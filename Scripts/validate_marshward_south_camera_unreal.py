"""Probe the nominal boom and fixed-pivot camera turns without entering PIE."""

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LAYOUT = ROOT / "ArtSource/Blender/Environment/MarshwardGreybox/layout.json"
WORLD_PATH = "/Game/Maps/L_MarshwardCauseway_Greybox.L_MarshwardCauseway_Greybox"
PITCHES = (-10, -25)
CORNER_TURNS = ((-90, -135, 180), (0, 45, 90))


def stations(route):
    north, turn, west = route[-3:]
    x, y, z = turn
    if not (north[0] == x and north[1] - y > 700 and north[2] == z and
            west[1] == y and x - west[0] > 500 and west[2] == z):
        raise ValueError("Expected the flat southbound-to-westbound connector")
    return (
        ("east_return", (x, y + 700, z), "Marshward_EastReturn", (-90, 90)),
        ("corner", (x, y, z), "Marshward_SouthReturn", CORNER_TURNS[0] + CORNER_TURNS[1]),
        ("south_connector", (x - 500, y, z), "Marshward_SouthReturn", (180, 0)),
    )


def camera_center(pivot, arm_length, pitch, yaw):
    pitch, yaw = math.radians(pitch), math.radians(yaw)
    forward = (math.cos(pitch) * math.cos(yaw),
               math.cos(pitch) * math.sin(yaw), math.sin(pitch))
    return tuple(origin - arm_length * axis for origin, axis in zip(pivot, forward))


def corner_sweeps(pivot, arm, radius, pitch, headings):
    """Enclose the camera tip's circular path with padded straight sphere sweeps."""
    horizontal = arm * math.cos(math.radians(pitch))
    for start, end in zip(headings, headings[1:]):
        # -135 to +180 is a -45 degree turn, not a 315 degree detour.
        delta = math.remainder(end - start, 360)
        if not delta:
            raise ValueError("Orbit leg must change heading")
        steps = math.ceil(abs(delta) / 5)
        step = delta / steps
        # Maximum arc-to-chord distance occurs at the midpoint. Round up in cm.
        gap = horizontal * (1 - math.cos(math.radians(step / 2)))
        padding = math.ceil(1000 * gap) / 1000
        assert 0 <= padding <= 0.5, f'Corner approximation exceeds 0.5 cm: {padding}'
        a = camera_center(pivot, arm, pitch, start)
        for i in range(1, steps + 1):
            b = camera_center(pivot, arm, pitch, start + step * i)
            yield a, b, radius + padding
            a = b


def check_orbit_control(marker, arm, radius, sphere, hit_label):
    # Offset only the mathematical pivot so the camera passes through the
    # saved marker at 22.5 degrees. Approach from clear space, not inside it.
    pivot = camera_center(marker, arm, 0, 202.5)
    sweeps = list(corner_sweeps(pivot, arm, radius, 0, (0, 45)))
    first, last = sphere(*sweeps[0]), sphere(*sweeps[-1])
    assert not first and not last, "Orbit control flanks blocked"
    for sweep in sweeps[1:-1]:
        hit = sphere(*sweep)
        if hit:
            assert hit_label(hit) == "Marshward_ArrivalMarker", f"Expected ArrivalMarker, got {hit_label(hit)}"
            return
    raise AssertionError("Orbit control missed Marshward_ArrivalMarker")


def check_corner(pivot, arm, radius, sphere, hit_label):
    checked = 0
    for pitch in PITCHES:
        for headings in CORNER_TURNS:
            sweeps = corner_sweeps(pivot, arm, radius, pitch, headings)
            for index, (a, b, padded) in enumerate(sweeps, 1):
                hit = sphere(a, b, padded)
                assert not hit, (
                    f'Corner camera envelope blocked: pitch={pitch} headings={headings} '
                    f'segment={index} radius={padded:g} actor={hit_label(hit)}'
                )
                checked += 1
    return checked


def main():
    import unreal

    editor = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    world = editor.get_editor_world()
    assert world and world.get_path_name() == WORLD_PATH and not editor.get_game_world(), (
        "Open saved Causeway outside PIE and allow the world to settle first"
    )
    layout = json.loads(LAYOUT.read_text())

    mode_class = world.get_world_settings().get_editor_property("default_game_mode")
    if not mode_class:
        settings = unreal.get_default_object(unreal.GameMapsSettings)
        mode_path = settings.get_editor_property("global_default_game_mode").to_dict()["path_string"]
        mode_class = unreal.load_class(None, mode_path)
    assert mode_class, "No default game mode"
    mode = unreal.get_default_object(mode_class)
    pawn_class = mode.get_editor_property("default_pawn_class")
    assert pawn_class and pawn_class.get_path_name() == "/Script/Embermere.EmbermereCharacter", pawn_class
    pawn = unreal.get_default_object(pawn_class)
    boom = pawn.get_editor_property("camera_boom")
    capsule = pawn.get_editor_property("capsule_component")
    arm = boom.get_editor_property("target_arm_length")
    radius = boom.get_editor_property("probe_size")
    pivot_height = capsule.get_unscaled_capsule_half_height()
    assert all(math.isfinite(v) and v > 0 for v in (arm, radius, pivot_height))
    assert boom.get_editor_property("do_collision_test")
    assert boom.get_editor_property("probe_channel") == unreal.CollisionChannel.ECC_CAMERA
    assert boom.get_editor_property("use_pawn_control_rotation")
    assert boom.get_editor_property("inherit_pitch") and boom.get_editor_property("inherit_yaw")
    assert not boom.get_editor_property("enable_camera_lag")
    assert not boom.get_editor_property("enable_camera_rotation_lag")
    for name in ("target_offset", "socket_offset", "relative_location"):
        v = boom.get_editor_property(name)
        assert (v.x, v.y, v.z) == (0, 0, 0), (name, v)

    def sphere(start, end, probe_radius):
        return unreal.SystemLibrary.sphere_trace_single(
            world, unreal.Vector(*start), unreal.Vector(*end), probe_radius,
            unreal.TraceTypeQuery.ECC_CAMERA, False, [], unreal.DrawDebugTrace.NONE, False,
        )

    def hit_label(hit):
        actor = hit.to_dict().get("hit_actor") if hit else None
        return actor.get_actor_label() if actor else "<unresolved>"

    mx, my, mz = next(row[2] for row in layout["kit"] if row[0] == "ArrivalMarker")
    control_pivot = (mx + 300, my, mz + pivot_height)
    control = sphere(control_pivot, camera_center(control_pivot, arm, 0, 0), radius)
    assert control and hit_label(control) == "Marshward_ArrivalMarker", "Camera blocker control missed"
    check_orbit_control((mx, my, mz + pivot_height), arm, radius, sphere, hit_label)
    unreal.log(f"MARSHWARD_SOUTH_CAMERA_CONTROL: {hit_label(control)} arm={arm:g} radius={radius:g} pivot_height={pivot_height:g}")

    clear = blocked = corner_clear = 0
    for name, (x, y, z), owner, headings in stations(layout["route"]):
        support = unreal.SystemLibrary.line_trace_single(
            world, unreal.Vector(x, y, z + 300), unreal.Vector(x, y, z - 20),
            unreal.TraceTypeQuery.ECC_VISIBILITY, False, [], unreal.DrawDebugTrace.NONE, False,
        )
        assert support and hit_label(support) == owner, (name, owner, hit_label(support))
        floor = support.to_dict()["impact_point"].z
        assert abs(floor - z) < 0.5, (name, floor, z)
        pivot = (x, y, floor + pivot_height)
        for yaw in headings:
            for pitch in PITCHES:
                hit = sphere(pivot, camera_center(pivot, arm, pitch, yaw), radius)
                if hit:
                    blocked += 1
                    unreal.log(f"MARSHWARD_SOUTH_CAMERA_BLOCKED: {name} yaw={yaw} pitch={pitch} actor={hit_label(hit)}")
                else:
                    clear += 1
        if name == "corner":
            corner_clear = check_corner(pivot, arm, radius, sphere, hit_label)
    assert clear + blocked == 20
    assert corner_clear == 72, f"Expected 72 corner sweeps, got {corner_clear}"
    unreal.log(f"EMBERMERE_MARSHWARD_CORNER_ORBIT_SUCCESS: {corner_clear} clear padded sweeps, 4 quarter turns, 2 clear flanks, 1 marker hit")
    unreal.log(f"EMBERMERE_MARSHWARD_SOUTH_CAMERA_DIAGNOSTIC_COMPLETE: {clear} clear, {blocked} blocked, 3 supports, 1 positive control")


if __name__ == "__main__":
    main()
