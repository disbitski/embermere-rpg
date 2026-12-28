"""Regressions for the ordered Causeway route, support, and clearance."""

import json
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from marshward_route_clearance import require_ordered_route


SCRIPTS = Path(__file__).resolve().parent
LAYOUT = SCRIPTS.parent / "ArtSource/Blender/Environment/MarshwardGreybox/layout.json"


class ReachedMarkerControl(Exception):
    """Stop the host fixture after the full route loop."""


class RouteLayoutTests(unittest.TestCase):
    def setUp(self):
        self.layout = json.loads(LAYOUT.read_text())

    def test_saved_waypoints_match_anchors(self):
        self.assertEqual(require_ordered_route(self.layout), [tuple(p) for p in self.layout['route']])

    def test_shifted_ramp_endpoint_is_rejected_even_on_same_axis(self):
        self.layout['route'][2][1] -= 10
        with self.assertRaisesRegex(ValueError, 'Waypoint 2'):
            require_ordered_route(self.layout)

    def test_reversing_closed_route_is_rejected(self):
        self.layout['route'].reverse()
        with self.assertRaisesRegex(ValueError, 'Waypoint 1'):
            require_ordered_route(self.layout)

    def test_moved_ramp_does_not_certify_stale_route(self):
        ramp = next(row for row in self.layout['kit'] if row[0] == 'ReturnRamp')
        ramp[2][0] += 10
        with self.assertRaisesRegex(ValueError, 'Waypoint 5'):
            require_ordered_route(self.layout)

    def test_dressing_validator_rejects_open_loop_before_loading_mesh_assets(self):
        self.layout['route'][-1][0] = 10
        load_asset = Mock(side_effect=AssertionError('Bad manifest reached a mesh load'))
        unreal = SimpleNamespace(load_asset=load_asset)
        with patch.dict(sys.modules, unreal=unreal):
            validate = runpy.run_path(str(SCRIPTS / 'validate_marshward_marsh_unreal.py'))['validate_dressing']
            with patch.object(Path, 'read_text', return_value=json.dumps(self.layout)):
                with self.assertRaisesRegex(ValueError, 'close at arrival'):
                    validate([])
        load_asset.assert_not_called()

    def test_live_validator_rejects_open_loop_before_any_trace(self):
        self.layout["route"][-1][0] = 10
        trace = Mock(side_effect=AssertionError("Bad manifest reached a collision trace"))
        unreal = SimpleNamespace(
            UnrealEditorSubsystem=object(),
            get_editor_subsystem=lambda _: SimpleNamespace(
                get_editor_world=lambda: SimpleNamespace(
                    get_path_name=lambda: self.layout["map"] + ".L_MarshwardCauseway_Greybox"
                )
            ),
            SystemLibrary=SimpleNamespace(line_trace_single=trace),
            Vector=lambda *xyz: xyz,
            TraceTypeQuery=SimpleNamespace(ECC_VISIBILITY=0),
            DrawDebugTrace=SimpleNamespace(NONE=0),
        )
        with patch.dict(sys.modules, unreal=unreal):
            validate = runpy.run_path(str(SCRIPTS / "validate_marshward_greybox_traces_unreal.py"))["main"]
            with patch.object(Path, "read_text", return_value=json.dumps(self.layout)):
                with self.assertRaisesRegex(ValueError, "close at arrival"):
                    validate()
        trace.assert_not_called()

    def validate_with_ramp_hits(self, wrong_ramp=None, height_error=0, wrong_join=None,
                                prefer_ramp=False, clearance_trace=None,
                                starts=(((0, 0, 100), 90),), reject_trace=False,
                                wrong_origin_hit=None, unwalkable_ramp=None,
                                deck_gap=None, wrong_deck_owner=None,
                                floor_response_fault=None, pawn_response='block',
                                pawn_query=True, prefer_south=False, return_fault=None, return_height=0):
        ramp_labels = ('ArrivalRamp', 'ReturnRamp')
        platform_labels = ('ArrivalIsland', 'RuinIsland', 'EastReturn', 'SouthReturn')
        span_labels = tuple(f'Span{i:02d}' for i in range(1, 8))
        join_owners = ('ArrivalIsland', 'Span01', 'RuinIsland', 'EastReturn')
        def collision_component(label):
            return SimpleNamespace(
                is_query_collision_enabled=lambda: True,
                get_collision_object_type=lambda: 'static',
                get_collision_response_to_channel=lambda channel: (
                    'ignore' if channel == 'pawn' and label == floor_response_fault else 'block'
                ),
            )
        actors = {label: SimpleNamespace(
            get_actor_label=lambda label=label: 'Marshward_' + label,
            get_component_by_class=lambda _, label=label: collision_component(label),
        ) for label in (*ramp_labels, *platform_labels, *span_labels, 'BasinCatch')}

        class PlayerStart:
            def __init__(self, position, yaw):
                self.position = SimpleNamespace(**dict(zip('xyz', position)))
                self.rotation = SimpleNamespace(yaw=yaw)

            def get_actor_label(self):
                return 'PlayerStart'

            def get_actor_location(self):
                return self.position

            def get_actor_rotation(self):
                return self.rotation

        origin_hits = 0

        def trace(_world, start, end, *_):
            nonlocal origin_hits
            if reject_trace:
                raise AssertionError('Invalid PlayerStart reached a collision trace')
            if start == (-1000, 650, 200):
                raise ReachedMarkerControl
            if start[:2] != end[:2]:
                return clearance_trace(start, end) if clearance_trace else None
            x, y, top = start
            z = top - 300
            actual_z = z
            join = None
            if abs(x) <= 50 and y in (900, 1500):
                join = 0 if y == 900 else 1
            elif abs(y - 6400) <= 50 and x in (1500, 2100):
                join = 2 if x == 1500 else 3
            if 900 < y < 1500 and abs(x) <= 50 and z > 0:
                ramp = 0
            elif 1500 < x < 2100 and abs(y - 6400) <= 50 and 0 < z < 120:
                ramp = 1
            else:
                ramp = None
            if z == 0 and (x, y) in ((-50, 0), (0, 0), (50, 0), (0, -50), (0, 50)):
                label = 'BasinCatch' if origin_hits == wrong_origin_hit else 'ArrivalIsland'
                origin_hits += 1
            elif join is not None:
                if join == wrong_join:
                    label = 'BasinCatch'
                else:
                    label = ramp_labels[join // 2] if prefer_ramp else join_owners[join]
            elif z == 120 and abs(x) <= 50 and 1500 < y < 5400:
                if (x, y) == deck_gap:
                    return None
                label = 'BasinCatch' if (x, y) == wrong_deck_owner else span_labels[int((y - 1500) // 600)]
            elif z == 0 and x >= 100:
                # Saved footprints, independent of the validator's manifest arithmetic.
                if x <= 1300 and not prefer_south:
                    label = 'ArrivalIsland'
                elif y > 600 or (y >= 400 and not prefer_south):
                    label = 'EastReturn'
                else:
                    label = 'SouthReturn'
                if return_fault and (x, y) == return_fault[:2]:
                    label = return_fault[2]
                    if label is None:
                        return None
                    actual_z = return_height
            else:
                label = 'BasinCatch' if ramp is None or ramp == wrong_ramp else ramp_labels[ramp]
                if ramp == 0:
                    actual_z += height_error
            return SimpleNamespace(
                walkable=ramp is None or ramp != unwalkable_ramp,
                to_dict=lambda: {
                    'impact_point': SimpleNamespace(z=actual_z),
                    'impact_normal': SimpleNamespace(z=0.980581),
                    'hit_actor': actors[label],
                },
            )

        editor, actor_subsystem = object(), object()
        mode_class, pawn_class = object(), object()
        movement = SimpleNamespace(is_walkable=lambda hit: hit.walkable, get_walkable_floor_z=lambda: 0.71)
        capsule = SimpleNamespace(
            is_query_collision_enabled=lambda: pawn_query,
            get_collision_object_type=lambda: 'pawn',
            get_collision_response_to_channel=lambda channel: pawn_response if channel == 'static' else 'block',
        )
        defaults = {
            mode_class: SimpleNamespace(get_editor_property={'default_pawn_class': pawn_class}.__getitem__),
            pawn_class: SimpleNamespace(get_editor_property={
                'character_movement': movement, 'capsule_component': capsule,
            }.__getitem__),
        }
        settings = SimpleNamespace(get_editor_property={'default_game_mode': mode_class}.__getitem__)
        world = SimpleNamespace(
            get_path_name=lambda: self.layout['map'] + '.L_MarshwardCauseway_Greybox',
            get_world_settings=lambda: settings,
        )
        level_actors = [*actors.values(), *(PlayerStart(*spec) for spec in starts)]
        subsystems = {
            editor: SimpleNamespace(get_editor_world=lambda: world),
            actor_subsystem: SimpleNamespace(get_all_level_actors=lambda: level_actors),
        }
        unreal = SimpleNamespace(
            UnrealEditorSubsystem=editor, EditorActorSubsystem=actor_subsystem,
            PlayerStart=PlayerStart,
            StaticMeshComponent=object(),
            CollisionChannel=SimpleNamespace(ECC_PAWN='pawn'),
            CollisionResponseType=SimpleNamespace(ECR_BLOCK='block'),
            get_editor_subsystem=subsystems.__getitem__, log=Mock(),
            get_default_object=defaults.__getitem__,
            SystemLibrary=SimpleNamespace(line_trace_single=trace), Vector=lambda *xyz: xyz,
            TraceTypeQuery=SimpleNamespace(ECC_VISIBILITY=0), DrawDebugTrace=SimpleNamespace(NONE=0),
        )
        with patch.dict(sys.modules, unreal=unreal):
            validate = runpy.run_path(str(SCRIPTS / 'validate_marshward_greybox_traces_unreal.py'))['main']
            validate()

    def test_live_route_requires_exactly_one_player_start(self):
        correct = ((0, 0, 100), 90)
        for starts in ((), (correct, correct)):
            with self.subTest(count=len(starts)), self.assertRaisesRegex(AssertionError, 'Expected one PlayerStart'):
                self.validate_with_ramp_hits(starts=starts, reject_trace=True)

    def test_live_route_rejects_player_start_off_arrival_origin(self):
        for position in ((10, 0, 100), (0, 10, 100), (0, 0, 110)):
            with self.subTest(position=position), self.assertRaisesRegex(AssertionError, 'PlayerStart position'):
                self.validate_with_ramp_hits(starts=((position, 90),), reject_trace=True)

    def test_live_route_rejects_player_start_facing_away(self):
        with self.assertRaisesRegex(AssertionError, 'PlayerStart yaw'):
            self.validate_with_ramp_hits(starts=(((0, 0, 100), -90),), reject_trace=True)

    def test_matching_height_from_wrong_actor_is_rejected_at_each_origin_sample(self):
        for hit in range(6):
            with self.subTest(hit=hit), self.assertRaisesRegex(
                AssertionError, 'Arrival origin support owner.*Marshward_ArrivalIsland.*Marshward_BasinCatch'
            ):
                self.validate_with_ramp_hits(wrong_origin_hit=hit)

    def test_matching_height_from_wrong_actor_does_not_certify_either_ramp(self):
        for ramp, label in enumerate(('ArrivalRamp', 'ReturnRamp')):
            with self.subTest(ramp=label), self.assertRaisesRegex(AssertionError, 'Ramp support owner.*' + label):
                self.validate_with_ramp_hits(wrong_ramp=ramp)

    def test_ramp_joins_accept_either_intended_owner(self):
        for prefer_ramp in (False, True):
            with self.subTest(prefer_ramp=prefer_ramp), self.assertRaises(ReachedMarkerControl):
                self.validate_with_ramp_hits(prefer_ramp=prefer_ramp)

    def test_correct_height_from_a_third_actor_is_rejected_at_every_join(self):
        for join, platform in enumerate(('ArrivalIsland', 'Span01', 'RuinIsland', 'EastReturn')):
            with self.subTest(platform=platform), self.assertRaisesRegex(AssertionError, 'Ramp join owner.*' + platform):
                self.validate_with_ramp_hits(wrong_join=join)

    def test_coplanar_return_joins_allow_either_platform(self):
        for prefer_south in (False, True):
            with self.subTest(prefer_south=prefer_south), self.assertRaises(ReachedMarkerControl):
                self.validate_with_ramp_hits(prefer_south=prefer_south)

    def test_foreign_level_floor_cannot_certify_return_or_shared_ground(self):
        for xy in ((2650, 3100), (2750, 400), (2700, 500), (2650, 600),
                   (2700, 0), (1600, 50), (1300, -50), (100, 0)):
            with self.subTest(xy=xy), self.assertRaisesRegex(AssertionError, 'Return support owner.*BasinCatch'):
                self.validate_with_ramp_hits(return_fault=(*xy, 'BasinCatch'))

    def test_return_platforms_are_not_interchangeable_outside_overlap(self):
        for fault in ((2700, 300, 'EastReturn'), (2750, 700, 'SouthReturn'),
                      (1400, 0, 'ArrivalIsland'), (1600, -50, 'EastReturn')):
            with self.subTest(fault=fault), self.assertRaisesRegex(AssertionError, 'support owner'):
                self.validate_with_ramp_hits(return_fault=fault)

    def test_exclusive_sides_of_return_overlap_require_their_own_floor(self):
        for x in (2650, 2700, 2750):
            for y, wrong in ((398, 'EastReturn'), (602, 'SouthReturn')):
                with self.subTest(x=x, y=y), self.assertRaisesRegex(AssertionError, 'Return support owner'):
                    self.validate_with_ramp_hits(return_fault=(x, y, wrong))

    def test_return_edge_gap_or_two_cm_step_fails(self):
        with self.assertRaisesRegex(AssertionError, 'Missing return support'):
            self.validate_with_ramp_hits(return_fault=(2650, 398, None))
        for z in (-2, 2):
            with self.subTest(z=z), self.assertRaisesRegex(AssertionError, 'Unexpected return height'):
                self.validate_with_ramp_hits(return_fault=(2750, 602, 'EastReturn'), return_height=z)

    def test_correct_ramp_actor_cannot_bypass_height_tolerance(self):
        with self.assertRaisesRegex(AssertionError, 'Unexpected support'):
            self.validate_with_ramp_hits(height_error=2)

    def test_correct_ramp_owner_and_height_cannot_bypass_native_walkability(self):
        for ramp, label in enumerate(('ArrivalRamp', 'ReturnRamp')):
            with self.subTest(ramp=label), self.assertRaisesRegex(AssertionError, 'Unwalkable ramp support.*' + label):
                self.validate_with_ramp_hits(unwalkable_ramp=ramp)

    def test_recessed_deck_edge_is_checked_on_both_sides_of_join(self):
        for y in (2098, 2102):
            with self.subTest(y=y), self.assertRaisesRegex(AssertionError, 'Missing deck support.*2100'):
                self.validate_with_ramp_hits(deck_gap=(0, y))

    def test_correct_height_from_wrong_deck_owner_is_rejected_near_join(self):
        with self.assertRaisesRegex(AssertionError, 'Deck support owner.*5100.*Marshward_Span07.*Marshward_BasinCatch'):
            self.validate_with_ramp_hits(wrong_deck_owner=(50, 5102))

    def test_visible_floor_must_block_configured_pawn(self):
        with self.assertRaisesRegex(AssertionError, 'Marshward_Span04.*does not block pawn'):
            self.validate_with_ramp_hits(floor_response_fault='Span04')

    def test_configured_pawn_must_block_floor_object_type(self):
        for response in ('ignore', 'overlap'):
            with self.subTest(response=response), self.assertRaisesRegex(AssertionError, 'Pawn capsule does not block'):
                self.validate_with_ramp_hits(pawn_response=response)

    def test_configured_pawn_must_have_query_collision(self):
        with self.assertRaisesRegex(AssertionError, 'Pawn capsule.*query collision'):
            self.validate_with_ramp_hits(pawn_query=False)

    def test_blocked_clearance_reports_actor_leg_lane_height_and_impact(self):
        for actor_label in ('Marshward_TestBlocker', None):
            with self.subTest(actor_label=actor_label):
                def clearance_trace(start, end):
                    if (start, end) != ((-50, 100, 155), (-50, 200, 155)):
                        return None
                    blocker = SimpleNamespace(get_actor_label=lambda: actor_label) if actor_label else None
                    impact = SimpleNamespace(x=-50, y=140, z=155)
                    return SimpleNamespace(to_dict=lambda: {'hit_actor': blocker, 'impact_point': impact})

                with self.assertRaisesRegex(AssertionError, 'Route blocked') as error:
                    self.validate_with_ramp_hits(clearance_trace=clearance_trace)
                for detail in ('leg 1', 'lane offset +50 cm', '155 cm above route',
                               actor_label or '<unresolved actor>', '(-50.00, 140.00, 155.00)'):
                    self.assertIn(detail, str(error.exception))


if __name__ == "__main__":
    unittest.main()
