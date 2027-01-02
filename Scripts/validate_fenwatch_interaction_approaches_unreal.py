"""Protect reachable Fenwatch F-interaction points in the initialized world."""

import math
import sys

import unreal


LEVEL_PATH = "/Game/Maps/L_Embermere_Prototype"
PLAYER_CENTER_Z = 95.0
PLAYER_HALF_WIDTH = 35.0
TRACE_HEIGHTS = (95.0, 155.0)
OWNERS = (
    (
        "Quest_Giver_Mara_Fenwatch",
        (-2050.0, -850.0, 140.0),
        (-2450.0, -1210.0),
        (-2230.0, -1010.0),
    ),
    (
        "Embermere_FenwatchQuartermaster_Service_01",
        (-1530.0, -1190.0, 0.0),
        (-1700.0, -950.0),
        (-1610.0, -1020.0),
    ),
    (
        "Embermere_FenwatchArmsmaster_Service_01",
        (-1320.0, -920.0, 0.0),
        (-950.0, -550.0),
        (-1200.0, -760.0),
    ),
    (
        "Embermere_FenwatchNoticeBoard_StillWatersService_01",
        (-1560.0, -260.0, 0.0),
        (-1150.0, -300.0),
        (-1460.0, -450.0),
    ),
    (
        "Embermere_FenwatchCommunalWell_RestService_01",
        (-950.0, -1600.0, 0.0),
        (-1400.0, -1600.0),
        (-1180.0, -1600.0),
    ),
)
BOARD_LABEL = "Embermere_FenwatchNoticeBoard_StillWatersService_01"
BOARD_ART_LABEL = "Embermere_FenwatchNoticeBoard_Road_01"
WELL_LABEL = "Embermere_FenwatchCommunalWell_RestService_01"
MARA_LABEL = "Quest_Giver_Mara_Fenwatch"
MARA_PRESENTATION_LABEL = "Embermere_FenwatchKeeper_Mara_Presentation_01"
PLAYER_START_LABEL = "PlayerStart_Embermere_Village"
PLAYER_START_LOCATION = (-2400.0, -1200.0, 95.0)


def fail(message):
    unreal.log_error(
        "Embermere Fenwatch interaction approach validation failed: {}".format(message)
    )
    sys.exit(1)


def label(actor):
    return actor.get_actor_label() if actor else "None"


def xyz(vector):
    return vector.x, vector.y, vector.z


def hit_actor(hit):
    return hit.to_dict().get("hit_actor") if hit else None


def trace(world, start, end):
    return unreal.SystemLibrary.line_trace_single(
        world,
        unreal.Vector(*start),
        unreal.Vector(*end),
        unreal.TraceTypeQuery.ECC_VISIBILITY,
        False,
        [],
        unreal.DrawDebugTrace.NONE,
        True,
    )


def require_ground(world, description, point):
    hit = trace(world, (point[0], point[1], 250.0), (point[0], point[1], -40.0))
    if label(hit_actor(hit)) != "Zone_Ground_Embermere_Glen":
        fail("{} rests on {} rather than zone ground".format(
            description, label(hit_actor(hit))
        ))


def require_width_clear(world, description, start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    if length <= 0.0:
        fail("{} has a degenerate approach".format(description))
    normal_x, normal_y = -dy / length, dx / length
    for offset in (-PLAYER_HALF_WIDTH, 0.0, PLAYER_HALF_WIDTH):
        for height in TRACE_HEIGHTS:
            a = (start[0] + normal_x * offset, start[1] + normal_y * offset, height)
            b = (end[0] + normal_x * offset, end[1] + normal_y * offset, height)
            hit = trace(world, a, b)
            if hit:
                fail("{} offset {} height {} hit {} at {}".format(
                    description,
                    offset,
                    height,
                    label(hit_actor(hit)),
                    hit.to_dict().get("impact_point"),
                ))


def require_interaction_sightline(world, description, stance, owner_location):
    start = (stance[0], stance[1], PLAYER_CENTER_Z + 90.0)
    end = (owner_location.x, owner_location.y, owner_location.z + 90.0)
    hit = trace(world, start, end)
    if hit:
        fail("{} F sightline hit {}".format(
            description, label(hit_actor(hit))
        ))


def require_route_support(world, description, offset, x, y):
    hit = trace(world, (x, y, 250.0), (x, y, -40.0))
    owner = label(hit_actor(hit))
    sample = "{} offset {} at ({:.1f}, {:.1f})".format(description, offset, x, y)
    if owner != "Zone_Ground_Embermere_Glen":
        fail("{} hit {} rather than zone ground".format(sample, owner))
    impact = hit.to_dict().get("impact_point")
    if impact is None or abs(impact.z) >= 2.0:
        fail("{} has invalid ground height {}".format(sample, impact))


def require_grounded_connection(world, description, start, end):
    require_width_clear(world, description, start, end)

    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    normal_x, normal_y = -dy / length, dx / length
    steps = math.ceil(length / 100.0)
    supports = 0
    for offset in (-PLAYER_HALF_WIDTH, 0.0, PLAYER_HALF_WIDTH):
        for index in range(steps + 1):
            fraction = index / steps
            x = start[0] + dx * fraction + normal_x * offset
            y = start[1] + dy * fraction + normal_y * offset
            require_route_support(world, description, offset, x, y)
            supports += 1
    return supports


def require_well_target(world, point, interactables, global_radius, rest_radius):
    center = (*point, PLAYER_CENTER_Z)
    well = interactables[WELL_LABEL].get_actor_location()
    distance = math.dist(center, xyz(well))
    if not distance <= min(global_radius, rest_radius):
        fail("Still Waters arrival {} outside F or rest range: {:.1f} cm".format(point, distance))
    require_interaction_sightline(world, "Still Waters arrival {}".format(point), point, well)

    # The controller skips covered candidates. A clear tie depends on actor
    # iteration order, so neither a nearer visible owner nor a tie is safe.
    for name in owners_in_range(center, interactables, distance) - {WELL_LABEL}:
        location = interactables[name].get_actor_location()
        eye = (*point, PLAYER_CENTER_Z + 90.0)
        if not trace(world, eye, (location.x, location.y, location.z + 90.0)):
            fail("Still Waters arrival {} has competing F owner {}".format(point, name))


def require_still_waters_connection(world, interactables, global_radius, rest_radius):
    stances = {name: stance for name, _, _, stance in OWNERS}
    start, end = stances[BOARD_LABEL], stances[WELL_LABEL]
    supports = require_grounded_connection(
        world, "Still Waters board-to-well connection", start, end
    )

    unreal.log(
        "EMBERMERE_STILL_WATERS_CONNECTION_SUCCESS: {} terrain supports, six player-width rays".format(supports)
    )

    # Guard only the last half-meter. Other village services and neutral
    # space are legitimate earlier on the walk.
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    for back in (50.0, 25.0, 0.0):
        for offset in (-PLAYER_HALF_WIDTH, 0.0, PLAYER_HALF_WIDTH):
            x = end[0] - (dx * back + dy * offset) / length
            y = end[1] + (dx * offset - dy * back) / length
            # The connection already sampled the end row, and the five
            # stance checks already established its center F sightline.
            if back:
                require_route_support(world, "Still Waters arrival", offset, x, y)
            if back or offset:
                require_well_target(world, (x, y), interactables, global_radius, rest_radius)
    unreal.log("EMBERMERE_WELL_ARRIVAL_SUCCESS: nine grounded samples inside F and rest range with clear well priority")


def owners_in_range(center, interactables, radius):
    return {
        name for name, actor in interactables.items()
        if math.dist(center, xyz(actor.get_actor_location())) <= radius
    }


def require_mara_board_connection(world, actors, interactables, global_radius):
    # The direct diagonal crosses the shelter furniture. Follow the open
    # west side, then turn toward the road without moving or hiding any prop.
    stances = {name: stance for name, _, _, stance in OWNERS}
    start, end = stances[MARA_LABEL], stances[BOARD_LABEL]
    bend = (start[0], -380.0)
    middle = tuple((a + b) / 2 for a, b in zip(bend, end))
    supports = require_grounded_connection(world, "Mara-to-board shelter side", start, bend)
    supports += require_grounded_connection(world, "Mara-to-board road side", bend, end)

    panels = [a for a in actors if label(a) == BOARD_ART_LABEL]
    if len(panels) != 1:
        fail("expected one notice-board mesh, found {}".format(len(panels)))
    service = interactables[BOARD_LABEL]
    origin = service.get_actor_location()
    component = service.get_component_by_class(unreal.EmbermereInteractableComponent)
    height = float(component.get_editor_property("marker_height"))
    if not component.get_editor_property("show_world_marker") or not math.isclose(height, 305.0, abs_tol=0.1):
        fail("Still Waters service marker disabled or misplaced")
    # CreateWorldMarker attaches to the service root with a local Z offset.
    # A clear ray to the nominal height can miss a scaled or tilted marker.
    anchor = xyz(service.get_actor_transform().transform_location(unreal.Vector(0.0, 0.0, height)))
    expected_anchor = (origin.x, origin.y, origin.z + 305.0)
    if not math.dist(anchor, expected_anchor) <= 0.1:
        fail("Still Waters marker anchor: expected {}, found {}".format(expected_anchor, anchor))

    for name, point, expected in (
        ("departure", start, {MARA_LABEL}), ("bend", bend, set()),
        ("road midpoint", middle, {BOARD_LABEL}), ("stance", end, {BOARD_LABEL}),
    ):
        candidates = owners_in_range((*point, PLAYER_CENTER_Z), interactables, global_radius)
        if candidates != expected:
            fail("Mara-to-board {} F range: expected {}, found {}".format(
                name, sorted(expected), sorted(candidates)
            ))

    # The solid notice board is a landmark, not the F owner. Do not ignore
    # the art when testing the two different clear paths to the service.
    for name, point in (("bend", bend), ("road midpoint", middle)):
        eye = (*point, PLAYER_CENTER_Z + 90.0)
        body = hit_actor(trace(world, eye, (origin.x, origin.y, eye[2])))
        if body != panels[0]:
            fail("Still Waters {} expected notice-board face, hit {}".format(name, label(body)))
        cover = trace(world, eye, anchor)
        if cover:
            fail("Still Waters {} marker sightline hit {}".format(name, label(hit_actor(cover))))
    require_interaction_sightline(world, "Still Waters road midpoint", middle, origin)

    unreal.log(
        "EMBERMERE_MARA_BOARD_CONNECTION_SUCCESS: {} terrain supports, twelve player-width rays, "
        "two board hits, two marker sightlines, Mara-only / neutral / board-only F ranges".format(supports)
    )


def require_mara_arrival(world, actors, interactables, global_radius):
    starts = [actor for actor in actors if isinstance(actor, unreal.PlayerStart)]
    if len(starts) != 1 or label(starts[0]) != PLAYER_START_LABEL:
        fail("expected one village PlayerStart, found {}".format([label(a) for a in starts]))
    start_location = xyz(starts[0].get_actor_location())
    if any(abs(a - b) > 0.1 for a, b in zip(start_location, PLAYER_START_LOCATION)):
        fail("village PlayerStart moved to {}".format(start_location))

    mara = xyz(interactables[MARA_LABEL].get_actor_location())
    bearing = math.degrees(math.atan2(mara[1] - start_location[1], mara[0] - start_location[0]))
    rotation = starts[0].get_actor_rotation()
    yaw_delta = (rotation.yaw - bearing + 180.0) % 360.0 - 180.0
    if abs(yaw_delta) >= 45.0 or abs(rotation.pitch) > 0.1 or abs(rotation.roll) > 0.1:
        fail("village PlayerStart no longer faces Mara within the forward 90-degree cone")

    presentations = [actor for actor in actors if label(actor) == MARA_PRESENTATION_LABEL]
    if len(presentations) != 1:
        fail("expected one Mara greeting presentation, found {}".format(len(presentations)))
    presentation = presentations[0]
    greeting_origin = xyz(presentation.get_actor_location())
    greeting_radius = float(presentation.get_editor_property("context_greeting_radius"))
    widget = presentation.get_editor_property("context_greeting_widget")
    if not presentation.get_editor_property("enable_context_greeting") or not widget:
        fail("Mara greeting presentation is disabled or missing")
    greeting_anchor = xyz(widget.get_world_location())

    start = start_location[:2]
    stance = next(stance for name, _, _, stance in OWNERS if name == MARA_LABEL)
    middle = tuple((a + b) / 2.0 for a, b in zip(start, stance))
    supports = require_grounded_connection(world, "PlayerStart-to-Mara connection", start, stance)
    for name, point, greeting_expected, f_expected in (
        ("start", start, False, False),
        ("midpoint", middle, True, False),
        ("stance", stance, True, True),
    ):
        center = (*point, PLAYER_CENTER_Z)
        greeting_in_range = math.dist(center, greeting_origin) <= greeting_radius
        f_candidates = owners_in_range(center, interactables, global_radius)
        if greeting_in_range != greeting_expected or f_candidates != ({MARA_LABEL} if f_expected else set()):
            fail("Mara arrival {} greeting/interaction range sequence drifted: greeting={}, F={}".format(
                name, greeting_in_range, sorted(f_candidates)
            ))
        if name != "stance":
            hit = trace(world, (*point, PLAYER_CENTER_Z + 90.0), greeting_anchor)
            if hit:
                fail("Mara arrival {} greeting sightline hit {}".format(name, label(hit_actor(hit))))

    unreal.log(
        "EMBERMERE_MARA_ARRIVAL_SUCCESS: {} terrain supports, six player-width rays, "
        "two greeting sightlines and greeting-before-interaction range sequence".format(supports)
    )


def main():
    world = unreal.EditorLevelLibrary.get_editor_world()
    expected_world = LEVEL_PATH + "." + LEVEL_PATH.rsplit("/", 1)[-1]
    if not world or world.get_path_name().split(":")[0] != expected_world:
        fail("initialize {} in the live editor before tracing".format(LEVEL_PATH))

    controller = unreal.get_default_object(unreal.EmbermerePlayerController)
    global_radius = float(controller.get_editor_property("interaction_radius"))
    rest_data = unreal.EditorAssetLibrary.load_asset(
        "/Game/Data/Services/DA_FenwatchCommunalWellRest"
    )
    if not rest_data or abs(global_radius - 350.0) > 0.01:
        fail("missing rest data or unexpected global F radius: {}".format(global_radius))
    rest_radius = float(rest_data.get_editor_property("interaction_radius"))
    if abs(rest_radius - 300.0) > 0.01:
        fail("well service radius drifted to {}".format(rest_radius))

    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    interactables = {}
    for actor in actors:
        if actor.get_component_by_class(unreal.EmbermereInteractableComponent):
            name = label(actor)
            if name in interactables:
                fail("duplicate F owner label: {}".format(name))
            interactables[name] = actor
    if set(interactables) != {entry[0] for entry in OWNERS}:
        fail("F owner set drifted: {}".format(sorted(interactables)))

    for owner_label, expected_home, staging, stance in OWNERS:
        location = interactables[owner_label].get_actor_location()
        actual_home = xyz(location)
        if math.dist(actual_home, expected_home) > 1.0:
            fail("{} moved to {}".format(owner_label, actual_home))

        player_location = (stance[0], stance[1], PLAYER_CENTER_Z)
        distances = sorted(
            (math.dist(player_location, xyz(actor.get_actor_location())), other_label)
            for other_label, actor in interactables.items()
        )
        nearest_distance, nearest_label = distances[0]
        if nearest_label != owner_label or nearest_distance > global_radius - 20.0:
            fail("{} stance would select {} at {:.1f} cm".format(
                owner_label, nearest_label, nearest_distance
            ))
        if distances[1][0] - nearest_distance < 50.0:
            fail("{} has ambiguous F ownership: {}".format(owner_label, distances[:2]))
        if owner_label == WELL_LABEL and nearest_distance > rest_radius - 20.0:
            fail("well stance is outside its service-owned range: {:.1f} cm".format(
                nearest_distance
            ))

        require_ground(world, owner_label + " staging", staging)
        require_ground(world, owner_label + " stance", stance)
        require_width_clear(world, owner_label, staging, stance)
        require_interaction_sightline(world, owner_label, stance, location)

    # A known solid hit ensures that clear approaches are not passing in an
    # uninitialized physics scene.
    fence = trace(world, (1200.0, 310.0, 125.0), (1800.0, 310.0, 125.0))
    if label(hit_actor(fence)) != "Embermere_BoundaryFence_GateSouth_01":
        fail("positive fence control missed: {}".format(label(hit_actor(fence))))

    service = interactables[WELL_LABEL].get_component_by_class(unreal.EmbermereRestServiceComponent)
    if not service or service.get_editor_property("rest_data") != rest_data:
        fail("well service data missing or disconnected from the reviewed radius")
    require_still_waters_connection(world, interactables, global_radius, rest_radius)
    require_mara_arrival(world, actors, interactables, global_radius)
    require_mara_board_connection(world, actors, interactables, global_radius)

    unreal.log(
        "EMBERMERE_FENWATCH_INTERACTION_APPROACHES_SUCCESS: five exact F owners, "
        "five unambiguous in-range stances and clear F sightlines, ten terrain supports, thirty "
        "player-width rays, and a live collision control"
    )


if __name__ == "__main__":
    main()
