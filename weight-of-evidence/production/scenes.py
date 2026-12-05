"""Weight of Evidence 3D scenes, built and rendered entirely from Python (Blender 5 bpy + Cycles).

    python scenes.py <scene> <out_dir> [--frames A:B] [--res 1920x1080] [--samples 32] [k=v ...]

Scenes:
  scale     The Scale: brass balance in a black void. k=v: tilt (deg, + tips right pan
            down), left/right (cards on each pan), anim=tip|settle|none, orbit (deg)
  brain     Stylized glass brain with the right orbitofrontal tumor. k=v: tumor (0..1
            size), glow (0..1), orbit (deg over the clip), view=front|side|three_q
  tower     Stylized tower silhouette at dawn (reconstruction, simplified massing).
            k=v: push (0..1 dolly over the clip)
  corridor  Hospital corridor at night, one failing light. k=v: flicker=1
  road      (Case 02) A divided arterial at night, simplified. k=v: view=push|top|median,
            dist (m, push), orbit (deg, top), exposure
  car       (Case 02) A generic test SUV with a roof lidar, black void. k=v: orbit (deg)
  sea       (Case 03) The South Atlantic with an empty 13-ft dinghy. k=v: view=dinghy|swell|
            storm|close|above, mood=dawn|dusk|grey|storm, sea=swell|calm|storm, speed, sun_az, flash
  book      (Case 04) A thick, closed, untitled book on a dark table under one key light. No
            pages are ever opened. k=v: mood=day|night, push (0..1 dolly over the clip)
  or        (Case 04) An empty operating room in near-darkness; the surgical lamp warms up
            over an empty table. k=v: warm (seconds for the lamp to come up), push (0..1)
  lot       (Case 05) A generic sedan alone in a store car park at dusk, one sodium lamp. No badge
            or plate. k=v: view=push|wide, push (0..1 dolly toward the driver's door handle)
  shelf     (Case 05) Steel shelving of plain archive boxes in a cold store, one box lit. No
            labels. k=v: push (0..1 dolly along the aisle)
  room      (Case 06) An empty precinct interview room at night, a 1980s video camera on a
            tripod aimed at an empty chair. No figures. k=v: view=push|camera, push (0..1)
  park      (Case 06) A park footpath at night under one old lamp, bare trees, a bench. No
            landmarks. k=v: push (0..1 drift along the path)
  dome      (Case 07) A generic floodlit dome at night, simplified massing; not a model of any
            real building. k=v: push (0..1)
  courtroom (Case 07) An empty courtroom in morning light: panelled, bench, witness stand with a
            microphone, pews, sun through the windows. No seals or names. k=v: view=push|bench|
            witness|gallery, push (0..1), haze (volume density for light shafts; 0 = off, default)
  ward      (shared) An empty care-home room at night: a made bed, an empty IV stand, blinds, street
            light. No one in it. k=v: view=push|window
  cell      (Case 08) An empty punitive-segregation cell, 6 x 8 ft per the DOJ report: block walls,
            bed slab, steel toilet-sink, steel door with a food slot, a narrow high window. No one in
            it. k=v: view=push|slot|window|door, push (0..1)
  tier      (Case 08) An empty jail tier: steel cell doors under caged tubes, a wall phone; or a
            dormitory of empty bunks. No numbers or signs. k=v: view=corridor|phone|dorm, push
  fax       (Case 09) An office fax machine on a night desk, a page feeding out; no names or logos.
            k=v: view=push|page
  fireroom  (Case 09) Flashover, illustrated: an empty test room with a couch; a glow builds, smoke
            comes down and the carpet darkens in patches. Not any real fire. k=v: view=push|floor
  tv        (shared) An old CRT TV showing only static, for footage we choose not to show. k=v: push
  desk      (shared) A typed page on a dark desk under one lamp, a pen beside it. The text is
            verbatim from the record (DOCS) or a labelled generic form. k=v: doc=pl109_3|
            directive|blank|t76|t76_complaint|civ4392|hipaa|luftsig14|..., view=push|pen|stack, push (0..1)
  consult   (Case 10) An empty consulting room in the evening: two armchairs facing each other, a
            small side table with one lamp, a rug, a window with blinds, plain walls. Nothing that reads
            as a real practice; no one in it. k=v: view=push|wide|chair, push (0..1)
  glider    (Case 11) A two-seat motor glider in a grey winter sky, generic, unmarked, canopy dark, no
            figure. k=v: view=far|close|alone
  jets      (Case 11) Two generic swept-wing fighters in cloud at dusk, unmarked. k=v: view=pair|close|pass
  cabin     (Case 11) An empty airliner cabin at night, 3+3 seats, a few reading lights. k=v:
            view=aisle|row|back, push (0..1)
  radar     (Case 11) An air-defence radar scope in a dark room, sweep and anonymous returns. k=v:
            view=push|face|room, push (0..1)
Each frame is written as <out_dir>/<scene>_####.png. Single stills: --frames 0:0.
Everything here is a reconstruction or a symbol and is tagged as such in the edit.
"""

import math
import os
import sys

import bpy
from mathutils import Euler, Vector

FPS = 24


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    scene, out = a[0], a[1]
    opts = {"frames": "0:0", "res": "1920x1080", "samples": "32"}
    kv = {}
    i = 2
    while i < len(a):
        if a[i].startswith("--"):
            opts[a[i][2:]] = a[i + 1]
            i += 2
        else:
            k, v = a[i].split("=", 1)
            kv[k] = v
            i += 1
    return scene, out, opts, kv


# ---------------------------------------------------------------- common setup

def reset(res, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6
    w, h = (int(v) for v in res.split("x"))
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.fps = FPS
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    world = bpy.data.worlds.new("World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.0, 0.0, 0.0, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    sc.world = world
    return sc


def mat_principled(name, color, metallic=0.0, rough=0.5, emission=None, strength=0.0,
                   alpha=1.0, transmission=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    b.inputs["Alpha"].default_value = alpha
    b.inputs["Transmission Weight"].default_value = transmission
    b.inputs["Coat Weight"].default_value = coat
    if emission:
        b.inputs["Emission Color"].default_value = (*emission, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def assign(obj, mat):
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj


def smooth(obj):
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def camera(loc, target, lens=50, name="Cam"):
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    cam.data.lens = lens
    cam.data.clip_end = 2000
    look_at(cam, target)
    bpy.context.scene.camera = cam
    return cam


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def area_light(loc, target, power, size=2.0, color=(1, 1, 1), name="Key"):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = power
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = loc
    look_at(obj, target)
    return obj


def spot(loc, target, power, angle=30, blend=0.4, color=(1, 1, 1), name="Spot"):
    data = bpy.data.lights.new(name, "SPOT")
    data.energy = power
    data.spot_size = math.radians(angle)
    data.spot_blend = blend
    data.color = color
    data.shadow_soft_size = 0.3
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = loc
    look_at(obj, target)
    return obj


def add(prim, name, **kw):
    getattr(bpy.ops.mesh, f"primitive_{prim}_add")(**kw)
    o = bpy.context.active_object
    o.name = name
    return o


def floor(color=(0.012, 0.012, 0.014), rough=0.22, size=60):
    f = add("plane", "Floor", size=size)
    assign(f, mat_principled("FloorMat", color, rough=rough, coat=0.3))
    return f


# ---------------------------------------------------------------- THE SCALE

def build_scale(kv):
    brass = mat_principled("Brass", (0.80, 0.58, 0.28), metallic=1.0, rough=0.28)
    dark = mat_principled("DarkBrass", (0.35, 0.24, 0.12), metallic=1.0, rough=0.4)
    paper = mat_principled("Card", (0.86, 0.82, 0.74), rough=0.75)
    floor()

    # Base: stepped round plinth, column, finial.
    b1 = smooth(add("cylinder", "Base1", radius=0.55, depth=0.06, location=(0, 0, 0.03), vertices=96))
    b2 = smooth(add("cylinder", "Base2", radius=0.40, depth=0.06, location=(0, 0, 0.09), vertices=96))
    col = smooth(add("cylinder", "Column", radius=0.045, depth=1.5, location=(0, 0, 0.87), vertices=48))
    fin = smooth(add("uv_sphere", "Finial", radius=0.07, location=(0, 0, 1.74), segments=48, ring_count=24))
    for o in (b1, b2, fin):
        assign(o, brass)
    assign(col, dark)

    # Beam rig: everything that tips is parented to an empty at the pivot.
    pivot = bpy.data.objects.new("Pivot", None)
    bpy.context.scene.collection.objects.link(pivot)
    pivot.location = (0, 0, 1.62)
    beam = smooth(add("cylinder", "Beam", radius=0.022, depth=1.6, location=(0, 0, 1.62), vertices=32,
                      rotation=(0, math.radians(90), 0)))
    hub = smooth(add("cylinder", "Hub", radius=0.06, depth=0.08, location=(0, 0, 1.62), vertices=48,
                     rotation=(math.radians(90), 0, 0)))
    needle = add("cone", "Needle", radius1=0.018, depth=0.32, location=(0, 0, 1.45), vertices=24,
                 rotation=(math.radians(180), 0, 0))
    for o in (beam, hub, needle):
        assign(o, brass)
        o.parent = pivot
        o.matrix_parent_inverse = pivot.matrix_world.inverted()

    pans = []
    for side, x in (("L", -0.78), ("R", 0.78)):
        tip = smooth(add("uv_sphere", f"Tip{side}", radius=0.035, location=(x, 0, 1.62)))
        assign(tip, brass)
        tip.parent = pivot
        tip.matrix_parent_inverse = pivot.matrix_world.inverted()
        # The hanger stays vertical while the beam tips: parent to an empty at the beam tip
        # whose rotation counters the pivot's (done per frame below).
        hang = bpy.data.objects.new(f"Hang{side}", None)
        bpy.context.scene.collection.objects.link(hang)
        hang.location = (x, 0, 1.62)
        hang.parent = pivot
        hang.matrix_parent_inverse = pivot.matrix_world.inverted()
        pan = smooth(add("uv_sphere", f"Pan{side}", radius=0.30, location=(x, 0, 0.92),
                         segments=96, ring_count=48))
        # flatten into a shallow dish: keep the lower cap only
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="DESELECT")
        bpy.ops.object.mode_set(mode="OBJECT")
        for v in pan.data.vertices:
            v.select = v.co.z > -0.12
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.delete(type="VERT")
        bpy.ops.object.mode_set(mode="OBJECT")
        pan.scale = (1, 1, 0.55)
        sol = pan.modifiers.new("Thick", "SOLIDIFY")
        sol.thickness = 0.008
        assign(pan, brass)
        parts = [pan]
        for k in range(3):  # three suspension rods
            ang = k * 2 * math.pi / 3 + math.pi / 2
            px, py = x + 0.27 * math.cos(ang), 0.27 * math.sin(ang)
            top, bot = Vector((x, 0, 1.6)), Vector((px, py, 0.92 - 0.12 * 0.55 + 0.05))
            mid = (top + bot) / 2
            length = (top - bot).length
            rod = smooth(add("cylinder", f"Rod{side}{k}", radius=0.004, depth=length, location=mid, vertices=12))
            rod.rotation_euler = (top - bot).to_track_quat("Z", "Y").to_euler()
            assign(rod, dark)
            parts.append(rod)
        n = int(kv.get("left" if side == "L" else "right", 0))
        for c in range(n):  # stacked evidence cards
            card = add("cube", f"Card{side}{c}", size=1, location=(x + 0.01 * ((c * 7) % 3 - 1),
                                                                    0.012 * ((c * 5) % 3 - 1),
                                                                    0.92 - 0.12 * 0.55 + 0.012 + c * 0.012))
            card.scale = (0.30, 0.20, 0.004)
            card.rotation_euler = (0, 0, math.radians((c * 37) % 40 - 20))
            assign(card, paper)
            parts.append(card)
        for p in parts:
            p.parent = hang
            p.matrix_parent_inverse = hang.matrix_world.inverted()
        pans.append(hang)

    return pivot, pans


def animate_scale(pivot, pans, kv, f0, f1):
    """Tilt in degrees (+ tips the right pan down)."""
    tilt = float(kv.get("tilt", 0))
    mode = kv.get("anim", "none")
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        if mode == "tip":  # level -> tilt with a small overshoot
            e = 1 - math.exp(-5 * u) * math.cos(7 * u)
            a = tilt * e
        elif mode == "settle":  # swinging, damping to tilt
            a = tilt + 9 * math.exp(-4 * u) * math.cos(10 * u)
        else:
            a = tilt
        pivot.rotation_euler = (0, math.radians(a), 0)
        pivot.keyframe_insert("rotation_euler", frame=f)
        for h in pans:
            h.rotation_euler = (0, -math.radians(a), 0)
            h.keyframe_insert("rotation_euler", frame=f)


def scene_scale(kv, f0, f1):
    pivot, pans = build_scale(kv)
    orbit = float(kv.get("orbit", 0))
    cam = camera((0, -4.2, 1.35), (0, 0, 1.15), lens=50)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        ang = math.radians(-orbit / 2 + orbit * u)
        cam.location = (4.2 * math.sin(ang), -4.2 * math.cos(ang), 1.35)
        look_at(cam, (0, 0, 1.15))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    animate_scale(pivot, pans, kv, f0, f1)
    spot((0.0, -0.4, 5.5), (0, 0, 1.1), 900, angle=34, blend=0.6, color=(1.0, 0.93, 0.82))
    area_light((-3, -2, 2.5), (0, 0, 1.2), 60, size=3, color=(0.55, 0.75, 1.0), name="Rim")
    area_light((3, 2.5, 2.0), (0, 0, 1.4), 90, size=2, color=(1, 0.85, 0.7), name="Back")


# ---------------------------------------------------------------- THE BRAIN

def scene_brain(kv, f0, f1):
    """Stylized brain: two displaced hemispheres, cerebellum, stem, in a cyan 'glass' look.
    The tumor sits in the right orbitofrontal region (front, low, the patient's right)."""
    glass = bpy.data.materials.new("Glass")
    glass.use_nodes = True
    nt = glass.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    emis = nt.nodes.new("ShaderNodeEmission")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    lw.inputs["Blend"].default_value = 0.35
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 0.95
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    emis.inputs["Color"].default_value = (0.25, 0.75, 0.85, 1)
    emis.inputs["Strength"].default_value = 3.0
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs["Fac"])
    nt.links.new(transp.outputs[0], mix.inputs[1])
    nt.links.new(emis.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])

    # Gyri: Voronoi distance-to-edge gives a network of ridges and furrows.
    tex = bpy.data.textures.new("Gyri", "VORONOI")
    tex.distance_metric = "DISTANCE"
    tex.color_mode = "INTENSITY"
    tex.noise_scale = 0.16
    tex.weight_1, tex.weight_2 = -1.0, 1.0  # F2 - F1: ridges along cell edges

    root = bpy.data.objects.new("BrainRoot", None)
    bpy.context.scene.collection.objects.link(root)
    for side, x in (("L", -0.36), ("R", 0.36)):
        h = add("uv_sphere", f"Hemi{side}", radius=1.0, location=(x, 0, 0), segments=128, ring_count=96)
        h.scale = (0.36, 0.86, 0.62)
        bpy.ops.object.transform_apply(scale=True)
        sub = h.modifiers.new("Sub", "SUBSURF")
        sub.levels = sub.render_levels = 1
        disp = h.modifiers.new("Gyri", "DISPLACE")
        disp.texture = tex
        disp.strength = 0.07
        disp.mid_level = 0.5
        smooth(h)
        assign(h, glass)
        h.parent = root
    cb = smooth(add("uv_sphere", "Cerebellum", radius=1.0, location=(0, 0.52, -0.42), segments=64, ring_count=32))
    cb.scale = (0.5, 0.3, 0.24)
    assign(cb, glass)
    cb.parent = root
    st = smooth(add("cylinder", "Stem", radius=0.11, depth=0.7, location=(0, 0.25, -0.75), vertices=32))
    st.rotation_euler = (math.radians(-20), 0, 0)
    assign(st, glass)
    st.parent = root

    size = float(kv.get("tumor", 1.0))
    glow = float(kv.get("glow", 1.0))
    if size > 0:
        tm = mat_principled("Tumor", (0.9, 0.35, 0.12), rough=0.6, emission=(1.0, 0.45, 0.15),
                            strength=1.6 * glow)
        # Front (-Y), low (-Z), the patient's right (+X when facing the camera at -Y... the
        # camera sits in front, so the patient's right appears on screen left: x < 0).
        site = (0.03, 0.05, -0.12) if kv.get("site") == "deep" else (-0.24, -0.58, -0.22)
        t = smooth(add("uv_sphere", "Tumor", radius=0.17 * size, location=site,
                       segments=48, ring_count=24))
        d = t.modifiers.new("Lumpy", "DISPLACE")
        d.texture = bpy.data.textures.new("Lump", "CLOUDS")
        d.texture.noise_scale = 0.12
        d.strength = 0.04
        assign(t, tm)
        t.parent = root
        pl = bpy.data.lights.new("TumorGlow", "POINT")
        pl.energy = 12 * glow * size
        pl.color = (1.0, 0.5, 0.2)
        pl.shadow_soft_size = 0.2
        po = bpy.data.objects.new("TumorGlow", pl)
        bpy.context.scene.collection.objects.link(po)
        po.location = site
        po.parent = root

    view = kv.get("view", "three_q")
    base = {"front": 0, "three_q": 50, "side": 90}[view]
    orbit = float(kv.get("orbit", 30))
    cam = camera((0, -4.6, 0.6), (0, 0, -0.05), lens=55)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        ang = math.radians(base - orbit / 2 + orbit * u)
        cam.location = (-4.6 * math.sin(ang), -4.6 * math.cos(ang), 1.3)
        look_at(cam, (0, 0, -0.05))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    sc = bpy.context.scene
    sc.cycles.transparent_max_bounces = 24


# ---------------------------------------------------------------- THE TOWER

def scene_tower(kv, f0, f1):
    """Simplified massing of a campus tower at dawn: a long base block, a tall square shaft,
    an open colonnade level, a stepped crown and cupola. Approximate proportions only
    (overall ~94 m); it is a symbol, tagged RECONSTRUCTION. No people, no event depicted."""
    stone = mat_principled("Limestone", (0.78, 0.70, 0.58), rough=0.85)
    roof = mat_principled("Roof", (0.30, 0.20, 0.16), rough=0.7)
    win = mat_principled("Window", (0.02, 0.02, 0.025), rough=0.15, metallic=0.2)
    ground = add("plane", "Ground", size=1200)
    assign(ground, mat_principled("Lawn", (0.05, 0.06, 0.045), rough=0.95))

    def box(name, cx, cy, z0, sx, sy, sz, m=stone):
        o = add("cube", name, size=1, location=(cx, cy, z0 + sz / 2))
        o.scale = (sx, sy, sz)
        assign(o, m)
        return o

    box("Main", 0, 0, 0, 90, 26, 18)
    box("MainRoof", 0, 0, 18, 92, 28, 1.2, roof)
    box("Shaft", 0, 0, 0, 18, 18, 66)
    for i in range(14):  # vertical window slots on the two visible faces
        for j in range(3):
            box(f"WinF{i}{j}", -5 + j * 5, -9.05, 20 + i * 3.1, 1.6, 0.2, 2.0, win)
            box(f"WinS{i}{j}", -9.05, -5 + j * 5, 20 + i * 3.1, 0.2, 1.6, 2.0, win)
    box("Cornice", 0, 0, 66, 20, 20, 1.2)
    for k in range(4):  # colonnade: corner piers + columns, open between
        for c in range(5):
            t = -8 + c * 4
            pos = [(t, -8.6), (t, 8.6), (-8.6, t), (8.6, t)][k]
            col = smooth(add("cylinder", f"Col{k}{c}", radius=0.55, depth=9, location=(pos[0], pos[1], 67.2 + 4.5), vertices=24))
            assign(col, stone)
    box("Core", 0, 0, 67.2, 12, 12, 9, win)
    box("Entab", 0, 0, 76.2, 20, 20, 2.0)
    box("Crown1", 0, 0, 78.2, 15, 15, 5)
    box("Crown2", 0, 0, 83.2, 10, 10, 4)
    cup = smooth(add("cylinder", "Cupola", radius=3.6, depth=4.5, location=(0, 0, 89.4), vertices=8))
    assign(cup, stone)
    dome = smooth(add("cone", "Lantern", radius1=3.8, depth=3.6, location=(0, 0, 93.4), vertices=8))
    assign(dome, roof)
    for k in range(4):  # clock faces, one per side, unlit discs
        ang = k * math.pi / 2
        x, y = 10.15 * math.sin(ang), -10.15 * math.cos(ang)
        cl = add("cylinder", f"Clock{k}", radius=3.0, depth=0.3, location=(x, y, 80.7), vertices=48)
        cl.rotation_euler = (math.radians(90), 0, ang)
        assign(cl, mat_principled("ClockFace", (0.75, 0.72, 0.62), rough=0.4))

    sc = bpy.context.scene
    sky = sc.world.node_tree
    sky.nodes.clear()
    tc = sky.nodes.new("ShaderNodeTexCoord")
    sep = sky.nodes.new("ShaderNodeSeparateXYZ")
    rmp = sky.nodes.new("ShaderNodeValToRGB")
    bg = sky.nodes.new("ShaderNodeBackground")
    o = sky.nodes.new("ShaderNodeOutputWorld")
    el = rmp.color_ramp.elements
    el[0].position, el[0].color = 0.0, (0.55, 0.22, 0.08, 1)   # horizon ember
    el[1].position, el[1].color = 0.35, (0.012, 0.02, 0.06, 1)  # high, still night
    mid = el.new(0.08)
    mid.color = (0.22, 0.12, 0.14, 1)
    sky.links.new(tc.outputs["Generated"], sep.inputs[0])  # world: view direction
    sky.links.new(sep.outputs["Z"], rmp.inputs["Fac"])
    sky.links.new(rmp.outputs["Color"], bg.inputs[0])
    bg.inputs["Strength"].default_value = 1.0
    sky.links.new(bg.outputs[0], o.inputs[0])
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 0.9
    sun.color = (1.0, 0.55, 0.32)
    sun.angle = math.radians(1.5)
    so = bpy.data.objects.new("Sun", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(87), 0, math.radians(110))
    push = float(kv.get("push", 0.15))
    cam = camera((-70, -190, 6), (0, 0, 52), lens=42)
    start = Vector((-70, -190, 6))
    end = start.lerp(Vector((0, 0, 52)), push)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        u = u * u * (3 - 2 * u)
        cam.location = start.lerp(end, u)
        look_at(cam, (0, 0, 52))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = -0.3


# ---------------------------------------------------------------- THE CORRIDOR

def scene_corridor(kv, f0, f1):
    """A hospital corridor at night: glossy floor, ceiling panels, doors; one panel failing."""
    wall = mat_principled("Wall", (0.55, 0.60, 0.58), rough=0.6)
    flo = mat_principled("Vinyl", (0.18, 0.22, 0.21), rough=0.18, coat=0.5)
    door = mat_principled("Door", (0.30, 0.36, 0.38), rough=0.5)
    L = 40.0

    def box(name, cx, cy, cz, sx, sy, sz, m):
        o = add("cube", name, size=1, location=(cx, cy, cz))
        o.scale = (sx, sy, sz)
        assign(o, m)
        return o

    box("Floor", 0, L / 2, -0.05, 3.2, L, 0.1, flo)
    box("Ceil", 0, L / 2, 2.85, 3.2, L, 0.1, wall)
    box("WallL", -1.6, L / 2, 1.4, 0.1, L, 2.9, wall)
    box("WallR", 1.6, L / 2, 1.4, 0.1, L, 2.9, wall)
    box("End", 0, L, 1.4, 3.2, 0.1, 2.9, door)
    for i in range(10):
        y = 2 + i * 4
        for side in (-1.53, 1.53):
            if (i + (side > 0)) % 2 == 0:
                box(f"Door{i}{side}", side, y + 1.2, 1.05, 0.08, 1.1, 2.1, door)
        box(f"Rail{i}", -1.52, y, 0.95, 0.06, 3.6, 0.05, mat_principled("Rail", (0.7, 0.7, 0.68), metallic=0.8, rough=0.3))
    flicker = kv.get("flicker", "1") == "1"
    lights = []
    for i in range(9):
        y = 3 + i * 4.3
        m = mat_principled(f"Panel{i}", (1, 1, 1), emission=(0.85, 0.95, 1.0), strength=6.0)
        p = box(f"Panel{i}", 0, y, 2.79, 0.7, 1.4, 0.02, m)
        l = area_light((0, y, 2.75), (0, y, 0), 70, size=1.0, color=(0.85, 0.95, 1.0), name=f"PanelLight{i}")
        lights.append((m, l))
    cam = camera((0, -0.5, 1.55), (0, 30, 1.25), lens=32)
    bad_m, bad_l = lights[3]
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        cam.location = (0.05 * math.sin(f / 13.0), -0.5 + 3.0 * u, 1.55 + 0.012 * math.sin(f / 5.0))
        cam.keyframe_insert("location", frame=f)
        on = 1.0
        if flicker:
            on = 0.15 if ((f * 7) % 23 < 4 or (f * 3) % 31 < 2) else 1.0
        bad_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0 * on
        bad_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        bad_l.data.energy = 70 * on
        bad_l.data.keyframe_insert("energy", frame=f)


# ---------------------------------------------------------------- THE ROAD (Case 02)

def night_sky(sc, low=(0.035, 0.03, 0.05), high=(0.002, 0.003, 0.008)):
    sky = sc.world.node_tree
    sky.nodes.clear()
    tc = sky.nodes.new("ShaderNodeTexCoord")
    sep = sky.nodes.new("ShaderNodeSeparateXYZ")
    rmp = sky.nodes.new("ShaderNodeValToRGB")
    bg = sky.nodes.new("ShaderNodeBackground")
    o = sky.nodes.new("ShaderNodeOutputWorld")
    el = rmp.color_ramp.elements
    el[0].position, el[0].color = 0.0, (*low, 1)   # city glow at the horizon
    el[1].position, el[1].color = 0.25, (*high, 1)
    sky.links.new(tc.outputs["Generated"], sep.inputs[0])
    sky.links.new(sep.outputs["Z"], rmp.inputs["Fac"])
    sky.links.new(rmp.outputs["Color"], bg.inputs[0])
    bg.inputs["Strength"].default_value = 1.0
    sky.links.new(bg.outputs[0], o.inputs[0])


def build_road():
    """A divided four-lane arterial at night, simplified: two lanes each way, a bike lane,
    a raised landscaped median with an X-shaped paved path and a sign pointing pedestrians to
    the crosswalk, LED streetlights on the median. Generic massing; tagged RECONSTRUCTION.
    +Y is the direction of travel; northbound lanes are x in [0.5, 8.5]."""
    asphalt = mat_principled("Asphalt", (0.035, 0.035, 0.038), rough=0.55, coat=0.15)
    paint = mat_principled("Paint", (0.75, 0.74, 0.70), rough=0.6)
    yellow = mat_principled("Yellow", (0.75, 0.55, 0.12), rough=0.6)
    curb = mat_principled("Curb", (0.32, 0.31, 0.29), rough=0.8)
    brick = mat_principled("Brick", (0.34, 0.13, 0.08), rough=0.85)
    gravel = mat_principled("Gravel", (0.20, 0.17, 0.13), rough=0.95)
    shrub = mat_principled("Shrub", (0.03, 0.05, 0.03), rough=0.9)
    pole = mat_principled("Pole", (0.25, 0.26, 0.27), metallic=0.7, rough=0.4)
    L0, L1 = -120, 260

    def box(name, cx, cy, cz, sx, sy, sz, m):
        o = add("cube", name, size=1, location=(cx, cy, cz))
        o.scale = (sx, sy, sz)
        assign(o, m)
        return o

    MX0, MX1 = -21.1, 0.5  # median edges: 71 ft (21.6 m) wide
    MC = (MX0 + MX1) / 2
    box("Road", -11, (L0 + L1) / 2, -0.05, 44, L1 - L0, 0.1, asphalt)
    box("Verge", 0, (L0 + L1) / 2, -0.12, 220, L1 - L0, 0.1, mat_principled("Dirt", (0.05, 0.045, 0.04), rough=0.95))
    # median: raised 15 cm, decorative rock with shrubs; an X of brick paving around y=40
    box("Median", MC, (L0 + L1) / 2, 0.075, MX1 - MX0, L1 - L0, 0.15, gravel)
    for k, ang in enumerate((35.8, -35.8)):
        p = box(f"Path{k}", MC, 40, 0.16, 2.4, 36.5, 0.02, brick)
        p.rotation_euler = (0, 0, math.radians(ang))
    for k in range(70):
        y = L0 + 5 + (k * 37) % (L1 - L0 - 10)
        x = MX0 + 1.5 + ((k * 53) % 100) / 100 * (MX1 - MX0 - 3)
        if 18 < y < 62:
            continue
        sz = 0.5 + ((k * 17) % 10) / 20
        sh = smooth(add("uv_sphere", f"Shrub{k}", radius=sz, location=(x, y, 0.15 + sz * 0.5), segments=12, ring_count=8))
        sh.scale = (1, 1.2, 0.65)
        assign(sh, shrub)
    # curbs and lane paint (northbound side gets full detail; it is what the camera sees)
    box("CurbE", 9.0, (L0 + L1) / 2, 0.08, 0.3, L1 - L0, 0.16, curb)
    box("Edge", 8.4, (L0 + L1) / 2, 0.005, 0.12, L1 - L0, 0.01, paint)       # bike lane line
    box("YellowN", MX1 + 0.15, (L0 + L1) / 2, 0.005, 0.1, L1 - L0, 0.01, yellow)
    box("YellowS", MX0 - 0.15, (L0 + L1) / 2, 0.005, 0.1, L1 - L0, 0.01, yellow)
    for y in range(L0, L1, 12):
        box(f"Dash{y}", 4.5, y, 0.005, 0.12, 3.0, 0.01, paint)
        box(f"DashS{y}", MX0 - 4.2, y, 0.005, 0.12, 3.0, 0.01, paint)
    # sign at the path, facing the northbound lanes: "USE CROSSWALK" and an arrow
    SX, SY = -0.9, 33.0
    box("SignPost", SX - 0.06, SY, 1.1, 0.06, 0.06, 2.2, pole)  # behind the plate, away from the lanes
    box("SignPlate", SX, SY, 2.0, 0.04, 1.15, 0.8, mat_principled("SignWhite", (0.85, 0.85, 0.82), rough=0.5))
    ink = mat_principled("SignInk", (0.02, 0.02, 0.02), rough=0.6)
    for txt, z, size in (("USE", 2.2, 0.17), ("CROSSWALK", 1.98, 0.17), ("\u2192", 1.74, 0.26)):
        bpy.ops.object.text_add(location=(SX + 0.03, SY, z))
        t = bpy.context.active_object
        t.data.body = txt
        t.data.align_x = "CENTER"
        t.data.align_y = "CENTER"
        t.data.size = size
        t.rotation_euler = (math.radians(90), 0, math.radians(90))
        assign(t, ink)
    # streetlights along both median edges, each arm over its own carriageway
    lamp_m = mat_principled("Lamp", (1, 1, 1), emission=(1.0, 0.86, 0.62), strength=40)
    for i, y in enumerate(range(L0 + 10, L1, 38)):
        for side, px in ((1, MX1 - 0.8), (-1, MX0 + 0.8)):
            box(f"Pole{i}{side}", px, y, 4.5, 0.18, 0.18, 9.0, pole)
            box(f"Arm{i}{side}", px + side * 2.0, y, 8.9, 4.0, 0.12, 0.12, pole)
            box(f"Head{i}{side}", px + side * 3.8, y, 8.82, 0.7, 0.35, 0.08, lamp_m)
            data = bpy.data.lights.new(f"SL{i}{side}", "SPOT")
            data.energy = 9000
            data.spot_size = math.radians(115)
            data.spot_blend = 0.6
            data.color = (1.0, 0.82, 0.58)
            data.shadow_soft_size = 0.4
            o = bpy.data.objects.new(f"SL{i}{side}", data)
            bpy.context.scene.collection.objects.link(o)
            o.location = (px + side * 3.8, y, 8.6)
    # distant blocks on both sides, a few lit windows: reads as city, not as any real building
    for k in range(18):
        side = 1 if k % 2 else -1
        x = (12 if side > 0 else -34) + side * (28 + (k * 13) % 30)
        y = L0 + 30 + k * 24
        h = 6 + (k * 7) % 14
        box(f"Bldg{k}", x, y, h / 2, 14, 18, h, mat_principled(f"B{k}", (0.02, 0.02, 0.022), rough=0.9))
        if k % 3 == 0:
            box(f"BW{k}", x - side * 7.05, y, h * 0.6, 0.05, 3, 1.2, mat_principled(f"BW{k}", (1, 1, 1), emission=(1.0, 0.75, 0.45), strength=3))


def scene_road(kv, f0, f1):
    """Mill Avenue at night, simplified. view=push (driver's-eye dolly up the right lane, hood
    and A-pillars framing), top (high slow orbit over the median crossing), median (the sign
    and the paved path, slow push). Nothing moving on the road; no person, no car ahead."""
    sc = bpy.context.scene
    night_sky(sc)
    build_road()
    view = kv.get("view", "push")
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = float(kv.get("exposure", 0.4))
    if view == "push":
        start, end = Vector((6.6, -60, 1.3)), Vector((6.6, -60 + float(kv.get("dist", 70)), 1.3))
        cam = camera(start, (6.2, 60, 1.0), lens=28)
        # hood edge and A-pillars as black silhouettes parented to the camera
        blk = mat_principled("Cabin", (0.0, 0.0, 0.0), rough=1.0)
        hood = add("cube", "Hood", size=1, location=(0, -0.62, -0.95))
        hood.scale = (3.0, 0.5, 1.0)
        assign(hood, blk)
        hood.parent = cam
        for side in (-1, 1):
            p = add("cube", f"Pillar{side}", size=1, location=(side * 1.05, 0.0, -1.0))
            p.scale = (0.12, 2.5, 0.12)
            p.rotation_euler = (math.radians(-25), 0, math.radians(side * 30))
            assign(p, blk)
            p.parent = cam
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            cam.location = start.lerp(end, u)
            cam.location.z = 1.3 + 0.006 * math.sin(f / 4.0)
            cam.keyframe_insert("location", frame=f)
    elif view == "top":
        sc.view_settings.exposure = float(kv.get("exposure", 1.3))
        tgt = Vector((-6.0, 40, 0))
        cam = camera((40, -20, 50), tgt, lens=32)
        orbit = math.radians(float(kv.get("orbit", 25)))
        r = math.hypot(46, 60)
        a0 = math.atan2(-60, 46)
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            a = a0 + orbit * u
            cam.location = (tgt.x + r * math.cos(a), tgt.y + r * math.sin(a), 50 - 8 * u)
            look_at(cam, tgt)
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
    else:  # median: low push toward the sign, across the paved X
        start, end = Vector((5.0, 27.0, 1.2)), Vector((2.6, 31.0, 1.4))
        cam = camera(start, (-0.9, 33.0, 1.7), lens=35)
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            u = u * u * (3 - 2 * u)
            cam.location = start.lerp(end, u)
            look_at(cam, (-0.9, 33.0, 1.8))
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE TEST CAR (Case 02)

# ---------------------------------------------------------------- car bodies (Cases 02, 05)

def rounded_box(name, loc, scale, m, bevel=0.15):
    o = add("cube", name, size=1, location=loc)
    o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    mod = o.modifiers.new("Bevel", "BEVEL")
    mod.width = bevel
    mod.segments = 4
    assign(o, m)
    smooth(o)
    return o


def extruded_profile(name, pts, width, m, bevel=0.04):
    """Extrude a side profile [(y, z), ...] across x in [-width/2, width/2]."""
    import bmesh
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    L = [bm.verts.new((-width / 2, y, z)) for y, z in pts]
    R = [bm.verts.new((width / 2, y, z)) for y, z in pts]
    bm.faces.new(L[::-1])
    bm.faces.new(R)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((L[i], L[j], R[j], R[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    mod = o.modifiers.new("Bevel", "BEVEL")
    mod.width = bevel
    mod.segments = 3
    mod.limit_method = "ANGLE"
    assign(o, m)
    return o


def scene_car(kv, f0, f1):
    """A generic test SUV, simplified (not a model of the actual vehicle): body, glasshouse,
    wheels, roof sensor rack with a spinning lidar puck. Black void, rim lights, slow orbit."""
    paint = mat_principled("Paint", (0.10, 0.105, 0.11), metallic=0.6, rough=0.25, coat=1.0)
    glass = mat_principled("Glass", (0.01, 0.01, 0.012), rough=0.05, metallic=0.3)
    rubber = mat_principled("Tyre", (0.02, 0.02, 0.02), rough=0.8)
    rack = mat_principled("Rack", (0.05, 0.05, 0.05), metallic=0.8, rough=0.3)
    floor(color=(0.008, 0.008, 0.01), rough=0.15)

    rbox, profile = rounded_box, extruded_profile

    # side profile of a generic mid-size SUV, metres; +Y is the front
    profile("Body", [(-2.45, 0.42), (2.42, 0.42), (2.48, 0.72), (2.35, 1.02), (1.30, 1.16),
                     (0.55, 1.74), (-1.95, 1.78), (-2.35, 1.40), (-2.48, 1.02)], 1.95, paint, 0.06)
    profile("Glass", [(-2.22, 1.18), (1.22, 1.18), (0.52, 1.70), (-1.92, 1.73), (-2.28, 1.38)], 1.97, glass, 0.02)
    for x in (-0.86, 0.86):
        for y in (-1.5, 1.45):
            w = add("cylinder", f"W{x}{y}", radius=0.38, depth=0.26, location=(x, y, 0.38), vertices=48)
            w.rotation_euler = (0, math.radians(90), 0)
            assign(w, rubber)
            hub = add("cylinder", f"H{x}{y}", radius=0.22, depth=0.27, location=(x, y, 0.38), vertices=32)
            hub.rotation_euler = (0, math.radians(90), 0)
            assign(hub, mat_principled("Rim", (0.5, 0.5, 0.52), metallic=1.0, rough=0.3))
    rbox("RackBase", (0, -0.5, 1.86), (1.3, 1.6, 0.12), rack, 0.04)
    puck = smooth(add("cylinder", "Lidar", radius=0.22, depth=0.28, location=(0, -0.3, 2.06), vertices=32))
    assign(puck, mat_principled("LidarMat", (0.05, 0.05, 0.06), metallic=0.5, rough=0.2,
                                emission=(0.25, 0.6, 1.0), strength=0.12))
    for k in range(6):  # side cameras on the rack
        c = add("cube", f"Cam{k}", size=1, location=((-0.6 + 0.24 * k), 0.32, 1.95))
        c.scale = (0.12, 0.1, 0.08)
        assign(c, rack)
    area_light((5, -6, 4), (0, 0, 1), 900, size=4, color=(0.75, 0.85, 1.0), name="Rim1")
    area_light((-6, 5, 3), (0, 0, 1), 700, size=4, color=(1.0, 0.85, 0.65), name="Rim2")
    area_light((0, 0, 7), (0, 0, 0), 150, size=6, name="Top")
    tgt = (0, 0, 1.0)
    cam = camera((7.5, -7.5, 2.4), tgt, lens=50)
    orbit = math.radians(float(kv.get("orbit", 30)))
    r = math.hypot(7.5, 7.5)
    a0 = math.atan2(-7.5, 7.5)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        a = a0 + orbit * u
        cam.location = (r * math.cos(a), r * math.sin(a), 2.4)
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        puck.rotation_euler = (0, 0, f * 0.6)  # the lidar spins
        puck.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE SEA (Case 03)

MOODS = {  # horizon, low sky, zenith, sun (elevation deg, strength, colour, glow), exposure
    "dawn": ((0.36, 0.19, 0.085), (0.035, 0.027, 0.035), (0.004, 0.006, 0.014), (3.0, 3.0, (1.0, 0.66, 0.40), 1.0), -0.5),
    "dusk": ((0.28, 0.10, 0.06), (0.025, 0.017, 0.025), (0.003, 0.004, 0.010), (1.0, 1.6, (1.0, 0.46, 0.26), 0.9), -0.6),
    "grey": ((0.16, 0.17, 0.18), (0.08, 0.085, 0.095), (0.035, 0.04, 0.048), (25.0, 0.8, (0.85, 0.9, 1.0), 0.0), -0.7),
    "storm": ((0.016, 0.019, 0.026), (0.006, 0.008, 0.011), (0.002, 0.003, 0.004), (35.0, 0.35, (0.62, 0.72, 0.95), 0.0), 1.1),
    "day": ((0.42, 0.40, 0.36), (0.20, 0.21, 0.22), (0.06, 0.08, 0.13), (42.0, 3.2, (1.0, 0.88, 0.70), 0.5), -1.1),
}
SEAS = {  # wind m/s, wave scale, choppiness, alignment, foam coverage
    "swell": (16.0, 0.55, 0.6, 0.85, 0.0),
    "calm": (11.0, 0.4, 0.5, 0.8, 0.0),
    "storm": (26.0, 1.6, 1.4, 0.35, 0.45),
}
# The dinghy: 13 ft (3.96 m), beam and depth assumed for a ship's boat of that length.
BOAT_L, BOAT_B, BOAT_D = 3.96, 1.45, 0.55
SHEER = 0.22  # rise of the gunwale toward the bow


def sea_sky(sc, mood, sun_az):
    """Graded sky with a soft glow round the sun, and the sun itself as the single key."""
    hz, low, zen, (el, power, col, glow), exposure = MOODS[mood]
    nt = sc.world.node_tree
    nt.nodes.clear()
    L = nt.links.new
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    el_ = rmp.color_ramp.elements
    el_[0].position, el_[0].color = 0.0, (*hz, 1)
    el_[1].position, el_[1].color = 0.22, (*zen, 1)
    mid = el_.new(0.035)
    mid.color = (*low, 1)
    L(tc.outputs["Generated"], sep.inputs[0])
    L(sep.outputs["Z"], rmp.inputs["Fac"])
    sd = Vector((math.cos(math.radians(el)) * math.sin(sun_az), math.cos(math.radians(el)) * math.cos(sun_az),
                 math.sin(math.radians(el))))
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = sd
    L(tc.outputs["Generated"], dot.inputs[0])
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 90.0
    L(dot.outputs["Value"], pw.inputs[0])
    gl = nt.nodes.new("ShaderNodeMix")
    gl.data_type = "RGBA"
    gl.blend_type = "ADD"
    L(pw.outputs[0], gl.inputs["Factor"])
    L(rmp.outputs["Color"], gl.inputs["A"])
    gl.inputs["B"].default_value = (col[0] * glow, col[1] * glow, col[2] * glow, 1)
    bg = nt.nodes.new("ShaderNodeBackground")
    out = nt.nodes.new("ShaderNodeOutputWorld")
    L(gl.outputs["Result"], bg.inputs[0])
    L(bg.outputs[0], out.inputs[0])
    data = bpy.data.lights.new("Sun", "SUN")
    data.energy = power
    data.color = col
    data.angle = math.radians(1.2 if el < 10 else (8 if mood == "day" else 50))
    sun = bpy.data.objects.new("Sun", data)
    sc.collection.objects.link(sun)
    sun.rotation_euler = (-sd).to_track_quat("-Z", "Y").to_euler()
    sc.view_settings.exposure = exposure
    return bg, data


class NodeMath:
    """Tiny expression helper for shader math chains."""

    def __init__(self, nt):
        self.nt = nt

    def op(self, operation, a, b=None):
        n = self.nt.nodes.new("ShaderNodeMath")
        n.operation = operation
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                self.nt.links.new(v, n.inputs[i])
        return n.outputs[0]


def hull_halfwidth(s, z):
    """Hull half-width (m) at station s (0 stern .. 1 bow) and height z (boat coords)."""
    b = BOAT_B / 2 * math.sin(math.pi * (0.15 + 0.85 * s))
    sheer = SHEER * s * s
    k = (sheer - z) / BOAT_D
    return b * math.sqrt(max(0.0, 1 - k * k)), sheer


def water_material(name, rough, boat=None, foam=False, haze=None):
    """Dark sea water. haze=(colour, metres) fades it toward the horizon colour with distance,
    which is also what hides the seam where the swell tiles meet the flat far sea. With a
    boat, the surface is cut away inside the hull section, so the swell never shows through
    the floor of the boat."""
    m = mat_principled(name, (0.004, 0.010, 0.014), rough=rough)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["IOR"].default_value = 1.333
    # small ripples on top of the swell
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = 2.2
    nz.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.12
    bump.inputs["Distance"].default_value = 0.03
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    if foam:
        at = nt.nodes.new("ShaderNodeAttribute")
        at.attribute_name = "foam"
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.inputs["A"].default_value = (0.004, 0.010, 0.014, 1)
        mx.inputs["B"].default_value = (0.32, 0.36, 0.40, 1)
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.35
        nt.links.new(at.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], mx.inputs["Factor"])
        nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    out = nt.nodes["Material Output"]
    surface = b.outputs["BSDF"]
    if haze is not None:
        M = NodeMath(nt)
        cd = nt.nodes.new("ShaderNodeCameraData")
        k = M.op("SUBTRACT", 1.0, M.op("EXPONENT", M.op("DIVIDE", M.op("MULTIPLY", cd.outputs["View Distance"], -1.0), haze[1])))
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*haze[0], 1)
        hm = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(k, hm.inputs["Fac"])
        nt.links.new(surface, hm.inputs[1])
        nt.links.new(em.outputs["Emission"], hm.inputs[2])
        surface = hm.outputs["Shader"]
    if boat is not None:
        M = NodeMath(nt)
        bc = nt.nodes.new("ShaderNodeTexCoord")
        bc.object = boat
        sp = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(bc.outputs["Object"], sp.inputs[0])
        x, y, z = sp.outputs["X"], sp.outputs["Y"], sp.outputs["Z"]
        s = M.op("ADD", M.op("DIVIDE", y, BOAT_L), 0.5)
        bw = M.op("MULTIPLY", M.op("SINE", M.op("MULTIPLY", M.op("ADD", M.op("MULTIPLY", s, 0.85), 0.15), math.pi)), BOAT_B / 2)
        sheer = M.op("MULTIPLY", M.op("MULTIPLY", s, s), SHEER)
        k = M.op("DIVIDE", M.op("SUBTRACT", sheer, z), BOAT_D)
        hw = M.op("MULTIPLY", bw, M.op("SQRT", M.op("MAXIMUM", M.op("SUBTRACT", 1.0, M.op("MULTIPLY", k, k)), 0.0)))
        inside_x = M.op("LESS_THAN", M.op("ABSOLUTE", x), M.op("SUBTRACT", hw, 0.004))
        inside_s = M.op("MULTIPLY", M.op("GREATER_THAN", s, 0.0), M.op("LESS_THAN", s, 1.0))
        under = M.op("LESS_THAN", z, sheer)
        inside = M.op("MULTIPLY", M.op("MULTIPLY", inside_x, inside_s), under)
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(inside, mix.inputs["Fac"])
        nt.links.new(surface, mix.inputs[1])
        nt.links.new(tr.outputs["BSDF"], mix.inputs[2])
        surface = mix.outputs["Shader"]
    nt.links.new(surface, out.inputs["Surface"])
    return m, nz


def build_ocean(kv, f0, f1, boat=None, res=12, haze=None):
    sea = kv.get("sea", "swell")
    wind, scale, chop, align, foam = SEAS[sea]
    speed = float(kv.get("speed", 1.0))
    bpy.ops.mesh.primitive_plane_add(size=2)
    ocean = bpy.context.active_object
    ocean.name = "Ocean"
    o = ocean.modifiers.new("Ocean", "OCEAN")
    o.geometry_mode = "GENERATE"
    o.spatial_size = 60
    o.repeat_x = o.repeat_y = int(kv.get("tiles", 9))
    off = -(o.repeat_x - 1) / 2 * o.spatial_size  # repeats grow toward +x/+y; centre them
    ocean.location = (off, off, 0)
    o.resolution = o.viewport_resolution = res
    o.wind_velocity = wind
    o.wave_scale = scale
    o.choppiness = chop
    o.wave_alignment = align
    o.wave_direction = math.radians(float(kv.get("wave_dir", 20)))
    o.random_seed = int(kv.get("seed", 7))
    o.use_normals = True
    if foam:
        o.use_foam = True
        o.foam_coverage = foam
        o.foam_layer_name = "foam"
    rough = 0.05 if sea != "storm" else 0.12
    mat, nz = water_material("Water", rough, boat=boat, foam=bool(foam), haze=haze)
    assign(ocean, mat)
    smooth(ocean)
    for f in range(f0, f1 + 1):
        o.time = 10.0 + f / FPS * speed
        o.keyframe_insert("time", frame=f)
        nz.inputs["W"].default_value = f / FPS * 0.35 * speed
        nz.inputs["W"].keyframe_insert("default_value", frame=f)
    # flat sea from the edge of the tiles to the horizon: a square hole that meets the tiles
    # exactly, so the two never overlap
    import bmesh
    me = bpy.data.meshes.new("FarSea")
    bm = bmesh.new()
    a, z = o.spatial_size * o.repeat_x / 2, 0.0
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    inner = [bm.verts.new((a * cx, a * cy, z)) for cx, cy in corners]
    outer = [bm.verts.new((4000 * cx, 4000 * cy, z)) for cx, cy in corners]
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((inner[i], inner[j], outer[j], outer[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    far = bpy.data.objects.new("FarSea", me)
    bpy.context.scene.collection.objects.link(far)
    far_mat, fnz = water_material("FarWater", rough + 0.22, haze=haze)  # rougher: averages the waves it stands in for
    assign(far, far_mat)
    return ocean


def build_dinghy(props=False):
    """An open 13-ft ship's boat, simplified: lofted round-bilge hull with a small transom,
    gunwale rail, two thwarts and bottom boards. Generic; nothing here is from a plan."""
    import bmesh
    wood = mat_principled("Wood", (0.15, 0.095, 0.055), rough=0.7)
    nt = wood.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave")  # clinker plank lines along the hull
    wv.wave_type = "BANDS"
    wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = 9.0
    wv.inputs["Distortion"].default_value = 0.0
    wv.inputs["Detail"].default_value = 1.0
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    mp = nt.nodes.new("ShaderNodeMapping")  # grain: noise stretched along the boat
    mp.inputs["Scale"].default_value = (30.0, 0.6, 30.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    gr = nt.nodes.new("ShaderNodeTexNoise")
    gr.inputs["Scale"].default_value = 3.0
    gr.inputs["Detail"].default_value = 8.0
    nt.links.new(mp.outputs["Vector"], gr.inputs["Vector"])
    col = nt.nodes.new("ShaderNodeValToRGB")
    col.color_ramp.elements[0].color = (0.07, 0.045, 0.028, 1)
    col.color_ramp.elements[1].color = (0.24, 0.17, 0.105, 1)
    nt.links.new(gr.outputs["Fac"], col.inputs["Fac"])
    nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.4
    bump.inputs["Distance"].default_value = 0.003
    nt.links.new(wv.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    rail_m = mat_principled("Rail", (0.07, 0.045, 0.03), rough=0.5)
    me = bpy.data.meshes.new("Hull")
    bm = bmesh.new()
    NS, NT = 28, 18
    rows = []
    for i in range(NS + 1):
        s = i / NS
        b = BOAT_B / 2 * math.sin(math.pi * (0.15 + 0.85 * s))
        sheer = SHEER * s * s
        y = (s - 0.5) * BOAT_L
        row = []
        for j in range(NT + 1):
            th = -math.pi / 2 + math.pi * j / NT
            row.append(bm.verts.new((b * math.sin(th), y, sheer - BOAT_D * math.cos(th))))
        rows.append(row)
    for i in range(NS):
        for j in range(NT):
            bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    bm.faces.new(rows[0])  # transom
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    hull = bpy.data.objects.new("Dinghy", me)
    bpy.context.scene.collection.objects.link(hull)
    sol = hull.modifiers.new("Solid", "SOLIDIFY")
    sol.thickness = 0.016
    sol.offset = -1
    assign(hull, wood)
    smooth(hull)
    # gunwale rail along the sheer, both sides
    cu = bpy.data.curves.new("Gunwale", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 0.024
    cu.bevel_resolution = 2
    for side in (-1, 1):
        sp = cu.splines.new("POLY")
        pts = []
        for i in range(NS + 1):
            s = i / NS
            hw, sheer = hull_halfwidth(s, SHEER * s * s)
            pts.append((side * hw, (s - 0.5) * BOAT_L, sheer))
        sp.points.add(len(pts) - 1)
        for p, c in zip(sp.points, pts):
            p.co = (*c, 1)
    rail = bpy.data.objects.new("Gunwale", cu)
    bpy.context.scene.collection.objects.link(rail)
    rail.data.materials.append(rail_m)
    rail.parent = hull
    parts = [rail]

    def box(name, loc, size, m):
        o = add("cube", name, size=1, location=loc)
        o.scale = size
        bpy.ops.object.transform_apply(scale=True)
        bv = o.modifiers.new("Bevel", "BEVEL")
        bv.width = 0.006
        bv.segments = 2
        assign(o, m)
        o.parent = hull
        parts.append(o)
        return o

    for s in (0.28, 0.62):  # thwarts
        z = SHEER * s * s - 0.2
        hw, _ = hull_halfwidth(s, z)
        box(f"Thwart{s}", (0, (s - 0.5) * BOAT_L, z), (2 * hw - 0.02, 0.2, 0.03), wood)
    for k in range(5):  # bottom boards
        s = 0.18 + 0.13 * k
        z = SHEER * s * s - BOAT_D + 0.07
        hw, _ = hull_halfwidth(s, z)
        box(f"Board{k}", (0, (s - 0.5) * BOAT_L, z), (2 * hw - 0.03, 0.42, 0.02), wood)
    if props:
        # a sodden oilskin left on the stern sheets, aft of the thwart
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=40, y_subdivisions=40, size=1, location=(-0.12, (0.16 - 0.5) * BOAT_L, -0.30))
        sk = bpy.context.active_object
        sk.name = "Oilskin"
        sk.scale = (0.7, 0.55, 1)
        sk.rotation_euler = (math.radians(4), math.radians(10), math.radians(-18))
        tex = bpy.data.textures.new("Folds", "CLOUDS")
        tex.noise_scale = 0.32  # a few broad folds, not bubbles
        tex.noise_depth = 1
        d = sk.modifiers.new("Folds", "DISPLACE")
        d.texture = tex
        d.strength = 0.15
        sk.modifiers.new("Thick", "SOLIDIFY").thickness = 0.004
        assign(sk, mat_principled("OilskinMat", (0.13, 0.095, 0.03), rough=0.38, coat=0.5))
        smooth(sk)
        sk.parent = hull
        parts.append(sk)
    return hull


def float_boat(hull, ocean, f0, f1, at=(0.0, 0.0), heading=0.0, damp=1.0, freeboard=0.30):
    """Sit the boat on the swell: sample the evaluated ocean under bow, stern and both sides
    every frame, then pitch, roll and heave to match (lightly smoothed)."""
    import numpy as np
    sc = bpy.context.scene
    ch, sh = math.cos(heading), math.sin(heading)

    def local(dx, dy):
        return (at[0] + dx * ch - dy * sh, at[1] + dx * sh + dy * ch)

    probes = {"c": local(0, 0), "bow": local(0, 1.6), "stern": local(0, -1.6),
              "port": local(-0.6, 0), "stb": local(0.6, 0)}
    raw = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        me = ocean.evaluated_get(dg).to_mesh()
        co = np.empty(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", co)
        ocean.evaluated_get(dg).to_mesh_clear()
        co = co.reshape(-1, 3) + np.array([ocean.location.x, ocean.location.y, 0.0], np.float32)
        pts = co[(np.abs(co[:, 0] - at[0]) < 5) & (np.abs(co[:, 1] - at[1]) < 5)]
        h = {}
        for k, (x, y) in probes.items():  # mean height of the 4 nearest displaced vertices
            d2 = (pts[:, 0] - x) ** 2 + (pts[:, 1] - y) ** 2
            h[k] = float(pts[np.argpartition(d2, 4)[:4], 2].mean())
        raw.append(h)
    n = len(raw)
    for idx, f in enumerate(range(f0, f1 + 1)):
        win = raw[max(0, idx - 3): min(n, idx + 4)]
        avg = {k: sum(w[k] for w in win) / len(win) for k in raw[0]}
        pitch = math.atan2(avg["bow"] - avg["stern"], 3.2) * damp
        roll = math.atan2(avg["port"] - avg["stb"], 1.2) * damp
        hull.location = (at[0], at[1], avg["c"] * damp + freeboard)
        hull.rotation_euler = (pitch, -roll, heading)
        hull.keyframe_insert("location", frame=f)
        hull.keyframe_insert("rotation_euler", frame=f)


def scene_sea(kv, f0, f1):
    """The South Atlantic, a reconstruction. view=dinghy (the empty boat, small, riding a long
    swell into a low sun), swell (open ocean, no boat), storm (night, heavy breaking sea),
    close (low over the gunwale, inside the empty boat), above (thumbnail: from high above). k=v: mood=dawn|dusk|grey|storm,
    sea=swell|calm|storm, speed (wave time scale), seed."""
    sc = bpy.context.scene
    view = kv.get("view", "dinghy")
    mood = kv.get("mood", {"storm": "storm", "swell": "grey", "close": "day"}.get(view, "dawn"))
    if view == "storm":
        kv.setdefault("sea", "storm")
    sc.cycles.max_bounces = 4
    # sun azimuth from +Y: ahead of the camera for the glint path; behind it when overcast
    sun_az = math.radians(float(kv.get("sun_az", 200 if mood == "grey" else 8)))
    bg, sun = sea_sky(sc, mood, sun_az)
    haze = (MOODS[mood][0], float(kv.get("haze", 1100)))
    boat = None
    if view in ("dinghy", "close", "above"):
        boat = build_dinghy(props=view != "dinghy")
    ocean = build_ocean(kv, f0, f1, boat=boat, res=16 if view == "close" else 12, haze=haze)
    if "exposure" in kv:
        sc.view_settings.exposure = float(kv["exposure"])
    if boat is not None:
        float_boat(boat, ocean, f0, f1, heading=math.radians(float(kv.get("heading", 35))),
                   damp=0.75 if view == "close" else 1.0)
    if view == "dinghy":
        tgt = Vector((0, 0, 0.4))
        # boat in the lower right third, the sun's path to its left, horizon high in frame
        start, end = Vector((-12.0, -30.0, 6.0)), Vector((-9.0, -27.5, 5.6))
        aim = Vector((10.4, 48.9, -3.06))
        cam = camera(start, tgt, lens=40)
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            u = u * u * (3 - 2 * u)
            cam.location = start.lerp(end, u)
            look_at(cam, cam.location + aim)
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
    elif view == "close":
        cam = camera((0, 0, 0), (0, 1, 0), lens=26)
        cam.parent = boat
        cam.rotation_euler = (math.radians(62), 0, math.radians(16))  # down into the boat, toward the bow
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            cam.location = (0.62 - 0.08 * u, -2.2 + 0.3 * u, 0.62)  # boat coords: off the starboard quarter
            cam.keyframe_insert("location", frame=f)
        tin = smooth(add("cylinder", "Tin", radius=0.055, depth=0.11, vertices=32))
        assign(tin, mat_principled("TinMat", (0.55, 0.51, 0.46), metallic=1.0, rough=0.35))
        tin.parent = boat
        s_tin = 0.44  # on the bottom boards, between the thwarts
        z_tin = SHEER * s_tin * s_tin - BOAT_D + 0.08 + 0.055
        for f in range(f0, f1 + 1):  # rolls across the bottom boards as the boat rolls
            x = 0.16 * math.sin(2 * math.pi * f / 120.0)
            tin.location = (x, (s_tin - 0.5) * BOAT_L, z_tin)
            tin.rotation_euler = (0, math.radians(90), x / 0.055)
            tin.keyframe_insert("location", frame=f)
            tin.keyframe_insert("rotation_euler", frame=f)
    elif view == "above":  # thumbnail: the boat from high above, small, lower left
        camera((-3.0, -12.0, 24.0), (2.6, 0.6, 0.0), lens=50)
    else:  # swell / storm: open water, slow pan along the horizon
        h = 2.2 if view == "storm" else 4.0
        lens = 28 if view == "storm" else 35
        cam = camera((0, -30, h), (0, 60, h - 6), lens=lens)
        pan = math.radians(float(kv.get("pan", 10)))
        for f in range(f0, f1 + 1):
            u = (f - f0) / max(1, f1 - f0)
            a = -pan / 2 + pan * u
            cam.location = (0, -30, h + (0.25 * math.sin(f / 30.0) if view == "storm" else 0))
            look_at(cam, (60 * math.sin(a), -30 + 60 * math.cos(a), h - (4.0 if view == "storm" else 5.0)))
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
    if view == "storm" and "flash" in kv:  # one distant lightning flash
        fl = int(kv["flash"])
        for f, k in ((fl - 1, 1.0), (fl, 9.0), (fl + 1, 3.0), (fl + 3, 6.0), (fl + 6, 1.0)):
            bg.inputs["Strength"].default_value = k
            bg.inputs["Strength"].keyframe_insert("default_value", frame=f)


# ---------------------------------------------------------------- THE BOOK (Case 04)

def scene_book(kv, f0, f1):
    """A thick closed book, untitled, on a dark table. Never opened: no plate is ever shown."""
    night = kv.get("mood", "day") == "night"
    push = float(kv.get("push", "0.25"))
    wood = mat_principled("Table", (0.035, 0.022, 0.015), rough=0.38, coat=0.25)
    cloth = mat_principled("Cloth", (0.055, 0.05, 0.048), rough=0.75)
    pages = mat_principled("Pages", (0.62, 0.57, 0.47), rough=0.9)
    spine_band = mat_principled("Band", (0.80, 0.58, 0.28), metallic=1.0, rough=0.35)
    t = add("cube", "Table", size=1, location=(0, 0, -0.03))
    t.scale = (3.2, 2.0, 0.06)
    assign(t, wood)
    # the book: page block inside two boards and a rounded spine
    W, D, H = 0.30, 0.40, 0.085
    rot = math.radians(-14)

    def part(name, loc, scale, m):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        bpy.ops.object.modifier_add(type="BEVEL")
        o.modifiers["Bevel"].width = 0.003
        o.modifiers["Bevel"].segments = 2
        return o

    parts = [part("Block", (0.006, 0, H / 2), (W - 0.012, D - 0.012, H - 0.012), pages),
             part("BoardBot", (0, 0, 0.003), (W, D, 0.006), cloth),
             part("BoardTop", (0, 0, H - 0.003), (W, D, 0.006), cloth)]
    sp = add("cylinder", "Spine", radius=H / 2, depth=D, location=(-W / 2, 0, H / 2),
             rotation=(math.radians(90), 0, 0), vertices=32)
    assign(sp, cloth)
    smooth(sp)
    parts.append(sp)
    for i, y in enumerate((-0.13, 0.13)):  # two dull brass bands on the spine, no lettering
        b = add("cylinder", f"Band{i}", radius=H / 2 + 0.0015, depth=0.008, location=(-W / 2, y, H / 2),
                rotation=(math.radians(90), 0, 0), vertices=32)
        assign(b, spine_band)
        parts.append(b)
    pivot = bpy.data.objects.new("BookPivot", None)
    bpy.context.scene.collection.objects.link(pivot)
    for o in parts:
        o.parent = pivot
    pivot.rotation_euler = (0, 0, rot)
    if night:
        spot((-0.9, -0.5, 1.1), (0, 0, 0.02), 220, angle=34, blend=0.7, color=(1.0, 0.72, 0.45), name="Key")
        area_light((1.2, 1.4, 0.8), (0, 0, 0), 4, size=2.0, color=(0.45, 0.55, 0.75), name="Fill")
    else:
        spot((-0.5, -0.3, 1.5), (0, 0, 0.02), 340, angle=30, blend=0.6, color=(1.0, 0.86, 0.68), name="Key")
        area_light((1.0, 1.2, 1.0), (0, 0, 0), 8, size=2.0, color=(0.6, 0.7, 0.85), name="Fill")
    cam = camera((0.0, -1.15, 0.62), (0.0, 0.0, 0.03), lens=55)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        k = 1.0 - push * u
        cam.location = (0.08 * math.sin(u * 0.8), -1.15 * k, 0.15 + 0.47 * k)
        look_at(cam, (0.0, 0.0, 0.03))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def G_ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- THE OPERATING ROOM (Case 04)

def scene_or(kv, f0, f1):
    """An empty operating room in near-darkness; the lamp over the table warms up."""
    warm = float(kv.get("warm", "2.5")) * FPS
    push = float(kv.get("push", "0.2"))
    flo = mat_principled("ORFloor", (0.10, 0.13, 0.13), rough=0.45, coat=0.1)
    wall = mat_principled("ORWall", (0.16, 0.22, 0.22), rough=0.6)
    steel = mat_principled("Steel", (0.62, 0.64, 0.66), metallic=1.0, rough=0.25)
    pad = mat_principled("Pad", (0.06, 0.09, 0.10), rough=0.55)

    def box(name, loc, scale, m):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        return o

    box("Floor", (0, 0, -0.05), (9, 9, 0.1), flo)
    box("WallB", (0, 3.5, 1.6), (9, 0.1, 3.4), wall)
    box("WallL", (-3.5, 0, 1.6), (0.1, 9, 3.4), wall)
    box("WallR", (3.5, 0, 1.6), (0.1, 9, 3.4), wall)
    box("Ceil", (0, 0, 3.2), (9, 9, 0.1), wall)
    # table: column, base, slab, pad
    box("Base", (0, 0, 0.05), (0.7, 0.45, 0.1), steel)
    col = add("cylinder", "Column", radius=0.11, depth=0.7, location=(0, 0, 0.45))
    assign(col, steel)
    box("Slab", (0, 0, 0.83), (0.6, 2.0, 0.06), steel)
    p = box("TablePad", (0, 0, 0.89), (0.56, 1.96, 0.06), pad)
    bpy.ops.object.modifier_add(type="BEVEL")
    p.modifiers["Bevel"].width = 0.02
    # lamp: ceiling mount, arm, dish head with an emissive ring
    box("Mount", (0.0, 0.6, 3.1), (0.25, 0.25, 0.12), steel)
    box("Arm", (0.0, 0.3, 2.75), (0.06, 0.06, 0.7), steel)
    head = add("cylinder", "Head", radius=0.38, depth=0.12, location=(0.0, 0.0, 2.35), vertices=48)
    assign(head, steel)
    smooth(head)
    glow = mat_principled("LampGlow", (1, 1, 1), emission=(1.0, 0.96, 0.88), strength=0.0)
    lens = add("cylinder", "Lens", radius=0.33, depth=0.02, location=(0.0, 0.0, 2.285), vertices=48)
    assign(lens, glow)
    key = spot((0.0, 0.0, 2.27), (0.0, 0.0, 0.9), 0.0, angle=34, blend=0.5, color=(1.0, 0.96, 0.88), name="Lamp")
    # one dim cyan monitor at the back, off-axis
    mon = mat_principled("Monitor", (0.02, 0.02, 0.02), emission=(0.38, 0.78, 0.84), strength=0.6)
    box("Screen", (-2.2, 3.42, 1.7), (0.7, 0.04, 0.45), mon)
    # cool fill so the room reads before the lamp comes up; a wash on the back wall for depth
    area_light((0, -3, 2.6), (0, 0, 0.8), 70, size=3.0, color=(0.5, 0.65, 0.75), name="Ambient")
    area_light((0, 1.6, 3.0), (0, 3.5, 1.2), 45, size=4.0, color=(0.45, 0.62, 0.70), name="Wash")
    area_light((0, 2.4, 1.6), (0, 0, 0.9), 25, size=1.2, color=(0.55, 0.70, 0.80), name="Rim")
    cam = camera((1.9, -3.1, 1.35), (0.0, 0.1, 1.55), lens=30)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        on = 1.0 if warm <= 0 else G_ease((f - f0) / warm)
        b = glow.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        b.default_value = 30.0 * on
        b.keyframe_insert("default_value", frame=f)
        key.data.energy = 2600 * on
        key.data.keyframe_insert("energy", frame=f)
        k = 1.0 - push * u
        cam.location = (1.9 * k, -3.1 * k, 1.35 - 0.05 * u)
        look_at(cam, (0.0, 0.1, 1.55))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE CAR PARK (Case 05)

def scene_lot(kv, f0, f1):
    """A generic sedan, alone in a store car park at dusk under one sodium lamp. Not a model of
    any real car: no badge, no plate. view=push (slow dolly toward the driver's door handle) or
    wide (static, high three-quarter)."""
    sc = bpy.context.scene
    night_sky(sc, low=(0.16, 0.07, 0.035), high=(0.004, 0.006, 0.016))
    asphalt = mat_principled("Asphalt", (0.035, 0.035, 0.038), rough=0.55, coat=0.15)
    paintline = mat_principled("Line", (0.55, 0.53, 0.48), rough=0.6)
    paint = mat_principled("Paint", (0.05, 0.065, 0.09), metallic=0.6, rough=0.3, coat=1.0)
    glass = mat_principled("Glass", (0.01, 0.01, 0.012), rough=0.05, metallic=0.3)
    rubber = mat_principled("Tyre", (0.02, 0.02, 0.02), rough=0.8)
    chrome = mat_principled("Handle", (0.55, 0.55, 0.57), metallic=1.0, rough=0.2)
    pole = mat_principled("Pole", (0.25, 0.25, 0.26), metallic=0.7, rough=0.4)
    g = add("plane", "Lot", size=80)
    assign(g, asphalt)
    for k in range(-4, 6):  # parking bay lines
        ln = add("cube", f"Bay{k}", size=1, location=(k * 2.7 - 1.35, 0.0, 0.003))
        ln.scale = (0.1, 5.2, 0.005)
        assign(ln, paintline)
    # a low sedan side profile, metres; +Y is the front
    extruded_profile("Body", [(-2.35, 0.36), (2.30, 0.36), (2.38, 0.62), (2.20, 0.82), (0.95, 0.92),
                              (0.35, 1.38), (-1.15, 1.40), (-1.90, 1.00), (-2.38, 0.86)], 1.82, paint, 0.06)
    extruded_profile("Glass", [(-1.80, 0.98), (0.90, 0.95), (0.33, 1.34), (-1.12, 1.36)], 1.84, glass, 0.02)
    for x in (-0.80, 0.80):
        for y in (-1.45, 1.40):
            w = add("cylinder", f"W{x}{y}", radius=0.33, depth=0.24, location=(x, y, 0.33), vertices=48)
            w.rotation_euler = (0, math.radians(90), 0)
            assign(w, rubber)
            hub = add("cylinder", f"H{x}{y}", radius=0.2, depth=0.25, location=(x, y, 0.33), vertices=32)
            hub.rotation_euler = (0, math.radians(90), 0)
            assign(hub, mat_principled("Rim", (0.5, 0.5, 0.52), metallic=1.0, rough=0.3))
    handle = rounded_box("DoorHandle", (0.925, 0.05, 0.86), (0.04, 0.26, 0.05), chrome, 0.015)
    # lamp post with a sodium head, behind and to the left
    post = add("cylinder", "Post", radius=0.09, depth=7.0, location=(5.5, 4.0, 3.5), vertices=16)
    assign(post, pole)
    head = rounded_box("LampHead", (5.0, 4.0, 7.0), (1.2, 0.5, 0.18), pole, 0.05)
    spot((4.6, 4.0, 6.85), (0.4, 0.0, 0.3), 9000, angle=80, blend=0.6, color=(1.0, 0.62, 0.28), name="Sodium")
    glow = mat_principled("SodiumGlow", (1, 1, 1), emission=(1.0, 0.62, 0.28), strength=8.0)
    lens = add("cube", "LampLens", size=1, location=(5.0, 4.0, 6.9))
    lens.scale = (1.0, 0.4, 0.02)
    assign(lens, glow)
    area_light((8, -10, 6), (0, 0, 1), 300, size=8, color=(0.45, 0.55, 0.75), name="SkyFill")
    area_light((6, -2, 1.5), (0.9, 0.05, 0.8), 120, size=3, color=(1.0, 0.75, 0.5), name="DoorFill")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.45"))
    tgt = (0.9, 0.05, 0.8)
    if view == "wide":
        cam = camera((9.5, -8.0, 4.2), (0.0, 0.5, 0.6), lens=35)
        for f in range(f0, f1 + 1):  # slow sideways drift
            u = G_ease((f - f0) / max(1, f1 - f0))
            cam.location = (9.5 - 2.0 * u, -8.0 - 1.0 * u, 4.2)
            look_at(cam, (0.0, 0.5, 0.6))
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
        return
    cam = camera((6.5, -3.5, 1.3), tgt, lens=45)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        k = 1.0 - push * u
        cam.location = (0.9 + 5.6 * k, 0.05 - 3.55 * k, 0.95 + 0.35 * k)
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE EVIDENCE STORE (Case 05)

def scene_shelf(kv, f0, f1):
    """Steel shelving of plain archive boxes in a cold store; one box picked out by a light.
    No labels or case numbers. Slow dolly along the aisle."""
    sc = bpy.context.scene
    night_sky(sc, low=(0.004, 0.005, 0.007), high=(0.002, 0.002, 0.003))
    steel = mat_principled("Shelf", (0.30, 0.32, 0.33), metallic=0.8, rough=0.45)
    floor(color=(0.05, 0.055, 0.06), rough=0.35)
    import random
    rng = random.Random(1980)
    boxes = [mat_principled(f"Box{i}", c, rough=0.85) for i, c in
             enumerate([(0.42, 0.33, 0.22), (0.38, 0.30, 0.20), (0.46, 0.37, 0.25)])]
    hero = None
    for side in (-1.4, 1.4):
        for bay in range(6):
            y0 = bay * 1.9
            for x in (side - 0.42, side + 0.42):
                for z in (0.0, 2.4):
                    up = add("cube", f"Up{side}{bay}{x}{z}", size=1, location=(x, y0 + (0.9 if z else -0.9), 1.2))
                    up.scale = (0.04, 0.04, 2.4)
                    assign(up, steel)
            for lvl in range(5):
                z = 0.15 + lvl * 0.55
                sh = add("cube", f"Sh{side}{bay}{lvl}", size=1, location=(side, y0, z))
                sh.scale = (0.9, 1.85, 0.025)
                assign(sh, steel)
                for b in range(3):
                    is_hero = side < 0 and bay == 3 and lvl == 2 and b == 1
                    if rng.random() < 0.18 and not is_hero:
                        continue
                    bx = add("cube", f"B{side}{bay}{lvl}{b}", size=1,
                             location=(side + rng.uniform(-0.04, 0.04), y0 - 0.58 + b * 0.58, z + 0.19))
                    bx.scale = (0.75, 0.5, 0.36)
                    bx.rotation_euler = (0, 0, math.radians(rng.uniform(-2, 2)))
                    assign(bx, boxes[rng.randrange(3)])
                    if is_hero:
                        hero = bx
    hx, hy, hz = hero.location
    spot((hx + 1.6, hy - 0.6, hz + 1.8), (hx, hy, hz), 1600, angle=12, blend=0.4, color=(1.0, 0.9, 0.75), name="Key")
    for k in range(4):  # cold tube lights down the aisle
        area_light((0, k * 3.2, 3.2), (0, k * 3.2, 0), 18, size=1.2, color=(0.65, 0.78, 0.9), name=f"Tube{k}")
    cam = camera((0.3, -2.5, 1.55), (hx, hy, hz), lens=35)
    push = float(kv.get("push", "0.35"))
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        cam.location = (0.3, -2.5 + 3.2 * push * u, 1.55)
        look_at(cam, (hx, hy, hz))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE INTERVIEW ROOM (Case 06)

def scene_room(kv, f0, f1):
    """An empty precinct interview room at night: metal table, two chairs, a 1980s shoulder video
    camera on a tripod facing the empty far chair, one fluorescent fixture. No figures, no papers.
    view=push (slow dolly from the door toward the table) | camera (close on the camera, its red
    tally light on, the empty chair beyond)."""
    wall = mat_principled("RoomWall", (0.075, 0.085, 0.07), rough=0.75)
    flo = mat_principled("RoomFloor", (0.035, 0.035, 0.032), rough=0.35, coat=0.2)
    steel = mat_principled("TableSteel", (0.30, 0.31, 0.30), metallic=0.6, rough=0.45)
    top = mat_principled("TableTop", (0.045, 0.042, 0.038), rough=0.35, coat=0.25)
    seat = mat_principled("Seat", (0.05, 0.05, 0.055), rough=0.6)
    body = mat_principled("CamBody", (0.03, 0.03, 0.032), rough=0.4)
    lensm = mat_principled("CamLens", (0.01, 0.01, 0.012), metallic=0.4, rough=0.15)
    tally = mat_principled("Tally", (1, 0, 0), emission=(1.0, 0.08, 0.05), strength=0.0)
    tube = mat_principled("Tube", (1, 1, 1), emission=(0.82, 0.93, 0.88), strength=6.0)

    def box(name, loc, scale, m, rot=(0, 0, 0)):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        o.rotation_euler = rot
        assign(o, m)
        return o

    def rod(name, a, b, r, m):
        a, b = Vector(a), Vector(b)
        o = add("cylinder", name, radius=r, depth=(b - a).length, location=(a + b) / 2, vertices=12)
        o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
        assign(o, m)
        return o

    box("Floor", (0, 0, -0.05), (5.0, 5.0, 0.1), flo)
    box("WallB", (0, 2.2, 1.5), (5.0, 0.1, 3.2), wall)
    box("WallL", (-2.0, 0, 1.5), (0.1, 5.0, 3.2), wall)
    box("WallR", (2.0, 0, 1.5), (0.1, 5.0, 3.2), wall)
    box("Ceil", (0, 0, 2.9), (5.0, 5.0, 0.1), wall)
    # table, legs, two chairs facing each other across it
    box("TableTop", (0, 0.3, 0.74), (1.5, 0.8, 0.04), top)
    for x in (-0.68, 0.68):
        for y in (-0.05, 0.65):
            rod(f"TLeg{x}{y}", (x, 0.3 + (y - 0.3), 0.0), (x, 0.3 + (y - 0.3), 0.72), 0.02, steel)

    def chair(name, y, facing):
        box(f"{name}Seat", (0, y, 0.45), (0.44, 0.42, 0.04), seat)
        box(f"{name}Back", (0, y + 0.2 * facing, 0.72), (0.42, 0.03, 0.42), seat)
        for dx in (-0.19, 0.19):
            for dy in (-0.18, 0.18):
                rod(f"{name}Leg{dx}{dy}", (dx, y + dy, 0.0), (dx, y + dy, 0.43), 0.012, steel)

    chair("Far", 1.0, 1)   # the empty chair the camera points at
    chair("Near", -0.4, -1)
    # a 1980s shoulder camera on a tripod, in the near-right corner, aimed at the far chair
    cx, cy, cz = 1.15, -0.85, 1.35
    aim = Vector((0.0, 1.0, 0.9)) - Vector((cx, cy, cz))
    yaw = math.atan2(aim.y, aim.x) - math.pi / 2
    cam_body = box("CamBody", (cx, cy, cz), (0.14, 0.42, 0.2), body, rot=(0, 0, yaw))
    fwd = Vector((math.cos(yaw + math.pi / 2), math.sin(yaw + math.pi / 2), 0))
    lens_c = Vector((cx, cy, cz)) + fwd * 0.27
    rod("CamLens", lens_c - fwd * 0.07, lens_c + fwd * 0.07, 0.055, lensm)
    vf = Vector((cx, cy, cz + 0.13)) + fwd * 0.08
    box("Viewfinder", tuple(vf), (0.05, 0.14, 0.05), body, rot=(0, 0, yaw))
    tl = Vector((cx, cy, cz + 0.07)) + fwd * 0.215
    led = add("uv_sphere", "TallyLight", radius=0.012, location=tuple(tl))
    assign(led, tally)
    rod("TripodHead", (cx, cy, cz - 0.1), (cx, cy, cz - 0.22), 0.03, steel)
    for k in range(3):
        a = math.radians(90 + k * 120)
        rod(f"TripodLeg{k}", (cx, cy, cz - 0.22), (cx + 0.38 * math.cos(a), cy + 0.38 * math.sin(a), 0.0),
            0.012, steel)
    # one fluorescent fixture over the table; a hard key under it; dim cool fill
    box("Fixture", (0, 0.3, 2.82), (0.35, 1.25, 0.06), steel)
    box("TubeA", (-0.08, 0.3, 2.785), (0.04, 1.15, 0.025), tube)
    box("TubeB", (0.08, 0.3, 2.785), (0.04, 1.15, 0.025), tube)
    area_light((0, 0.3, 2.74), (0, 0.3, 0), 70, size=0.8, color=(0.85, 0.95, 0.9), name="Fluor")
    area_light((-1.6, -1.6, 2.2), (0.3, 0.6, 0.8), 4, size=1.5, color=(0.5, 0.6, 0.7), name="Fill")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.3"))
    if view == "camera":
        side = Vector((fwd.y, -fwd.x, 0))
        start = Vector((cx, cy, cz + 0.22)) - fwd * 0.7 + side * 0.5
        chair_c = Vector((0.0, 1.0, 0.7))
        cam = camera(tuple(start), tuple(chair_c), lens=35)
        for f in range(f0, f1 + 1):
            u = G_ease((f - f0) / max(1, f1 - f0))
            t_on = (f - f0) / FPS
            s = tally.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            s.default_value = 12.0 if (t_on > 0.8 or kv.get("tally")) else 0.0  # the light comes on: recording
            s.keyframe_insert("default_value", frame=f)
            cam.location = tuple(start + fwd * (0.3 * push * u))
            look_at(cam, tuple(chair_c))
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
        return
    s = tally.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    s.default_value = 12.0
    tgt = (0.2, 0.6, 0.75)
    cam = camera((-1.4, -1.9, 1.6), tgt, lens=24)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        k = 1.0 - push * u
        cam.location = (0.2 + (-1.6) * k, 0.6 + (-2.5) * k, 0.75 + 0.85 * k)
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE PARK PATH (Case 06)

def scene_park(kv, f0, f1):
    """A park footpath at night under one old lamp post: bare trees, a bench, wet asphalt.
    Generic, no landmarks. Slow drift along the path."""
    sc = bpy.context.scene
    night_sky(sc, low=(0.02, 0.025, 0.04), high=(0.002, 0.003, 0.008))
    grass = mat_principled("Grass", (0.03, 0.04, 0.028), rough=0.9)
    path = mat_principled("Path", (0.03, 0.03, 0.033), rough=0.25, coat=0.6)
    bark = mat_principled("Bark", (0.03, 0.025, 0.022), rough=0.9)
    iron = mat_principled("Iron", (0.03, 0.035, 0.03), metallic=0.6, rough=0.5)
    slat = mat_principled("Slat", (0.06, 0.04, 0.025), rough=0.7)
    glow = mat_principled("Lantern", (1, 1, 1), emission=(1.0, 0.78, 0.5), strength=18.0)
    g = add("plane", "Ground", size=120)
    assign(g, grass)
    import random
    rng = random.Random(1989)
    # a gently curving path along +Y
    pts = [(1.2 * math.sin(i * 0.12), i * 1.0) for i in range(-10, 45)]
    verts, faces = [], []
    for i, (x, y) in enumerate(pts):  # one continuous strip, 2.6 m wide
        verts += [(x - 1.3, y, 0.01), (x + 1.3, y, 0.01)]
        if i:
            faces.append((2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i))
    me = bpy.data.meshes.new("PathMesh")
    me.from_pydata(verts, [], faces)
    strip = bpy.data.objects.new("Path", me)
    sc.collection.objects.link(strip)
    assign(strip, path)

    def rod(name, a, b, r, m):
        a, b = Vector(a), Vector(b)
        o = add("cylinder", name, radius=r, depth=(b - a).length, location=(a + b) / 2, vertices=8)
        o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
        assign(o, m)
        return o

    def tree(n, x, y):
        h = rng.uniform(5.5, 8.0)
        rod(f"Trunk{n}", (x, y, 0), (x, y, h), rng.uniform(0.14, 0.22), bark)
        for b in range(rng.randint(5, 8)):
            z = rng.uniform(h * 0.45, h * 0.95)
            a = rng.uniform(0, 2 * math.pi)
            ln = rng.uniform(1.2, 2.8)
            end = (x + ln * math.cos(a), y + ln * math.sin(a), z + rng.uniform(0.6, 1.8))
            rod(f"Br{n}_{b}", (x, y, z), end, 0.05, bark)
            for t in range(2):
                a2 = a + rng.uniform(-0.9, 0.9)
                rod(f"Tw{n}_{b}_{t}", end, (end[0] + 0.9 * math.cos(a2), end[1] + 0.9 * math.sin(a2),
                                             end[2] + rng.uniform(0.2, 0.8)), 0.02, bark)

    n = 0
    for y in range(-6, 44, 4):
        for side in (-1, 1):
            if rng.random() < 0.75:
                tree(n, 1.2 * math.sin(y * 0.12) + side * rng.uniform(3.5, 7.5), y + rng.uniform(-1.5, 1.5))
                n += 1
    # one lamp post beside the path, a bench under it
    lx, ly = 1.2 * math.sin(14 * 0.12) + 1.9, 14.0
    rod("Post", (lx, ly, 0), (lx, ly, 3.6), 0.07, iron)
    lan = add("cylinder", "LanternGlass", radius=0.2, depth=0.4, location=(lx, ly, 3.8), vertices=6)
    assign(lan, glow)
    cap = add("cone", "LanternCap", radius1=0.3, depth=0.25, location=(lx, ly, 4.1), vertices=6)
    assign(cap, iron)
    spot((lx, ly, 3.7), (lx - 1.2, ly, 0), 900, angle=110, blend=0.8, color=(1.0, 0.78, 0.5), name="Lamp")
    for k, dz in enumerate((0.45, 0.62, 0.79)):
        sl = add("cube", f"Slat{k}", size=1, location=(lx + 0.55, ly - 1.6, dz if k == 0 else 0.5 + 0.12 * k))
        sl.scale = (0.45 if k == 0 else 0.05, 1.6, 0.04 if k == 0 else 0.12)
        assign(sl, slat)
    for dy in (-0.7, 0.7):
        rod(f"BenchLeg{dy}", (lx + 0.55, ly - 1.6 + dy, 0), (lx + 0.55, ly - 1.6 + dy, 0.45), 0.03, iron)
    area_light((0, 60, 25), (0, 10, 0), 900, size=40, color=(0.35, 0.45, 0.7), name="SkyGlow")
    push = float(kv.get("push", "0.35"))
    cam = camera((0.3, -2.0, 1.6), (1.2, 16.0, 1.4), lens=32)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        y = -2.0 + 9.0 * push * u
        cam.location = (1.2 * math.sin(y * 0.12) - 0.4, y, 1.6)
        look_at(cam, (1.2 * math.sin((y + 16) * 0.12) + 0.6, y + 16, 1.3))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE DOME (Case 07)

def scene_dome(kv, f0, f1):
    """A generic lit dome at night: a colonnaded base, a drum ringed with columns, a ribbed dome and a
    small lantern, floodlit from below. Simplified massing; not a model of any real building.
    Slow push from a low angle."""
    sc = bpy.context.scene
    night_sky(sc, low=(0.012, 0.016, 0.035), high=(0.001, 0.002, 0.006))
    stone = mat_principled("Stone", (0.5, 0.48, 0.45), rough=0.6)
    dark = mat_principled("Shadow", (0.05, 0.05, 0.055), rough=0.8)
    glow = mat_principled("WindowGlow", (1, 1, 1), emission=(1.0, 0.82, 0.55), strength=3.0)
    lawn = mat_principled("Lawn", (0.01, 0.014, 0.01), rough=0.9)
    g = add("plane", "Ground", size=400)
    assign(g, lawn)

    def box(name, loc, scale, m):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        return o

    box("Base", (0, 0, 6), (90, 30, 12), stone)
    box("Steps", (0, -17, 1.5), (40, 6, 3), stone)
    for k in range(-9, 10):  # a portico of columns across the front, lit windows between
        col = add("cylinder", f"Col{k}", radius=0.7, depth=10, location=(k * 2.2, -15.6, 8), vertices=16)
        assign(col, stone)
        if k % 2 == 0:
            box(f"Win{k}", (k * 2.2 + 1.1, -15.05, 7), (0.9, 0.05, 2.4), glow)
    box("Pediment", (0, -15.6, 13.6), (44, 2, 1.2), stone)
    drum = add("cylinder", "Drum", radius=11, depth=10, location=(0, 0, 17), vertices=64)
    assign(drum, stone)
    for k in range(36):  # columns round the drum
        a = 2 * math.pi * k / 36
        col = add("cylinder", f"DCol{k}", radius=0.45, depth=9, location=(11.8 * math.cos(a), 11.8 * math.sin(a), 17),
                  vertices=12)
        assign(col, stone)
    box("Ring", (0, 0, 22.3), (25, 25, 0.6), stone)
    dome = add("uv_sphere", "Dome", radius=10.5, location=(0, 0, 22.5), segments=64, ring_count=32)
    dome.scale = (1, 1, 1.25)
    assign(dome, stone)
    smooth(dome)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="DESELECT")
    bpy.ops.object.mode_set(mode="OBJECT")
    for v in dome.data.vertices:  # keep only the upper half
        v.select = v.co.z < -0.01
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.delete(type="VERT")
    bpy.ops.object.mode_set(mode="OBJECT")
    lan = add("cylinder", "Lantern", radius=2.2, depth=5, location=(0, 0, 37.5), vertices=24)
    assign(lan, stone)
    cap = add("cone", "LanternCap", radius1=2.4, depth=3, location=(0, 0, 41.5), vertices=24)
    assign(cap, stone)
    lg = add("cylinder", "LanternGlow", radius=1.9, depth=3, location=(0, 0, 37.5), vertices=24)
    assign(lg, glow)
    # floodlights from the ground, cool moonlight from behind
    for k, x in enumerate((-30, 0, 30)):
        spot((x, -60, 1), (0, 0, 24 if k == 1 else 10), 30000, angle=34, blend=0.9, color=(1.0, 0.9, 0.78),
             name=f"Flood{k}")
    area_light((0, 80, 60), (0, 0, 20), 40000, size=40, color=(0.4, 0.5, 0.8), name="Moon")
    # framed right of centre, with dark sky and lawn on the left for the lower third
    push = float(kv.get("push", "0.25"))
    cam = camera((40, -150, 4), (-26, 0, 20), lens=40)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        k = 1.0 - push * u
        cam.location = (40 * k, -150 * k, 4 + 2 * u)
        look_at(cam, (-26 * k, 0, 20))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE COURTROOM (Case 07)

def mat_wood(name, color, rough=0.42, scale=3.0, coat=0.3):
    """Principled wood: the base colour broken into soft grain bands (distorted wave texture)."""
    m = mat_principled(name, color, rough=rough, coat=coat)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = scale
    wv.inputs["Distortion"].default_value = 3.0
    wv.inputs["Detail"].default_value = 3.0
    wv.inputs["Detail Scale"].default_value = 1.5
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (color[0] * 0.85, color[1] * 0.85, color[2] * 0.85, 1)
    ramp.color_ramp.elements[1].color = (color[0] * 1.12, color[1] * 1.1, color[2] * 1.08, 1)
    nt.links.new(tc.outputs["Generated"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def bevel(o, width=0.02, segments=2):
    mod = o.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    return o


def scene_courtroom(kv, f0, f1):
    """An empty courtroom in the morning: panelled walls with pilasters, a raised bench with a tall
    empty chair, a witness stand with a microphone, counsel tables and chairs, a railed bar and
    gallery pews, light falling through tall mullioned windows in soft shafts. No seals, flags or
    nameplates. view=push (dolly up the aisle) | bench (low, beside the witness stand) |
    witness (close on the empty witness chair) | gallery (from the stand back over the pews)."""
    wood = mat_wood("Panel", (0.085, 0.05, 0.028))
    lightwood = mat_wood("Desk", (0.15, 0.09, 0.05), rough=0.35)
    wall = mat_principled("CWall", (0.16, 0.15, 0.135), rough=0.85)
    flo = mat_principled("Carpet", (0.07, 0.035, 0.03), rough=0.95)
    leather = mat_principled("Leather", (0.045, 0.022, 0.016), rough=0.6)
    metal = mat_principled("Mic", (0.05, 0.05, 0.055), metallic=0.9, rough=0.3)
    brass = mat_principled("Brass", (0.80, 0.58, 0.28), metallic=1.0, rough=0.3)
    sky = mat_principled("Daylight", (1, 1, 1), emission=(0.92, 0.95, 1.0), strength=7.0)

    def box(name, loc, scale, m, bev=0.02):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    box("Floor", (0, 4, -0.05), (16, 26, 0.1), flo, 0)
    box("WallB", (0, 13, 3.5), (16, 0.2, 7), wall, 0)
    box("WallL", (-8, 4, 3.5), (0.2, 26, 7), wall, 0)
    box("WallF", (0, -9, 3.5), (16, 0.2, 7), wall, 0)
    for x in (-1.0, 1.0):  # double doors at the back of the gallery
        box(f"Door{x}", (x * 0.62, -8.85, 1.3), (1.2, 0.1, 2.6), wood)
    win_y = [-4 + k * 4.5 for k in range(4)]
    box("WallR_lo", (8, 4, 1.1), (0.2, 26, 2.2), wall, 0)
    box("WallR_hi", (8, 4, 6.4), (0.2, 26, 1.2), wall, 0)
    edges = [-9.0] + [e for y in win_y for e in (y - 0.8, y + 0.8)] + [17.0]
    for k in range(0, len(edges), 2):
        y0, y1 = edges[k], edges[k + 1]
        box(f"Pier{k}", (8, (y0 + y1) / 2, 4.0), (0.2, y1 - y0, 3.6), wall, 0)
    box("Ceil", (0, 4, 7), (16, 26, 0.2), wall, 0)
    box("Wainscot", (0, 12.85, 1.2), (16, 0.15, 2.4), wood)
    box("Cap", (0, 12.75, 2.42), (16, 0.3, 0.08), lightwood)
    for x in (-7.85, 7.85):
        box(f"WainS{x}", (x, 4, 1.2), (0.15, 26, 2.4), wood)
        box(f"CapS{x}", (x * 0.995, 4, 2.42), (0.3, 26, 0.08), lightwood)
    for k in range(7):  # pilasters on the back wall and coffered ceiling beams
        x = -6.6 + k * 2.2
        box(f"Pil{k}", (x, 12.8, 3.5), (0.45, 0.25, 7), wood)
    for k in range(6):
        box(f"Beam{k}", (0, -6 + k * 4, 6.8), (16, 0.35, 0.35), wood)
    for k in range(6):  # raised panels along the back wainscot
        box(f"Inset{k}", (-5.5 + k * 2.2, 12.75, 1.2), (1.6, 0.06, 1.6), lightwood, 0.03)
    # tall mullioned windows down the right wall; a faint haze gives the light shafts
    skyb = box("Sky", (9.5, 4, 4.0), (0.05, 26, 8), sky, 0)
    skyb.visible_shadow = False
    for k, y in enumerate(win_y):
        for j in range(3):
            box(f"MulH{k}{j}", (8.0, y, 2.9 + j * 1.1), (0.08, 1.6, 0.06), wood, 0)
        box(f"MulV{k}", (8.0, y, 4.0), (0.08, 0.06, 3.6), wood, 0)
        area_light((7.6, y, 4.0), (0, y + 2, 0.5), 70, size=1.6, color=(0.95, 0.97, 1.0), name=f"WinL{k}")
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 6.0
    sun.angle = math.radians(1.0)
    sun.color = (1.0, 0.9, 0.76)
    so = bpy.data.objects.new("Sun", sun)
    bpy.context.scene.collection.objects.link(so)
    so.location = (14, 0, 9)
    look_at(so, (2, 3, 0))
    if float(kv.get("haze", "0")) > 0:  # light shafts; slow on CPU and noisy at low samples
        haze = box("Haze", (4.0, 4, 3.4), (7.6, 25.6, 6.8), mat_principled("HazeM", (1, 1, 1)), 0)
        hm = bpy.data.materials.new("HazeVol")
        hm.use_nodes = True
        nt = hm.node_tree
        nt.nodes.remove(nt.nodes["Principled BSDF"])
        vol = nt.nodes.new("ShaderNodeVolumeScatter")
        vol.inputs["Density"].default_value = float(kv["haze"])
        nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
        assign(haze, hm)
        bpy.context.scene.cycles.volume_step_rate = 6.0
    # the bench, its tall empty chair and a brass lamp
    box("Bench", (0, 11.2, 1.0), (6, 1.4, 2.0), wood)
    box("BenchTop", (0, 11.0, 2.05), (6.2, 1.6, 0.1), lightwood)
    for k in range(3):
        box(f"BenchInset{k}", (-2 + k * 2, 10.48, 1.0), (1.5, 0.05, 1.3), lightwood, 0.03)
    box("ChairBack", (0, 12.1, 2.9), (1.0, 0.2, 1.6), leather, 0.06)
    box("ChairSeat", (0, 11.7, 2.25), (1.0, 0.8, 0.15), leather, 0.05)
    lamp = add("cylinder", "LampStem", radius=0.02, depth=0.4, location=(1.6, 10.9, 2.3))
    assign(lamp, brass)
    shade = add("cone", "LampShade", radius1=0.16, radius2=0.08, depth=0.16, location=(1.6, 10.9, 2.52))
    assign(shade, mat_principled("Shade", (0.05, 0.2, 0.08), rough=0.3, coat=0.5))
    # the witness stand: rail, chair, microphone on a gooseneck
    box("Witness", (4.2, 10.2, 0.6), (1.6, 1.4, 1.2), wood)
    box("WitnessTop", (4.2, 9.55, 1.24), (1.75, 0.2, 0.06), lightwood)
    box("WChairBack", (4.2, 10.75, 1.55), (0.6, 0.12, 0.8), leather, 0.05)
    box("WChairSeat", (4.2, 10.45, 1.25), (0.6, 0.55, 0.1), leather, 0.04)
    mic = add("cylinder", "MicStem", radius=0.008, depth=0.35, location=(4.2, 9.6, 1.42),
              rotation=(math.radians(25), 0, 0))
    assign(mic, metal)
    head = add("uv_sphere", "MicHead", radius=0.025, location=(4.2, 9.68, 1.58))
    assign(head, metal)
    # counsel tables and chairs
    for x in (-2.6, 2.6):
        box(f"Counsel{x}", (x, 6.5, 0.76), (3.2, 1.2, 0.06), lightwood)
        box(f"Apron{x}", (x, 6.5, 0.66), (3.0, 1.0, 0.16), wood)
        for dx in (-1.4, 1.4):
            for dy in (-0.5, 0.5):
                box(f"CLeg{x}{dx}{dy}", (x + dx, 6.5 + dy, 0.37), (0.06, 0.06, 0.74), wood, 0.01)
        for dx in (-0.8, 0.8):
            box(f"CChB{x}{dx}", (x + dx, 5.55, 0.85), (0.5, 0.08, 0.6), leather, 0.03)
            box(f"CChS{x}{dx}", (x + dx, 5.75, 0.48), (0.5, 0.45, 0.08), leather, 0.03)
    # the bar with balusters, and the pews
    box("Bar", (0, 4.6, 0.95), (14, 0.16, 0.1), lightwood)
    box("BarBase", (0, 4.6, 0.05), (14, 0.2, 0.1), wood)
    for k in range(57):
        x = -6.9 + k * 0.25
        if abs(x) < 0.7:
            continue
        b = add("cylinder", f"Bal{k}", radius=0.03, depth=0.85, location=(x, 4.6, 0.5), vertices=12)
        assign(b, wood)
    for r in range(6):
        y = 3.0 - r * 1.5
        for x in (-4.2, 4.2):
            box(f"Pew{r}{x}", (x, y, 0.45), (5.6, 0.5, 0.08), lightwood)
            box(f"PewB{r}{x}", (x, y - 0.25, 0.85), (5.6, 0.06, 0.8), wood)
            for e in (-2.8, 2.8):
                box(f"PewE{r}{x}{e}", (x + e, y - 0.05, 0.5), (0.08, 0.6, 1.0), wood)
    area_light((0, 4, 6.6), (0, 6, 0), 30, size=6, color=(1.0, 0.92, 0.8), name="Ceiling")
    spot((0, 6, 6.6), (0, 10.4, 1.6), 700, angle=30, blend=0.7, color=(1.0, 0.9, 0.75), name="BenchKey")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.4"))
    if view == "bench":
        a, b, tgt, lens = (6.2, 2.5, 1.5), (5.4, 3.7, 1.5), (0.5, 10.8, 1.8), 28
    elif view == "witness":
        a, b, tgt, lens = (2.6, 7.4, 1.35), (3.0, 7.9, 1.4), (4.2, 10.3, 1.45), 40
    elif view == "gallery":
        a, b, tgt, lens = (3.4, 9.6, 2.2), (2.6, 9.0, 2.3), (-1.5, -3.0, 0.6), 24
    else:
        a, b, tgt, lens = (0, -8, 1.7), (0, -8 + 11 * push, 1.7), (0, 11, 1.8), 28
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- main

# ---------------------------------------------------------------- THE DESK (shared: any case)

DOCS = {
    # Every line is verbatim from the record (research.md E6 / [PL109-3]); "..." marks a cut.
    "pl109_3": ("PUBLIC LAW 109-3 — MAR. 21, 2005", "119 STAT. 15",
                ["An Act", "For the relief of the parents of Theresa Marie Schiavo."],
                ["... shall have jurisdiction ...",
                 "Any parent of Theresa Marie Schiavo shall have standing ...",
                 "... shall determine de novo any claim ... notwithstanding any prior State "
                 "court determination ...",
                 "Nothing in this Act shall constitute a precedent with respect to future "
                 "legislation, including the provision of private relief bills."]),
    # A generic, illustrative form: field labels only, no state, no wording of any real statute.
    "directive": ("", "", ["ADVANCE DIRECTIVE"],
                  ["Name ______________________________________",
                   "", "______________________________________________",
                   "______________________________________________",
                   "______________________________________________", "",
                   "Signature _________________________  Date ________",
                   "Witness ___________________________  Date ________"]),
    "blank": ("", "", [], []),
    # Case 07: each page carries only the words its card quotes, with the card's source as header.
    "petition": ("MAY 11, 1998", "", ["Petition for Authorization", "to Discontinue Artificial Life Support"], []),
    "greer": ("JUDGE GEORGE GREER", "FEB. 11, 2000", [],
              ["... is reliable, is creditable and rises to the level of clear and convincing evidence."]),
    "dca2003": ("FLORIDA SECOND DISTRICT COURT OF APPEAL", "JUNE 6, 2003", [],
                ["If Mrs. Schiavo were our own daughter, we could not but hold to such a faith.",
                 "But in the end, this case is not about the aspirations that loving parents have for their "
                 "children. It is about Theresa Schiavo's right to make her own decision ..."]),
    "wolfson": ("GUARDIAN AD LITEM", "DEC. 1, 2003", [],
                ["Sometimes good law is not enough, good medicine is not enough, and all too often, good "
                 "intentions do not suffice."]),
    "pariente": ("BUSH v. SCHIAVO", "FLA. 2004", [], ["... But our hearts are not the law."]),
    "birch": ("ELEVENTH CIRCUIT", "MARCH 30, 2005", [],
              ["... acted in a manner demonstrably at odds with our Founding Fathers' blueprint for the "
               "governance of a free people — our Constitution."]),
    "examiner": ("PINELLAS-PASCO MEDICAL EXAMINER", "2005", [],
                 ["... the cause of which cannot be determined with reasonable medical certainty.",
                  "... cannot prove or disprove a diagnosis of persistent vegetative state or minimally "
                  "conscious state."]),
    "cruzan": ("CRUZAN v. DIRECTOR, MISSOURI DEPT. OF HEALTH", "1990", [],
               ["... a State may apply a clear and convincing evidence standard in proceedings where a "
                "guardian seeks to discontinue nutrition and hydration of a person diagnosed to be in a "
                "persistent vegetative state."]),
    "mca": ("MENTAL CAPACITY ACT 2005", "s. 4", [],
            ["... the person's past and present wishes and feelings ...",
             "... the beliefs and values that would be likely to influence his decision ..."]),
    # Case 08: verbatim (checked 27 Oct 2026, script "Before recording"); "docket" is the words said
    # in court as The New Yorker quotes them, typed up: tagged RECONSTRUCTION in the edit.
    "cpl3030": ("N.Y. CRIMINAL PROCEDURE LAW", "§ 30.30", [],
                ["... must be granted where the people are not ready for trial within:",
                 "(a) six months of the commencement of a criminal action ... at least one of which "
                 "is a felony;"]),
    "docket": ("JAN. 28, 2011", "", [], ["The People are not ready. We are requesting one week."]),
    "sdny": ("U.S. ATTORNEY, SOUTHERN DISTRICT OF NEW YORK", "AUG. 4, 2014", [],
             ["... a deep-seated culture of violence is pervasive throughout the adolescent "
              "facilities ..."]),
    "stack": ("STACK v. BOYLE", "1951", [],
              ["Unless this right to bail before trial is preserved, the presumption of innocence, "
               "secured only after centuries of struggle, would lose its meaning."]),
    "salerno": ("UNITED STATES v. SALERNO", "1987", [],
                ["In our society liberty is the norm, and detention prior to trial or without trial "
                 "is the carefully limited exception."]),
    "bailact": ("BAIL ACT 1976", "s. 4", [],
                ["A person to whom this section applies shall be granted bail except as provided in "
                 "Schedule 1 to this Act."]),
    "dgy": ("AMERICAN ECONOMIC REVIEW", "2018", [],
            ["... pretrial detention significantly increases the probability of conviction, "
             "primarily through an increase in guilty pleas."]),
    "bjs": ("BUREAU OF JUSTICE STATISTICS", "2026", [],
            ["At midyear 2024, 68% of jail inmates (450,700) were unconvicted ..."]),
    # Case 09: verbatim (checked 31 Oct 2026, script "Before recording"); "Marshall" is Hurst's spelling
    "hurst": ("GERALD L. HURST, PH.D.", "FEB. 13, 2004", [],
              ["... most of the conclusions reached by the Fire Marshall would be considered invalid in light "
               "of current knowledge."]),
    "vasquez": ("TEXAS FORENSIC SCIENCE COMMISSION", "2011", [],
                ["\u201cThe fire tells a story. I am just the interpreter.\u201d"]),
    "beyler": ("CRAIG L. BEYLER, PH.D.", "2009", [],
               ["... hardly consistent with a scientific mindset and is more characteristic of mystics or "
                "psychics.",
                "A finding of arson could not be sustained."]),
    "herrera": ("HERRERA v. COLLINS", "1993", [],
                ["... a claim of \u2018actual innocence\u2019 is not itself a constitutional claim ..."]),
    # Case 10: verbatim from the opinion, the statute and the regulation (research D4, D5, D6, T5/B3, G3, G8);
    # never a recreated letter or note. t76_complaint carries only the complaint's words the opinion quotes.
    "t76": ("TARASOFF v. REGENTS OF UNIV. OF CAL.", "17 CAL.3D 425 (1976)", [],
            ["When a therapist determines, or pursuant to the standards of his profession should determine, "
             "that his patient presents a serious danger of violence to another, he incurs an obligation to use "
             "reasonable care to protect the intended victim against such danger.",
             "We conclude that the public policy favoring protection of the confidential character of "
             "patient-psychotherapist communications must yield to the extent to which disclosure is essential "
             "to avert danger to others. The protective privilege ends where the public peril begins.",
             "The risk that unnecessary warnings may be given is a reasonable price to pay for the lives of "
             "possible victims that may be saved."]),
    "t76_complaint": ("TARASOFF v. REGENTS OF UNIV. OF CAL.", "17 CAL.3D 425 (1976)", [],
                      ["... \u2018ordered no action to place Prosenjit Poddar in 72-hour treatment and "
                       "evaluation facility.\u2019"]),
    "civ4392": ("CALIFORNIA CIVIL CODE", "\u00a7 43.92", [],
                ["(a) There shall be no monetary liability on the part of, and no cause of action shall arise "
                 "against, any person who is a psychotherapist ... except if the patient has communicated to the "
                 "psychotherapist a serious threat of physical violence against a reasonably identifiable victim "
                 "or victims.",
                 "(b) There shall be no monetary liability on the part of, and no cause of action shall arise "
                 "against, a psychotherapist who, under the limited circumstances specified in subdivision (a), "
                 "discharges his or her duty to protect by making reasonable efforts to communicate the threat to "
                 "the victim or victims and to a law enforcement agency."]),
    "hipaa": ("45 C.F.R.", "\u00a7 164.512(j)", [],
              ["A covered entity may, consistent with applicable law and standards of ethical conduct, use or "
               "disclose protected health information, if the covered entity, in good faith, believes the use or "
               "disclosure:",
               "(i)(A) Is necessary to prevent or lessen a serious and imminent threat to the health or safety of "
               "a person or the public; and",
               "(B) Is to a person or persons reasonably able to prevent or lessen the threat, including the "
               "target of the threat."]),
    "luftsig14": ("LUFTSICHERHEITSGESETZ", "\u00a7 14 \u00b7 BGBl. I 2005 S. 78", [],
                  ["(1) Zur Verhinderung des Eintritts eines besonders schweren Ungl\u00fccksfalles d\u00fcrfen die "
                   "Streitkr\u00e4fte im Luftraum Luftfahrzeuge abdr\u00e4ngen, zur Landung zwingen, den Einsatz von "
                   "Waffengewalt androhen oder Warnsch\u00fcsse abgeben.",
                   "(2) Von mehreren m\u00f6glichen Ma\u00dfnahmen ist diejenige auszuw\u00e4hlen, die den Einzelnen "
                   "und die Allgemeinheit voraussichtlich am wenigsten beeintr\u00e4chtigt. \u2026",
                   "(3) Die unmittelbare Einwirkung mit Waffengewalt ist nur zul\u00e4ssig, wenn nach den Umst\u00e4nden "
                   "davon auszugehen ist, dass das Luftfahrzeug gegen das Leben von Menschen eingesetzt werden soll, "
                   "und sie das einzige Mittel zur Abwehr dieser gegenw\u00e4rtigen Gefahr ist.",
                   "(4) Die Ma\u00dfnahme nach Absatz 3 kann nur der Bundesminister der Verteidigung oder im "
                   "Vertretungsfall das zu seiner Vertretung berechtigte Mitglied der Bundesregierung anordnen. Im "
                   "\u00dcbrigen kann der Bundesminister der Verteidigung den Inspekteur der Luftwaffe generell "
                   "erm\u00e4chtigen, Ma\u00dfnahmen nach Absatz 1 anzuordnen."]),
}


def doc_texture(doc, path, w=1275, h=1650):
    """A letter-size page as an image (150 dpi): typed in Courier Prime, slightly aged paper."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    import random
    fonts = os.environ.get("WOE_FONTS", os.path.join(os.path.dirname(__file__), "fonts"))
    f = lambda n: ImageFont.truetype(os.path.join(fonts, "CourierPrime.ttf"), n)  # noqa: E731
    head, stat, title, body = DOCS[doc]
    img = Image.new("RGB", (w, h), (226, 219, 202))
    rng = random.Random(doc)
    px = img.load()
    for _ in range(9000):  # paper tooth
        x, y = rng.randrange(w), rng.randrange(h)
        v = rng.randint(-10, 6)
        r, g, b = px[x, y]
        px[x, y] = (r + v, g + v, b + v)
    d = ImageDraw.Draw(img)
    ink = (40, 37, 34)
    y = 120
    if head:
        d.text((110, y), head, font=f(26), fill=ink)
        d.text((w - 110, y), stat, font=f(26), fill=ink, anchor="ra")
        d.line((110, y + 46, w - 110, y + 46), fill=ink, width=2)
        y += 110
    for i, t in enumerate(title):
        d.text((w // 2, y), t, font=f(54 if i == 0 else 34), fill=ink, anchor="ma")
        y += 80 if i == 0 else 70
    y += 50
    for para in body:
        line = ""
        for word in para.split(" "):
            test = (line + " " + word).strip()
            if d.textlength(test, font=f(31)) > w - 240:
                d.text((120, y), line, font=f(31), fill=ink)
                y, line = y + 46, word
            else:
                line = test
        d.text((120, y), line, font=f(31), fill=ink)
        y += 46 + 30
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    img.save(path)
    return path


def scene_desk(kv, f0, f1):
    """A typed document on a dark desk under one lamp, a pen beside it. The page text is real
    (DOCS, verbatim from the record) or a labelled generic form. k=v: doc=pl109_3|directive|blank,
    view=push|pen|stack, push (0..1)."""
    doc = kv.get("doc", "blank")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.3"))
    wood = mat_principled("Desk", (0.03, 0.019, 0.013), rough=0.42, coat=0.2)
    t = add("cube", "Desk", size=1, location=(0, 0, -0.03))
    t.scale = (3.2, 2.0, 0.06)
    assign(t, wood)
    tex = doc_texture(doc, os.path.join(bpy.app.tempdir or "/tmp", f"doc_{doc}.png"))
    page = mat_principled("Page", (0.8, 0.78, 0.72), rough=0.85)
    nt = page.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(tex)
    nt.links.new(im.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    plain = mat_principled("Under", (0.62, 0.59, 0.52), rough=0.9)
    pw, ph = 0.2159, 0.2794
    n_under = 6 if view == "stack" else 2
    for i in range(n_under):  # the pages underneath, a little out of square
        u = add("plane", f"Under{i}", size=1, location=(0.004 * i, -0.003 * i, 0.0005 + 0.0004 * i))
        u.scale = (pw, ph, 1)
        u.rotation_euler = (0, 0, math.radians((-5 + 3 * i) if view == "stack" else (2 - 3 * i)))
        assign(u, plain)
    top = add("plane", "Page", size=1, location=(0, 0, 0.003 + 0.0004 * n_under))
    top.scale = (pw, ph, 1)
    top.rotation_euler = (0, 0, math.radians(-6))
    assign(top, page)
    # the pen: black barrel, brass clip and tip, lying across the lower right of the page
    black = mat_principled("Barrel", (0.012, 0.012, 0.014), rough=0.25, coat=0.6)
    brass = mat_principled("Brass", (0.80, 0.58, 0.28), metallic=1.0, rough=0.3)
    pen = add("cylinder", "Pen", radius=0.0055, depth=0.14, location=(0.1, -0.11, 0.0065),
              rotation=(0, math.radians(90), math.radians(28)), vertices=32)
    assign(pen, black)
    smooth(pen)
    tip = add("cone", "Tip", radius1=0.0055, radius2=0.0006, depth=0.018, location=(0.1 - 0.0698 * 0.883, -0.11 - 0.0698 * 0.469, 0.0065),
              rotation=(0, math.radians(-90), math.radians(28)), vertices=32)
    assign(tip, brass)
    smooth(tip)
    spot((-0.6, -0.15, 0.85), (0.04, 0.02, 0.0), 120, angle=30, blend=0.9, color=(1.0, 0.78, 0.55), name="Lamp")
    area_light((0.9, 1.0, 0.7), (0, 0, 0), 1.2, size=2.0, color=(0.45, 0.55, 0.75), name="Fill")
    if view == "pen":
        a, b, tgt, lens = (0.32, -0.42, 0.10), (0.20, -0.30, 0.07), (0.05, -0.08, 0.0), 70
    elif view == "stack":
        a, b, tgt, lens = (0.0, -0.05, 0.75), (0.02, -0.03, 0.55), (0.0, 0.0, 0.0), 45
    else:
        a, b, tgt, lens = (-0.10, -0.50, 0.34), (-0.02, -0.30, 0.22), (0.0, 0.03, 0.0), 55
    cam = camera(a, tgt, lens=lens)
    focus = bpy.data.objects.new("Focus", None)  # shallow depth of field on the target
    bpy.context.scene.collection.objects.link(focus)
    focus.location = tgt
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = focus
    cam.data.dof.aperture_fstop = 2.8 if view == "pen" else 4.0
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0)) * push / 0.3
        u = min(u, 1.0)
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        if view == "stack":
            cam.rotation_euler[2] += math.radians(8 * u)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- THE ROOM AND THE TV (shared)

def scene_ward(kv, f0, f1):
    """An empty room in a care home at night: a made hospital bed with rails, an IV stand with
    nothing on it, a bedside cabinet, an armchair, a window with venetian blinds and street light
    outside. No one is in it. view=push (from the door toward the bed) | window (the blinds, light
    through the slats)."""
    wall = mat_principled("WWall", (0.42, 0.44, 0.40), rough=0.8)
    flo = mat_principled("WFloor", (0.20, 0.21, 0.19), rough=0.25, coat=0.4)
    sheet = mat_principled("Sheet", (0.70, 0.71, 0.70), rough=0.9)
    blanket = mat_principled("Blanket", (0.32, 0.38, 0.42), rough=0.95)
    frame = mat_principled("Frame", (0.6, 0.62, 0.63), metallic=0.8, rough=0.35)
    wood = mat_wood("Cab", (0.20, 0.13, 0.08), rough=0.5)
    fabric = mat_principled("Chair", (0.18, 0.20, 0.17), rough=0.95)
    slat_m = mat_principled("Slat", (0.75, 0.74, 0.70), rough=0.6)
    night = mat_principled("Night", (1, 1, 1), emission=(0.55, 0.65, 0.85), strength=0.7)

    def box(name, loc, scale, m, bev=0.01):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    box("Floor", (0, 0, -0.05), (6, 6, 0.1), flo, 0)
    box("Ceil", (0, 0, 2.8), (6, 6, 0.1), wall, 0)
    box("WallB", (0, 3, 1.4), (6, 0.1, 2.8), wall, 0)
    box("WallL", (-3, 0, 1.4), (0.1, 6, 2.8), wall, 0)
    box("WallF", (0, -3, 1.4), (6, 0.1, 2.8), wall, 0)
    # right wall with a window opening (x=3), blinds, the night outside
    box("WR_lo", (3, 0, 0.45), (0.1, 6, 0.9), wall, 0)
    box("WR_hi", (3, 0, 2.5), (0.1, 6, 0.6), wall, 0)
    box("WR_a", (3, -1.85, 1.5), (0.1, 2.3, 1.3), wall, 0)
    box("WR_b", (3, 1.85, 1.5), (0.1, 2.3, 1.3), wall, 0)
    outside = box("Outside", (4.5, 0, 1.4), (0.05, 6, 3), night, 0)
    outside.visible_shadow = False
    for k in range(22):
        sl = box(f"Slat{k}", (2.96, 0, 0.88 + k * 0.058), (0.05, 1.42, 0.006), slat_m, 0)
        sl.rotation_euler = (0, math.radians(35), 0)
    street = bpy.data.lights.new("Street", "SPOT")
    street.energy = 450
    street.spot_size = math.radians(40)
    street.color = (1.0, 0.72, 0.42)
    st = bpy.data.objects.new("Street", street)
    bpy.context.scene.collection.objects.link(st)
    st.location = (6, -0.8, 2.6)
    look_at(st, (0, 0.6, 0.4))
    # the bed: frame, mattress, sheet folded back, pillow, rails
    box("BedBase", (0.4, 0.9, 0.45), (1.0, 2.1, 0.12), frame, 0.02)
    box("Mattress", (0.4, 0.9, 0.6), (0.92, 2.0, 0.18), sheet, 0.04)
    box("Blanket", (0.4, 0.55, 0.705), (0.95, 1.3, 0.03), blanket, 0.012)
    box("Fold", (0.4, 1.2, 0.72), (0.95, 0.16, 0.05), sheet, 0.02)
    box("Pillow", (0.4, 1.68, 0.76), (0.62, 0.36, 0.12), sheet, 0.05)
    box("Head", (0.4, 1.98, 0.85), (1.02, 0.05, 0.8), frame, 0.02)
    box("Foot", (0.4, -0.18, 0.7), (1.02, 0.05, 0.5), frame, 0.02)
    for x in (-0.12, 0.92):
        box(f"Rail{x}", (x, 1.15, 0.86), (0.03, 0.9, 0.12), frame, 0.01)
        for y in (-0.15, 1.95):
            box(f"Leg{x}{y}", (x + (0.04 if x > 0 else -0.04), y, 0.2), (0.04, 0.04, 0.4), frame, 0.005)
    # the IV stand, empty; cabinet; armchair under the window
    pole = add("cylinder", "Pole", radius=0.015, depth=1.9, location=(-0.6, 1.7, 0.95))
    assign(pole, frame)
    hook = add("cylinder", "Hook", radius=0.008, depth=0.4, location=(-0.6, 1.7, 1.88), rotation=(0, math.radians(90), 0))
    assign(hook, frame)
    box("Cab", (1.45, 1.7, 0.4), (0.45, 0.45, 0.8), wood)
    box("CabTop", (1.45, 1.7, 0.81), (0.5, 0.5, 0.03), wood)
    box("ChairSeat", (2.4, -0.6, 0.42), (0.7, 0.7, 0.18), fabric, 0.06)
    box("ChairBack", (2.68, -0.6, 0.8), (0.14, 0.7, 0.7), fabric, 0.06)
    for y in (-0.92, -0.28):
        box(f"Arm{y}", (2.4, y, 0.6), (0.7, 0.1, 0.22), fabric, 0.04)
    area_light((-1.5, -1.0, 2.6), (0, 0, 0), 18, size=1.0, color=(1.0, 0.8, 0.6), name="Night light")
    view = kv.get("view", "push")
    if view == "window":
        a, b, tgt, lens = (1.2, -1.2, 1.3), (1.6, -0.9, 1.35), (3.0, 0.2, 1.45), 45
    else:
        a, b, tgt, lens = (-2.3, -2.5, 1.55), (-1.7, -1.8, 1.45), (0.6, 1.0, 0.7), 26
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def scene_tv(kv, f0, f1):
    """An old CRT television on a low cabinet in a dark room, showing only static. Stands for
    footage we choose not to show. k=v: push (0..1)."""
    case = mat_principled("TVCase", (0.025, 0.024, 0.023), rough=0.4, coat=0.3)
    wood = mat_wood("Stand", (0.12, 0.075, 0.045), rough=0.45)
    floor(color=(0.02, 0.018, 0.016), rough=0.5)
    wallm = mat_principled("TVWall", (0.08, 0.075, 0.07), rough=0.9)
    w = add("cube", "Wall", size=1, location=(0, 1.2, 1.5))
    w.scale = (6, 0.1, 3)
    assign(w, wallm)
    st = add("cube", "Stand", size=1, location=(0, 0, 0.3))
    st.scale = (1.2, 0.55, 0.6)
    assign(st, wood)
    bevel(st, 0.015)
    tv = add("cube", "TV", size=1, location=(0, 0.05, 0.9))
    tv.scale = (0.78, 0.58, 0.6)
    assign(tv, case)
    bevel(tv, 0.06, 4)
    scr = bpy.data.materials.new("Static")
    scr.use_nodes = True
    nt = scr.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = 150.0
    nz.inputs["Detail"].default_value = 0.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.42
    ramp.color_ramp.elements[1].position = 0.58
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    em.inputs["Strength"].default_value = 0.55
    nt.links.new(em.outputs["Emission"], nt.nodes["Material Output"].inputs["Surface"])
    s_ = add("plane", "Screen", size=1, location=(0, -0.247, 0.92), rotation=(math.radians(90), 0, 0))
    s_.scale = (0.6, 0.44, 1)
    assign(s_, scr)
    glow = bpy.data.lights.new("Glow", "AREA")
    glow.energy = 6
    glow.size = 0.6
    glow.color = (0.8, 0.85, 1.0)
    go = bpy.data.objects.new("Glow", glow)
    bpy.context.scene.collection.objects.link(go)
    go.location = (0, -0.32, 0.92)
    area_light((-1.5, -1.5, 2.2), (0, 0, 0.8), 6, size=1.5, color=(0.6, 0.65, 0.8), name="Fill")
    area_light((-1.2, 0.9, 1.8), (0, 0, 0.9), 25, size=0.8, color=(1.0, 0.85, 0.7), name="Rim")
    look_at(go, (0, -3, 0.9))
    push = float(kv.get("push", "0.3"))
    a, b, tgt = (0.7, -2.0, 1.0), (0.4, -1.25, 0.97), (0, 0, 0.9)
    cam = camera(a, tgt, lens=40)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0)) * min(1.0, push / 0.3)
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        nz.inputs["W"].default_value = f * 7.31
        nz.inputs["W"].keyframe_insert("default_value", frame=f)
        glow.energy = 5 + 2 * math.sin(f * 1.7)
        glow.keyframe_insert("energy", frame=f)


def mat_block(name, paint, rough=0.75, scale=(0.4, 0.2)):
    """Painted cinder-block wall: brick texture with shallow mortar lines under thick paint."""
    m = mat_principled(name, paint, rough=rough)
    nt = m.node_tree
    geo = nt.nodes.new("ShaderNodeNewGeometry")  # world position in metres: (x + y, z) works
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")  # for walls facing either axis
    add_ = nt.nodes.new("ShaderNodeMath")
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nt.links.new(sep.outputs["X"], add_.inputs[0])
    nt.links.new(sep.outputs["Y"], add_.inputs[1])
    nt.links.new(add_.outputs[0], comb.inputs["X"])
    nt.links.new(sep.outputs["Z"], comb.inputs["Y"])
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.006
    br.inputs["Brick Width"].default_value = scale[0]
    br.inputs["Row Height"].default_value = scale[1]
    br.inputs["Color1"].default_value = (*paint, 1)
    br.inputs["Color2"].default_value = tuple(c * 0.93 for c in paint) + (1,)
    br.inputs["Mortar"].default_value = tuple(c * 0.72 for c in paint) + (1,)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.25
    nt.links.new(comb.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    nt.links.new(br.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    return m


def scene_cell(kv, f0, f1):
    """(Case 08) An empty punitive-segregation cell built to the DOJ report's figure: 6 x 8 ft
    (1.83 x 2.44 m), painted block walls, a concrete bed slab with a thin mattress, a steel
    toilet-sink, a steel door with a narrow wired window and a food slot, a narrow high window.
    No one in it, no marks, no numbers. view=push (from the back of the cell toward the door) |
    slot (low, from outside, through the open food slot) | window (up at the high window) |
    door (close on the closed slot from inside)."""
    W, L, H = 1.83, 2.44, 2.6
    paint = mat_block("Block", (0.30, 0.32, 0.29))
    conc = mat_principled("Concrete", (0.17, 0.17, 0.16), rough=0.45, coat=0.2)
    steel = mat_principled("Steel", (0.55, 0.56, 0.57), metallic=1.0, rough=0.32)
    door_m = mat_principled("DoorPaint", (0.13, 0.17, 0.2), metallic=0.4, rough=0.45)
    vinyl = mat_principled("Mattress", (0.06, 0.12, 0.2), rough=0.5, coat=0.3)
    glass = mat_principled("Wired", (0.6, 0.65, 0.65), rough=0.15, transmission=0.9)
    sky = mat_principled("Day", (1, 1, 1), emission=(0.8, 0.88, 1.0), strength=5.0)

    def box(name, loc, scale, m, bev=0.0):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    # door wall at y=0 (x from -W/2..W/2), window wall at y=L
    box("Floor", (0, L / 2, -0.05), (W + 0.4, L + 0.4, 0.1), conc)
    box("Ceil", (0, L / 2, H + 0.05), (W + 0.4, L + 0.4, 0.1), paint)
    box("WallL", (-W / 2 - 0.1, L / 2, H / 2), (0.2, L + 0.4, H), paint)
    box("WallR", (W / 2 + 0.1, L / 2, H / 2), (0.2, L + 0.4, H), paint)
    # back wall with a narrow high window (0.12 x 0.9 m, sill at 1.8 m)
    wx, ww, wz0, wz1 = 0.25, 0.12, 1.75, 2.35
    box("WB_lo", (0, L + 0.1, wz0 / 2), (W + 0.4, 0.2, wz0), paint)
    box("WB_hi", (0, L + 0.1, (wz1 + H) / 2 + 0.05), (W + 0.4, 0.2, H - wz1 + 0.1), paint)
    box("WB_a", ((-W / 2 - 0.2 + wx - ww / 2) / 2, L + 0.1, (wz0 + wz1) / 2), (wx - ww / 2 + W / 2 + 0.2, 0.2, wz1 - wz0), paint)
    box("WB_b", ((wx + ww / 2 + W / 2 + 0.2) / 2, L + 0.1, (wz0 + wz1) / 2), (W / 2 + 0.2 - wx - ww / 2, 0.2, wz1 - wz0), paint)
    pane = box("Pane", (wx, L + 0.06, (wz0 + wz1) / 2), (ww, 0.01, wz1 - wz0), glass)
    pane.visible_shadow = False  # no caustics in Cycles: let the sun through the glass
    for k in range(4):
        box(f"WinBar{k}", (wx, L + 0.03, wz0 + 0.12 + k * 0.12), (ww, 0.015, 0.012), steel)
    outside = box("Outside", (wx, L + 1.5, 2.0), (2.5, 0.05, 2.5), sky)
    outside.visible_shadow = False
    win = bpy.data.lights.new("WinSun", "SUN")
    win.energy = 9.0
    win.angle = math.radians(0.8)
    win.color = (0.88, 0.94, 1.0)
    wo = bpy.data.objects.new("WinSun", win)
    bpy.context.scene.collection.objects.link(wo)
    wo.location = (wx + 0.3, L + 3, 4.5)
    look_at(wo, (-0.2, 0.6, 0.0))
    # door wall: a steel door 0.85 x 2.05 m with a vision panel and a food slot at 1.0 m
    dx0, dx1, dz = -0.2, 0.65, 2.05
    box("WF_l", ((-W / 2 - 0.2 + dx0) / 2, -0.1, H / 2), (dx0 + W / 2 + 0.2, 0.2, H), paint)
    box("WF_r", ((dx1 + W / 2 + 0.2) / 2, -0.1, H / 2), (W / 2 + 0.2 - dx1, 0.2, H), paint)
    box("WF_t", ((dx0 + dx1) / 2, -0.1, (dz + H) / 2 + 0.05), (dx1 - dx0, 0.2, H - dz + 0.1), paint)
    cx = (dx0 + dx1) / 2
    sz0, sz1, sw = 0.95, 1.07, 0.36   # food slot opening
    vz0, vz1, vw = 1.45, 1.85, 0.1    # vision panel
    slot_open = kv.get("view", "push") == "slot"
    parts = [  # the door leaf as pieces around the two openings
        ((cx, -0.05, sz0 / 2), (dx1 - dx0, 0.06, sz0)),
        ((cx, -0.05, (sz1 + vz0) / 2), (dx1 - dx0, 0.06, vz0 - sz1)),
        ((cx, -0.05, (vz1 + dz) / 2), (dx1 - dx0, 0.06, dz - vz1)),
        (((dx0 + cx - sw / 2) / 2, -0.05, (sz0 + sz1) / 2), (cx - sw / 2 - dx0, 0.06, sz1 - sz0)),
        (((cx + sw / 2 + dx1) / 2, -0.05, (sz0 + sz1) / 2), (dx1 - cx - sw / 2, 0.06, sz1 - sz0)),
        (((dx0 + cx - vw / 2) / 2, -0.05, (vz0 + vz1) / 2), (cx - vw / 2 - dx0, 0.06, vz1 - vz0)),
        (((cx + vw / 2 + dx1) / 2, -0.05, (vz0 + vz1) / 2), (dx1 - cx - vw / 2, 0.06, vz1 - vz0)),
    ]
    for k, (loc, sc_) in enumerate(parts):
        box(f"Door{k}", loc, sc_, door_m, 0.004)
    box("Vision", (cx, -0.05, (vz0 + vz1) / 2), (vw, 0.01, vz1 - vz0), glass)
    flap = box("Flap", (cx, -0.05, (sz0 + sz1) / 2), (sw + 0.02, 0.03, sz1 - sz0 + 0.02), steel, 0.004)
    if slot_open:  # hinged at the bottom, folded down outward into a shelf
        flap.location = (cx, -0.05 - (sz1 - sz0) / 2 - 0.02, sz0 - 0.01)
        flap.scale = (sw + 0.02, sz1 - sz0 + 0.02, 0.03)
    for z in (0.3, 1.0, 1.75):  # hinges, frame
        box(f"Hinge{z}", (dx1 - 0.02, -0.13, z), (0.03, 0.04, 0.14), steel)
    box("FrameL", (dx0 - 0.03, -0.02, dz / 2), (0.06, 0.1, dz), steel)
    box("FrameR", (dx1 + 0.03, -0.02, dz / 2), (0.06, 0.1, dz), steel)
    box("FrameT", (cx, -0.02, dz + 0.03), (dx1 - dx0 + 0.12, 0.1, 0.06), steel)
    # outside the door: a corridor wall lit green-white, so the slot view has depth
    box("Corr", (cx, -1.6, 1.3), (4, 0.1, 2.6), paint)
    area_light((cx + 1.2, -1.2, H - 0.1), (cx, -0.1, 0.5), 0.5, size=0.4, color=(0.85, 0.95, 0.9), name="CorrTube")
    box("CorrFloor", (cx, -0.9, -0.05), (4, 1.6, 0.1), conc)
    box("CorrCeil", (cx, -0.9, H + 0.05), (4, 1.6, 0.1), paint)
    for sx in (-1, 1):
        box(f"CorrSide{sx}", (cx + sx * 2, -0.9, H / 2), (0.1, 1.6, H), paint)
    # the bed slab along the left wall, a thin mattress; steel toilet-sink in the far right corner
    box("Slab", (-W / 2 + 0.4, L - 1.0, 0.42), (0.8, 1.95, 0.08), conc, 0.01)
    box("SlabFace", (-W / 2 + 0.4, L - 1.0, 0.2), (0.78, 1.9, 0.38), paint)
    box("Mattress", (-W / 2 + 0.4, L - 1.0, 0.5), (0.72, 1.85, 0.06), vinyl, 0.025)
    box("Combo", (W / 2 - 0.28, L - 0.3, 0.45), (0.5, 0.42, 0.9), steel, 0.02)
    box("Basin", (W / 2 - 0.28, L - 0.34, 0.91), (0.34, 0.24, 0.03), mat_principled("Dark", (0.02, 0.02, 0.02), rough=0.3))
    # a caged ceiling fixture, cold and weak
    fx = box("Fixture", (0, L / 2, H - 0.04), (0.5, 0.18, 0.05), mat_principled(
        "Tube", (1, 1, 1), emission=(0.85, 0.95, 0.9), strength=1.5))
    for k in range(5):
        box(f"Cage{k}", (-0.24 + k * 0.12, L / 2, H - 0.09), (0.01, 0.22, 0.01), steel)
    area_light((0, L / 2, H - 0.1), (0, L / 2, 0), 4, size=0.5, color=(0.85, 0.95, 0.9), name="Tube")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.35"))
    if view == "slot":
        a, b, tgt, lens = (cx, -0.42, 0.99), (cx, -0.42 + 0.5 * push, 1.0), (0.05, L, 1.2), 22
    elif view == "window":
        a, b, tgt, lens = (-0.2, 0.5, 0.9), (-0.05, 0.75, 0.95), (wx, L, 2.05), 24
    elif view == "door":
        a, b, tgt, lens = (cx - 0.25, 1.3, 1.25), (cx - 0.2, 1.0, 1.2), (cx, 0, 1.05), 30
    else:
        a, b, tgt, lens = (0.35, L - 0.25, 1.62), (0.25, L - 0.25 - 0.9 * push, 1.55), (cx - 0.05, 0, 1.15), 16
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def scene_tier(kv, f0, f1):
    """(Case 08) A jail housing tier, empty: a long corridor of identical steel cell doors under caged
    fluorescent tubes, a wall phone. Or a dormitory of steel bunks. No numbers, signs or people.
    view=corridor (slow dolly down the tier) | phone (the wall phone, receiver on the hook) |
    dorm (rows of empty bunks)."""
    paint = mat_block("TBlock", (0.30, 0.31, 0.27))
    conc = mat_principled("TConc", (0.15, 0.15, 0.14), rough=0.3, coat=0.4)
    steel = mat_principled("TSteel", (0.5, 0.51, 0.52), metallic=1.0, rough=0.35)
    door_m = mat_principled("TDoor", (0.13, 0.17, 0.2), metallic=0.4, rough=0.45)
    stripe = mat_principled("Stripe", (0.55, 0.42, 0.08), rough=0.6)
    tube = mat_principled("TTube", (1, 1, 1), emission=(0.85, 0.95, 0.9), strength=4.0)
    black = mat_principled("Phone", (0.02, 0.02, 0.022), rough=0.35, coat=0.4)
    vinyl = mat_principled("TMat", (0.06, 0.12, 0.2), rough=0.5, coat=0.3)

    def box(name, loc, scale, m, bev=0.0):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    view = kv.get("view", "corridor")
    if view == "dorm":
        box("Floor", (0, 6, -0.05), (16, 20, 0.1), conc)
        box("Ceil", (0, 6, 3.2), (16, 20, 0.1), paint)
        box("WallB", (0, 16, 1.6), (16, 0.2, 3.2), paint)
        box("WallL", (-8, 6, 1.6), (0.2, 20, 3.2), paint)
        box("WallR", (8, 6, 1.6), (0.2, 20, 3.2), paint)
        box("WallF", (0, -4, 1.6), (16, 0.2, 3.2), paint)
        for r in range(7):
            for c in (-5.4, -3.0, 3.0, 5.4):
                y = 1.5 + r * 2.0
                for z in (0.45, 1.45):
                    box(f"Bunk{r}{c}{z}", (c, y, z), (0.9, 1.95, 0.05), steel, 0.005)
                    box(f"BMat{r}{c}{z}", (c, y, z + 0.06), (0.82, 1.85, 0.07), vinyl, 0.025)
                for dx in (-0.43, 0.43):
                    for dy in (-0.95, 0.95):
                        box(f"Post{r}{c}{dx}{dy}", (c + dx, y + dy, 0.85), (0.04, 0.04, 1.7), steel)
        for k in range(5):
            for x in (-4.2, 4.2):
                box(f"DTube{k}{x}", (x, 0.5 + k * 3.2, 3.12), (0.2, 1.3, 0.05), tube)
                area_light((x, 0.5 + k * 3.2, 3.05), (x, 0.5 + k * 3.2, 0), 60, size=1.2,
                           color=(0.85, 0.95, 0.9), name=f"DL{k}{x}")
        a, b, tgt, lens = (0, -3.4, 2.3), (0, -2.0, 2.15), (0, 12, 0.6), 22
    else:
        n = 14
        box("Floor", (0, 14, -0.05), (3.2, 34, 0.1), conc)
        box("Ceil", (0, 14, 3.0), (3.2, 34, 0.1), paint)
        box("WallR", (1.6, 14, 1.5), (0.1, 34, 3.0), paint)
        box("WallEnd", (0, 30.5, 1.5), (3.2, 0.1, 3.0), paint)
        box("StripeR", (1.54, 14, 1.0), (0.01, 34, 0.08), stripe)
        for k in range(n):  # the cell side: block piers between steel doors
            y = k * 2.2
            box(f"Pier{k}", (-1.6, y + 1.55, 1.5), (0.2, 1.3, 3.0), paint)
            box(f"Over{k}", (-1.6, y + 0.45, 2.55), (0.2, 0.9, 0.9), paint)
            box(f"TDoor{k}", (-1.55, y + 0.45, 1.05), (0.06, 0.86, 2.1), door_m, 0.004)
            box(f"TVis{k}", (-1.52, y + 0.45, 1.65), (0.01, 0.1, 0.4), mat_principled(
                f"Dark{k}", (0.02, 0.025, 0.03), rough=0.1))
            box(f"TSlot{k}", (-1.51, y + 0.45, 1.0), (0.03, 0.38, 0.14), steel, 0.004)
            for z in (0.3, 1.0, 1.75):
                box(f"TH{k}{z}", (-1.5, y + 0.86, z), (0.04, 0.03, 0.14), steel)
        for k in range(8):
            y = 1 + k * 4
            box(f"Tube{k}", (0, y, 2.93), (0.2, 1.3, 0.05), tube)
            for j in range(4):
                box(f"TC{k}{j}", (-0.1 + j * 0.067, y, 2.89), (0.008, 1.35, 0.008), steel)
            area_light((0, y, 2.88), (0, y, 0), 22, size=1.0, color=(0.85, 0.95, 0.9), name=f"TL{k}")
        # the phone on the right wall: steel plate, black handset on the hook, armoured cord
        py = 5.6
        box("PPlate", (1.53, py, 1.35), (0.04, 0.24, 0.42), steel, 0.01)
        box("PKeys", (1.5, py + 0.02, 1.28), (0.02, 0.1, 0.13), mat_principled("Keys", (0.3, 0.3, 0.31), metallic=1.0, rough=0.5))
        hs = add("cylinder", "Handset", radius=0.025, depth=0.22, location=(1.47, py - 0.07, 1.42))
        assign(hs, black)
        for dz in (-0.12, 0.12):
            box(f"Cup{dz}", (1.47, py - 0.07, 1.42 + dz), (0.06, 0.06, 0.05), black, 0.015)
        cord = add("cylinder", "Cord", radius=0.008, depth=0.3, location=(1.49, py - 0.02, 1.15),
                   rotation=(math.radians(10), 0, 0))
        assign(cord, steel)
        if view == "phone":
            a, b, tgt, lens = (0.3, py - 1.4, 1.5), (0.55, py - 0.9, 1.45), (1.5, py, 1.35), 40
        else:
            a, b, tgt, lens = (0.2, -2.0, 1.6), (0.2, 4.5, 1.6), (-0.1, 30, 1.2), 22
    push = float(kv.get("push", "1.0"))
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0)) * push
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def fax_texture(path, w=860, h=1110):
    """The page coming out of the fax: a thermal-paper page with the fax header line (date and
    page number) and grey bars where the typed lines are. No words: the reader can't read it."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import random
    fonts = os.environ.get("WOE_FONTS", os.path.join(os.path.dirname(__file__), "fonts"))
    f = ImageFont.truetype(os.path.join(fonts, "CourierPrime.ttf"), 22)
    img = Image.new("RGB", (w, h), (236, 234, 226))
    d = ImageDraw.Draw(img)
    d.text((40, 24), "FEB-13-2004", font=f, fill=(70, 70, 70))
    d.text((w - 40, 24), "P. 1", font=f, fill=(70, 70, 70), anchor="ra")
    rng = random.Random(9)
    y = 120
    while y < h - 80:
        if rng.random() < 0.12:
            y += 34
            continue
        d.rectangle((70, y, 70 + rng.randint(420, w - 140), y + 9), fill=(120, 120, 118))
        y += 26
    img.filter(ImageFilter.GaussianBlur(1.2)).save(path)
    return path


def scene_fax(kv, f0, f1):
    """(Case 09) An office fax machine of the early 2000s on an empty desk at night, one desk lamp,
    a page feeding slowly out of it; a phone and a closed folder beside it. No names or logos.
    view=push (slow push toward the machine) | page (close on the page as it feeds out);
    page_out=0..1 fixes how far the page is out (for stills)."""
    wood = mat_principled("FDesk", (0.035, 0.024, 0.017), rough=0.4, coat=0.2)
    plastic = mat_principled("FaxBody", (0.62, 0.6, 0.55), rough=0.45)
    dark = mat_principled("FaxDark", (0.05, 0.05, 0.055), rough=0.4)
    lcd = mat_principled("LCD", (0.1, 0.13, 0.08), emission=(0.45, 0.6, 0.3), strength=0.8)
    folder = mat_principled("Folder", (0.42, 0.33, 0.2), rough=0.8)
    wall = mat_principled("FWall", (0.06, 0.06, 0.065), rough=0.9)
    paper = mat_principled("FaxPage", (0.9, 0.9, 0.86), rough=0.85)
    tex = fax_texture(os.path.join(bpy.app.tempdir or "/tmp", "fax_page.png"))
    im = paper.node_tree.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(tex)
    paper.node_tree.links.new(im.outputs["Color"], paper.node_tree.nodes["Principled BSDF"].inputs["Base Color"])

    def box(name, loc, scale, m, bev=0.0):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    box("Desk", (0, 0.1, -0.03), (2.4, 1.2, 0.06), wood)
    box("Wall", (0, 0.75, 0.8), (3, 0.05, 2), wall)
    # the machine: a sloped body, a paper feeder at the back, a panel with keys and a small screen
    box("Body", (0, 0.12, 0.06), (0.38, 0.3, 0.12), plastic, 0.02)
    hood = box("Hood", (0, 0.2, 0.135), (0.36, 0.14, 0.04), plastic, 0.015)
    hood.rotation_euler = (math.radians(-12), 0, 0)
    box("Panel", (0, 0.03, 0.125), (0.34, 0.1, 0.02), dark, 0.006)
    box("Screen", (-0.08, 0.03, 0.137), (0.1, 0.03, 0.004), lcd)
    for i in range(4):
        for j in range(3):
            box(f"Key{i}{j}", (0.04 + i * 0.03, 0.005 + j * 0.022, 0.138), (0.018, 0.014, 0.006), plastic, 0.002)
    feeder = box("Feeder", (0, 0.31, 0.2), (0.24, 0.01, 0.16), dark, 0.004)
    feeder.rotation_euler = (math.radians(-25), 0, 0)
    box("Slot", (0, -0.03, 0.05), (0.24, 0.01, 0.012), dark)
    # the page: slides out of the front slot onto the desk over the clip
    page = add("plane", "Page", size=1, location=(0, -0.03, 0.045))
    page.scale = (0.216, 0.279, 1)
    assign(page, paper)
    # a desk phone, a folder, the lamp
    box("Phone", (-0.5, 0.05, 0.035), (0.2, 0.22, 0.07), dark, 0.02)
    hs = add("cylinder", "Handset", radius=0.025, depth=0.2, location=(-0.5, 0.05, 0.085), rotation=(math.radians(90), 0, 0))
    assign(hs, dark)
    box("Folder", (0.48, -0.05, 0.004), (0.24, 0.31, 0.008), folder, 0.002).rotation_euler = (0, 0, math.radians(8))
    stem = add("cylinder", "LampStem", radius=0.01, depth=0.45, location=(0.55, 0.38, 0.22))
    assign(stem, dark)
    shade = add("cone", "LampShade", radius1=0.1, radius2=0.04, depth=0.12, location=(0.5, 0.3, 0.45),
                rotation=(math.radians(35), 0, math.radians(25)))
    assign(shade, mat_principled("Shade", (0.05, 0.16, 0.08), rough=0.3, coat=0.5))
    spot((0.45, 0.22, 0.42), (0.0, -0.05, 0.0), 60, angle=55, blend=0.8, color=(1.0, 0.8, 0.58), name="Lamp")
    area_light((-1.0, -0.8, 1.2), (0, 0, 0), 2.0, size=2.0, color=(0.45, 0.55, 0.8), name="Window")
    view = kv.get("view", "push")
    if view == "page":
        a, b, tgt, lens = (0.18, -0.52, 0.3), (0.12, -0.42, 0.24), (0, -0.12, 0.02), 50
    else:
        a, b, tgt, lens = (0.35, -1.05, 0.55), (0.22, -0.72, 0.4), (0, 0.05, 0.08), 45
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = G_ease((f - f0) / max(1, f1 - f0))
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        out = min(1.0, (f - f0) / max(1, f1 - f0) * 1.15)  # the page creeps out, then rests
        if "page_out" in kv:  # a still with the page part-way out (thumbnails)
            out = float(kv["page_out"])
        page.location = (0, -0.03 - 0.17 * out, 0.045 - 0.04 * max(0.0, out - 0.6) / 0.4)
        page.rotation_euler = (math.radians(-8 * (1 - out)), 0, 0)
        page.keyframe_insert("location", frame=f)
        page.keyframe_insert("rotation_euler", frame=f)


def scene_fireroom(kv, f0, f1):
    """(Case 09) An illustration of flashover, not a model of any real fire: an empty test room, open on
    one side, with a single couch. Over the clip a glow builds behind the couch, a dark smoke layer
    comes down from the ceiling, and the carpet darkens in irregular patches that look like 'pour
    patterns' though nothing was poured. No flames as objects, no people. view=push | floor."""
    wallm = mat_principled("Gypsum", (0.55, 0.54, 0.5), rough=0.9)
    fabric = mat_principled("Couch", (0.2, 0.17, 0.13), rough=0.95)
    smoke = mat_principled("Smoke", (0.01, 0.01, 0.01), rough=1.0, alpha=0.55)
    # the carpet: base colour mixed toward char by a noise mask whose threshold follows "Burn"
    carpet = mat_principled("Carpet", (0.32, 0.26, 0.2), rough=0.95)
    nt = carpet.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 4.5
    nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.6
    burn = nt.nodes.new("ShaderNodeValue")
    burn.outputs[0].default_value = 0.0
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.use_clamp = True
    mul.inputs[1].default_value = 9.0
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 0.78
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (0.32, 0.26, 0.2, 1)
    mix.inputs["B"].default_value = (0.015, 0.012, 0.01, 1)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(burn.outputs[0], inv.inputs[1])          # 0.78 - burn*: the threshold falls
    nt.links.new(nz.outputs["Fac"], sub.inputs[0])
    nt.links.new(inv.outputs[0], sub.inputs[1])
    nt.links.new(sub.outputs[0], mul.inputs[0])
    nt.links.new(mul.outputs[0], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])

    def box(name, loc, scale, m, bev=0.0):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    W, D, H = 3.6, 3.0, 2.4
    fl = box("Floor", (0, D / 2, -0.02), (W, D, 0.04), carpet)
    fl.data.uv_layers.new()
    box("Back", (0, D + 0.05, H / 2), (W + 0.2, 0.1, H), wallm)
    box("Left", (-W / 2 - 0.05, D / 2, H / 2), (0.1, D, H), wallm)
    box("Right", (W / 2 + 0.05, D / 2, H / 2), (0.1, D, H), wallm)
    box("Ceil", (0, D / 2, H + 0.05), (W + 0.2, D, 0.1), wallm)
    box("Soffit", (0, 0.05, H - 0.2), (W + 0.2, 0.1, 0.4), wallm)  # the open side's header
    # the couch against the back wall
    box("Seat", (0.3, D - 0.55, 0.25), (1.9, 0.85, 0.4), fabric, 0.05)
    box("SBack", (0.3, D - 0.2, 0.6), (1.9, 0.25, 0.75), fabric, 0.06)
    for x in (-0.65, 1.25):
        box(f"Arm{x}", (x, D - 0.55, 0.42), (0.22, 0.85, 0.5), fabric, 0.05)
    sm = box("SmokeLayer", (0, D / 2, H - 0.05), (W - 0.02, D - 0.02, 0.1), smoke)
    ember = mat_principled("Ember", (0.1, 0.05, 0.02), emission=(1.0, 0.42, 0.12), strength=0.0)
    seat_glow = box("SeatGlow", (0.3, D - 0.55, 0.455), (1.7, 0.7, 0.01), ember)
    glow = bpy.data.lights.new("Glow", "AREA")
    glow.size = 1.4
    glow.color = (1.0, 0.45, 0.15)
    go = bpy.data.objects.new("Glow", glow)
    bpy.context.scene.collection.objects.link(go)
    go.location = (0.3, D - 0.6, 1.25)
    look_at(go, (0.3, 0.6, 0.0))
    area_light((0, -2.5, 2.0), (0, 1.5, 0.5), 25, size=3.0, color=(0.75, 0.8, 0.9), name="Work")
    view = kv.get("view", "push")
    if view == "floor":
        a, b, tgt, lens = (-1.3, -0.6, 0.75), (-0.9, -0.2, 0.6), (0.2, 1.3, 0.0), 30
    else:
        a, b, tgt, lens = (0.0, -2.6, 1.35), (0.0, -1.6, 1.25), (0.1, 1.8, 0.6), 26
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        e = G_ease(u)
        cam.location = tuple(a[i] + (b[i] - a[i]) * e for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        k = u ** 1.6  # slow start, then the room goes quickly
        burn.outputs[0].default_value = 0.3 * k  # threshold 0.78 -> 0.48: about half the floor
        burn.outputs[0].keyframe_insert("default_value", frame=f)
        glow.energy = 10 + 320 * k + 25 * math.sin(f * 1.3) * k
        glow.keyframe_insert("energy", frame=f)
        em = ember.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        em.default_value = 6.0 * k * (1 + 0.15 * math.sin(f * 2.1))
        em.keyframe_insert("default_value", frame=f)
        depth = 0.1 + 1.0 * k  # the smoke layer thickens downward from the ceiling
        sm.scale = (W - 0.02, D - 0.02, depth)
        sm.location = (0, D / 2, H - depth / 2)
        sm.keyframe_insert("scale", frame=f)
        sm.keyframe_insert("location", frame=f)


def armchair(name, loc, facing, fabric, legs):
    """A plain upholstered armchair; its front faces `facing` (degrees about z, 0 = toward -y)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)

    def part(pn, ploc, scale, m, bev, rot=(0, 0, 0)):
        o = add("cube", f"{name}_{pn}", size=1, location=ploc)
        o.scale = scale
        o.rotation_euler = rot
        assign(o, m)
        bevel(o, bev, 3)
        o.parent = root
        return o

    part("Base", (0, 0.03, 0.23), (0.54, 0.64, 0.24), fabric, 0.02)
    part("Seat", (0, -0.02, 0.41), (0.54, 0.62, 0.13), fabric, 0.05)
    part("Back", (0, 0.31, 0.72), (0.78, 0.16, 0.66), fabric, 0.06, rot=(math.radians(-9), 0, 0))
    for s in (-1, 1):
        part(f"Arm{s}", (s * 0.33, 0.03, 0.39), (0.12, 0.70, 0.56), fabric, 0.05)
        for y in (-0.28, 0.32):
            leg = add("cylinder", f"{name}_Leg{s}{y}", radius=0.018, depth=0.12, location=(s * 0.33, y, 0.05),
                      vertices=16)
            assign(leg, legs)
            leg.parent = root
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(facing))
    return root


def scene_consult(kv, f0, f1):
    """(Case 10) An empty consulting room in the evening, generic: plain walls, a wooden floor and a rug,
    two armchairs facing each other, a small round side table with one lamp, a window with blinds and
    dusk outside. No certificates, books, names or anything that reads as a real practice; no one in it.
    view=push (slow push toward the far, empty chair) | wide (both chairs, nearly static) |
    chair (low and close on one empty chair, lamp and window behind it)."""
    wall = mat_principled("CWall", (0.36, 0.34, 0.31), rough=0.85)
    wood = mat_wood("CFloor", (0.16, 0.10, 0.06), rough=0.35, scale=6.0, coat=0.35)
    rug = mat_principled("Rug", (0.16, 0.13, 0.11), rough=1.0)
    fabric = mat_principled("Upholstery", (0.30, 0.28, 0.24), rough=0.95)
    legs = mat_principled("Legs", (0.05, 0.035, 0.025), rough=0.4, coat=0.3)
    table_m = mat_wood("CTable", (0.12, 0.075, 0.045), rough=0.4)
    brass = mat_principled("LampBrass", (0.7, 0.52, 0.28), metallic=1.0, rough=0.35)
    shade_m = mat_principled("LampShade", (0.62, 0.50, 0.34), rough=0.8, emission=(1.0, 0.58, 0.28), strength=0.18)
    slat_m = mat_principled("CSlat", (0.50, 0.49, 0.46), rough=0.6)
    dusk = mat_principled("Dusk", (1, 1, 1), emission=(0.30, 0.40, 0.65), strength=0.9)

    def box(name, loc, scale, m, bev=0.0):
        o = add("cube", name, size=1, location=loc)
        o.scale = scale
        assign(o, m)
        if bev:
            bevel(o, bev)
        return o

    R, H = 2.6, 2.7
    box("Floor", (0, 0, -0.05), (2 * R, 2 * R, 0.1), wood)
    box("Ceil", (0, 0, H + 0.05), (2 * R, 2 * R, 0.1), wall)
    box("WallL", (-R, 0, H / 2), (0.1, 2 * R, H), wall)
    box("WallR", (R, 0, H / 2), (0.1, 2 * R, H), wall)
    box("WallF", (0, -R - 0.6, H / 2), (2 * R, 0.1, H), wall)
    # back wall with a window opening (x 0.5..1.9, z 0.9..2.1), blinds part-open, dusk outside
    wx0, wx1, wz0, wz1 = 0.5, 1.9, 0.9, 2.1
    box("WB_lo", (0, R, wz0 / 2), (2 * R, 0.1, wz0), wall)
    box("WB_hi", (0, R, (wz1 + H) / 2), (2 * R, 0.1, H - wz1), wall)
    box("WB_l", ((-R + wx0) / 2, R, (wz0 + wz1) / 2), (wx0 + R, 0.1, wz1 - wz0), wall)
    box("WB_r", ((wx1 + R) / 2, R, (wz0 + wz1) / 2), (R - wx1, 0.1, wz1 - wz0), wall)
    box("Sill", ((wx0 + wx1) / 2, R - 0.07, wz0 - 0.01), (wx1 - wx0 + 0.12, 0.16, 0.03), slat_m)
    out = box("Outside", ((wx0 + wx1) / 2, R + 1.2, 1.5), (4, 0.05, 3), dusk)
    out.visible_shadow = False
    for k in range(20):
        sl = box(f"Slat{k}", ((wx0 + wx1) / 2, R - 0.09, wz0 + 0.05 + k * 0.058), (wx1 - wx0 - 0.04, 0.05, 0.005), slat_m)
        sl.rotation_euler = (math.radians(55), 0, 0)
    box("Rug", (0, 0.75, 0.005), (2.8, 1.9, 0.01), rug)
    # the two chairs, angled a little toward the room; the side table and lamp between and behind them
    armchair("ChairA", (-1.0, 0.75, 0), 71, fabric, legs)
    armchair("ChairB", (1.0, 0.75, 0), -71, fabric, legs)
    top = add("cylinder", "TableTop", radius=0.26, depth=0.03, location=(0, 1.55, 0.56), vertices=48)
    assign(top, table_m)
    stem = add("cylinder", "TableStem", radius=0.03, depth=0.54, location=(0, 1.55, 0.28), vertices=16)
    assign(stem, table_m)
    foot = add("cylinder", "TableFoot", radius=0.18, depth=0.02, location=(0, 1.55, 0.01), vertices=32)
    assign(foot, table_m)
    lb = add("cylinder", "LampBase", radius=0.07, depth=0.03, location=(-0.05, 1.6, 0.59), vertices=32)
    assign(lb, brass)
    ls = add("cylinder", "LampStem", radius=0.008, depth=0.36, location=(-0.05, 1.6, 0.78), vertices=12)
    assign(ls, brass)
    sh = add("cone", "Shade", radius1=0.16, radius2=0.10, depth=0.2, location=(-0.05, 1.6, 0.98), vertices=48,
             end_fill_type="NOTHING")
    sh.modifiers.new("Solid", "SOLIDIFY").thickness = 0.006
    assign(sh, shade_m)
    bulb = bpy.data.lights.new("Bulb", "POINT")
    bulb.energy = 95
    bulb.shadow_soft_size = 0.05
    bulb.color = (1.0, 0.70, 0.42)
    bo = bpy.data.objects.new("Bulb", bulb)
    bpy.context.scene.collection.objects.link(bo)
    bo.location = (-0.05, 1.6, 0.95)
    area_light(((wx0 + wx1) / 2, R - 0.3, 1.5), (0, 0, 0.4), 20, size=1.2, color=(0.55, 0.65, 0.95), name="Window")
    area_light((-1.8, -2.0, 2.4), (0, 0.8, 0.5), 6, size=2.0, color=(0.9, 0.85, 0.8), name="Fill")
    view = kv.get("view", "push")
    push = float(kv.get("push", "0.3"))
    if view == "wide":
        a, b, tgt, lens = (0.0, -2.35, 1.4), (0.0, -2.05, 1.35), (0.0, 0.95, 0.62), 26
    elif view == "chair":
        a, b, tgt, lens = (-0.85, -1.25, 0.9), (-0.65, -1.0, 0.88), (0.95, 0.85, 0.6), 34
    else:
        a, b, tgt, lens = (-0.9, -2.2, 1.3), (-0.45, -1.4, 1.12), (0.9, 0.85, 0.6), 30
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = min(1.0, G_ease((f - f0) / max(1, f1 - f0)) * push / 0.3)
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- AIRCRAFT, CABIN, RADAR (Case 11)

def cloud_sky(sc, hz, zen, below, cloud, sun=None, density=0.5, drift=(0.0, 0.0), f0=0, f1=0, strength=1.0):
    """A graded sky with soft procedural cloud banks (world shader, so it also lights the scene).
    drift = (deg of rotation of the cloud field about Z over the clip, rise) gives a sense of flight."""
    nt = sc.world.node_tree
    nt.nodes.clear()
    L = nt.links.new
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    L(tc.outputs["Generated"], mp.inputs["Vector"])
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    L(tc.outputs["Generated"], sep.inputs[0])
    rmp = nt.nodes.new("ShaderNodeValToRGB")  # z -1..1 -> 0..1
    el = rmp.color_ramp.elements
    el[0].position, el[0].color = 0.40, (*below, 1)
    el[1].position, el[1].color = 0.80, (*zen, 1)
    e = el.new(0.505)
    e.color = (*hz, 1)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -1.0
    L(sep.outputs["Z"], mr.inputs["Value"])
    L(mr.outputs["Result"], rmp.inputs["Fac"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 2.2
    nz.inputs["Detail"].default_value = 9.0
    nz.inputs["Roughness"].default_value = 0.62
    L(mp.outputs["Vector"], nz.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    ce = cr.color_ramp.elements
    ce[0].position, ce[0].color = 0.62 - 0.22 * density, (0, 0, 0, 1)
    ce[1].position, ce[1].color = 0.72 - 0.12 * density, (1, 1, 1, 1)
    L(nz.outputs["Fac"], cr.inputs["Fac"])
    # clouds thin out toward the zenith and fade into the haze at the horizon
    band = nt.nodes.new("ShaderNodeValToRGB")
    be = band.color_ramp.elements
    be[0].position, be[0].color = 0.38, (0, 0, 0, 1)
    be[1].position, be[1].color = 0.75, (0, 0, 0, 1)
    b1 = be.new(0.47)
    b1.color = (0.9, 0.9, 0.9, 1)
    b2 = be.new(0.56)
    b2.color = (1, 1, 1, 1)
    L(mr.outputs["Result"], band.inputs["Fac"])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    L(cr.outputs["Color"], mul.inputs[0])
    L(band.outputs["Color"], mul.inputs[1])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    L(mul.outputs[0], mix.inputs["Factor"])
    L(rmp.outputs["Color"], mix.inputs["A"])
    mix.inputs["B"].default_value = (*cloud, 1)
    last = mix.outputs["Result"]
    if sun:
        sd, col, glow = sun
        dot = nt.nodes.new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        dot.inputs[1].default_value = Vector(sd).normalized()
        L(tc.outputs["Generated"], dot.inputs[0])
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = "POWER"
        pw.inputs[1].default_value = 24.0
        L(dot.outputs["Value"], pw.inputs[0])
        add_ = nt.nodes.new("ShaderNodeMix")
        add_.data_type = "RGBA"
        add_.blend_type = "ADD"
        L(pw.outputs[0], add_.inputs["Factor"])
        L(last, add_.inputs["A"])
        add_.inputs["B"].default_value = (col[0] * glow, col[1] * glow, col[2] * glow, 1)
        last = add_.outputs["Result"]
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    L(last, bg.inputs[0])
    L(bg.outputs[0], out.inputs[0])
    rot, rise = drift
    for f, u in ((f0, 0.0), (f1, 1.0)):
        mp.inputs["Rotation"].default_value = (0, 0, math.radians(rot * u))
        mp.inputs["Location"].default_value = (0, 0, rise * u)
        mp.inputs["Rotation"].keyframe_insert("default_value", frame=f)
        mp.inputs["Location"].keyframe_insert("default_value", frame=f)
    return bg


def loft(name, rings, m, subsurf=2, cap=True):
    """Skin a list of rings (each a list of 3D points, same count) into a closed mesh."""
    import bmesh
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(rings[0])
    for a, b in zip(vs, vs[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap:
        bm.faces.new(vs[0][::-1])
        bm.faces.new(vs[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    if subsurf:
        o.modifiers.new("Sub", "SUBSURF").levels = subsurf
        o.modifiers["Sub"].render_levels = subsurf
    assign(o, m)
    smooth(o)
    return o


def body_rings(stations, n=20):
    """Fuselage sections: (y, half-width, half-height, z-centre, flat) -> ellipse rings in XZ."""
    rings = []
    for y, rx, rz, zc, *flat in stations:
        p = flat[0] if flat else 2.0  # superellipse exponent (2 = ellipse, higher = boxier)
        ring = []
        for i in range(n):
            t = 2 * math.pi * i / n
            c, s = math.cos(t), math.sin(t)
            ring.append((rx * math.copysign(abs(c) ** (2 / p), c), y, zc + rz * math.copysign(abs(s) ** (2 / p), s)))
        rings.append(ring)
    return rings


def airfoil(x, y_le, chord, z, tr=0.12, n=14, vertical=False):
    """A lens-shaped wing section at span station x (or height z for a fin), chord running to -Y."""
    ring = []
    for i in range(n):
        t = 2 * math.pi * i / n
        xc = 0.5 * (1 - math.cos(t))  # 0 at the leading edge, 1 at the trailing edge
        th = 0.5 * tr * chord * math.sin(t) * (1.15 - 0.6 * xc)
        if vertical:
            ring.append((th, y_le - xc * chord, z))
        else:
            ring.append((x, y_le - xc * chord, z + th))
    return ring


def surface(name, stations, m, tr=0.12, vertical=False, mirror=False, sub=1):
    """A wing, tailplane or fin lofted through stations (span pos, LE y, chord, height)."""
    obs = []
    for side in ((1, -1) if mirror else (1,)):
        rings = []
        for s, yle, ch, h in stations:
            if vertical:
                rings.append(airfoil(0, yle, ch, s, tr, vertical=True))
            else:
                rings.append(airfoil(side * s, yle, ch, h, tr))
        if side < 0:
            rings = rings[::-1]
        obs.append(loft(f"{name}{'L' if side < 0 else 'R'}", rings, m, subsurf=sub))
    return obs


def parent_all(root, obs):
    for o in obs:
        o.parent = root


def build_glider():
    """A generic two-seat motor glider, unmarked: white fuselage, long slender low wings, a small nose
    propeller (a translucent disc while it turns), conventional tail, dark tinted canopy (no figure)."""
    white = mat_principled("GWhite", (0.78, 0.78, 0.76), rough=0.3, coat=0.5)
    grey = mat_principled("GGrey", (0.22, 0.22, 0.23), rough=0.45)
    glass = mat_principled("GCanopy", (0.01, 0.012, 0.016), rough=0.04, coat=1.0)
    prop = mat_principled("GProp", (0.08, 0.08, 0.08), rough=0.5, alpha=0.10)
    root = bpy.data.objects.new("Glider", None)
    bpy.context.scene.collection.objects.link(root)
    obs = [loft("GFus", body_rings([
        (2.55, 0.05, 0.05, 0.22), (2.45, 0.30, 0.28, 0.22), (2.05, 0.50, 0.46, 0.24),
        (1.20, 0.58, 0.55, 0.26), (0.20, 0.56, 0.52, 0.22), (-0.80, 0.44, 0.42, 0.20),
        (-2.20, 0.22, 0.26, 0.26), (-3.80, 0.12, 0.16, 0.34), (-4.95, 0.06, 0.12, 0.40)]), white)]
    can = add("uv_sphere", "GCan", radius=1, location=(0, 1.15, 0.62), segments=48, ring_count=24)
    can.scale = (0.50, 0.95, 0.40)
    assign(can, glass)
    smooth(can)
    obs.append(can)
    obs += surface("GWing", [(0.3, 0.75, 1.55, 0.0), (4.0, 0.62, 1.25, 0.18), (8.6, 0.38, 0.62, 0.45)],
                   white, tr=0.13, mirror=True)
    obs += surface("GStab", [(0.05, -4.05, 0.80, 0.42), (1.6, -4.30, 0.52, 0.42)], white, tr=0.10, mirror=True)
    obs += surface("GFin", [(0.30, -3.85, 1.15, 0), (1.75, -4.45, 0.62, 0)], white, tr=0.11, vertical=True)
    sp = add("cone", "GSpin", radius1=0.17, radius2=0.01, depth=0.32, location=(0, 2.70, 0.22),
             rotation=(math.radians(-90), 0, 0), vertices=32)
    assign(sp, grey)
    smooth(sp)
    disc = add("cylinder", "GDisc", radius=0.85, depth=0.01, location=(0, 2.62, 0.22),
               rotation=(math.radians(90), 0, 0), vertices=64)
    assign(disc, prop)
    disc.visible_shadow = False
    obs += [sp, disc]
    for side in (1, -1):  # main wheel fairing and a tail skid, kept small
        w = add("uv_sphere", "GWheel", radius=1, location=(0, 0.2, -0.36), segments=24, ring_count=12)
        w.scale = (0.12, 0.30, 0.16)
        assign(w, white)
        smooth(w)
        obs.append(w)
        break
    parent_all(root, obs)
    return root


def build_jet(name):
    """A generic swept-wing fighter, unmarked (no roundels, codes or badges): pointed nose, dark canopy,
    side intakes, swept wings and tailplanes, one fin, one nozzle."""
    paint = mat_principled(f"{name}Paint", (0.36, 0.38, 0.41), metallic=0.25, rough=0.42, coat=0.2)
    dark = mat_principled(f"{name}Dark", (0.035, 0.035, 0.04), metallic=0.6, rough=0.35)
    glass = mat_principled(f"{name}Glass", (0.015, 0.018, 0.022), rough=0.03, coat=1.0)
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    obs = [loft(f"{name}Fus", body_rings([
        (7.6, 0.02, 0.02, 0.15), (6.6, 0.32, 0.30, 0.10), (5.0, 0.62, 0.58, 0.08), (3.2, 0.95, 0.70, 0.02, 2.6),
        (0.5, 1.15, 0.72, 0.0, 3.0), (-3.0, 1.10, 0.66, 0.0, 3.0), (-5.6, 0.82, 0.56, 0.05, 2.6),
        (-6.9, 0.62, 0.52, 0.05)]), paint)]
    can = add("uv_sphere", f"{name}Can", radius=1, location=(0, 4.0, 0.62), segments=48, ring_count=24)
    can.scale = (0.46, 1.55, 0.40)
    assign(can, glass)
    smooth(can)
    obs.append(can)
    for side in (1, -1):
        it = loft(f"{name}Intake{side}", body_rings([(2.6, 0.30, 0.40, -0.12, 4), (-1.5, 0.34, 0.44, -0.10, 4)], n=16),
                  paint, subsurf=1)
        it.location = (side * 1.05, 0, 0)
        mouth = add("cube", f"{name}Mouth{side}", size=1, location=(side * 1.05, 2.62, -0.12))
        mouth.scale = (0.5, 0.03, 0.72)
        assign(mouth, dark)
        obs += [it, mouth]
    obs += surface(f"{name}Wing", [(0.9, 1.8, 6.2, -0.05), (3.2, -0.6, 3.6, -0.09), (5.6, -2.9, 1.3, -0.14)],
                   paint, tr=0.04, mirror=True, sub=0)
    obs += surface(f"{name}Tail", [(0.8, -4.6, 2.5, 0.0), (3.1, -6.2, 1.1, -0.05)], paint, tr=0.04, mirror=True, sub=0)
    obs += surface(f"{name}Fin", [(0.5, -3.4, 3.4, 0), (3.3, -5.9, 1.2, 0)], paint, tr=0.05, vertical=True, sub=0)
    noz = add("cylinder", f"{name}Noz", radius=0.55, depth=0.9, location=(0, -7.25, 0.05),
              rotation=(math.radians(90), 0, 0), vertices=32)
    assign(noz, dark)
    obs.append(noz)
    parent_all(root, obs)
    return root


def bank_path(f, f0, f1, radius, turn_deg, alt, bank_deg, bob=0.0, phase=0.0):
    """Position and rotation along a level turn (anticlockwise seen from above), heading along +Y at u=0."""
    u = (f - f0) / max(1, f1 - f0)
    a = math.radians(turn_deg) * u
    x = radius * (1 - math.cos(a)) * -1
    y = radius * math.sin(a)
    z = alt + bob * math.sin(f * 0.07 + phase)
    rot = (0.0, math.radians(-bank_deg) + 0.02 * math.sin(f * 0.05 + phase), a)
    return Vector((x, y, z)), rot


def scene_glider(kv, f0, f1):
    """(Case 11) A two-seat motor glider in a grey winter sky, generic and unmarked, canopy dark, no
    figure. view=far (small, circling, long lens tracking it) | close (alongside, banked, clouds
    drifting past) | alone (very small in a wide sky)."""
    sc = bpy.context.scene
    view = kv.get("view", "far")
    cloud_sky(sc, hz=(0.46, 0.47, 0.48), zen=(0.25, 0.27, 0.30), below=(0.16, 0.17, 0.16),
              cloud=(0.58, 0.58, 0.59), density=0.75, drift=(-25 if view == "close" else -6, 0.0), f0=f0, f1=f1)
    sun = bpy.data.lights.new("Overcast", "SUN")
    sun.energy = 0.6
    sun.angle = math.radians(40)
    so = bpy.data.objects.new("Overcast", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(25), 0, math.radians(30))
    sc.view_settings.exposure = -0.4
    g = build_glider()
    if view == "close":
        cam = camera((0, 0, 0), (0, 0, 0), lens=60)
        for f in range(f0, f1 + 1):
            pos, rot = bank_path(f, f0, f1, 400, 10, 0, 14, bob=0.25)
            g.location, g.rotation_euler = pos, rot
            g.keyframe_insert("location", frame=f)
            g.keyframe_insert("rotation_euler", frame=f)
            yaw = rot[2]
            off = Vector((-23 + 3 * (f - f0) / max(1, f1 - f0), -16, 3.5))
            off.rotate(Euler((0, 0, yaw)))
            cam.location = pos + off
            look_at(cam, pos + Vector((0, 0.5, 0.2)))
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
    else:
        lens, base = (300, Vector((-160, -260, -35))) if view == "far" else (85, Vector((-150, -330, -55)))
        cam = camera(tuple(base), (0, 0, 0), lens=lens)
        for f in range(f0, f1 + 1):
            pos, rot = bank_path(f, f0, f1, 180, 70, 0, 22, bob=0.3)
            g.location, g.rotation_euler = pos, rot
            g.keyframe_insert("location", frame=f)
            g.keyframe_insert("rotation_euler", frame=f)
            look_at(cam, pos + Vector((0, 0, 4 if view == "alone" else 0)))
            cam.keyframe_insert("rotation_euler", frame=f)


def scene_jets(kv, f0, f1):
    """(Case 11) Two generic swept-wing fighters flying together through cloud at dusk, unmarked.
    view=pair (rear three-quarter on both, drifting) | close (alongside the leader, nose to tail) |
    pass (they slide through the frame left to right, small)."""
    sc = bpy.context.scene
    view = kv.get("view", "pair")
    sd = (0.9, 0.35, 0.06)
    cloud_sky(sc, hz=(0.34, 0.16, 0.08), zen=(0.025, 0.035, 0.07), below=(0.05, 0.045, 0.05),
              cloud=(0.20, 0.13, 0.12), sun=(sd, (1.0, 0.55, 0.30), 2.2), density=0.85,
              drift=(-30, 0.0), f0=f0, f1=f1)
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 2.4
    sun.color = (1.0, 0.62, 0.38)
    sun.angle = math.radians(1.5)
    so = bpy.data.objects.new("Sun", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = (-Vector(sd)).to_track_quat("-Z", "Y").to_euler()
    sc.view_settings.exposure = 0.0
    lead, wing = build_jet("JetA"), build_jet("JetB")
    fill = bpy.data.lights.new("SkyFill", "SUN")
    fill.energy = 0.5
    fill.color = (0.55, 0.62, 0.85)
    fill.angle = math.radians(60)
    fo = bpy.data.objects.new("SkyFill", fill)
    sc.collection.objects.link(fo)
    fo.rotation_euler = (math.radians(30), 0, math.radians(200))
    cam = camera((0, 0, 0), (0, 0, 0), lens=50)
    for f in range(f0, f1 + 1):
        u = (f - f0) / max(1, f1 - f0)
        pos, rot = bank_path(f, f0, f1, 900, 8, 0, 8, bob=0.35)
        lead.location, lead.rotation_euler = pos, rot
        off = Vector((17, -13, -2.0 + 0.4 * math.sin(f * 0.05)))
        off.rotate(Euler((0, 0, rot[2])))
        wing.location = pos + off
        wing.rotation_euler = (rot[0], rot[1] + 0.03 * math.sin(f * 0.04 + 1), rot[2])
        for o in (lead, wing):
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_euler", frame=f)
        if view == "close":
            c = Vector((-22 + 4 * u, 4 - 6 * u, 2.5))
            tgt = Vector((0, 1.0 - 2 * u, 0))
            cam.data.lens = 55
        elif view == "pass":
            c = Vector((-70, 60 - 150 * u, 6))
            tgt = Vector((0, 0, 0))
            cam.data.lens = 50
        else:
            c = Vector((-30 + 8 * u, -52 + 6 * u, 9 - 2 * u))
            tgt = Vector((8, -4, -1))
            cam.data.lens = 50
        c.rotate(Euler((0, 0, rot[2])))
        tgt.rotate(Euler((0, 0, rot[2])))
        cam.location = pos + c
        look_at(cam, pos + tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def scene_cabin(kv, f0, f1):
    """(Case 11) An empty airliner cabin at night, generic: rows of 3+3 seats, overhead bins, dark
    windows with a faint blue night outside, a few reading lights on, dim blue cove lighting. No people,
    no logos, no seat-back screens with content. view=aisle (slow push down the aisle) | row (low, across
    an empty row under one reading light, the window beyond) | back (from the front, looking aft)."""
    sc = bpy.context.scene
    view = kv.get("view", "aisle")
    rows, pitch, y0 = 24, 0.80, 0.0
    zc, R = 0.95, 1.95
    shell = mat_principled("Shell", (0.62, 0.61, 0.58), rough=0.55)
    bin_m = mat_principled("Bins", (0.70, 0.69, 0.66), rough=0.45, coat=0.2)
    carpet = mat_principled("Carpet", (0.06, 0.065, 0.08), rough=1.0)
    fabric = mat_principled("SeatFabric", (0.07, 0.085, 0.12), rough=0.95)
    cover = mat_principled("Headrest", (0.55, 0.55, 0.53), rough=0.8)
    plastic = mat_principled("SeatShell", (0.16, 0.16, 0.17), rough=0.4)
    night = mat_principled("Night", (0, 0, 0), emission=(0.05, 0.09, 0.20), strength=0.45)
    bezel = mat_principled("Bezel", (0.66, 0.65, 0.62), rough=0.4)
    cove = mat_principled("Cove", (0, 0, 0), emission=(0.25, 0.32, 0.85), strength=1.6)
    lamp_on = mat_principled("LampOn", (1, 1, 1), emission=(1.0, 0.86, 0.62), strength=30.0)
    lamp_off = mat_principled("LampOff", (0.3, 0.3, 0.3), rough=0.3)
    floorlite = mat_principled("FloorLite", (0, 0, 0), emission=(1.0, 0.75, 0.45), strength=0.8)
    length = rows * pitch + 6
    yc = y0 + rows * pitch / 2
    wall = add("cylinder", "Hull", radius=R, depth=length, location=(0, yc, zc), rotation=(math.radians(90), 0, 0),
               vertices=96, end_fill_type="NOTHING")
    wall.modifiers.new("Solid", "SOLIDIFY").thickness = 0.04
    assign(wall, shell)
    smooth(wall)
    fl = add("cube", "Floor", size=1, location=(0, yc, -0.05))
    fl.scale = (2 * R, length, 0.1)
    assign(fl, carpet)
    ceil = add("cube", "Ceiling", size=1, location=(0, yc, 2.17))
    ceil.scale = (1.5, length, 0.04)
    assign(ceil, shell)
    for s in (1, -1):
        b = add("cube", f"Bin{s}", size=1, location=(s * 1.30, yc, 1.92))
        b.scale = (0.78, length, 0.38)
        b.rotation_euler = (0, math.radians(s * 8), 0)
        assign(b, bin_m)
        bevel(b, 0.03)
        psu = add("cube", f"PSU{s}", size=1, location=(s * 1.22, yc, 1.70))
        psu.scale = (0.62, length, 0.04)
        assign(psu, bezel)
        cv = add("cube", f"Cove{s}", size=1, location=(s * 0.74, yc, 2.13))
        cv.scale = (0.03, length, 0.02)
        assign(cv, cove)
        st = add("cube", f"FloorStrip{s}", size=1, location=(s * 0.30, yc, 0.005))
        st.scale = (0.02, length, 0.01)
        assign(st, floorlite)
    bh = add("cube", "Bulkhead", size=1, location=(0, y0 + rows * pitch + 1.2, 1.0))
    bh.scale = (2 * R, 0.08, 2.4)
    assign(bh, mat_principled("Curtain", (0.05, 0.06, 0.09), rough=1.0))
    bpy.ops.object.select_all(action="DESELECT")
    parts = []
    def part(name, loc, scale, m, rot=(0, 0, 0)):
        o = add("cube", name, size=1, location=loc, rotation=rot)
        o.scale = scale
        assign(o, m)
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        parts.append(o)
        return o
    part("Cushion", (0, 0, 0.44), (0.44, 0.46, 0.11), fabric)
    part("Back", (0, -0.24, 0.80), (0.44, 0.10, 0.62), fabric, rot=(math.radians(-10), 0, 0))
    part("Shell", (0, -0.30, 0.76), (0.45, 0.03, 0.66), plastic, rot=(math.radians(-10), 0, 0))
    part("Cover", (0, -0.17, 1.02), (0.40, 0.06, 0.18), cover, rot=(math.radians(-10), 0, 0))
    part("Arm", (0.24, -0.02, 0.62), (0.04, 0.42, 0.05), plastic)
    part("Leg", (0, 0.0, 0.18), (0.36, 0.05, 0.36), plastic)
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    seat = bpy.context.active_object
    seat.name = "Seat"
    import random
    rng = random.Random(11)
    lit = set(rng.sample(range(2, rows), 6)) | {3}
    xs = (0.56, 1.02, 1.48)
    for r in range(rows):
        y = y0 + r * pitch
        for s in (1, -1):
            for x in xs:
                o = bpy.data.objects.new(f"S{r}{s}{x}", seat.data)
                sc.collection.objects.link(o)
                o.location = (s * x, y, 0)
            wz = 1.18
            wx = s * (math.sqrt(R * R - (wz - zc) ** 2) - 0.05)
            win = add("plane", f"Win{r}{s}", size=1, location=(wx - s * 0.008, y - 0.1, wz),
                      rotation=(0, math.radians(90 + s * 6), 0))
            win.scale = (0.32, 0.22, 1)
            assign(win, night)
            bz = add("plane", f"Bez{r}{s}", size=1, location=(wx, y - 0.1, wz),
                     rotation=(0, math.radians(90 + s * 6), 0))
            bz.scale = (0.42, 0.32, 1)
            assign(bz, bezel)
            on = (r in lit) and (s == 1 or r % 3 == 0)
            lx = s * 1.02
            lp = add("cylinder", f"Lamp{r}{s}", radius=0.025, depth=0.01, location=(lx, y + 0.05, 1.675), vertices=16)
            assign(lp, lamp_on if on else lamp_off)
            if on:
                spot((lx, y + 0.05, 1.66), (lx * 0.9, y + 0.15, 0.4), 28, angle=26, blend=0.6,
                     color=(1.0, 0.82, 0.58), name=f"Read{r}{s}")
    bpy.data.objects.remove(seat)
    for k in range(4):  # dim blue night wash along the cabin
        area_light((0, y0 + 2 + k * 5, 2.05), (0, y0 + 2 + k * 5, 0), 12, size=1.0, color=(0.45, 0.55, 1.0),
                   name=f"Wash{k}")
    sc.view_settings.exposure = 0.3
    push = float(kv.get("push", "0.3"))
    if view == "row":
        a, b, tgt, lens = (-0.12, y0 + 3 * pitch + 0.75, 1.55), (0.0, y0 + 3 * pitch + 0.6, 1.5), (1.4, y0 + 3 * pitch - 0.1, 0.7), 24
    elif view == "back":
        a, b, tgt, lens = (0.0, y0 + rows * pitch + 0.6, 1.55), (0.0, y0 + rows * pitch - 0.4, 1.5), (0.0, y0, 1.1), 24
    else:
        a, b, tgt, lens = (0.0, y0 - 1.4, 1.55), (0.0, y0 + 2.6, 1.5), (0.0, y0 + rows * pitch, 1.15), 24
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = min(1.0, G_ease((f - f0) / max(1, f1 - f0)) * push / 0.3)
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def scope_texture(path, w=1024):
    """The face of the scope: range rings, a cross, a few anonymous returns (no labels, no map)."""
    from PIL import Image, ImageDraw, ImageFilter
    import random
    img = Image.new("L", (w, w), 0)
    d = ImageDraw.Draw(img)
    c = w // 2
    for k in range(1, 5):
        r = int(c * 0.92 * k / 4)
        d.ellipse((c - r, c - r, c + r, c + r), outline=70, width=2)
    d.line((c, int(c * 0.08), c, w - int(c * 0.08)), fill=55, width=2)
    d.line((int(c * 0.08), c, w - int(c * 0.08), c), fill=55, width=2)
    for a in range(0, 360, 10):
        x0 = c + c * 0.9 * math.cos(math.radians(a))
        y0 = c + c * 0.9 * math.sin(math.radians(a))
        x1 = c + c * 0.94 * math.cos(math.radians(a))
        y1 = c + c * 0.94 * math.sin(math.radians(a))
        d.line((x0, y0, x1, y1), fill=60, width=2)
    rng = random.Random(911)
    for _ in range(7):
        rr = rng.uniform(0.2, 0.85) * c
        aa = rng.uniform(0, 2 * math.pi)
        x, y = c + rr * math.cos(aa), c + rr * math.sin(aa)
        d.ellipse((x - 7, y - 5, x + 7, y + 5), fill=255)
    for _ in range(260):  # faint clutter
        rr = rng.uniform(0.05, 0.9) * c
        aa = rng.uniform(0, 2 * math.pi)
        x, y = c + rr * math.cos(aa), c + rr * math.sin(aa)
        d.point((x, y), fill=rng.randint(30, 90))
    img = img.filter(ImageFilter.GaussianBlur(1.6))
    img.save(path)
    return path


def scene_radar(kv, f0, f1):
    """(Case 11) An air-defence radar scope in a dark operations room: a round phosphor screen with a
    rotating sweep lighting range rings and a few anonymous returns, set in a plain grey console with
    unlabelled keys. No maps, no text, no people. view=push (slow push to the scope) | face (the screen
    nearly filling the frame) | room (wide, the console glowing in the dark)."""
    sc = bpy.context.scene
    view = kv.get("view", "push")
    floor(color=(0.015, 0.016, 0.018), rough=0.6)
    consol = mat_principled("Console", (0.10, 0.11, 0.115), rough=0.55, coat=0.1)
    bezel_m = mat_principled("ScopeBezel", (0.02, 0.02, 0.022), rough=0.35)
    key_m = mat_principled("Keys", (0.03, 0.03, 0.032), rough=0.5, emission=(0.35, 0.55, 0.35), strength=0.04)
    wallm = mat_principled("OpsWall", (0.03, 0.032, 0.035), rough=0.9)
    w = add("cube", "Wall", size=1, location=(0, 1.6, 1.6))
    w.scale = (10, 0.1, 3.2)
    assign(w, wallm)
    body = add("cube", "Console", size=1, location=(0, 0.35, 0.55))
    body.scale = (1.5, 0.75, 1.1)
    assign(body, consol)
    bevel(body, 0.02)
    upper = add("cube", "Upper", size=1, location=(0, 0.52, 1.35))
    upper.scale = (1.5, 0.45, 0.85)
    upper.rotation_euler = (math.radians(-18), 0, 0)
    assign(upper, consol)
    bevel(upper, 0.02)
    shelf = add("cube", "Shelf", size=1, location=(0, -0.12, 1.08))
    shelf.scale = (1.55, 0.42, 0.04)
    assign(shelf, consol)
    for i in range(14):
        for j in range(3):
            k = add("cube", f"Key{i}{j}", size=1, location=(-0.6 + i * 0.09, -0.24 + j * 0.08, 1.11))
            k.scale = (0.06, 0.05, 0.02)
            assign(k, key_m)
    rad = 0.36
    ring = add("cylinder", "Bezel", radius=rad + 0.04, depth=0.04, location=(0, 0.30, 1.42),
               rotation=(math.radians(90 - 18), 0, 0), vertices=96)
    assign(ring, bezel_m)
    scr = add("cylinder", "Scope", radius=rad, depth=0.01, location=(0, 0.276, 1.43),
              rotation=(math.radians(90 - 18), 0, 0), vertices=96)
    tex = scope_texture(os.path.join(bpy.app.tempdir or "/tmp", "scope.png"))
    m = bpy.data.materials.new("Phosphor")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    Lk = nt.links.new
    NM = NodeMath(nt)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    Lk(tc.outputs["Object"], sep.inputs[0])
    # angle of this point, 0..1, and the sweep's angle (animated)
    ang = NM.op("ARCTAN2", sep.outputs["Y"], sep.outputs["X"])
    ang01 = NM.op("DIVIDE", NM.op("ADD", ang, math.pi), 2 * math.pi)
    sweep = nt.nodes.new("ShaderNodeValue")
    trail = NM.op("FRACT", NM.op("SUBTRACT", sweep.outputs[0], ang01))
    glow = NM.op("POWER", NM.op("SUBTRACT", 1.0, trail), 14.0)
    edge = NM.op("POWER", NM.op("SUBTRACT", 1.0, trail), 240.0)
    mapv = nt.nodes.new("ShaderNodeMapping")
    mapv.inputs["Scale"].default_value = (1 / (2 * rad), 1 / (2 * rad), 1)
    mapv.inputs["Location"].default_value = (0.5, 0.5, 0)
    Lk(tc.outputs["Object"], mapv.inputs["Vector"])
    img = nt.nodes.new("ShaderNodeTexImage")
    img.image = bpy.data.images.load(tex)
    img.image.colorspace_settings.name = "Non-Color"
    img.extension = "CLIP"
    Lk(mapv.outputs["Vector"], img.inputs["Vector"])
    face = img.outputs["Color"]
    lum = NM.op("ADD", NM.op("MULTIPLY", NM.op("ADD", NM.op("MULTIPLY", face, 1.0), 0.04), glow), 0.0)
    lum = NM.op("ADD", lum, NM.op("MULTIPLY", face, 0.10))
    lum = NM.op("ADD", lum, NM.op("MULTIPLY", edge, 0.6))
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.35, 1.0, 0.45, 1)
    st = NM.op("MULTIPLY", lum, 6.0)
    Lk(st, em.inputs["Strength"])
    glass = nt.nodes.new("ShaderNodeBsdfGlossy")
    glass.inputs["Roughness"].default_value = 0.08
    glass.inputs["Color"].default_value = (0.04, 0.05, 0.045, 1)
    add_ = nt.nodes.new("ShaderNodeAddShader")
    Lk(em.outputs[0], add_.inputs[0])
    Lk(glass.outputs[0], add_.inputs[1])
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    Lk(add_.outputs[0], out.inputs["Surface"])
    assign(scr, m)
    period = 4.0 * FPS  # one turn every four seconds
    for f in range(f0, f1 + 1):
        sweep.outputs[0].default_value = (f - f0) / period
        sweep.outputs[0].keyframe_insert("default_value", frame=f)
    gl = bpy.data.lights.new("ScopeGlow", "AREA")
    gl.energy = 4
    gl.size = 0.6
    gl.color = (0.4, 1.0, 0.5)
    go = bpy.data.objects.new("ScopeGlow", gl)
    sc.collection.objects.link(go)
    go.location = (0, 0.12, 1.45)
    look_at(go, (0, -2, 1.2))
    area_light((-2.2, -1.6, 3.0), (0, 0.3, 1.0), 5, size=1.5, color=(0.55, 0.62, 0.8), name="Fill")
    area_light((1.6, 1.2, 2.8), (0, 0.3, 1.2), 8, size=0.8, color=(0.7, 0.75, 0.9), name="Rim")
    push = float(kv.get("push", "0.3"))
    if view == "face":
        a, b, tgt, lens = (0.05, -0.75, 1.62), (0.02, -0.60, 1.58), (0, 0.28, 1.43), 50
    elif view == "room":
        a, b, tgt, lens = (-1.9, -3.2, 1.75), (-1.6, -2.8, 1.7), (0, 0.3, 1.1), 32
    else:
        a, b, tgt, lens = (-0.75, -1.9, 1.55), (-0.25, -1.05, 1.52), (0, 0.28, 1.38), 40
    cam = camera(a, tgt, lens=lens)
    for f in range(f0, f1 + 1):
        u = min(1.0, G_ease((f - f0) / max(1, f1 - f0)) * push / 0.3)
        cam.location = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
        look_at(cam, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)


def main():
    scene, out, opts, kv = args()
    f0, f1 = (int(v) for v in opts["frames"].split(":"))
    sc = reset(opts["res"], int(opts["samples"]))
    {"scale": scene_scale, "brain": scene_brain, "tower": scene_tower,
     "corridor": scene_corridor, "road": scene_road, "car": scene_car, "sea": scene_sea,
     "book": scene_book, "or": scene_or, "lot": scene_lot, "shelf": scene_shelf,
     "room": scene_room, "park": scene_park, "dome": scene_dome, "courtroom": scene_courtroom,
     "desk": scene_desk, "ward": scene_ward, "tv": scene_tv,
     "cell": scene_cell, "tier": scene_tier, "fax": scene_fax, "fireroom": scene_fireroom,
     "consult": scene_consult, "glider": scene_glider, "jets": scene_jets,
     "cabin": scene_cabin, "radar": scene_radar}[scene](kv, f0, f1)
    os.makedirs(out, exist_ok=True)
    tag = kv.get("name", scene)
    for f in range(f0, f1 + 1, int(opts.get("step", 1))):
        path = os.path.join(out, f"{tag}_{f:04d}.png")
        if os.path.exists(path) and os.path.getsize(path) > 0:  # resume an interrupted clip
            continue
        sc.frame_set(f)
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print("frame", f, flush=True)


if __name__ == "__main__":
    main()
