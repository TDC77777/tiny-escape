"""Lights, cameras and render helpers."""
import bpy, math, sys, os, time
from math import pi, sin, cos, radians as rad
from mathutils import Vector
import kit
from cams import V as HUT_V, W, HT

def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; c = sc.cycles
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.use_adaptive_sampling = True; c.adaptive_threshold = .05
    c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 5; c.transparent_max_bounces = 5
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    sc.render.film_transparent = True; sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.compression = 15
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = 'AgX - Medium High Contrast'
    except TypeError as e: print(e)
    sc.view_settings.exposure = .3
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = kit.lin('#8f86d8'); bg.inputs[1].default_value = .42
    return sc

SC = clear()          # an empty file first: scene.py makes materials as it loads
import importlib
S = importlib.import_module(os.environ.get('ROOM', 'scene'))   # which room to build: scene (the first), or room_<id>

V = getattr(S, 'CAMS', HUT_V)
HIDE0 = getattr(S, 'HIDE0', None) or ['drawer_open', 'face_awake', 'face_yuck', 'chest_open', 'bellows', 'halfA', 'blanket_off', 'starlid_open', 'hatch_open', 'cup_open', 'tdrawer_open',
         'bean', 'cheese', 'cauli', 'longhand', 'stinkcap', 'log', 'crank', 'gus_eat', 'gus0', 'gus1', 'gus2', 'gus3', 'gus0s', 'gus1s', 'gus2s', 'gus3s', 'iconface', 'crankitem', 'broth1', 'broth2', 'broth3', 'broth4', 'witch_giggle', 'flybroom',
         'out_roof', 'out_chimney', 'out_step', 'out_window', 'out_dark', 'out_ground']

class Studio:
    def __init__(self, items=False):
        self.sc = SC; S.build(); self.items = S.items() if items else []
        self.th = {}
        for o in bpy.data.objects:
            if 'thing' in o: self.th.setdefault(o['thing'], []).append(o)
        cam = bpy.data.cameras.new('c'); self.cam = bpy.data.objects.new('cam', cam); self.sc.collection.objects.link(self.cam); self.sc.camera = self.cam
        self.lights = {}
        def area(n, e, size, col):
            l = bpy.data.lights.new(n, 'AREA'); l.energy = e; l.size = size; l.color = kit.lin(col)[:3]; o = bpy.data.objects.new(n, l); self.sc.collection.objects.link(o); self.lights[n] = o; return o
        def point(n, e, r, col, loc):
            l = bpy.data.lights.new(n, 'POINT'); l.energy = e; l.shadow_soft_size = r; l.color = kit.lin(col)[:3]; o = bpy.data.objects.new(n, l); self.sc.collection.objects.link(o); o.location = loc; self.lights[n] = o; return o
        area('key', 900, 3.2, '#ffe2bd'); area('rim', 420, 3, '#8fa8ff')
        if hasattr(S, 'lights'): S.lights(point, area); self.res(1); self.base(); return
        for n, l in (('c1', (-1.18, 2.8, 2.55)), ('c2', (1.18, 2.8, 2.5)), ('c3', (1.7, 2.95, 3.75)), ('c4', (.2, -2.9, 1.45)), ('c5', (-2.9, 2.7, 1.4))): point(n, 14, .08, '#ffb04a', l)
        point('brew', 10, .4, '#9dff4a', (0, 2.35, 1.75))
        point('fire', 0, .28, '#ff7a22', (0, 2.62, .42)); point('fire2', 0, .3, '#ff7a22', (0, 1.75, .35))
        self.res(1); self.base()
    def res(self, k, spp=48):
        self.k = k; self.sc.render.resolution_x = int(W*k); self.sc.render.resolution_y = int(HT*k); self.sc.render.resolution_percentage = 100; self.sc.cycles.samples = spp
    def names(self): return list(self.th)
    def show(self, *n, on=True):
        for a in n:
            for o in self.th[a]: o.hide_render = not on
    def hide(self, *n): self.show(*n, on=False)
    def base(self):
        for n in self.th: self.show(n, on=not (n in HIDE0 or n.startswith('item_')))
        for os_ in self.th.values():
            for o in os_: o.visible_camera = True
    def aim(self, target, az, el, width, lens=62):
        """Portrait camera whose picture is `width` metres wide at the target."""
        c = self.cam.data; c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 36; c.lens = lens; c.clip_end = 200
        d = width*lens/36; a, e = rad(az), rad(el)
        dirv = Vector((-sin(a)*cos(e), -cos(a)*cos(e), sin(e)))   # from target to camera
        p = Vector(target)+dirv*d; self.cam.location = p
        self.cam.rotation_euler = (Vector(target)-p).to_track_quat('-Z', 'Y').to_euler()
        self.walls(p); self.keylight(az); return p
    def walls(self, p):
        H = S.H; vis = {'N': p.y < H-.4, 'S': p.y > -H+.4, 'E': p.x < H-.4, 'W': p.x > -H+.4}
        self.vis = vis
        for n, t in S.TAG.items():
            ok = all(vis[c] for c in t)
            if n in self.th and not ok: self.hide(n)
    def keylight(self, az):
        a = rad(az+34); k = self.lights['key']; k.location = (-sin(a)*6.2, -cos(a)*6.2, 9.4); k.rotation_euler = (Vector((0, 0, .6))-k.location).to_track_quat('-Z', 'Y').to_euler()
        a = rad(az-120); k = self.lights['rim']; k.location = (-sin(a)*7, -cos(a)*7, 7.5); k.rotation_euler = (Vector((0, 0, 1))-k.location).to_track_quat('-Z', 'Y').to_euler()
    def view(self, name):
        self.base(); t, az, el, w, hid = V[name]; self.aim(t, az, el, w); self.hide(*hid)
    def over(self, i, el=33):
        """The four corner views of the whole room."""
        self.base(); self.aim((0, 0, 1.25), [45, 135, 225, 315][i], el, 10.3, 90)
    def render(self, path, border=None):
        r = self.sc.render
        if border:
            r.use_border = True; r.use_crop_to_border = True; x0, y0, x1, y1 = border   # pixels, top left origin
            X, Y = r.resolution_x, r.resolution_y; r.border_min_x = x0/X; r.border_max_x = x1/X; r.border_min_y = 1-y1/Y; r.border_max_y = 1-y0/Y
        else: r.use_border = False
        r.filepath = path; bpy.ops.render.render(write_still=True)
    def bbox(self, names, pad=0):
        """Screen rectangle (pixels at full size W x HT) around some things."""
        from bpy_extras.object_utils import world_to_camera_view as w2c
        dg = bpy.context.evaluated_depsgraph_get(); xs, ys = [], []
        for n in names:
            for o in self.th[n]:
                for c in o.evaluated_get(dg).bound_box:
                    p = w2c(self.sc, self.cam, o.matrix_world @ Vector(c)); xs.append(p.x*W); ys.append((1-p.y)*HT)
        return [max(0, min(xs)-pad), max(0, min(ys)-pad), min(W, max(xs)+pad), min(HT, max(ys)+pad)]
    def pt(self, p):
        from bpy_extras.object_utils import world_to_camera_view as w2c
        bpy.context.view_layer.update(); q = w2c(self.sc, self.cam, Vector(p)); return [round(q.x*W, 1), round((1-q.y)*HT, 1)]
