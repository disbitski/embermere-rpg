"""Host fault injection for the initialized board-to-well route guard."""

import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch


class StillWatersConnectionTests(unittest.TestCase):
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
        actors = []
        for name, home, _, _ in self.module.OWNERS:
            actor = Mock()
            actor.get_actor_label.return_value = name
            actor.get_actor_location.return_value = SimpleNamespace(x=home[0], y=home[1], z=home[2])
            actors.append(actor)
        self.unreal.get_editor_subsystem.return_value.get_all_level_actors.return_value = actors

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
            return None

        with patch.object(self.module, "trace", side_effect=trace) as probe:
            self.module.main()
        return probe.call_args_list

    def test_existing_connection_has_39_supports_and_six_width_rays(self):
        probes = self.run_validation()
        self.assertEqual(len(probes), 10 + 30 + 5 + 1 + 39 + 6)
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


if __name__ == "__main__":
    unittest.main()
