"""Fault injection for the saved Prowlers' target-plane clearance."""

import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch


def vector(x, y, z):
    return SimpleNamespace(x=x, y=y, z=z)


class ProwlerRingSupportTests(unittest.TestCase):
    def setUp(self):
        self.unreal = Mock()
        path = Path(__file__).with_name("validate_marsh_prowler_pull_lanes_unreal.py")
        spec = importlib.util.spec_from_file_location("prowler_pull_lanes_under_test", path)
        self.module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"unreal": self.unreal}):
            spec.loader.exec_module(self.module)
        self.world = self.unreal.EditorLevelLibrary.get_editor_world.return_value
        self.world.get_path_name.return_value = self.module.LEVEL_PATH + ".L_Embermere_Prototype"
        self.props = {"aggro_radius": 525.0, "trace_target_ring_surface": True,
                      "target_ring_height_offset": -79.0}
        self.enemies = {}
        for name, home in self.module.ENEMIES.items():
            actor = Mock()
            actor.get_actor_label.return_value = name
            actor.get_actor_location.return_value = vector(*home)
            actor.get_actor_scale3d.return_value = vector(1, 1, 1)
            actor.get_actor_rotation.return_value = SimpleNamespace(pitch=0, yaw=0, roll=0)
            actor.get_editor_property.side_effect = self.props.__getitem__
            actor.get_effective_target_ring_surface_clearance.return_value = 16.0
            actor.get_target_ring_segment_count.return_value = 48
            actor.are_target_ring_segments_non_colliding.return_value = True
            self.enemies[name] = actor
        self.pocket = Mock()
        self.pocket.get_actor_label.return_value = "Combat_Pocket_Ring"
        self.pocket.get_actor_bounds.return_value = (vector(2100, 800, 8), vector(750, 750, 4))
        self.component = self.pocket.get_component_by_class.return_value
        self.component.get_collision_enabled.return_value = self.unreal.CollisionEnabled.NO_COLLISION
        self.actors = [*self.enemies.values(), self.pocket]
        self.unreal.get_editor_subsystem.return_value.get_all_level_actors.return_value = self.actors

    @staticmethod
    def hit(name, height=0):
        owner = Mock()
        owner.get_actor_label.return_value = name
        return SimpleNamespace(to_dict=lambda: {"hit_actor": owner, "impact_point": vector(0, 0, height)})

    def validate(self, fault=None):
        def probe(world, start, end, ignored=None):
            if start == (1200, 310, 125):
                return self.hit("Embermere_BoundaryFence_GateSouth_01")
            if end == (2300, 500, 185):
                return self.hit(self.module.COVER_ACTOR_LABEL)
            if start[:2] != end[:2]:
                return None
            if start == (1900, 300, 159):
                if fault == "miss":
                    return None
                if fault == "foreign":
                    return self.hit("NewFloorAtZero")
                if fault == "height":
                    return self.hit("Zone_Ground_Embermere_Glen", -1)
            return self.hit("Zone_Ground_Embermere_Glen", 0.0001)

        with patch.object(self.module, "trace", side_effect=probe) as trace:
            self.module.main()
        return trace.call_args_list

    def test_each_home_uses_native_segment_and_ignores_only_itself(self):
        calls = self.validate()
        for name, (x, y, z) in self.module.ENEMIES.items():
            matches = [c.args for c in calls if c.args[1][:2] == (x, y) == c.args[2][:2]]
            self.assertEqual(matches, [(self.world, (x, y, z + 64), (x, y, z - 640), [self.enemies[name]])])
        self.pocket.get_actor_bounds.assert_called_once_with(False)

    def test_clear_pull_lanes_cannot_mask_missing_foreign_or_lower_ground(self):
        for fault in ("miss", "foreign", "height"):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.validate(fault)
                self.assertIn("Starter_Enemy_01", self.unreal.log_error.call_args.args[0])

    def test_raised_visual_top_rejects_even_when_all_support_traces_still_hit_ground(self):
        self.pocket.get_actor_bounds.return_value = (vector(2100, 800, 9), vector(750, 750, 4))
        with self.assertRaises(SystemExit):
            self.validate()
        self.assertIn("clearance", self.unreal.log_error.call_args.args[0])

    def test_tracing_and_fallback_are_independently_required(self):
        for key, value in (("trace_target_ring_surface", False), ("target_ring_height_offset", -84.0)):
            with self.subTest(key=key), patch.dict(self.props, {key: value}):
                with self.assertRaises(SystemExit):
                    self.validate()
                self.assertIn("Starter_Enemy_01", self.unreal.log_error.call_args.args[0])

    def test_loaded_instance_override_and_colliding_pocket_reject(self):
        enemy = self.enemies["Starter_Enemy_03"]
        enemy.get_effective_target_ring_surface_clearance.return_value = 14
        with self.assertRaises(SystemExit):
            self.validate()
        self.assertIn("Starter_Enemy_03", self.unreal.log_error.call_args.args[0])
        enemy.get_effective_target_ring_surface_clearance.return_value = 16
        self.component.get_collision_enabled.return_value = self.unreal.CollisionEnabled.QUERY_ONLY
        with self.assertRaises(SystemExit):
            self.validate()
        self.assertIn("Combat_Pocket_Ring", self.unreal.log_error.call_args.args[0])

    def test_nonfinite_and_unsupported_plane_transforms_reject(self):
        enemy = self.enemies["Starter_Enemy_02"]
        for method, bad_value in (
            ("get_effective_target_ring_surface_clearance", float("nan")),
            ("get_actor_scale3d", vector(1, 1, 0.5)),
            ("get_actor_rotation", SimpleNamespace(pitch=10, yaw=0, roll=0)),
            ("get_target_ring_segment_count", 47),
            ("are_target_ring_segments_non_colliding", False),
        ):
            with self.subTest(method=method), patch.object(enemy, method, return_value=bad_value):
                with self.assertRaises(SystemExit):
                    self.validate()
                self.assertIn("Starter_Enemy_02", self.unreal.log_error.call_args.args[0])

    def test_missing_pocket_is_not_a_zero_height_control(self):
        self.actors.remove(self.pocket)
        with self.assertRaises(SystemExit):
            self.validate()
        self.assertIn("Combat_Pocket_Ring", self.unreal.log_error.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
