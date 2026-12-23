"""Independent comparison of a raised village ring, shallow rim, and bare ground."""

import json
import math
from collections import Counter
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector


ROOT = Path(args["project_root"]).resolve()
OUTPUT = ROOT / "ArtSource/Blender/Environment/FenwatchVillageRimStudy"
BASELINE = "RaisedRing_ComparisonOnly"
CANDIDATE = "ShallowRim_StudyOnly"
SIDES = 32
RADIUS = 400.0


def preview_material():
    material = bpy.data.materials.new("M_VillageRimStudy_PreviewOnly")
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links

    def math_node(operation, a, b=None):
        node = nodes.new("ShaderNodeMath")
        node.operation = operation
        for index, value in enumerate((a, b)):
            if value is None:
                continue
            if isinstance(value, (int, float)):
                node.inputs[index].default_value = value
            else:
                links.new(value, node.inputs[index])
        return node.outputs[0]

    position = nodes.new("ShaderNodeNewGeometry")
    axes = nodes.new("ShaderNodeSeparateXYZ")
    links.new(position.outputs["Position"], axes.inputs[0])
    x = math_node("ADD", axes.outputs["X"], -1800.0)
    y = math_node("ADD", axes.outputs["Y"], -850.0)
    # The original path is computed from world XY; match its line and width.
    line = math_node("ADD", math_node("ADD", math_node("MULTIPLY", x, -0.4444), y), 133.0)
    ratio = math_node("DIVIDE", math_node("ABSOLUTE", line), 300.0)
    mask = math_node("SUBTRACT", 1.0, math_node("MINIMUM", ratio, 1.0))
    mix = nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (0.085, 0.145, 0.055, 1.0)
    mix.inputs[2].default_value = (0.135, 0.080, 0.035, 1.0)
    links.new(mask, mix.inputs[0])
    bsdf = nodes.get("Principled BSDF")
    links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.87
    return material


def make_disc(name, top_rings, bottom_z, material):
    vertices = [(0.0, 0.0, top_rings[0][1])]
    for radius, z in (*top_rings, (RADIUS, bottom_z)):
        vertices.extend((radius * math.cos(i * math.tau / SIDES),
                         radius * math.sin(i * math.tau / SIDES), z)
                        for i in range(SIDES))
    bottom = len(vertices)
    vertices.append((0.0, 0.0, bottom_z))
    faces = []
    for i in range(SIDES):
        j = (i + 1) % SIDES
        faces.append((0, 1 + i, 1 + j))
        for ring in range(len(top_rings)):
            a = 1 + ring * SIDES
            b = a + SIDES
            faces.append((a + i, b + i, b + j, a + j))
        base = 1 + len(top_rings) * SIDES
        faces.append((bottom, base + j, base + i))
    mesh = bpy.data.meshes.new(name + "_Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.025)
    bpy.ops.object.mode_set(mode="OBJECT")
    modifier = obj.modifiers.new("StudyTriangulation", "TRIANGULATE")
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    obj["study_only"] = True
    return obj


def metrics(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    non_manifold = sum(not edge.is_manifold for edge in bm.edges)
    volume = bm.calc_volume(signed=True)
    bm.free()
    assert volume > 0 and all(p.area > 0 for p in obj.data.polygons)
    return {
        "dimensions_cm": [round(v, 4) for v in obj.dimensions],
        "triangles": sum(len(p.vertices) - 2 for p in obj.data.polygons),
        "uv_channels": len(obj.data.uv_layers),
        "non_manifold_edges": non_manifold,
        "origin_cm": list(obj.location),
        "local_z_cm": [round(min(v.co.z for v in obj.data.vertices), 4),
                       round(max(v.co.z for v in obj.data.vertices), 4)],
        "radius_cm": round(max(math.hypot(v.co.x, v.co.y) for v in obj.data.vertices), 4),
        "authored_collision_objects": 0,
    }


def verify_geometry():
    expected = {
        BASELINE: ([800.0, 800.0, 8.0], 128, [4.0, 12.0]),
        CANDIDATE: ([800.0, 800.0, 1.25], 192, [0.25, 1.5]),
    }
    actual = {}
    for name, (dimensions, triangles, z_range) in expected.items():
        obj = bpy.data.objects[name]
        values = metrics(obj)
        assert values == {
            "dimensions_cm": dimensions, "triangles": triangles,
            "uv_channels": 1, "non_manifold_edges": 0,
            "origin_cm": [0.0, 0.0, 0.0], "local_z_cm": z_range,
            "radius_cm": 400.0, "authored_collision_objects": 0,
        }, values
        # Confirm the actual taper survives the saved-source round trip.
        profile = Counter((round(math.hypot(v.co.x, v.co.y), 4), round(v.co.z, 4))
                          for v in obj.data.vertices)
        if name == BASELINE:
            assert profile == {(0.0, 12.0): 1, (400.0, 12.0): 32,
                               (400.0, 4.0): 32, (0.0, 4.0): 1}
        else:
            assert profile == {(0.0, 1.5): 1, (350.0, 1.5): 32,
                               (400.0, 0.5): 32, (400.0, 0.25): 32,
                               (0.0, 0.25): 1}
        actual[name] = values
    assert not any(o.name.startswith(("UCX_", "UBX_", "USP_", "UCP_")) for o in bpy.context.scene.objects)
    assert bpy.data.objects[BASELINE].data.materials[0] == bpy.data.objects[CANDIDATE].data.materials[0]
    assert bpy.data.objects[BASELINE].data.materials[0] == bpy.data.objects["Preview_Ground"].data.materials[0]
    return actual


def main():
    assert bpy.app.background, "Use an isolated headless Blender process"
    bpy.ops.wm.read_factory_settings(use_empty=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01
    material = preview_material()
    baseline = make_disc(BASELINE, ((RADIUS, 12.0),), 4.0, material)
    candidate = make_disc(CANDIDATE, ((350.0, 1.5), (RADIUS, 0.5)), 0.25, material)
    bpy.ops.mesh.primitive_plane_add(size=2400)
    ground = bpy.context.object
    ground.name = "Preview_Ground"
    ground.data.materials.append(material)

    camera_data = bpy.data.cameras.new("MeasuredView")
    camera = bpy.data.objects.new("MeasuredView", camera_data)
    scene.collection.objects.link(camera)
    camera.location = (-520, -300, 185)
    yaw, pitch = math.radians(30), math.radians(-12)
    direction = Vector((math.cos(pitch) * math.cos(yaw), math.cos(pitch) * math.sin(yaw), math.sin(pitch)))
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    camera_data.sensor_fit = "HORIZONTAL"
    camera_data.sensor_width = 36
    camera_data.lens = 18
    camera_data.clip_start = 0.1
    camera_data.clip_end = 10000
    scene.camera = camera
    sun_data = bpy.data.lights.new("MatchedSun", "SUN")
    sun_data.energy = 3.0
    sun_data.angle = math.radians(3)
    sun = bpy.data.objects.new("MatchedSun", sun_data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = Vector((0.65, 0.35, -0.55)).to_track_quat("-Z", "Y").to_euler()
    scene.world = bpy.data.worlds.new("StudyWorld")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.27, 0.36, 0.48, 1)
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 560
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    bpy.context.view_layer.update()
    report = verify_geometry()
    for name, visible in (("raised", baseline), ("shallow", candidate), ("bare", None)):
        baseline.hide_render = visible != baseline
        candidate.hide_render = visible != candidate
        scene.render.filepath = str(OUTPUT / f"{name}.png")
        bpy.ops.render.render(write_still=True)

    baseline.hide_render = True
    candidate.hide_render = False
    baseline.hide_set(True)
    report.update({
        "status": "comparison only; no FBX export or Unreal placement",
        "preview_position_cm": list(camera.location), "preview_yaw": 30,
        "preview_pitch": -12, "horizontal_fov": 90,
        "candidate_inner_radius_cm": 350, "candidate_edge_top_cm": 0.5,
        "candidate_inner_top_cm": 1.5, "ground_z_cm": 0,
    })
    (OUTPUT / "study_metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    scene.render.filepath = "//shallow.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / "FenwatchVillageRimStudy.blend"), copy=True)
    return report


def verify_saved():
    assert bpy.app.background
    assert Path(bpy.data.filepath) == OUTPUT / "FenwatchVillageRimStudy.blend"
    actual = verify_geometry()
    expected = json.loads((OUTPUT / "study_metrics.json").read_text())
    assert all(expected[k] == v for k, v in actual.items())
    assert bpy.data.objects[BASELINE].hide_render and not bpy.data.objects[CANDIDATE].hide_render
    return {"saved_study_verified": True, "metrics": actual}


__result__ = verify_saved() if args.get("verify_only") else main()
