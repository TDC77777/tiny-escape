"""Small modelling kit on top of Blender's Python module (bpy). Everything is procedural."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler

R = random.Random(7)
_m = {}
_ctx = {'thing': None, 'parent': None}

def lin(h):
    h = h.lstrip('#'); out = []
    for i in (0, 2, 4):
        c = int(h[i:i+2], 16) / 255
        out.append(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4)
    return (*out, 1)

def mat(col, rough=.55, metal=0, emit=0, sss=0, glass=0, wood=0, noise=0, coat=0):
    """Material from a hex colour. wood/noise add gentle procedural variation."""
    key = (col, rough, metal, emit, sss, glass, wood, noise, coat)
    if key in _m: return _m[key]
    m = bpy.data.materials.new(str(key)); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    c = lin(col)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.12, .08, .05); b.inputs['Subsurface Scale'].default_value = .5
    if glass:
        b.inputs['Transmission Weight'].default_value = glass; b.inputs['IOR'].default_value = 1.25
    if coat: b.inputs['Coat Weight'].default_value = coat
    if wood or noise:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
        nz = nt.nodes.new('ShaderNodeTexNoise'); oi = nt.nodes.new('ShaderNodeObjectInfo')
        mp.inputs['Scale'].default_value = (1.2, 14, 14) if wood else (5, 5, 5)
        nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 3
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        add = nt.nodes.new('ShaderNodeVectorMath')
        mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 37
        nt.links.new(oi.outputs['Random'], mul.inputs[0])
        nt.links.new(mp.outputs['Vector'], add.inputs[0]); nt.links.new(mul.outputs[0], add.inputs[1])
        nt.links.new(add.outputs[0], nz.inputs['Vector'])
        hsv = nt.nodes.new('ShaderNodeHueSaturation'); hsv.inputs['Color'].default_value = c
        amt = wood or noise
        ma = nt.nodes.new('ShaderNodeMapRange')
        ma.inputs['From Min'].default_value = .3; ma.inputs['From Max'].default_value = .7
        ma.inputs['To Min'].default_value = 1-amt; ma.inputs['To Max'].default_value = 1+amt
        nt.links.new(nz.outputs[0], ma.inputs['Value'])
        mr = nt.nodes.new('ShaderNodeMapRange')
        mr.inputs['To Min'].default_value = 1-amt*.7; mr.inputs['To Max'].default_value = 1+amt*.7
        nt.links.new(oi.outputs['Random'], mr.inputs['Value'])
        mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
        nt.links.new(ma.outputs[0], mm.inputs[0]); nt.links.new(mr.outputs[0], mm.inputs[1])
        nt.links.new(mm.outputs[0], hsv.inputs['Value'])
        nt.links.new(hsv.outputs[0], b.inputs['Base Color'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .02
        nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    _m[key] = m
    return m

class thing:
    """Group of objects that is shown, hidden and measured together."""
    def __init__(self, name, loc=(0, 0, 0), rz=0, scale=1, rot=None):
        self.name = name; self.loc = loc; self.rot = rot or (0, 0, rz); self.scale = scale
    def __enter__(self):
        e = bpy.data.objects.new('E_'+self.name, None); bpy.context.scene.collection.objects.link(e)
        e.location = self.loc; e.rotation_euler = self.rot; e.scale = (self.scale,)*3
        e.parent = _ctx['parent'] if self.name.startswith('+') else None
        self.old = dict(_ctx)
        if not self.name.startswith('+'): _ctx['thing'] = self.name
        _ctx['parent'] = e
        return e
    def __exit__(self, *a): _ctx.update(self.old)

def _add(me, m, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), smooth=True):
    o = bpy.data.objects.new('o', me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = scale
    if m: me.materials.append(m)
    if smooth and hasattr(me, 'polygons'):
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    o['thing'] = _ctx['thing'] or 'misc'; o.parent = _ctx['parent']
    return o

def _bm(fn):
    bm = bmesh.new(); fn(bm); me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); return me

def bevel(o, w, seg=3):
    b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = .6
    b.harden_normals = False
    return o

def box(size, loc, m, bev=.03, rot=(0, 0, 0)):
    def f(bm):
        bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = _add(_bm(f), m, loc, rot)
    if bev: bevel(o, min(bev, min(size)*.45))
    else: o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons))
    return o

def cyl(r, h, loc, m, r2=None, rot=(0, 0, 0), bev=.02, seg=40):
    """Cylinder or cone frustum, standing on loc."""
    def f(bm):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    o = _add(_bm(f), m, loc, rot)
    if bev: bevel(o, bev)
    return o

def sph(r, loc, m, rot=(0, 0, 0), seg=32):
    r = (r, r, r) if not isinstance(r, (tuple, list)) else r
    return _add(_bm(lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=1)), m, loc, rot, r)

def torus(R1, r, loc, m, rot=(0, 0, 0), a0=0, a1=2*math.pi):
    n = 40; full = abs(a1-a0-2*math.pi) < 1e-4
    pts = [(R1*math.cos(a0+(a1-a0)*i/n), R1*math.sin(a0+(a1-a0)*i/n), 0) for i in range(n if full else n+1)]
    return tube(pts, r, m, loc, rot, cyclic=full)

def tube(pts, r, m, loc=(0, 0, 0), rot=(0, 0, 0), cyclic=False, radii=None, spline=True):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5
    cu.use_fill_caps = True; cu.resolution_u = 10
    if spline and len(pts) > 2:
        s = cu.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u = min(4, len(pts)); s.use_endpoint_u = True
    else:
        s = cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = radii[i] if radii else 1
    s.use_cyclic_u = cyclic
    if cyclic: s.use_endpoint_u = False
    return _add(cu, m, loc, rot)

def lathe(prof, loc, m, rot=(0, 0, 0), seg=48, scale=(1, 1, 1)):
    """Spin a list of (radius, height) points."""
    def f(bm):
        rings = []
        for (r, z) in prof:
            rings.append([bm.verts.new((max(r, 1e-4)*math.cos(2*math.pi*i/seg), max(r, 1e-4)*math.sin(2*math.pi*i/seg), z)) for i in range(seg)])
        for a, b in zip(rings, rings[1:]):
            for i in range(seg): bm.faces.new((a[i], a[(i+1) % seg], b[(i+1) % seg], b[i]))
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=3e-4)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _add(_bm(f), m, loc, rot, scale)
    s = o.modifiers.new('s', 'EDGE_SPLIT'); s.split_angle = math.radians(50)
    return o

def slab(pts, depth, m, loc=(0, 0, 0), rot=(0, 0, 0), bev=.015):
    """Extrude a flat outline (x, z) towards -y."""
    def f(bm):
        vs = [bm.verts.new((x, 0, z)) for x, z in pts]; fc = bm.faces.new(vs)
        r = bmesh.ops.extrude_face_region(bm, geom=[fc])
        bmesh.ops.translate(bm, vec=(0, -depth, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _add(_bm(f), m, loc, rot)
    if bev: bevel(o, bev, 2)
    return o

def blob(parts, m, loc=(0, 0, 0), rot=(0, 0, 0), voxel=.022, smooth=10):
    """Fuse balls and capsules into one soft clay shape. parts: (centre, radius or radii[, rotation])."""
    def f(bm):
        for p in parts:
            r = p[1]; r = (r, r, r) if not isinstance(r, (tuple, list)) else r
            mx = Matrix.Translation(p[0]) @ (Euler(p[2]).to_matrix().to_4x4() if len(p) > 2 else Matrix()) @ Matrix.Diagonal((*r, 1))
            bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=1, matrix=mx)
    o = _add(_bm(f), m, loc, rot)
    q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = voxel; q.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = .6; s.iterations = smooth
    return o

def limb(a, b, ra, rb, n=6):
    """Parts for blob(): a row of balls between two points."""
    a, b = Vector(a), Vector(b)
    return [(tuple(a.lerp(b, i/n)), ra+(rb-ra)*i/n) for i in range(n+1)]
