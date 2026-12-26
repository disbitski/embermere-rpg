"""Read two retained reed sources in headless Blender; no asset writes."""

import hashlib
import json
import math
from itertools import combinations
from pathlib import Path


SOURCES = (
    ("MarshwardMarshAssets.blend", "mesh_metrics.json", "SM_MarshwardReedClump_01", 616),
    ("MarshwardTallReeds.blend", "tall_reeds_metrics.json", "SM_MarshwardTallReeds_01", 264),
)


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def separated(a, b):
    # CCW triangles: a supporting line with all of b outside or on it
    # separates the interiors. Equality allows edge and point contact.
    return any(all(cross(start, end, p) <= 0 for p in b)
               for start, end in zip(a, a[1:] + a[:1]))


def analyze(faces):
    """Each row is (three source vertex IDs, three matching loop UV pairs)."""
    if not faces:
        raise ValueError("empty UV input")
    # Stored floats are dyadic. Lift to a common integer grid so tiny slivers
    # remain distinct from coincident borders without an arbitrary epsilon.
    ratios = []
    for index, (ids, uv) in enumerate(faces):
        if len(ids) != 3 or len(set(ids)) != 3 or len(uv) != 3 or any(len(p) != 2 for p in uv):
            raise ValueError(f"invalid triangle {index}")
        if not all(math.isfinite(c) and 0 <= c <= 1 for p in uv for c in p):
            raise ValueError(f"invalid UV coordinate at triangle {index}")
        ratios.append([tuple(float(c).as_integer_ratio() for c in p) for p in uv])
    unit = max(d for row in ratios for point in row for _, d in point)
    edges, triangles, areas = {}, [], []
    parent = list(range(len(faces)))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, ((ids, _), row) in enumerate(zip(faces, ratios)):
        points = tuple(tuple(n * (unit // d) for n, d in point) for point in row)
        area = cross(*points)
        if not area:
            raise ValueError(f"zero-area UV triangle {i}")
        areas.append(abs(area))
        triangles.append(points if area > 0 else points[::-1])
        # Stacked coordinates alone cannot join unrelated pieces of mesh.
        corners = list(zip(ids, points))
        for a, b in zip(corners, corners[1:] + corners[:1]):
            key = tuple(sorted((a, b)))
            parent[root(i)] = root(edges.setdefault(key, i))

    islands = [root(i) for i in range(len(faces))]
    within = between = stacks = 0
    examples = []
    bounds = [(min(xs), max(xs), min(ys), max(ys))
              for xs, ys in (zip(*t) for t in triangles)]
    for i, j in combinations(range(len(faces)), 2):
        x0, x1, y0, y1 = bounds[i]
        u0, u1, v0, v1 = bounds[j]
        if x1 <= u0 or u1 <= x0 or y1 <= v0 or v1 <= y0:
            continue
        a, b = triangles[i], triangles[j]
        if separated(a, b) or separated(b, a):
            continue
        if islands[i] == islands[j]:
            within += 1
        else:
            between += 1
        stacks += set(a) == set(b)
        if len(examples) < 8:
            examples.append((i, j))
    return dict(triangles=len(faces), islands=len(set(islands)),
                area_sum=sum(areas) / (2 * unit**2), minimum_area=min(areas) / (2 * unit**2),
                within_islands=within, between_islands=between, stacks=stacks, examples=examples)


def require_clean(report):
    if report["within_islands"] or report["between_islands"]:
        raise ValueError(f"positive-area UV overlap: {report}")


def main(project_root):
    import bpy

    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("Use isolated factory-startup Blender, not a working scene")
    folder = Path(project_root) / "ArtSource/Blender/Environment/MarshwardMarsh"
    results = {}
    for blend, metrics, name, count in SOURCES:
        path = folder / blend
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        spec = json.loads((folder / metrics).read_text())[name]
        with bpy.data.libraries.load(str(path), link=False) as (source, loaded):
            if name not in source.objects:
                raise ValueError(f"{blend}: missing {name}")
            loaded.objects = [name]
        obj, = loaded.objects
        if not obj or obj.name != name or obj.type != "MESH" or obj.modifiers:
            raise ValueError(f"{blend}: expected unmodified mesh {name}")
        mesh = obj.data
        if len(mesh.uv_layers) != 1 or spec["uv_channels"] != 1:
            raise ValueError(f"{name}: expected exactly one UV channel")
        if len(mesh.polygons) != count or spec["triangles"] != count:
            raise ValueError(f"{name}: expected {count} authored triangles")
        uv = mesh.uv_layers[0].data
        rows = [(tuple(face.vertices), tuple(tuple(uv[k].uv) for k in face.loop_indices))
                for face in mesh.polygons]
        try:
            results[name] = dict(analyze(rows), source_sha256=digest)
            require_clean(results[name])
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from error
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError(f"{blend}: source bytes changed")
    return results
