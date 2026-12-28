"""Initialized-world support and player-width clearance for the complete loop."""

import json
import math
import runpy
from pathlib import Path
import unreal


LANE_OFFSETS = (-50, 0, 50)
SPAN_LABELS = tuple(f'Span{i:02d}' for i in range(1, 8))


def validate_deck_joins(layout, labels, actors, trace):
    spans = {label: (pos, yaw) for label, kind, pos, yaw in layout['kit'] if kind == 'Span'}
    ordered = SPAN_LABELS
    assert spans.keys() == set(ordered), 'Expected seven authored crossing spans'
    for label in ordered:
        assert labels.count('Marshward_' + label) == 1, 'Expected one crossing actor: ' + label

    checked = 0
    for south, north in zip(ordered, ordered[1:]):
        (x, y, z), south_yaw = spans[south]
        north_pos, north_yaw = spans[north]
        assert tuple(north_pos) == (x, y + 600, z) and south_yaw == north_yaw == 90, (south, north)
        seam_y = y + 300
        # The exact seam can hit either box; just inside each side it must hit that span.
        for lane in LANE_OFFSETS:
            for side, span in ((-2, south), (2, north)):
                px, py = x + lane, seam_y + side
                hit = trace((px, py, z + 300), (px, py, z - 20))
                sample = f'join Y={seam_y}, sample {(px, py, z)}'
                assert hit, f'Missing deck support at {sample}'
                data = hit.to_dict()
                height = data['impact_point'].z
                assert abs(height - z) < 2, f'Unexpected deck height at {sample}: {height}'
                expected = 'Marshward_' + span
                owner = data['hit_actor']
                actual = owner.get_actor_label() if owner else None
                assert owner == actors[expected], f'Deck support owner at {sample}: expected {expected}, got {actual}'
                checked += 1
    return checked


def return_platforms(layout):
    """Inclusive top footprints: either first hit is valid where flat blocks overlap."""
    roles = {'EastReturn', 'SouthReturn', 'ArrivalIsland'}
    floors = {}
    for name, (x, y, z), (w, d, h), _ in layout['blocks']:
        if name in roles:
            label = 'Marshward_' + name
            assert label not in floors and z + h/2 == 0, 'Invalid return floor: ' + name
            floors[label] = (x-w/2, x+w/2, y-d/2, y+d/2)
    assert len(floors) == len(roles), 'Expected three return floors'
    return floors


def return_owners(floors, x, y):
    owners = tuple(label for label, (left, right, bottom, top) in floors.items()
                   if left <= x <= right and bottom <= y <= top)
    assert owners, f'No authored return floor at {(x, y)}'
    return owners


def require_owner(owner, actors, owners, check, point):
    actual = owner.get_actor_label() if owner else None
    assert any(owner == actors[label] for label in owners), (
        f'{check} at {point}: expected {" or ".join(owners)}, got {actual}'
    )


def validate_return_edges(floors, center_x, actors, trace):
    # The 100 cm grid hits both boundaries of the shared strip, not the
    # exclusive ground immediately outside them. Never ignore either actor.
    east = 'Marshward_EastReturn'
    south = 'Marshward_SouthReturn'
    low, high = floors[east][2], floors[south][3]
    assert low < high, 'Expected overlapping return platforms'
    for offset in LANE_OFFSETS:
        x = center_x + offset
        for y, label in ((low - 2, south), (high + 2, east)):
            assert return_owners(floors, x, y) == (label,), f'Expected exclusive {label} at {(x, y)}'
            hit = trace((x, y, 300), (x, y, -20))
            assert hit, f'Missing return support at {(x, y)}'
            data = hit.to_dict()
            z = data['impact_point'].z
            assert abs(z) < 2, f'Unexpected return height at {(x, y)}: {z}'
            require_owner(data['hit_actor'], actors, (label,), 'Return support owner', (x, y, 0))


def configured_pawn(world):
    mode_class = world.get_world_settings().get_editor_property('default_game_mode')
    if not mode_class:
        settings = unreal.get_default_object(unreal.GameMapsSettings)
        mode_path = settings.get_editor_property('global_default_game_mode').to_dict()['path_string']
        mode_class = unreal.load_class(None, mode_path)
    assert mode_class, 'No configured game mode for ramp walkability'
    pawn_class = unreal.get_default_object(mode_class).get_editor_property('default_pawn_class')
    assert pawn_class, 'No configured pawn for ramp walkability'
    return unreal.get_default_object(pawn_class)


def require_pawn_support(pawn, labels, actors):
    capsule = pawn.get_editor_property('capsule_component')
    assert capsule and capsule.is_query_collision_enabled(), 'Pawn capsule must have query collision enabled'
    channel = capsule.get_collision_object_type()
    assert channel == unreal.CollisionChannel.ECC_PAWN, 'Expected the configured pawn capsule object channel'
    block = unreal.CollisionResponseType.ECR_BLOCK
    roles = ('ArrivalIsland', 'ArrivalRamp', *SPAN_LABELS,
             'RuinIsland', 'ReturnRamp', 'EastReturn', 'SouthReturn')
    for role in roles:
        label = 'Marshward_' + role
        assert labels.count(label) == 1, 'Expected one walking support actor: ' + label
        floor = actors[label].get_component_by_class(unreal.StaticMeshComponent)
        assert floor and floor.is_query_collision_enabled(), f'{label} must have query collision enabled'
        assert floor.get_collision_response_to_channel(channel) == block, f'{label} does not block pawn'
        assert capsule.get_collision_response_to_channel(floor.get_collision_object_type()) == block, (
            f'Pawn capsule does not block {label}'
        )
    return len(roles)


def main():
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    assert world.get_path_name().startswith('/Game/Maps/L_MarshwardCauseway_Greybox.')
    layout = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardGreybox/layout.json').read_text())
    require_route = runpy.run_path(str(Path(__file__).with_name('marshward_route_clearance.py')))['require_ordered_route']
    route = require_route(layout)
    level_actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    starts = [actor for actor in level_actors if isinstance(actor, unreal.PlayerStart)]
    assert len(starts) == 1, f'Expected one PlayerStart, got {len(starts)}'
    x, y, z = route[0]
    expected_position = (x, y, z + 100)
    position = starts[0].get_actor_location()
    actual_position = (position.x, position.y, position.z)
    assert all(abs(actual - expected) < 0.1 for actual, expected in zip(actual_position, expected_position)), (
        f'PlayerStart position must match the arrival origin plus 100 cm: expected {expected_position}, got {actual_position}'
    )
    next_x, next_y, _ = route[1]
    expected_yaw = math.degrees(math.atan2(next_y - y, next_x - x))
    yaw = starts[0].get_actor_rotation().yaw
    assert abs(yaw - expected_yaw) < 0.1, f'PlayerStart yaw must face the first route leg: expected {expected_yaw}, got {yaw}'
    labels = [actor.get_actor_label() for actor in level_actors]
    actors = dict(zip(labels, level_actors))
    arrival_label = 'Marshward_ArrivalIsland'
    ramp_labels = {1: 'Marshward_ArrivalRamp', 5: 'Marshward_ReturnRamp'}
    # Waypoint indices are fixed by the ordered route preflight.
    join_labels = {
        1: (ramp_labels[1], arrival_label),
        2: (ramp_labels[1], 'Marshward_Span01'),
        5: (ramp_labels[5], 'Marshward_RuinIsland'),
        6: (ramp_labels[5], 'Marshward_EastReturn'),
    }
    for label in sorted({label for pair in join_labels.values() for label in pair}):
        assert labels.count(label) == 1, 'Expected one ramp or adjoining actor: ' + label
    pawn = configured_pawn(world)
    movement = pawn.get_editor_property('character_movement')
    assert movement, 'Configured pawn has no character movement component'
    pawn_supports = require_pawn_support(pawn, labels, actors)
    floors = return_platforms(layout)
    return_supports = 0

    def trace(a,b,ignore=()):
        return unreal.SystemLibrary.line_trace_single(world, unreal.Vector(*a), unreal.Vector(*b),
            unreal.TraceTypeQuery.ECC_VISIBILITY, False, list(ignore), unreal.DrawDebugTrace.NONE, True)

    supports = clearance = join_supports = origin_supports = 0
    ramp_normal_zs = []
    for leg, (start,end) in enumerate(zip(route,route[1:])):
        ramp_label = ramp_labels.get(leg)
        length = math.dist(start,end)
        count = math.ceil(length/100)
        dx,dy = end[0]-start[0], end[1]-start[1]
        horizontal = math.hypot(dx,dy)
        normal = (-dy/horizontal, dx/horizontal)
        for offset in LANE_OFFSETS:
            previous = None
            for index in range(count+1):
                t = index/count
                x = start[0] + dx*t + normal[0]*offset
                y = start[1] + dy*t + normal[1]*offset
                z = start[2] + (end[2]-start[2])*t
                hit = trace((x,y,z+300),(x,y,z-20))
                assert hit, 'Missing route support: ' + str((x,y,z))
                hit_data = hit.to_dict()
                actual = hit_data['impact_point']
                assert abs(actual.z-z)<2, 'Unexpected support: ' + str(actual)
                owners = ()
                ramp_interior = ramp_label and 0 < index < count
                if index == 0 or index == count:
                    waypoint = leg + (index == count)
                    if waypoint in (0, len(route) - 1):
                        owners = (arrival_label,)
                        check = 'Arrival origin support owner'
                        origin_supports += 1
                    elif waypoint in join_labels:
                        owners = join_labels[waypoint]
                        check = 'Ramp join owner'
                        join_supports += 1
                elif ramp_interior:
                    owners = (ramp_label,)
                    check = 'Ramp support owner'
                # Last two legs: the ramp toe and arrival origin retain their stricter checks.
                if leg >= len(route) - 3 and not owners:
                    owners = return_owners(floors, x, y)
                    check = 'Return support owner'
                    return_supports += 1
                if owners:
                    require_owner(hit_data['hit_actor'], actors, owners, check, (x, y, z))
                if ramp_interior:
                    normal_z = hit_data['impact_normal'].z
                    assert movement.is_walkable(hit), (
                        f'Unwalkable ramp support: {ramp_label} at {(x, y, z)}, impact normal Z {normal_z:.6f}'
                    )
                    ramp_normal_zs.append(normal_z)
                supports += 1
                if previous:
                    for height in [95,155]:
                        obstruction = trace((previous[0],previous[1],previous[2]+height),(x,y,z+height))
                        if obstruction:
                            blocker = obstruction.to_dict()
                            actor = blocker.get('hit_actor')
                            label = actor.get_actor_label() if actor else '<unresolved actor>'
                            point = blocker['impact_point']
                            raise AssertionError(
                                f'Route blocked on leg {leg + 1} (lane offset {offset:+d} cm, '
                                f'{height} cm above route): {label} at '
                                f'({point.x:.2f}, {point.y:.2f}, {point.z:.2f}) cm'
                            )
                        clearance += 1
                previous = (x,y,z)
    assert len(ramp_normal_zs) == 36, f'Expected 36 walkable ramp interiors, got {len(ramp_normal_zs)}'
    assert join_supports == 24, f'Expected 24 ramp join supports, got {join_supports}'
    assert origin_supports == 6, f'Expected 6 arrival origin supports, got {origin_supports}'
    deck_supports = validate_deck_joins(layout, labels, actors, trace)
    assert return_supports == 276, f'Expected 276 return owner checks, got {return_supports}'
    validate_return_edges(floors, route[-2][0], actors, trace)
    control = trace((-1000,650,200),(-500,650,200))
    assert control and control.to_dict()['hit_actor'].get_actor_label() == 'Marshward_ArrivalMarker'
    dressing = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/placements.json').read_text())
    berm_hits = 0
    for label,kind,pos,yaw,scale in dressing['placements']:
        if kind not in ('PeatBerm','PeatShelf'):
            continue
        hit = trace((pos[0],pos[1],pos[2]+500),(pos[0],pos[1],pos[2]-10))
        assert hit and hit.to_dict()['hit_actor'].get_actor_label()=='Marshward_'+label
        berm_hits += 1
    assert berm_hits==6
    metrics = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/rock_metrics.json').read_text())['SM_MarshwardRockCluster_01']
    rock_hits = ground_hits = 0
    for label,kind,pos,yaw,scale in dressing['placements']:
        if kind != 'RockCluster':
            continue
        actor = actors['Marshward_'+label]
        angle = math.radians(yaw)
        for local in metrics['stone_centers_cm']:
            # Classic FBX mirrors authored local Y; route rays above ignore nothing.
            lx,ly = local[0]*scale[0],-local[1]*scale[1]
            x = pos[0]+lx*math.cos(angle)-ly*math.sin(angle)
            y = pos[1]+lx*math.sin(angle)+ly*math.cos(angle)
            hit = trace((x,y,pos[2]+500),(x,y,pos[2]-10))
            assert hit and hit.to_dict()['hit_actor']==actor
            rock_hits += 1
            support = trace((x,y,pos[2]+10),(x,y,pos[2]-30),[actor])
            assert support and support.to_dict()['hit_actor'].get_actor_label()=='Marshward_BasinCatch'
            assert abs(support.to_dict()['impact_point'].z-pos[2])<.5
            ground_hits += 1
    assert rock_hits==ground_hits==12
    edge = actors['Marshward_BankEdgeEast']
    component = edge.get_component_by_class(unreal.StaticMeshComponent)
    assert component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION
    samples = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/bank_edge_metrics.json').read_text())['SM_MarshwardBankEdge_01']
    pos,angle = edge.get_actor_location(),math.radians(edge.get_actor_rotation().yaw)
    edge_ground = edge_join = 0
    for field,expected in [('ground_samples_cm','Marshward_BasinCatch'),('join_samples_cm','Marshward_BermEast')]:
        for lx,ly,_ in samples[field]:
            # Classic FBX local-Y mirroring, with no ignored actors in either control.
            x = pos.x+lx*math.cos(angle)+ly*math.sin(angle)
            y = pos.y+lx*math.sin(angle)-ly*math.cos(angle)
            hit = trace((x,y,pos.z+400),(x,y,pos.z-20))
            assert hit and hit.to_dict()['hit_actor'].get_actor_label()==expected, (field,x,y)
            if field=='ground_samples_cm':
                assert abs(hit.to_dict()['impact_point'].z-pos.z)<.5
                edge_ground += 1
            else:
                edge_join += 1
    assert edge_ground==9 and edge_join==2
    foundation = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/foundation_metrics.json').read_text())['SM_MarshwardFoundation_01']
    foundation_hits = footing_hits = 0
    for label,kind,pos,yaw,scale in dressing['placements']:
        if kind!='Foundation':
            continue
        assert yaw==0 and scale==[1,1,1]
        for (lx,ly,_),height in zip(foundation['block_centers_cm'],foundation['block_heights_cm']):
            x,y = pos[0]+lx,pos[1]-ly
            hit = trace((x,y,pos[2]+300),(x,y,pos[2]-10))
            assert hit and hit.to_dict()['hit_actor']==actors['Marshward_'+label]
            assert abs(hit.to_dict()['impact_point'].z-(pos[2]+height))<.5
            foundation_hits += 1
        for lx,ly,_ in foundation['ground_samples_cm']:
            x,y = pos[0]+lx,pos[1]-ly
            hit = trace((x,y,pos[2]+40),(x,y,pos[2]-20))
            assert hit and hit.to_dict()['hit_actor']==actors['Marshward_RuinIsland']
            assert abs(hit.to_dict()['impact_point'].z-pos[2])<.5
            footing_hits += 1
    assert foundation_hits==footing_hits==6
    masonry = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/fallen_masonry_metrics.json').read_text())['SM_MarshwardFallenMasonry_01']
    fragment_hits = masonry_ground = 0
    rows = [row for row in dressing['placements'] if row[1]=='FallenMasonry']
    assert len(rows)==1
    label,kind,pos,yaw,scale = rows[0]
    assert yaw==0 and scale==[1,1,1]
    for (lx,ly,_),height in zip(masonry['fragment_centers_cm'],masonry['fragment_heights_cm']):
        x,y = pos[0]+lx,pos[1]-ly
        hit = trace((x,y,pos[2]+300),(x,y,pos[2]-10))
        assert hit and hit.to_dict()['hit_actor']==actors['Marshward_'+label]
        assert abs(hit.to_dict()['impact_point'].z-(pos[2]+height))<.5
        fragment_hits += 1
    for lx,ly,_ in masonry['ground_samples_cm']:
        x,y = pos[0]+lx,pos[1]-ly
        hit = trace((x,y,pos[2]+40),(x,y,pos[2]-20))
        assert hit and hit.to_dict()['hit_actor']==actors['Marshward_RuinIsland']
        assert abs(hit.to_dict()['impact_point'].z-pos[2])<.5
        masonry_ground += 1
    assert fragment_hits==masonry_ground==2
    reeds = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/tall_reeds_metrics.json').read_text())['SM_MarshwardTallReeds_01']
    reed_supports = 0
    rows = [row for row in dressing['placements'] if row[1]=='TallReeds']
    assert len(rows)==2 and len(reeds['base_samples_cm'])==3
    for label,kind,pos,yaw,scale in rows:
        component = actors['Marshward_'+label].get_component_by_class(unreal.StaticMeshComponent)
        assert component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION
        assert scale==[1,1,1]
        angle = math.radians(yaw)
        for lx,ly,_ in reeds['base_samples_cm']:
            x = pos[0]+lx*math.cos(angle)+ly*math.sin(angle)
            y = pos[1]+lx*math.sin(angle)-ly*math.cos(angle)
            hit = trace((x,y,pos[2]+400),(x,y,pos[2]-20))
            assert hit and hit.to_dict()['hit_actor']==actors['Marshward_BasinCatch']
            assert abs(hit.to_dict()['impact_point'].z-pos[2])<.5
            reed_supports += 1
    assert reed_supports==6
    scrub = json.loads(Path('/Users/wizard/Documents/Unreal Game/ArtSource/Blender/Environment/MarshwardMarsh/low_scrub_metrics.json').read_text())['SM_MarshwardLowScrub_01']
    rows = [row for row in dressing['placements'] if row[1]=='LowScrub']
    assert rows==[['ScrubEast','LowScrub',[3550,2450,-120],0,[1,1,1]]]
    component = actors['Marshward_ScrubEast'].get_component_by_class(unreal.StaticMeshComponent)
    assert component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION
    assert len(scrub['base_samples_cm'])==3
    scrub_supports = 0
    for lx,ly,_ in scrub['base_samples_cm']:
        x,y = 3550+lx,2450-ly
        hit = trace((x,y,100),(x,y,-140))
        assert hit and hit.to_dict()['hit_actor']==actors['Marshward_BasinCatch']
        assert abs(hit.to_dict()['impact_point'].z+120)<.5
        scrub_supports += 1
    assert scrub_supports==3
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_arrival_vista_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_waymarker_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_return_shoulders_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_rocky_bank_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_timber_debris_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_mooring_posts_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_dead_tree_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_west_tussock_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_ruin_wall_traces_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_still_pool_unreal.py')),run_name='__main__')
    runpy.run_path(str(Path(__file__).with_name('validate_marshward_pool_shore_unreal.py')),run_name='__main__')
    unreal.log('EMBERMERE_MARSHWARD_LOW_SCRUB_TRACES_SUCCESS: 3 unfiltered basin supports, 1 NoCollision clump, no new support authority')
    unreal.log('EMBERMERE_MARSHWARD_TALL_REEDS_TRACES_SUCCESS: 6 unfiltered basin supports, 2 NoCollision clumps, no new support authority')
    unreal.log('EMBERMERE_MARSHWARD_MASONRY_TRACES_SUCCESS: 2 solid fragment controls, 2 adjacent ruin-island supports at Z120, no ignored actors')
    unreal.log('EMBERMERE_MARSHWARD_FOUNDATION_TRACES_SUCCESS: 6 solid block controls, 6 adjacent ruin-island supports at Z120, no ignored actors')
    unreal.log('EMBERMERE_MARSHWARD_BANK_EDGE_TRACES_SUCCESS: 9 unfiltered basin supports, 2 existing-shelf join controls, decorative apron has no collision')
    unreal.log('EMBERMERE_MARSHWARD_ROCK_TRACES_SUCCESS: 12 stone controls, 12 underlying basin supports; only support diagnostics ignore own cluster')
    unreal.log('EMBERMERE_MARSHWARD_TERRAIN_TRACES_SUCCESS: 6 solid terrain support controls including 2 shelves')
    unreal.log('EMBERMERE_MARSHWARD_RAMP_SUPPORT_OWNERS_SUCCESS: 36 interior first hits on the two saved ramps')
    unreal.log(f'EMBERMERE_MARSHWARD_RAMP_WALKABILITY_SUCCESS: 36 native walkable hits, impact normal Z '
               f'{min(ramp_normal_zs):.6f}..{max(ramp_normal_zs):.6f}, default floor Z {movement.get_walkable_floor_z():.6f}')
    unreal.log('EMBERMERE_MARSHWARD_RAMP_JOIN_OWNERS_SUCCESS: 24 endpoint first hits at 12 positions on their ramp or adjoining surface')
    unreal.log('EMBERMERE_MARSHWARD_ROUTE_START_SUCCESS: one PlayerStart at the arrival origin plus 100 cm, facing the first route leg')
    unreal.log('EMBERMERE_MARSHWARD_ORIGIN_SUPPORT_OWNER_SUCCESS: 6 endpoint first hits at 5 positions on the saved arrival island')
    unreal.log(f'EMBERMERE_MARSHWARD_DECK_SIDE_SUPPORT_SUCCESS: {deck_supports} first hits, three lanes on both sides of six span joins')
    unreal.log(f'EMBERMERE_MARSHWARD_PAWN_SUPPORT_RESPONSE_SUCCESS: {pawn_supports} walking roles mutually block the configured pawn capsule')
    unreal.log(f'EMBERMERE_MARSHWARD_RETURN_OWNER_SUCCESS: {return_supports} route owners, 6 exclusive-side supports, no ignored actors')
    unreal.log('EMBERMERE_MARSHWARD_TRACES_SUCCESS: {} support rays, {} clearance rays, positive marker control'.format(supports,clearance))


if __name__ == '__main__':
    main()
