"""Render an independent, non-exported well shaft art comparison."""

import json
import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector


ROOT = Path(args["project_root"]).resolve()
WELL = "SM_EmbermereFenwatchCommunalWell_01"
SOURCE = ROOT / "ArtSource/Blender/Environment/FenwatchCommunalWell" / f"{WELL}.blend"
OUTPUT = ROOT / "ArtSource/Blender/Environment/FenwatchWellShaftStudy"
INSERT = "WellShaftDepthStudy_VisualOnly"
SIDES = 24
PREVIEW_PITCH = -20


def material(name, color):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.95
    return mat


def make_insert():
    vertices = [(0, 0, 1)]
    for radius, z in ((36, 1), (68, 2), (68, 0.5)):
        vertices.extend(
            (radius * math.cos(i * math.tau / SIDES),
             radius * math.sin(i * math.tau / SIDES), z)
            for i in range(SIDES)
        )
    bottom = len(vertices)
    vertices.append((0, 0, 0.5))
    faces, materials = [], []
    for i in range(SIDES):
        j = (i + 1) % SIDES
        inner, next_inner = 1 + i, 1 + j
        outer, next_outer = inner + SIDES, next_inner + SIDES
        base, next_base = outer + SIDES, next_outer + SIDES
        faces.extend(((0, inner, next_inner),
                      (inner, outer, next_outer, next_inner),
                      (outer, base, next_base, next_outer),
                      (bottom, next_base, base)))
        materials.extend((0, 1, 1, 1))
    mesh = bpy.data.meshes.new(INSERT + "_Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material("M_WellDepthStudy_Shadow", (0.025, 0.035, 0.036)))
    mesh.materials.append(material("M_WellDepthStudy_Edge", (0.048, 0.057, 0.056)))
    for face, index in zip(mesh.polygons, materials):
        face.material_index = index
    obj = bpy.data.objects.new(INSERT, mesh)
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
    return obj


def donor_signature(objects):
    return [
        (obj.name, tuple(obj.location), tuple(obj.rotation_euler), tuple(obj.scale),
         tuple(tuple(v.co) for v in obj.data.vertices),
         tuple((tuple(p.vertices), p.material_index) for p in obj.data.polygons),
         tuple(slot.material.name for slot in obj.material_slots))
        for obj in objects
    ]


def metrics(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    non_manifold = sum(not e.is_manifold for e in bm.edges)
    bm.free()
    values = {
        "dimensions_cm": [round(v, 4) for v in obj.dimensions],
        "triangles": sum(len(p.vertices) - 2 for p in obj.data.polygons),
        "non_manifold_edges": non_manifold,
        "uv_channels": len(obj.data.uv_layers),
        "origin_cm": list(obj.location),
        "local_z_cm": [min(v.co.z for v in obj.data.vertices), max(v.co.z for v in obj.data.vertices)],
        "maximum_radius_cm": round(max(math.hypot(v.co.x, v.co.y) for v in obj.data.vertices), 4),
        "authored_collision_shapes": 0,
    }
    assert values == {
        "dimensions_cm": [136.0, 136.0, 1.5],
        "triangles": 144, "non_manifold_edges": 0, "uv_channels": 1,
        "origin_cm": [0.0, 0.0, 0.0], "local_z_cm": [0.5, 2.0],
        "maximum_radius_cm": 68.0, "authored_collision_shapes": 0,
    }, values
    assert all(p.area > 0 for p in obj.data.polygons)
    return values


def main():
    assert bpy.app.background, "Open the donor only in an isolated headless process"
    assert Path(bpy.data.filepath) == SOURCE, "Expected the accepted well donor"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    well = bpy.data.objects[WELL]
    boxes = sorted((o for o in scene.objects if o.name.startswith(f"UBX_{WELL}_")), key=lambda o: o.name)
    assert len(boxes) == 6 and all(o.hide_render for o in boxes)
    assert sum(len(p.vertices) - 2 for p in well.data.polygons) == 6760
    donor = [well, *boxes]
    before = donor_signature(donor)
    insert = make_insert()
    bpy.context.view_layer.update()
    report = metrics(insert)
    assert donor_signature(donor) == before

    ground = bpy.data.objects["Preview_Ground"]
    ground.data.materials.clear()
    ground.data.materials.append(material("M_WellStudy_PreviewGround", (0.34, 0.49, 0.22)))
    camera = scene.camera
    # Invert the saved -135 degree yaw and classic-FBX Y reflection.
    distance = 230.0
    offset = distance / math.sqrt(2)
    camera.location = (offset, offset, 185)
    look_at = Vector((0, 0, 185 + distance * math.tan(math.radians(PREVIEW_PITCH))))
    camera.rotation_euler = (look_at - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.sensor_fit = "HORIZONTAL"
    camera.data.sensor_width = 36
    camera.data.lens = 18
    scene.render.resolution_x = 960
    scene.render.resolution_y = 560
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    for label, visible in (("baseline", False), ("candidate", True)):
        insert.hide_render = not visible
        scene.render.filepath = str(OUTPUT / f"{label}.png")
        bpy.ops.render.render(write_still=True)
    assert donor_signature(donor) == before
    assert len([o for o in scene.objects if o.name.startswith(("UBX_", "UCX_"))]) == 6
    report.update({
        "status": "independent study; no FBX export or Unreal placement",
        "donor_triangles": 6760, "donor_collision_boxes": len(boxes),
        "donor_geometry_and_material_slots_unchanged": True,
        "preview_camera_cm": list(camera.location),
        "preview_pitch_degrees": PREVIEW_PITCH,
    })
    (OUTPUT / "study_metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    scene.render.filepath = "//candidate.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / "FenwatchWellShaftStudy.blend"), copy=True)
    return report


def verify_saved_study():
    assert bpy.app.background
    assert Path(bpy.data.filepath) == OUTPUT / "FenwatchWellShaftStudy.blend"
    insert = bpy.data.objects[INSERT]
    actual = metrics(insert)
    expected = json.loads((OUTPUT / "study_metrics.json").read_text())
    assert all(expected[key] == value for key, value in actual.items())
    assert not insert.hide_render
    well = bpy.data.objects[WELL]
    assert sum(len(p.vertices) - 2 for p in well.data.polygons) == 6760
    assert len([o for o in bpy.context.scene.objects if o.name.startswith(("UBX_", "UCX_"))]) == 6
    return {"saved_study_verified": True, "metrics": actual}


__result__ = verify_saved_study() if args.get("verify_only") else main()
