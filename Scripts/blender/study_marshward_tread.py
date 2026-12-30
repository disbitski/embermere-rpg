"""Off-map Marshward worn stone comparison; run only in factory-startup headless Blender."""

import hashlib
import json
import math
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


ROOT = Path(args["project_root"]).resolve()
OUTPUT = ROOT / "ArtSource/Blender/Environment/MarshwardTreadStudy"
SOURCE = OUTPUT / "MarshwardTreadStudy.blend"
METRICS = OUTPUT / "tread_metrics.json"
FLOOR = "Return | Joined footprint"
MASK = "Tread | Stone, tone, relief"
VIEWS = {
    "approach": ((2700, 1500, 260), -10, -90),
    "diagonal": ((2700, 700, 260), -16, -135),
    "detail": ((2960, 720, 600), -44, -127),
}
# Local Blender centimeters: (UE X - 2700, -UE Y, UE Z). No coplanar stack.
PLAN = [(-600, -6800), (600, -6800), (600, 600), (-2600, 600), (-2600, -600), (-600, -600)]
SIZE = 1536
BEND = 420
FIELD = 2000
U0, V0 = 1500, 1300  # Local (-1500,-1300) is the field's lower-left corner.
ATLAS = 9000


def tread_field():
    """Draw individual chipped courses in arc length / signed cross-path coordinates."""
    rng = np.random.default_rng(302)
    coord = (np.arange(SIZE, dtype=np.float32) + .5) * (FIELD / SIZE)
    x, y = coord[None, :] - U0, coord[:, None] - V0
    dx, dy = x + BEND, y + BEND
    turn = math.pi * BEND / 2
    along = np.where(dy < 0, dy, np.where(dx < 0, turn - dx, BEND * np.arctan2(dy, dx)))
    across = np.where(dy < 0, x, np.where(dx < 0, y, np.hypot(dx, dy) - BEND))

    def grit(width):
        # Coarse-to-fine planar weathering shared by stone and broken margins.
        grid = rng.uniform(-1, 1, (width + 1, width + 1)).astype('f')
        t = np.arange(SIZE) * width / SIZE
        i, f = t.astype(int), (t % 1).astype('f')
        f = f*f*(3 - 2*f)
        rows = grid[:, i]*(1-f) + grid[:, i+1]*f
        return rows[i]*(1-f[:, None]) + rows[i+1]*f[:, None]

    wash, chips, sand = grit(19), grit(94), grit(357)
    across += 8*wash + 2*chips + sand
    along += 5*grit(15) + 2*chips + sand
    # Five unequal runs. Shorten the inside stones so the joints fan around the turn.
    edges = [-184, -125, -42, 38, 119, 184]
    field = np.zeros((SIZE, SIZE, 4), dtype='f')
    field[:, :, 3] = 1
    for lane, (a, b) in enumerate(zip(edges, edges[1:])):
        mid = (a+b)/2
        u = along + mid * np.clip(along/BEND, 0, math.pi/2)
        start = -rng.uniform(570, 760)
        finish = turn*(1 + mid/BEND)
        while start < finish + 575:
            end = start + rng.uniform(68, 124)
            # Evaluate only this flag's neighborhood, not an entire image per stone.
            rows, cols = np.nonzero((u >= start) & (u < end) & (across >= a) & (across < b))
            side = across[rows, cols] - mid
            run = u[rows, cols] - (start+end)/2
            raw_x = (b-a)/2 - abs(side)
            raw_y = (end-start)/2 - abs(run + rng.uniform(-.13, .13)*side)
            bevel = np.where(run > 0, rng.uniform(4, 17), rng.uniform(3, 12))
            edge = np.minimum(np.minimum(raw_x, raw_y), (raw_x+raw_y-bevel)*.707)
            worn = wash[rows, cols]
            grain = sand[rows, cols]
            edge -= rng.uniform(1.5, 4) + np.maximum(0, chips[rows, cols])*5
            # Keep a few split stones. A fissure crosses the face, never the support.
            if rng.random() < .22:
                shift = rng.uniform(-15, 15) + rng.uniform(-.48, .48)*side
                crack = abs(run - shift + 4*chips[rows, cols] + 1.5*grain)
                edge = np.minimum(edge, crack - 1.15)
            face = np.clip(edge/2, 0, 1)
            rim = np.clip(edge/7, 0, 1)
            strength = rng.uniform(.75, 1) if lane in (1, 2, 3) else rng.uniform(.27, .75)
            fade = np.clip(min(start+780, finish+730-end)/270, 0, 1)
            if lane in (0, 4) and rng.random() < .32:
                strength *= .12
            wear = np.clip(fade*strength + .32*worn + .17*grain, 0, 1)
            tone = rng.uniform(.61, .93) + .13*worn + .09*grain - .36*(1-rim)
            height = .12 + .64*rim + .1*worn + .055*grain
            field[rows, cols, 0] = face*wear
            field[rows, cols, 1] = np.clip(tone, 0, 1)
            field[rows, cols, 2] = face*np.clip(height, 0, 1)
            start = end
    return field


def joined_floor():
    # Give the top, underside and perimeter separate islands at one metric scale.
    n = len(PLAN)
    mesh = bpy.data.meshes.new(FLOOR)
    faces = [tuple(range(n)), tuple(reversed(range(n, 2*n)))]
    for i in range(n):
        j = (i+1) % n
        faces.append((i, n+i, n+j, j))
    mesh.from_pydata([(x, y, z) for z in (0, -120) for x, y in PLAN], [], faces)
    uv = mesh.uv_layers.new(name="Stone_cm")
    for face, left in zip(mesh.polygons[:2], (1800, 5400)):
        for loop in face.loop_indices:
            x, y, _ = mesh.vertices[mesh.loops[loop].vertex_index].co
            # The underside winds oppositely. Keep positive UV orientation on both faces.
            v = 7100 + y if face.index == 0 else 900 - y
            uv.data[loop].uv = ((x+left+1100)/ATLAS, v/ATLAS)
    cursor = 200
    row = 7900
    for i, face in enumerate(mesh.polygons[2:]):
        width = math.dist(PLAN[i], PLAN[(i+1) % n])
        if cursor+width > ATLAS-100:
            cursor, row = 200, row+300
        for loop, (u, v) in zip(face.loop_indices, ((0, 120), (0, 0), (width, 0), (width, 120))):
            uv.data[loop].uv = ((cursor+u)/ATLAS, (row+v)/ATLAS)
        cursor += width+100
    mesh.update()
    obj = bpy.data.objects.new(FLOOR, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def material(name, rgb):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1)
    return mat


def surface():
    mat = material("Worn turn | Preview only", (.23, .31, .22))
    nodes, links = mat.node_tree.nodes, mat.node_tree.links

    def node(kind, x, y, **inputs):
        item = nodes.new("ShaderNode" + kind)
        item.location = (x, y)
        for key, value in inputs.items():
            if isinstance(value, bpy.types.NodeSocket):
                links.new(value, item.inputs[key])
            else:
                item.inputs[key].default_value = value
        return item

    def mix(x, y, factor, a, b):
        return node("MixRGB", x, y, Fac=factor, Color1=a, Color2=b).outputs[0]

    image = bpy.data.images.new(MASK, SIZE, SIZE, alpha=False)
    image.colorspace_settings.name = 'Non-Color'
    image.pixels.foreach_set(tread_field().ravel())
    image.pack()
    uv = node('TexCoord', -1390, 120)
    # Extract the local field from the deck's top UV island; CLIP keeps all other faces bare.
    shift = node('Mapping', -1130, 120, Vector=uv.outputs['UV'],
                 Location=((U0-2900)/FIELD, (V0-7100)/FIELD, 0),
                 Scale=(ATLAS/FIELD, ATLAS/FIELD, 1))
    tex = node('TexImage', -890, 120, Vector=shift.outputs[0])
    tex.image, tex.extension = image, 'CLIP'
    red, green, blue = node('SeparateColor', -570, 120, Color=tex.outputs[0]).outputs
    strength = node('Value', -550, 340)
    strength.name = "Wear"
    strength.label = "0  Plain    /    1  Worn"
    strength.outputs[0].default_value = 1
    amount = node('Math', -320, 300)
    amount.operation = 'MULTIPLY'
    links.new(red, amount.inputs[0])
    links.new(strength.outputs[0], amount.inputs[1])
    stone = mix(-320, 50, green, (.105, .092, .068, 1), (.70, .56, .32, 1))
    floor = mix(-55, 300, amount.outputs[0], (.23, .31, .22, 1), stone)
    pores = node('TexNoise', -270, -260, Vector=uv.outputs['Object'], Scale=.16, Detail=4, Roughness=.67)
    diffuse = mix(170, 310, pores.outputs[0], floor, (.16, .185, .125, 1))
    diffuse.node.blend_type = 'MULTIPLY'
    relief = node("Bump", 190, -85, Strength=amount.outputs[0], Distance=1.6, Height=blue)
    grain = node("Bump", 418, -120, Strength=.32, Distance=.25, Height=pores.outputs[0], Normal=relief.outputs[0])
    shader = nodes["Principled BSDF"]
    shader.location = (660, 286)
    nodes["Material Output"].location = (990, 286)
    links.new(diffuse, shader.inputs["Base Color"])
    links.new(grain.outputs[0], shader.inputs["Normal"])
    shader.inputs["Roughness"].default_value = .89
    return mat


def make_camera(label, pose):
    (x, y, z), pitch, yaw = pose
    data = bpy.data.cameras.new(label)
    data.lens, data.sensor_width, data.sensor_fit = 18, 36, "HORIZONTAL"
    data.clip_start, data.clip_end = 1, 25000
    obj = bpy.data.objects.new(label, data)
    bpy.context.collection.objects.link(obj)
    obj.location = (x-2700, -y, z)
    p, a = math.radians(pitch), math.radians(-yaw)
    forward = Vector((math.cos(p)*math.cos(a), math.cos(p)*math.sin(a), math.sin(p)))
    obj.rotation_euler = forward.to_track_quat('-Z', 'Y').to_euler()
    return obj


def inspect_source():
    scene = bpy.context.scene
    floor = scene.objects[FLOOR]
    assert bpy.app.background and scene.unit_settings.scale_length == np.float32(.01)
    assert len([o for o in scene.objects if o.type == 'MESH']) == 2
    assert not floor.modifiers and floor.matrix_world.is_identity
    mesh = floor.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
    assert all(v.co.z == 0 for f in bm.faces if f.normal.z > .99 for v in f.verts)
    volume = bm.calc_volume(signed=True)
    bm.free()
    # The 200 cm overlap belongs to the two reference boxes only once.
    area = 1200*6400 + 3200*1200 - 1200*200
    assert abs(volume - area*120) < .1
    assert len(mesh.uv_layers) == len(mesh.materials) == 1
    for face in mesh.polygons:
        uv = [mesh.uv_layers.active.data[i].uv for i in face.loop_indices]
        assert all(0 < c < 1 for p in uv for c in p)
        uv_area = sum(a.x*b.y - a.y*b.x for a,b in zip(uv, uv[1:]+uv[:1]))/2
        assert math.isclose(uv_area*ATLAS**2, face.area, rel_tol=.0001)
    mesh.calc_loop_triangles()
    assert len(mesh.loop_triangles) == 20
    image = bpy.data.images[MASK]
    assert image.packed_file and image.colorspace_settings.name == 'Non-Color'
    pixels = np.empty(SIZE*SIZE*4, dtype='f')
    image.pixels.foreach_get(pixels)
    rgb = pixels.reshape(SIZE, SIZE, 4)[:, :, :3]
    assert np.isfinite(rgb).all() and np.min(rgb) >= 0 and np.max(rgb) <= 1
    if bpy.data.filepath:
        # The packed field is 8-bit, unlike the generator's float working buffer.
        assert np.max(abs(rgb - tread_field()[:, :, :3])) <= .5/255 + 1e-6
    rows, cols = np.nonzero(rgb[:,:,0] > 0)
    x = (cols+.5)*FIELD/SIZE - U0
    y = (rows+.5)*FIELD/SIZE - V0
    assert ((x >= -600) | (y >= -600)).all() and max(x.max(), y.max()) < 250
    assert min(x.min(), y.min()) > -1300
    assert not np.any(rgb[[0, -1]]) and not np.any(rgb[:, [0, -1]])
    for label, ((cx, cy, cz), pitch, yaw) in VIEWS.items():
        cam = scene.objects[label]
        assert math.dist(cam.location, (cx-2700, -cy, cz)) < .001
        assert math.isclose(cam.data.angle, math.pi/2, abs_tol=.00001)
        f = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
        assert abs(math.degrees(math.asin(f.z)) - pitch) < .001
        assert abs(math.degrees(math.atan2(-f.y, f.x)) - yaw) < .001
    return dict(dimensions_cm=list(floor.dimensions), floor_triangles=len(mesh.loop_triangles),
                top_cm=0, area_m2=area/10000, volume_m3=volume/1e6, uv_channels=1,
                mask_size=SIZE, texel_cm=FIELD/SIZE, mask_sha256=hashlib.sha256(rgb.tobytes()).hexdigest(),
                wear_weighted_m2=round(float(rgb[:,:,0].sum(dtype='d'))*(FIELD/SIZE)**2/10000, 4),
                local_wear_xy_cm=[round(float(c), 2) for c in (x.min(), y.min(), x.max(), y.max())],
                cameras_ue_cm_pitch_yaw=VIEWS, horizontal_fov=90, bend_cm=BEND,
                scope="Blender surface comparison only. No collision helpers, export or installation.")


def build():
    assert bpy.app.background and not bpy.data.filepath, "Use an isolated factory process"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = .01
    floor = joined_floor()
    floor.data.materials.append(surface())
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1800, -3400, -240))
    basin = bpy.context.object
    basin.name = 'Preview | Basin only'
    basin.dimensions = (10000, 11000, 240)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    basin.data.materials.append(material("Peat proxy", (.062, .085, .063)))
    for label, pose in VIEWS.items():
        make_camera(label, pose)
    sun = bpy.data.objects.new('Late light', bpy.data.lights.new('Late light', 'SUN'))
    scene.collection.objects.link(sun)
    sun.data.energy = 2.9
    sun.data.angle = math.radians(7)
    sun.data.color = (1, .875, .72)
    sun.rotation_euler = Vector((-.8, .5, -.7)).to_track_quat('-Z', 'Y').to_euler()
    scene.world = bpy.data.worlds.new('Estuary | Overcast')
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes['Background']
    bg.inputs[0].default_value = (.36, .56, .74, 1)
    bg.inputs[1].default_value = .62
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 24
    scene.cycles.max_bounces = 1
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1152, 648
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.image_settings.compression = 70
    scene.view_settings.view_transform = 'AgX'
    bpy.context.view_layer.update()
    report = inspect_source()
    value = floor.data.materials[0].node_tree.nodes['Wear'].outputs[0]
    for label in VIEWS:
        scene.camera = scene.objects[label]
        for variant in (('worn',) if label == 'detail' else ('plain', 'worn')):
            value.default_value = float(variant == 'worn')
            scene.render.filepath = str(OUTPUT / f'{label}_{variant}.png')
            bpy.ops.render.render(write_still=True)
    scene.camera = scene.objects['diagonal']
    scene.render.filepath = '//diagonal_worn.png'
    bpy.context.view_layer.objects.active = floor
    basin.select_set(False)
    bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE), copy=True, compress=True)
    METRICS.write_text(json.dumps(report, indent=2) + '\n')
    return report


def check_footprint(floor):
    """Compare the reopened mesh with both independent layout rectangles, not PLAN."""
    layout = json.loads((OUTPUT.parent / 'MarshwardGreybox/layout.json').read_text())
    bounds = []
    for name, (x, y, z), (w, d, h), _ in layout['blocks']:
        if name in ('EastReturn', 'SouthReturn'):
            assert z + h/2 == 0
            bounds.append((x-w/2, x+w/2, y-d/2, y+d/2))
    assert len(bounds) == 2
    tree = BVHTree.FromObject(floor, bpy.context.evaluated_depsgraph_get())

    def supported(x, y):
        point, normal, _, _ = tree.ray_cast((x-2700, -y, 300), (0, 0, -1), 350)
        if point is None:
            return False
        assert abs(point.z) < .001 and normal.z > .999
        return True

    hits = misses = 0
    for x in range(-50, 3450, 100):
        for y in range(-750, 6950, 100):
            expected = any(l <= x <= r and b <= y <= t for l, r, b, t in bounds)
            assert supported(x, y) == expected, (x, y)
            if expected:
                hits += 1
            else:
                misses += 1
    assert (hits, misses) == (1128, 1567)
    for x in (2650, 2700, 2750):
        for y in (398, 400, 402, 500, 598, 600, 602):
            assert supported(x, y), (x, y)
    return dict(top_hits=hits, outside_misses=misses, join_hits=21)


def check_previews():
    """Require a visible difference on the floor, not a shifted sky or a duplicate pair."""
    def read(name):
        image = bpy.data.images.load(str(OUTPUT / (name + '.png')), check_existing=False)
        assert tuple(image.size) == (1152, 648)
        pixels = np.empty(len(image.pixels), dtype='f')
        image.pixels.foreach_get(pixels)
        bpy.data.images.remove(image)
        return pixels.reshape(648, 1152, 4)[:, :, :3]

    changed = {}
    for view in ('approach', 'diagonal'):
        delta = abs(read(view + '_worn') - read(view + '_plain')).max(axis=2)
        # Blender pixels start at bottom left. Allow one output code of denoiser drift.
        assert delta[420:].max() <= 1/255 + 1e-6, 'Check matched framing and lighting: ' + view
        changed[view] = int((delta > .03).sum())
        assert changed[view] > 0, 'Missing surface difference: ' + view
    return changed


def reopen():
    assert bpy.app.background and Path(bpy.data.filepath) == SOURCE
    assert bpy.context.scene.camera.name == 'diagonal'
    assert bpy.data.objects[FLOOR].data.materials[0].node_tree.nodes['Wear'].outputs[0].default_value == 1
    report = inspect_source()
    assert json.loads(METRICS.read_text()) == json.loads(json.dumps(report))
    return dict(metrics=report, layout=check_footprint(bpy.data.objects[FLOOR]),
                rgb_delta_over_003=check_previews())


__result__ = reopen() if args.get("verify_only") else build()
