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
        self.well = next(a for a in actors if a.get_actor_label() == self.module.WELL_LABEL)
        self.service = self.well.get_component_by_class.return_value
        self.service.get_editor_property.return_value = self.unreal.EditorAssetLibrary.load_asset.return_value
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
        self.board = next(a for a in actors if a.get_actor_label() == self.module.BOARD_LABEL)
        self.marker = {"show_world_marker": True, "marker_height": 305.0}
        self.board.get_component_by_class.return_value.get_editor_property.side_effect = self.marker.__getitem__
        self.unreal.Vector.side_effect = lambda x, y, z: SimpleNamespace(x=x, y=y, z=z)
        self.transform = self.board.get_actor_transform.return_value
        self.transform.transform_location.side_effect = lambda local: SimpleNamespace(
            x=-1560 + local.x, y=-260 + local.y, z=local.z
        )
        self.panel = Mock()
        self.panel.get_actor_label.return_value = "Embermere_FenwatchNoticeBoard_Road_01"
        self.panel.get_component_by_class.return_value = None
        self.actors = actors + [self.start, self.presentation, self.panel]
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
            if round(start[0], 2) == -1225.83 and round(start[1], 2) == -1559.70:
                if fault == "well_ground" and start[2] == 250:
                    return self.hit("StrayCrate")
                if fault == "well_cover" and end == (-950, -1600, 90):
                    return self.hit("LowRoof", 110)
            if start == (1200.0, 310.0, 125.0):
                return self.hit("Embermere_BoundaryFence_GateSouth_01")
            if start[:2] == end[:2]:
                if fault == "shelter_floor" and start[:2] == (-2265, -740):
                    return self.hit("VillageTable")
                if fault == "road_gap" and start[:2] == (-1845, -415):
                    return None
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
            if fault == "shelter_post" and start == (-2195, -1010, 155) and end == (-2195, -380, 155):
                return self.hit("ShelterPost", 155)
            if fault == "road_cover" and start == (-1845, -415, 185) and end == (-1560, -260, 90):
                return self.hit("RoadCover", 120)
            if start in ((-2230, -380, 185), (-1845, -415, 185)):
                if fault == "marker_cover" and end == (-1560, -260, 305):
                    return self.hit("MarkerCover", 260)
                if end == (-1560, -260, 185):
                    if fault == "panel_miss":
                        return None
                    if fault == "wrong_panel":
                        return self.hit("ForeignNotice", 185)
                    return SimpleNamespace(to_dict=lambda: {"hit_actor": self.panel})
            return None

        with patch.object(self.module, "trace", side_effect=trace) as probe:
            self.module.main()
        return probe.call_args_list

    def test_existing_connection_has_39_supports_and_six_width_rays(self):
        probes = self.run_validation()
        self.assertEqual(len(probes), 10 + 30 + 5 + 1 + 39 + 6 + 12 + 6 + 2 + 51 + 12 + 4 + 1 + 6 + 8)
        self.unreal.log.assert_any_call(
            "EMBERMERE_STILL_WATERS_CONNECTION_SUCCESS: 39 terrain supports, six player-width rays"
        )

    def test_well_arrival_needs_ground_and_diagonal_f_clearance_before_the_stance(self):
        for fault, reason in (("well_ground", "StrayCrate"), ("well_cover", "LowRoof")):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.run_validation(fault)
                self.assertIn(reason, self.unreal.log_error.call_args.args[0])

    def test_well_arrival_spans_three_lanes_and_three_depths(self):
        probes = self.run_validation()
        eyes = {(round(p.args[1][0], 1), round(p.args[1][1], 1))
                for p in probes if p.args[2] == (-950, -1600, 90)}
        self.assertEqual(eyes, {
            (-1225.8, -1559.7), (-1191.8, -1551.4), (-1157.8, -1543.1),
            (-1219.9, -1584.0), (-1185.9, -1575.7), (-1151.9, -1567.4),
            (-1214.0, -1608.3), (-1180.0, -1600.0), (-1146.0, -1591.7),
        })

    def test_f_range_alone_is_not_rest_range_and_height_counts(self):
        owners = {self.module.WELL_LABEL: self.well}
        with patch.object(self.module, "trace", return_value=None):
            # Both clear samples are inside 350 cm. Even 290 cm in plan
            # is outside 300 cm once the standing center is included.
            for x in (-1270, -1240):
                with self.subTest(x=x), self.assertRaises(SystemExit):
                    self.module.require_well_target(None, (x, -1600), owners, 350, 300)
            self.module.require_well_target(None, (-1180, -1600), owners, 350, 300)

    def test_only_clear_equal_or_nearer_owners_compete_with_the_well(self):
        other = Mock()
        owners = {self.module.WELL_LABEL: self.well, "Other": other}
        with patch.object(self.module, "trace", return_value=None) as probe:
            for x in (-1380, -1410, -1420):
                with self.subTest(x=x):
                    other.get_actor_location.return_value = SimpleNamespace(x=x, y=-1600, z=0)
                    if x == -1420:  # farther away but still inside F range
                        self.module.require_well_target(None, (-1180, -1600), owners, 350, 300)
                    else:
                        with self.assertRaises(SystemExit):
                            self.module.require_well_target(None, (-1180, -1600), owners, 350, 300)
            other.get_actor_location.return_value = SimpleNamespace(x=-1380, y=-1600, z=0)
            probe.side_effect = lambda w, a, b: self.hit("Screen") if b == (-1380, -1600, 90) else None
            self.module.require_well_target(None, (-1180, -1600), owners, 350, 300)

    def test_canonical_radius_does_not_cover_a_disconnected_well(self):
        for service, data in ((None, None), (self.service, None), (self.service, Mock())):
            with self.subTest(service=service, data=data):
                self.well.get_component_by_class.side_effect = (
                    lambda cls: service if cls == self.unreal.EmbermereRestServiceComponent else self.service
                )
                self.service.get_editor_property.return_value = data
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("well service data", self.unreal.log_error.call_args.args[0])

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

    def test_board_connection_preserves_the_two_legs_and_the_quest_handoff(self):
        probes = self.run_validation()
        self.unreal.log.assert_any_call(
            "EMBERMERE_MARA_BOARD_CONNECTION_SUCCESS: 51 terrain supports, twelve player-width rays, "
            "two board hits, two marker sightlines, Mara-only / neutral / board-only F ranges"
        )
        for start, end in (
            ((-2230, -1010, 95), (-2230, -380, 95)),
            ((-2230, -380, 155), (-1460, -450, 155)),
            ((-1845, -415, 185), (-1560, -260, 90)),
        ):
            self.assertIn((start, end), [p.args[1:] for p in probes])

    def test_board_connection_rejects_faults_away_from_saved_stances(self):
        for fault, reason in (("shelter_floor", "VillageTable"), ("road_gap", "rather than zone ground"),
                              ("shelter_post", "ShelterPost"), ("road_cover", "RoadCover")):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.run_validation(fault)
                self.assertIn(reason, self.unreal.log_error.call_args.args[0])

    def test_board_needs_its_own_physical_face_and_uncovered_marker_anchor(self):
        for fault, reason in (("panel_miss", "None"), ("wrong_panel", "ForeignNotice"),
                              ("marker_cover", "MarkerCover")):
            with self.subTest(fault=fault):
                with self.assertRaises(SystemExit):
                    self.run_validation(fault)
                self.assertIn(reason, self.unreal.log_error.call_args.args[0])

    def test_duplicate_board_owner_does_not_collapse_to_a_single_f_candidate(self):
        duplicate = Mock()
        duplicate.get_actor_label.return_value = self.module.BOARD_LABEL
        self.actors.append(duplicate)
        with self.assertRaises(SystemExit):
            self.run_validation()
        self.assertIn("duplicate F owner", self.unreal.log_error.call_args.args[0])

    def test_clear_rays_do_not_excuse_a_disabled_or_lowered_marker(self):
        for enabled, height in ((False, 305.0), (True, 250.0)):
            with self.subTest(enabled=enabled, height=height):
                self.marker.update(show_world_marker=enabled, marker_height=height)
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("service marker", self.unreal.log_error.call_args.args[0])

    def test_marker_uses_the_service_root_not_an_unscaled_vertical_offset(self):
        for delta_x, scale_z in ((0, 0.5), (12, 1), (0, -1)):
            with self.subTest(delta_x=delta_x, scale_z=scale_z):
                self.transform.transform_location.side_effect = lambda p: SimpleNamespace(
                    x=-1560 + delta_x, y=-260, z=p.z * scale_z
                )
                with self.assertRaises(SystemExit):
                    self.run_validation()
                self.assertIn("marker anchor", self.unreal.log_error.call_args.args[0])

    def test_both_marker_rays_end_at_the_actual_transformed_point_within_tolerance(self):
        self.transform.transform_location.side_effect = lambda p: SimpleNamespace(
            x=-1560.04, y=-260, z=p.z + 0.02
        )
        endpoints = [p.args[1:] for p in self.run_validation()]
        for eye in ((-2230, -380, 185), (-1845, -415, 185)):
            self.assertIn((eye, (-1560.04, -260, 305.02)), endpoints)
            self.assertNotIn((eye, (-1560, -260, 305)), endpoints)

    def test_competing_service_cannot_claim_the_bend_or_road_midpoint(self):
        owners = {a.get_actor_label(): a for a in self.actors if a.get_component_by_class(None)}
        competitor = Mock()
        owners["OtherService"] = competitor
        with patch.object(self.module, "require_grounded_connection", return_value=24):
            for x, y, name in ((-2230, -380, "bend"), (-1845, -415, "road midpoint")):
                with self.subTest(name=name):
                    competitor.get_actor_location.return_value = SimpleNamespace(x=x, y=y, z=95)
                    with self.assertRaises(SystemExit):
                        self.module.require_mara_board_connection(None, self.actors, owners, 350)
                    self.assertIn(name + " F range", self.unreal.log_error.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
