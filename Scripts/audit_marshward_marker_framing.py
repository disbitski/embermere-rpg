"""Isolated source comparison. No Unreal import, scene save or map edits."""

import json
import math
from pathlib import Path

from validate_marshward_south_camera_unreal import LAYOUT, PITCHES, camera_center, stations


SOURCES = {
    "greybox": ("MarshwardGreybox/MarshwardGreyboxKit.blend", "SM_MarshwardWaymarker_Greybox", 36),
    "carved": ("MarshwardWaymarker/MarshwardWaymarker.blend", "SM_MarshwardWaymarker_01", 352),
}
WIDTH, HEIGHT = 1280, 720
ARM, PIVOT_HEIGHT = 450, 88


def local(v, yaw):
    """Undo the role rotation; Blender Y is the negative of imported local Y."""
    x, y, z = v
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return (x*c + y*s, x*s - y*c, z)


def basis(pitch, yaw):
    p, y = math.radians(pitch), math.radians(yaw)
    cp, sp, cy, sy = math.cos(p), math.sin(p), math.cos(y), math.sin(y)
    return (cp*cy, cp*sy, sp), (-sy, cy, 0), (-sp*cy, -sp*sy, cp)


def poses(layout):
    for station, (x, y, z), _, headings in stations(layout["route"]):
        for pitch in PITCHES:
            for yaw in headings:
                eye = camera_center((x, y, z + PIVOT_HEIGHT), ARM, pitch, yaw)
                yield station, pitch, yaw, eye


def pixel_window(points, width, height):
    """Conservative candidate rectangle in camera (depth, right, up) coordinates."""
    if max(x for x, _, _ in points) <= 0:
        return range(0), range(0)
    # Projecting vertices alone is unsafe for triangles crossing the eye plane.
    if min(x for x, _, _ in points) <= 0:
        return range(width), range(height)

    def span(values, size):
        return range(max(0, math.floor(min(values))), min(size, math.ceil(max(values))))

    f = width / 2  # horizontal FOV 90, square pixels
    return (span([f + f*y/x for x, y, _ in points], width),
            span([height/2 - f*z/x for x, _, z in points], height))


def load_source(root, spec):
    import bpy
    from mathutils.bvhtree import BVHTree

    path, name, triangles = spec
    with bpy.data.libraries.load(str(root/path), link=False) as (available, selected):
        assert name in available.objects
        selected.objects = [name]
    obj, = selected.objects
    assert obj.type == "MESH" and not obj.modifiers and obj.matrix_world.is_identity
    mesh = obj.data
    mesh.calc_loop_triangles()
    assert len(mesh.loop_triangles) == triangles
    vertices = [v.co.copy() for v in mesh.vertices]
    # The retained blockout's joined foot starts 0.000031 cm above the pivot.
    for axis, (low, high) in enumerate(((-90, 90), (-70, 70), (0, 520))):
        assert abs(min(v[axis] for v in vertices) - low) < .001
        assert abs(max(v[axis] for v in vertices) - high) < .001
    faces = [tuple(t.vertices) for t in mesh.loop_triangles]
    return vertices, BVHTree.FromPolygons(vertices, faces, all_triangles=True)


def sample(source, role, eye, pitch, yaw):
    from mathutils import Vector

    vertices, tree = source
    label, _, position, angle = role
    origin = Vector(local([a-b for a, b in zip(eye, position)], angle))
    forward, right, up = [Vector(local(axis, angle)) for axis in basis(pitch, yaw)]
    points = [tuple((v-origin).dot(axis) for axis in (forward, right, up)) for v in vertices]
    xs, ys = pixel_window(points, WIDTH, HEIGHT)
    if not xs or not ys:
        return {}
    hits = {}
    focal = WIDTH/2
    for y in ys:
        row = forward + up*((HEIGHT/2 - y - .5)/focal)
        for x in xs:
            ray = row + right*((x + .5 - focal)/focal)
            point, _, _, _ = tree.ray_cast(origin, ray)
            if point is not None:
                # Isolate first-hit inset/diamond protrusions, not cap or foot.
                detail = abs(point.y) > 54.01 and 240 < point.z < 400
                hits[(x, y)] = (label, detail)
    return hits


def arrival_edge(vertices, role, pivot, pitch):
    """First whole-degree sample with a vertex in frame in the last 45 degrees."""
    _, _, position, angle = role
    for turn in range(45, 91):
        yaw = -90 - turn
        eye = camera_center(pivot, ARM, pitch, yaw)
        origin = local([a-b for a, b in zip(eye, position)], angle)
        axes = [local(axis, angle) for axis in basis(pitch, yaw)]
        for vertex in vertices:
            delta = [a-b for a, b in zip(vertex, origin)]
            d, r, u = [sum(a*b for a, b in zip(axis, delta)) for axis in axes]
            if abs(r) < d and abs(u)*WIDTH < d*HEIGHT:
                return turn
    return None


def compare(original, carved):
    old, new = set(original), set(carved)
    return {"greybox": len(old), "carved": len(new),
            "lost": len(old-new), "gained": len(new-old),
            "owner_changes": sum(original[p][0] != carved[p][0] for p in old & new)}


def main(root):
    import bpy

    assert bpy.app.background, "Factory-startup headless Blender only"
    layout = json.loads((root/"MarshwardGreybox/layout.json").read_text())
    roles = [role for role in layout["kit"] if role[1] == "Waymarker"]
    assert {r[0] for r in roles} == {"ArrivalMarker", "RuinMarker", "ReturnMarker"} and len(roles) == 3
    sources = {key: load_source(root, spec) for key, spec in SOURCES.items()}
    report = []
    for station, pitch, yaw, eye in poses(layout):
        masks = {}
        counts = {}
        for key, source in sources.items():
            mask = {}
            for role in roles:
                hits = sample(source, role, eye, pitch, yaw)
                if hits:
                    detail = sum(hit[1] for hit in hits.values())
                    counts.setdefault(role[0], {})[key] = [len(hits), detail]
                # Don't count two distant landmarks as one or double-count their relief.
                assert mask.keys().isdisjoint(hits), (station, pitch, yaw, role[0])
                mask.update(hits)
            masks[key] = mask
        report.append(dict(station=station, pitch=pitch, yaw=yaw, roles=counts,
                           **compare(masks["greybox"], masks["carved"])))
    assert len(report) == 20
    x, y, z = layout["route"][-2]
    arrival, = [role for role in roles if role[0] == "ArrivalMarker"]
    edges = {key: [arrival_edge(vertices, arrival, (x, y, z + PIVOT_HEIGHT), pitch)
                   for pitch in PITCHES] for key, (vertices, _) in sources.items()}
    return {"frames": report, "arrival_edge_turn_degrees": edges}


if __name__ == "__main__":
    print(json.dumps(main(LAYOUT.parents[1]), indent=2))
