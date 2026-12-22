"""Host fault injection for the initialized Fenwatch approach guards."""

import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch


class PlayerStart(Mock):
    pass


class FenwatchInteractionApproachTests(unittest.TestCase):
    def setUp(self):
        self.unreal = Mock()
        path = Path(__file__).with_name("validate_fenwatch_interaction_approaches_unreal.py")
        spec = importlib.util.spec_from_file_location("fenwatch_approaches_under_test", path)
        self.module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"unreal": self.unreal}):
            spec.loader.exec_module(self.module)
        self.unreal.EditorLevelLibrary.get_editor_world.return_value.get_path_name.return_value = (
            self.module.LEVEL_PATH + ".L_Embermere_Prototype"
        )
        self.unreal.get_default_object.return_value.get_editor_property.return_value = 350.0
        self.unreal.EditorAssetLibrary.load_asset.return_value.get_editor_property.return_value = 300.0
        self.unreal.PlayerStart = PlayerStart
        actors = []
        for name, home, _, _ in self.module.OWNERS:
            actor = Mock()
            actor.get_actor_label.return_value = name
            actor.get_actor_location.return_value = SimpleNamespace(x=home[0], y=home[1], z=home[2])
            actors.append(actor)
        self.start = PlayerStart()
        self.start.get_actor_label.return_value = "PlayerStart_Embermere_Village"
        self.start.get_actor_location.return_value = SimpleNamespace(x=-2400, y=-1200, z=95)
        self.start.get_actor_rotation.return_value = SimpleNamespace(pitch=0, yaw=32, roll=0)
        self.start.get_component_by_class.return_value = None
        self.presentation = Mock()
        self.presentation.get_actor_label.return_value = "Embermere_FenwatchKeeper_Mara_Presentation_01"
        self.presentation.get_actor_location.return_value = SimpleNamespace(x=-2050, y=-850, z=0)
        self.presentation.get_component_by_class.return_value = None
        self.widget = Mock()
        self.widget.get_world_location.return_value = SimpleNamespace(x=-2050, y=-850, z=235)
        self.properties = {"enable_context_greeting": True, "context_greeting_radius": 420.0,
                           "context_greeting_widget": self.widget}
        self.presentation.get_editor_property.side_effect = self.properties.__getitem__
        self.actors = actors + [self.start, self.presentation]
        self.unreal.get_editor_subsystem.return_value.get_all_level_actors.return_value = self.actors

    @staticmethod
    def hit(name, z=0.0):
        actor = Mock()
        actor.get_actor_label.return_value = name
        return SimpleNamespace(to_dict=lambda: {
            "hit_actor": actor, "impact_point": SimpleNamespace(z=z),
        })

    def run_validation(self, fault=None):
        def trace(_world, start, end):
            if start == (1200.0, 310.0, 125.0):
                return self.hit("Embermere_BoundaryFence_GateSouth_01")
            if start[:2] == end[:2]:
                if fault == "arrival_ground" and start[:2] == (-2400, -1200):
                    return None
                if abs(start[0] + 1320) < 0.01 and abs(start[1] + 1025) < 0.01:
                    if fault == "missing":
                        return None
                    if fault == "wrong_owner":
                        return self.hit("ForeignPlatform")
                    if fault == "height":
                        return self.hit("Zone_Ground_Embermere_Glen", 20.0)
                return self.hit("Zone_Ground_Embermere_Glen")
            if fault == "blocked" and start[2] == end[2] == 155 and (
                abs(start[0] + 1460) < 35 and abs(start[1] + 450) < 10
                and abs(end[0] + 1180) < 35 and abs(end[1] + 1600) < 10
                and start[0] != -1460
            ):
                return self.hit("NewObstacle", 155.0)
            if fault == "greeting_cover" and start == (-2315.0, -1105.0, 185.0) and end == (-2050, -850, 235):
                return self.hit("GreetingCover", 200.0)
            return None

        with patch.object(self.module, "trace", side_effect=trace) as probe:
            self.module.main()
        return probe.call_args_list

    def test_existing_connection_has_39_supports_and_six_width_rays(self):
        probes = self.run_validation()
        self.assertEqual(len(probes), 10 + 30 + 5 + 1 + 39 + 6 + 12 + 6 + 2)
        self.unreal.log.assert_any_call(
            "EMBERMERE_STILL_WATERS_CONNECTION_SUCCESS: 39 terrain supports, six player-width rays"
        )

    def test_middle_ground_faults_reject_instead_of_passing_endpoints(self):
        for fault in ("missing", "wrong_owner", "height"):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.run_validation(fault)
                message = self.unreal.log_error.call_args.args[0]
                self.assertIn("Still Waters board-to-well connection", message)
                self.assertIn("(-1320.0, -1025.0)", message)

    def test_offset_connection_blocker_rejects_even_with_clear_stances(self):
        with self.assertRaises(SystemExit):
            self.run_validation("blocked")
        message = self.unreal.log_error.call_args.args[0]
        self.assertIn("Still Waters board-to-well connection", message)
        self.assertIn("hit NewObstacle", message)

    def test_arrival_success_includes_actual_start_and_greeting_handoff(self):
        self.run_validation()
        self.unreal.log.assert_any_call(
            "EMBERMERE_MARA_ARRIVAL_SUCCESS: 12 terrain supports, six player-width rays, "
            "two greeting sightlines and greeting-before-interaction range sequence"
        )

    def test_arrival_rejects_missing_and_duplicate_start(self):
        for starts in ([], [self.start, self.start]):
            with self.subTest(count=len(starts)):
                self.actors[:] = [a for a in self.actors if not isinstance(a, PlayerStart)] + starts
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("PlayerStart", self.unreal.log_error.call_args.args[0])

    def test_arrival_rejects_reversed_or_shifted_start(self):
        for location, yaw in (((-2400, -1200, 95), 212), ((-2450, -1210, 95), 32)):
            with self.subTest(location=location, yaw=yaw):
                self.start.get_actor_location.return_value = SimpleNamespace(x=location[0], y=location[1], z=location[2])
                self.start.get_actor_rotation.return_value.yaw = yaw
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("PlayerStart", self.unreal.log_error.call_args.args[0])

    def test_arrival_rejects_missing_ground_and_midpoint_greeting_cover(self):
        for fault, diagnostic in (("arrival_ground", "PlayerStart-to-Mara connection"),
                                  ("greeting_cover", "midpoint greeting sightline hit GreetingCover")):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.run_validation(fault)
                self.assertIn(diagnostic, self.unreal.log_error.call_args.args[0])

    def test_arrival_rejects_greeting_range_without_preview_window(self):
        for radius in (300.0, 600.0):
            with self.subTest(radius=radius):
                self.properties["context_greeting_radius"] = radius
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("greeting", self.unreal.log_error.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
