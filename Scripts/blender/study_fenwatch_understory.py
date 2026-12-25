"""Build or recheck an independent, original understory comparison in headless Blender MCP."""

import json
import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


ROOT = Path(args["project_root"]).resolve()
OUTPUT = ROOT / "ArtSource/Blender/Environment/FenwatchUnderstoryStudy"
SOURCE = OUTPUT / "FenwatchUnderstoryStudy.blend"
PLANT = "Fenwatch_SplitSedge_StudyOnly"
GAUGE = "Preview_TrunkGauge"
CENTER = Vector((20, 160, 16))  # Tree-relative cm, with Unreal Y reflected.
RADIUS = 152.78857421875
PULSE = 0.035
SEGMENTS = 48
HALF_LENGTH = RADIUS * math.tan(math.pi / SEGMENTS) * 1.06
OUTER = math.hypot(RADIUS * (1 + PULSE) + 2.75, HALF_LENGTH)
VIEWS = {"stance": ((-455, 260, 185), 12, -12), "reverse": ((20, -400, 185), -90, -10)}


def material(name, rgb):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Roughness"].default_value = 0.88
    mat.diffuse_color = (*rgb, 1)
    return mat


def understory():
    verts, faces, slots = [], [], []

    def face(indices, slot):
        faces.append(indices)
        slots.append(slot)

    def loop(center, u, v, count):
        start = len(verts)
        for j in range(count):
            theta = math.tau * j / count
            verts.append(center + u * math.cos(theta) + v * math.sin(theta))
        return list(range(start, start + count))

    def bridge(a, b, slot):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            face((a[i], a[j], b[j], b[i]), slot)

    def blade(start, end, width, slot, seed=False):
        axis = end - start
        u = axis.cross(Vector((0, 0, 1))).normalized()
        v = axis.normalized().cross(u)
        # Closed folded blades with a raised keel, or six-sided seed tips.
        if seed:
            rings = [loop(start + axis * 0.47, u * width, v * width, 6)]
        else:
            bend = Vector((0, 0, 4))
            rings = [loop(start + axis * 0.32 + bend, u * width, v * 1.6, 4),
                     loop(start + axis * 0.71 + bend, u * width * 0.67, v * 1.1, 4)]
            bridge(*rings, slot)
        tip = len(verts)
        verts.extend((start, end))
        for i in range(len(rings[0])):
            j = (i + 1) % len(rings[0])
            face((tip, rings[0][j], rings[0][i]), slot)
            face((tip + 1, rings[-1][i], rings[-1][j]), slot)

    for sign in (-1, 1):
        for i, (x, y, height) in enumerate(((72, 47, 44), (86, 62, 64), (91, 84, 38))):
            base = Vector((sign * x, -y, 0))
            crown = base + Vector((sign * (5 + i * 3), -4, height + sign * 3))
            foot = loop(base, Vector((2.5, 0, 0)), Vector((0, 2.5, 0)), 6)
            neck = loop(crown, Vector((1.35, 0, 0)), Vector((0, 1.35, 0)), 6)
            bridge(foot, neck, 0)
            face(tuple(reversed(foot)), 0)
            face(neck, 0)
            blade(crown - Vector((0, 0, 1)), crown + Vector((sign * 3, -2, 13)), 3.8, 3, True)
            for k, (dx, dy, rise) in enumerate(((24, 12, 7), (-23, 20, 11),
                                                (17, -28, 13), (-19, -20, 17))):
                root = base.lerp(crown, 0.38 + k * 0.135)
                blade(root, root + Vector((sign * dx, dy, rise)), 7.8 - k * 0.6, 1 + (i + k) % 2)

    # Shorten the eastern fan without shifting its pivot. Full height
    # screened segments 7, 9 and 10 from the reverse study pose.
    for point in verts:
        if point.x > 0:
            point.z *= 0.65
    mesh = bpy.data.meshes.new(PLANT + "_Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(PLANT, mesh)
    bpy.context.scene.collection.objects.link(obj)
    for name, color in (("PeatStem", (0.135, 0.057, 0.026)), ("Willow", (0.105, 0.225, 0.09)),
                        ("Sage", (0.265, 0.385, 0.155)), ("AmberSeed", (0.69, 0.31, 0.065))):
        mesh.materials.append(material("Study_" + name, color))
    for polygon, slot in zip(mesh.polygons, slots):
        polygon.material_index = slot
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.modifier_apply(modifier=obj.modifiers.new("Triangulate", "TRIANGULATE").name)
    obj["study_only"] = True
    return obj


def arc_points(scale):
    for i in range(SEGMENTS):
        theta = math.tau * i / SEGMENTS
        yield CENTER + Vector((math.cos(theta), -math.sin(theta), 0)) * RADIUS * scale


def reference_ring():
    # Preview segments are inert geometry, never the runtime material or actor.
    vertices, faces = [], []
    for p in arc_points(1.0):
        radial = (p - CENTER).normalized()
        tangent = Vector((-radial.y, radial.x, 0))
        n = len(vertices)
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            vertices.append(p + radial * (a * 2.75) + tangent * (b * HALF_LENGTH))
        faces.append((n, n+1, n+2, n+3))
    mesh = bpy.data.meshes.new("Preview_48_Segments")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("Preview_Circle", mesh)
    bpy.context.scene.collection.objects.link(obj)
    cyan = material("Preview_Cyan", (0.015, 0.68, 1.0))
    shader = cyan.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (0.015, 0.68, 1, 1)
    shader.inputs["Emission Strength"].default_value = 1.35
    mesh.materials.append(cyan)


def inspect(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
    assert all(f.calc_area() > 0 for f in bm.faces) and bm.calc_volume(signed=True) > 0
    bm.free()
    assert obj.matrix_world.is_identity and len(obj.data.uv_layers) == 1
    assert all(math.isfinite(x) and -0.0001 <= x <= 1.0001 for v in obj.data.uv_layers[0].data for x in v.uv)
    assert not any(o.name.startswith(("UCX_", "UBX_", "USP_", "UCP_")) for o in bpy.context.scene.objects)
    vs = [v.co for v in obj.data.vertices]
    assert len(obj.data.polygons) == 576 and all(len(p.vertices) == 3 for p in obj.data.polygons)
    assert sum(p.material_index == 0 and all(vs[i].z == 0 for i in p.vertices)
               for p in obj.data.polygons) == 24
    assert min(v.z for v in vs) == 0 and max(v.z for v in vs) < 90
    assert obj.dimensions.x < 260 and obj.dimensions.y < 140
    # Every point on a triangle is a convex combination of its vertices.
    # This half-space bound protects even the unsampled edges of the foliage.
    distance = CENTER.y - max(v.y for v in vs)
    assert distance - OUTER >= 10
    assert all(min(vs[i].x for i in f.vertices) > 35 or max(vs[i].x for i in f.vertices) < -35
               for f in obj.data.polygons)
    report = {}
    for name in (GAUGE, "Sensitivity_8.5cm", PLANT):
        obj = bpy.data.objects[GAUGE if name == "Sensitivity_8.5cm" else name]
        if name == "Sensitivity_8.5cm":
            # Retain the narrower reference that missed at the base pulse.
            tree = BVHTree.FromPolygons(
                [(v.co.x * 8.5 / 8.6, v.co.y * 8.5 / 8.6, v.co.z) for v in obj.data.vertices],
                [tuple(face.vertices) for face in obj.data.polygons],
            )
        else:
            tree = BVHTree.FromObject(obj, bpy.context.evaluated_depsgraph_get())
        local = obj.matrix_world.inverted()
        for view, (eye, _, _) in VIEWS.items():
            origin = local @ Vector(eye)
            for scale in (1.0, 1.035):
                blocked = []
                for i, point in enumerate(arc_points(scale)):
                    ray = local @ point - origin
                    if tree.ray_cast(origin, ray.normalized(), ray.length)[0] is not None:
                        blocked.append(i)
                report[f"{name}_{view}_{scale}"] = blocked
                if name == PLANT:
                    assert not blocked, (view, scale, blocked)
                elif name == GAUGE:
                    assert 13 in blocked, (view, scale, blocked)
    assert not report["Sensitivity_8.5cm_stance_1.0"]
    return {
        "mesh": PLANT, "triangles": len(obj.data.polygons), "uv_channels": 1,
        "non_manifold_edges": 0, "grounded_stems": 6, "authored_collision": 0,
        "dimensions_cm": [round(v, 4) for v in obj.dimensions],
        "max_circle_corner_radius_cm": round(OUTER, 4),
        "conservative_plan_gap_cm": round(distance - OUTER, 4),
        "blocked_center_indices_by_proxy_only": report,
    }


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    OUTPUT.mkdir(exist_ok=True, parents=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01
    plant = understory()
    bpy.ops.mesh.primitive_plane_add(size=5000, location=(0, 0, 12))
    ground = bpy.context.object
    ground.name = "Preview_Pocket"
    ground.data.materials.append(material("Preview_Moss", (0.15, 0.22, 0.082)))
    # Round the measured south reach (8.5883 cm) outward to one decimal.
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=8.6, depth=325, location=(0, 0, 162.5))
    gauge = bpy.context.object
    gauge.name = GAUGE
    gauge.data.materials.append(material("Preview_Gauge", (0.066, 0.047, 0.036)))
    reference_ring()
    # Only a neutral, measured center guide; no creature or vendor art.
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(20, 160, 95))
    guide = bpy.context.object
    guide.name = "Preview_SubjectCenter"
    guide.scale = (36, 36, 59)
    guide.data.materials.append(material("Preview_Anchor", (0.24, 0.18, 0.12)))
    bpy.ops.object.camera_add()
    scene.camera = cam = bpy.context.object
    cam.data.sensor_fit = "HORIZONTAL"
    cam.data.lens = 18
    cam.data.sensor_width = 36
    cam.data.clip_end = 6000
    bpy.ops.object.light_add(type="SUN")
    sun = bpy.context.object
    sun.data.energy = 3.5
    sun.data.angle = math.radians(6)
    sun.rotation_euler = Vector((0.45, 0.5, -0.8)).to_track_quat("-Z", "Y").to_euler()
    scene.world = bpy.data.worlds.new("UnderstoryWorld")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.55, 0.66, 1)
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.7
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = 960, 560
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    bpy.context.view_layer.update()
    report = inspect(plant)
    for view, (eye, yaw, pitch) in VIEWS.items():
        cam.location = eye
        y, p = math.radians(yaw), math.radians(pitch)
        cam.rotation_euler = Vector((math.cos(p)*math.cos(y), -math.cos(p)*math.sin(y),
                                     math.sin(p))).to_track_quat("-Z", "Y").to_euler()
        for variant, visible in (("gauge", gauge), ("bare", None), ("open", plant)):
            gauge.hide_render = visible != gauge
            plant.hide_render = visible != plant
            scene.render.filepath = str(OUTPUT / f"{view}_{variant}.png")
            bpy.ops.render.render(write_still=True)
    # Inspect the art separately, without the combat reference shapes.
    guide.hide_render = bpy.data.objects["Preview_Circle"].hide_render = True
    ground.location.z = 0
    cam.location = (74, -268, 119)
    cam.rotation_euler = (Vector((0, -64, 35)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 26
    scene.render.filepath = str(OUTPUT / "split_sedge.png")
    bpy.ops.render.render(write_still=True)
    ground.location.z = 12
    guide.hide_render = bpy.data.objects["Preview_Circle"].hide_render = False
    cam.location = eye
    cam.rotation_euler = Vector((math.cos(p)*math.cos(y), -math.cos(p)*math.sin(y),
                                 math.sin(p))).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 18
    gauge.hide_set(True)
    bpy.ops.object.select_all(action="DESELECT")
    plant.select_set(True)
    bpy.context.view_layer.objects.active = plant
    scene.render.filepath = "//reverse_open.png"
    report.update({"scope": "source only; gauge is not vendor geometry", "views_local_cm_yaw_pitch": VIEWS,
                   "ring_center_local_cm": list(CENTER), "horizontal_fov": 90})
    (OUTPUT / "study_metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE), copy=True)
    return report


def reopen():
    assert Path(bpy.data.filepath) == SOURCE
    actual = inspect(bpy.data.objects[PLANT])
    saved = json.loads((OUTPUT / "study_metrics.json").read_text())
    assert all(saved[k] == v for k, v in actual.items())
    assert bpy.data.objects[GAUGE].hide_render and not bpy.data.objects[PLANT].hide_render
    return {"verified_reopened_study": True, "metrics": actual}


assert bpy.app.background, "Only run in isolated Blender"
__result__ = reopen() if args.get("verify_only") else build()
