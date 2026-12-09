"""Regressions for the ordered Causeway route and ramp support."""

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

    def validate_with_ramp_hits(self, wrong_ramp=None, height_error=0):
        ramp_labels = ('Marshward_ArrivalRamp', 'Marshward_ReturnRamp')
        ramps = tuple(SimpleNamespace(get_actor_label=lambda label=label: label)
                      for label in ramp_labels)
        platform = SimpleNamespace(get_actor_label=lambda: 'Marshward_ArrivalIsland')

        def trace(_world, start, end, *_):
            if start == (-1000, 650, 200):
                raise ReachedMarkerControl
            if start[:2] != end[:2]:
                return None  # Horizontal clearance.
            x, y, top = start
            z = top - 300
            if 900 < y < 1500 and abs(x) <= 50 and z > 0:
                ramp = 0
            elif 1500 < x < 2100 and abs(y - 6400) <= 50 and 0 < z < 120:
                ramp = 1
            else:
                ramp = None
            owner = platform if ramp is None or ramp == wrong_ramp else ramps[ramp]
            actual_z = z + height_error if ramp == 0 else z
            return SimpleNamespace(to_dict=lambda: {
                'impact_point': SimpleNamespace(z=actual_z), 'hit_actor': owner,
            })

        editor, actor_subsystem = object(), object()
        world = SimpleNamespace(get_path_name=lambda: self.layout['map'] + '.L_MarshwardCauseway_Greybox')
        subsystems = {
            editor: SimpleNamespace(get_editor_world=lambda: world),
            actor_subsystem: SimpleNamespace(get_all_level_actors=lambda: [*ramps, platform]),
        }
        unreal = SimpleNamespace(
            UnrealEditorSubsystem=editor, EditorActorSubsystem=actor_subsystem,
            get_editor_subsystem=subsystems.__getitem__, log=Mock(),
            SystemLibrary=SimpleNamespace(line_trace_single=trace), Vector=lambda *xyz: xyz,
            TraceTypeQuery=SimpleNamespace(ECC_VISIBILITY=0), DrawDebugTrace=SimpleNamespace(NONE=0),
        )
        with patch.dict(sys.modules, unreal=unreal):
            validate = runpy.run_path(str(SCRIPTS / 'validate_marshward_greybox_traces_unreal.py'))['main']
            validate()

    def test_matching_height_from_wrong_actor_does_not_certify_either_ramp(self):
        for ramp, label in enumerate(('ArrivalRamp', 'ReturnRamp')):
            with self.subTest(ramp=label), self.assertRaisesRegex(AssertionError, 'Ramp support owner.*' + label):
                self.validate_with_ramp_hits(wrong_ramp=ramp)

    def test_ramp_interiors_accept_the_right_actors_without_locking_endpoint_owners(self):
        with self.assertRaises(ReachedMarkerControl):
            self.validate_with_ramp_hits()

    def test_correct_ramp_actor_cannot_bypass_height_tolerance(self):
        with self.assertRaisesRegex(AssertionError, 'Unexpected support'):
            self.validate_with_ramp_hits(height_error=2)


if __name__ == "__main__":
    unittest.main()
