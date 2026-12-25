"""The witch's hut: every object in the game, built from code."""
import bpy, math
from math import pi, sin, cos, radians as rad
from kit import *

H = 3.3          # half size of the room
WH = 4.2         # wall height
TAG = {}         # thing -> wall letter (things that disappear with their wall)
RZ = {'N': 0, 'E': -pi/2, 'S': pi, 'W': pi/2}

def at(name, side, x=0, d=0, z=0, rz=0, tag=True, scale=1):
    """Open a thing in wall coordinates: x to the right, d out from the wall."""
    a = RZ[side]; bx, by = {'N': (0, H), 'E': (H, 0), 'S': (0, -H), 'W': (-H, 0)}[side]
    lx, ly = x, -d
    if tag: TAG[name] = side
    return thing(name, (bx+lx*cos(a)-ly*sin(a), by+lx*sin(a)+ly*cos(a), z), a+rz, scale)

# ---------- palette
WOOD = mat('#8a5a44', .6, wood=.16); PLANK = mat('#6d4a63', .7, wood=.18); FLOOR = mat('#a8714a', .55, wood=.2)
DARK = mat('#4a2f45', .6, wood=.18); HONEY = mat('#c98a4b', .5, wood=.15); STONE = mat('#7f7f98', .85, noise=.14)
STONE2 = mat('#5f5f7c', .85, noise=.14); IRON = mat('#2c2a3a', .45, metal=.6); BRASS = mat('#e2a93b', .28, metal=.9)
CREAM = mat('#f3e3c3', .6); PURPLE = mat('#6b3fa0', .6); TEAL = mat('#2f8f8b', .5); PUMP = mat('#ff8a2a', .45, sss=.1)
GREEN = mat('#7fb23c', .6); MOSS = mat('#6f9a3e', .95, noise=.2); BLACK = mat('#17141f', .5); WHITE = mat('#fbf7ee', .3, coat=.5)
EYE = mat('#fdfdf6', .15, coat=1); PUPIL = mat('#14101a', .1, coat=1); ROPE = mat('#d8b47a', .9)
SLIME = mat('#a6e34a', .15, coat=1, sss=.2); PINK = mat('#f08aa8', .5); RED = mat('#d8413a', .5)
WAX = mat('#f6ead0', .5, sss=.3); FLAME = mat('#ffc04d', emit=9); LEAF = mat('#4f8a4a', .8)

def eye(loc, r, look=(0, -1, 0), lid=0, lidm=None, pr=.5):
    """Googly eye looking along look; lid 0..1 closes it."""
    sph(r, loc, EYE); v = Vector(look).normalized()
    sph(r*pr, tuple(Vector(loc)+v*r*.62), PUPIL)
    sph(r*.15, tuple(Vector(loc)+v*r*1.02+Vector((r*.2, 0, r*.24))), WHITE)
    if lid:
        def f(bm):
            bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=r*1.09)
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(0, 0, r*(1.0-lid*1.9)), plane_no=(0, 0, -1), clear_outer=True)
        from kit import _bm, _add
        o = _add(_bm(f), lidm, loc, (rad(12), 0, 0)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = r*.1

def candle(loc, h=.26, lit=True):
    x, y, z = loc
    lathe([(0, 0), (.13, 0), (.14, .02), (.1, .035), (0, .035)], loc, BRASS)
    lathe([(0, 0), (.062, 0), (.06, h*.8), (.066, h*.9), (.05, h), (0, h-.02)], (x, y, z+.03), WAX)
    sph((.02, .02, .05), (x+.055, y-.02, z+h*.72), WAX)
    cyl(.006, .05, (x, y, z+h+.045), BLACK, bev=0)
    if lit: lathe([(0, 0), (.026, .035), (.02, .075), (0, .13)], (x, y, z+h+.055), FLAME)

def pumpkin(loc, r=.24, rz=0):
    x, y, z = loc
    with thing('+p', loc, rz):
        for i in range(9):
            a = 2*pi*i/9
            sph((r*.42, r*.55, r*.78), (cos(a)*r*.52, sin(a)*r*.52, r*.74), PUMP, rot=(0, 0, a))
        sph((r*.5, r*.5, r*.7), (0, 0, r*.72), PUMP)
        tube([(0, 0, r*1.25), (.01, 0, r*1.6), (.07, 0, r*1.85)], r*.12, mat('#5d7a35', .8), radii=[1.5, 1, .8])
        for s in (-1, 1):
            slab([(-.05, 0), (.05, 0), (0, .08)], .03, BLACK, (s*r*.38, -r*.93, r*.82), rot=(rad(-6), 0, 0), bev=.004)
        tube([(-r*.45, -r*.93, r*.55), (0, -r*1.13, r*.38), (r*.45, -r*.93, r*.55)], .022, BLACK)

def bat(loc, rz=0, s=1):
    with thing('+b', loc, rz, s):
        m = mat('#4b3b78', .7); w = mat('#37295e', .7)
        blob([((0, 0, 0), (.11, .1, .13)), ((0, -.01, .13), .1)], m, voxel=.012, smooth=5)
        for k in (-1, 1):
            cyl(.045, .1, (k*.06, 0, .25), m, r2=.004, bev=0, rot=(0, k*.25, 0))
            sph(.028, (k*.04, -.09, .16), EYE); sph(.015, (k*.04, -.113, .16), PUPIL)
            pts = [(0, .02), (.12, .15), (.3, .17), (.36, .02), (.29, -.05), (.22, -.02), (.17, -.1), (.1, -.05), (0, -.08)]
            slab([(k*(x+.07), z+.02) for x, z in pts], .02, w, (0, .01, 0), bev=.006)
        for k in (-1, 1): cyl(.012, .035, (k*.02, -.1, .085), WHITE, r2=.001, bev=0, rot=(pi, 0, 0))

def mushroom(loc, s=.2, cap=None, tilt=0):
    x, y, z = loc; cap = cap or RED
    with thing('+m', loc, 0, s, rot=(tilt, 0, 0)):
        lathe([(0, 0), (.22, 0), (.17, .3), (.15, .6), (0, .62)], (0, 0, 0), CREAM)
        lathe([(0, .5), (.45, .5), (.55, .56), (.5, .75), (.3, .95), (0, 1.03)], (0, 0, 0), cap)
        for a, r, zz in ((0, .4, .82), (2, .42, .8), (4.2, .38, .84), (5.3, .25, .97), (1, .15, 1.0), (3.1, .43, .78)):
            sph((.07, .07, .04), (cos(a)*r, sin(a)*r, zz), WHITE)

# ---------- shell of the hut
def shell():
    with thing('ground'):
        def f(bm):
            n = 96; vs = []
            for i in range(n):
                a = 2*pi*i/n; c, s = cos(a), sin(a); k = (abs(c)**5+abs(s)**5)**(-1/5)
                r = 4.15*k*(1+.018*sin(a*7)+.012*sin(a*11+1)); vs.append(bm.verts.new((r*c, r*s, 0)))
            fc = bm.faces.new(vs); q = bmesh.ops.extrude_face_region(bm, geom=[fc])
            bmesh.ops.translate(bm, vec=(0, 0, -.5), verts=[v for v in q['geom'] if isinstance(v, bmesh.types.BMVert)])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        from kit import _bm, _add
        bevel(_add(_bm(f), MOSS, (0, 0, -.06)), .16, 5)
        for i in range(70):
            a = R.uniform(0, 2*pi); k = (abs(cos(a))**5+abs(sin(a))**5)**(-1/5); r = R.uniform(3.62, 3.95)*k
            x, y = r*cos(a), r*sin(a)
            if abs(x) < 3.6 and abs(y) < 3.6: continue
            if i % 7 == 0: mushroom((x, y, -.07), R.uniform(.16, .3), R.choice([mat('#b04fc4', .5), mat('#3fb0c4', .5), mat('#f06a9a', .5)]))
            elif i % 3 == 0: box([R.uniform(.12, .3)]*3, (x, y, -.06), STONE, .07, (R.random(), R.random(), R.random()))
            else:
                for j in range(4): cyl(.02, .2, (x+R.uniform(-.06, .06), y+R.uniform(-.06, .06), .02), mat('#8fbf4a', .9), r2=.002, bev=0, rot=(R.uniform(-.4, .4), R.uniform(-.4, .4), 0))
    with thing('floor'):
        box((2*H+.34, 2*H+.34, .1), (0, 0, -.08), DARK, .02)
        n = 13; w = 2*H/n
        for i in range(n):
            y = -H+w*(i+.5); x = -H; k = R.uniform(1.2, 2.6)
            while x < H-.01:
                k = min(k, H-x)
                if H-x-k < .5: k = H-x
                box((k-.012, w-.014, .07), (x+k/2, y, -.035), FLOOR, .012); x += k; k = R.uniform(1.6, 3)
    with thing('rug', (0, -.75, .005)):
        for i, (r, c) in enumerate(((1.3, '#4d2f7d'), (1.17, '#e08a3c'), (1.08, '#6b3fa0'), (.72, '#e9c25a'), (.64, '#4d2f7d'))):
            lathe([(0, 0), (r, 0), (r, .018+i*.005), (r-.02, .024+i*.005), (0, .024+i*.005)], (0, 0, 0), mat(c, .95, noise=.12), seg=64)
        slab([(sin(a)*(.52 if i % 2 == 0 else .24), cos(a)*(.52 if i % 2 == 0 else .24)) for i, a in enumerate([k*pi/5 for k in range(10)])], .012, mat('#a6e34a', .95, noise=.12), (0, 0, .062), rot=(-pi/2, 0, 0), bev=0)
        for i in range(56):
            a = 2*pi*i/56; box((.1, .025, .012), (cos(a)*1.35, sin(a)*1.35, .012), CREAM, .004, (0, 0, a))

    def planks(side, holes=()):
        rows = 10; h = WH/rows
        for i in range(rows):
            z0 = i*h; spans = [(-H-.1, H+.1)]
            for (x0, x1, a, b) in holes:
                if z0+h*.5 > a and z0+h*.5 < b:
                    spans = [s for q in spans for s in ((q[0], min(q[1], x0)), (max(q[0], x1), q[1])) if s[1]-s[0] > .05]
            for (a, b) in spans:
                box((b-a-.01, .2, h-.018), ((a+b)/2, .1, z0+h/2), PLANK, .035, (0, R.uniform(-.004, .004), 0))
        # skirting
        for (a, b) in ([(-H, H)] if side != 'E' else [(-H, -.25), (1.45, H)]):
            box((b-a, .06, .16), ((a+b)/2, -.03, .08), DARK, .02)
    for s, holes in (('N', ()), ('E', ((-.22, 1.42, 0, 3.1),)), ('S', ((-1.75, -.05, 1.35, 3.2),)), ('W', ())):
        with at('wall'+s, s): planks(s, holes)
        with at('sill'+s, s, tag=False):   # stays when the wall is folded away
            for (a, b) in ([(-H-.1, H+.1)] if s != 'E' else [(-H-.1, -.22), (1.42, H+.1)]):
                box((b-a, .2, .14), ((a+b)/2, .1, .05), DARK, .03)
    for nm, x, y in (('postNE', 1, 1), ('postNW', -1, 1), ('postSE', 1, -1), ('postSW', -1, -1)):
        TAG[nm] = nm[4:]
        with thing(nm): box((.3, .3, WH+.12), (x*(H+.1), y*(H+.1), WH/2+.04), WOOD, .05)

# ---------- north wall
def fireplace():
    with at('fireplace', 'N'):
        W2, D, oh = 1.32, .62, 1.62
        rows = 5
        for side in (-1, 1):
            for i in range(rows):
                h = oh/rows
                w = .36
                box((w-.015, D, h-.02), (side*(W2-w/2+R.uniform(-.015, .015)), -D/2, h*(i+.5)), R.choice([STONE, STONE2, STONE]), .05, (0, 0, R.uniform(-.03, .03)))
        n = 7
        for i in range(n):  # arch stones
            x = -W2+(i+.5)*2*W2/n
            box((2*W2/n-.02, D+(.06 if i == 3 else 0), .36+(.08 if i == 3 else 0)), (x, -D/2, oh+.18), R.choice([STONE, STONE2]), .05)
        box((2*W2-.5, .06, oh+.1), (0, -.03, oh/2), mat('#231d30', .95), 0)
        for s in (-1, 1): box((.04, D, oh), (s*(W2-.37), -D/2, oh/2), mat('#2c253b', .95), 0)
        box((2*W2+.3, D+.5, .09), (0, -(D+.5)/2, .045), STONE2, .03)
        box((2*W2+.36, D+.22, .15), (0, -(D+.22)/2, oh+.45), WOOD, .04)
        # chimney breast
        z = oh+.55; k = 0
        while z < WH-.1:
            t = (z-oh-.5)/(WH-oh); w = W2*2-.5-t*.55; n = 4+(k % 2)
            for i in range(n):
                box((w/n-.02, .44, .3), (-w/2+(i+.5)*w/n, -.22, z+.14), R.choice([STONE, STONE2, STONE]), .05, (0, 0, R.uniform(-.03, .03)))
            z += .315; k += 1
        with thing('+k', (-.05, -.5, oh+.53)): bat((0, 0, .13), 0, 1.0)
        candle((-1.18, -.45, oh+.53)); candle((1.18, -.45, oh+.53), .19)
        # portrait of the witch's favourite toad
        with thing('+portrait', (0, -.5, 3.1), 0, rot=(rad(4), rad(5), 0)):
            box((.92, .07, 1.05), (0, 0, 0), HONEY, .03); box((.74, .05, .87), (0, -.03, 0), mat('#3b5a6b', .8, noise=.2), .01)
            blob([((0, 0, -.18), (.27, .07, .2)), ((0, -.02, .02), (.21, .08, .14)), ((-.12, -.02, .15), (.07, .06, .07)), ((.12, -.02, .15), (.07, .06, .07))], GREEN, (0, -.07, 0), voxel=.015)
            for s in (-1, 1): eye((s*.12, -.12, .17), .05)
            tube([(-.14, -.15, 0), (0, -.18, -.04), (.14, -.15, 0)], .012, BLACK)
            lathe([(0, 0), (.2, 0), (.19, .02), (.1, .03), (.05, .2), (0, .3)], (0, -.08, .2), PURPLE, scale=(1, .4, 1))
        cobweb((1.35, -.06, 3.9), .6)
    with at('cauldron', 'N', d=.82):
        prof = [(0, .3), (.3, .32), (.55, .45), (.68, .7), (.66, .95), (.57, 1.12), (.6, 1.17), (.67, 1.2), (.66, 1.25), (.58, 1.25), (.53, 1.16), (.5, 1.1), (0, 1.1)]
        lathe(prof, (0, 0, 0), mat('#33304a', .38, metal=.35, noise=.12), seg=64)
        for a in (.6, 2.55, 4.7): tube([(cos(a)*.42, sin(a)*.42, .45), (cos(a)*.55, sin(a)*.55, .2), (cos(a)*.6, sin(a)*.6, .05)], .055, IRON)
        for s in (-1, 1): torus(.12, .028, (s*.7, 0, .98), BRASS, (rad(90), 0, 0))
        # friendly face cast in the iron
        for s in (-1, 1): sph((.075, .03, .1), (s*.2, -.64, .86), SLIME)
        tube([(-.22, -.62, .66), (0, -.7, .57), (.22, -.62, .66)], .028, SLIME)
    with at('broth', 'N', d=.82):
        cyl(.54, .02, (0, 0, 1.13), mat('#4a8a78', .08, coat=1), bev=0)
    for i, (c, e) in enumerate((('#8a5fd0', .1), ('#e06ab0', .15), ('#e0a83a', .15), ('#8ee01e', .9))):
        with at(f'broth{i+1}', 'N', d=.82): cyl(.541, .022, (0, 0, 1.131), mat(c, .1, coat=1, emit=e), bev=0)
    with at('spoon', 'N', d=.82):
        tube([(-.12, .05, 1.1), (.2, -.05, 1.65), (.34, -.09, 1.95)], .032, HONEY); sph(.05, (.34, -.09, 1.95), HONEY)
    with at('ash', 'N', d=.62):
        for i in range(7): sph(R.uniform(.05, .09), (R.uniform(-.4, .4), R.uniform(-.1, .12), .1), mat('#3a3040', .95), seg=12)
        for i in range(6): sph(.03, (R.uniform(-.35, .35), R.uniform(-.16, .1), .15), mat('#ff4a12', emit=1.6), seg=10)
    with at('log', 'N', d=.7): log((0, 0, .2), .85)

def log(loc, L=.8, rz=0):
    with thing('+log', loc, rz):
        cyl(.13, L, (0, 0, 0), mat('#6b4632', .9, noise=.25), rot=(0, pi/2, 0), bev=.02)
        for s in (-1, 1):
            cyl(.115, .01, (s*L/2, 0, 0), mat('#dcb27c', .8), rot=(0, pi/2, 0), bev=0)
            torus(.07, .006, (s*(L/2+.006), 0, 0), mat('#a87848', .8), (0, pi/2, 0)); torus(.03, .006, (s*(L/2+.006), 0, 0), mat('#a87848', .8), (0, pi/2, 0))
        cyl(.05, .16, (.12, -.1, .08), mat('#6b4632', .9, noise=.25), rot=(rad(50), 0, 0)); 

def cobweb(loc, s=.5, flip=1):
    m = mat('#cfcbe0', .8)
    with thing('+web', loc, 0, s):
        rays = [0, .4, .8, 1.2, 1.57]
        for a in rays: tube([(0, 0, 0), (-flip*cos(a), 0, -sin(a))], .006, m, spline=False)
        for r in (.3, .5, .72, .92):
            for a, b in zip(rays, rays[1:]):
                p = lambda q, k: (-flip*cos(q)*r*k, 0, -sin(q)*r*k)
                tube([p(a, 1), p((a+b)/2, .86), p(b, 1)], .005, m)

def lectern():
    with thing('lectern', (-1.98, 2.42, 0), rad(12)):
        lathe([(0, 0), (.24, 0), (.24, .05), (.08, .12), (.06, .5), (.09, .55), (.06, .6), (.07, .95), (0, .95)], (0, 0, 0), WOOD)
        with thing('+top', (0, 0, 1.02), 0, rot=(rad(28), 0, 0)):
            box((.72, .52, .05), (0, 0, 0), WOOD, .02); box((.72, .04, .07), (0, -.26, .04), WOOD, .015)
            box((.62, .44, .03), (0, .01, .04), mat('#5b2a6e', .7), .01)
            for s in (-1, 1):
                box((.29, .4, .035), (s*.148, .01, .068), CREAM, .015, (0, s*-.07, 0))
                for i in range(5): box((.18-(i % 2)*.05, .012, .004), (s*.148, .13-i*.055, .092), mat('#9a7f6a', .9), 0, (0, s*-.07, 0))
            sph((.05, .05, .012), (.15, -.12, .09), SLIME)

BOTTLES = [  # left to right on the shelf: colour, symbol
    ('#e84a4a', 'heart'), ('#8d8aa6', None), ('#f2c230', 'bolt'), ('#3fa7e8', 'drop'), ('#5fc94f', 'star'), ('#b8723c', None), ('#a45be0', 'moon')]
def icon3d(kind, m, loc, s=.05):
    P = {
        'heart': [(sin(t)**3, (13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))/16) for t in [i*2*pi/28 for i in range(28)]],
        'bolt': [(.2, 1), (-.6, -.1), (-.05, -.1), (-.25, -1), (.6, .2), (.05, .2)],
        'drop': [(0, 1)]+[(.62*sin(t), -.35-.62*cos(t)) for t in [2.3-i*4.6/16 for i in range(17)]],
        'star': [(sin(k*pi/5)*(1.05 if k % 2 == 0 else .45), cos(k*pi/5)*(1.05 if k % 2 == 0 else .45)) for k in range(10)],
        'moon': [(.9*cos(t)+.1, .9*sin(t)) for t in [rad(50+i*260/18) for i in range(19)]]+[(.7*cos(t)+.42, .7*sin(t)) for t in [rad(290-i*220/18) for i in range(1, 18)]],
    }[kind]
    slab([(x*s, z*s) for x, z in P], .012, m, loc, bev=0)

SHELF_X, SHELF_Z = 2.1, 1.72
def shelf():
    with at('shelf', 'N', SHELF_X):
        w, d = 1.5, .46
        for s in (-1, 1): box((.09, d, 3.3), (s*w/2, -d/2, 1.65), WOOD, .025)
        box((w, .04, 3.25), (0, -.02, 1.65), mat('#3d2740', .8, wood=.15), 0)
        for z in (.12, .82, 1.32, SHELF_Z, 2.52, 3.28): box((w+(.14 if z > 3.2 else 0), d+(.06 if z > 3.2 else 0), .07), (0, -d/2, z), WOOD, .02)
        pumpkin((-.32, -.27, .155), .24, .25)
        for i, (c, h) in enumerate((('#7a3b8f', .5), ('#2f7f86', .44), ('#b5483c', .48))):
            box((.1, .28, h), (.3+i*.115, -.2, .155+h/2), mat(c, .7), .015, (0, 0 if i < 2 else -.12, 0)); box((.102, .01, .05), (.3+i*.115, -.342, .155+h*.75), BRASS, 0, (0, 0 if i < 2 else -.12, 0))
        # eyeball jar, dried mushrooms, a small stack of books
        lathe([(0, 0), (.15, 0), (.17, .04), (.17, .24), (.12, .3), (.12, .34), (0, .34)], (-.45, -.25, .86), mat('#bfe8df', .05, glass=.92)); cyl(.13, .05, (-.45, -.25, 1.21), HONEY)
        for p, l in (((-.5, -.27, .95), (-.4, -1, .2)), ((-.4, -.3, .97), (.3, -1, 0)), ((-.46, -.22, 1.06), (0, -1, .5))): eye(p, .055, l)
        for i, (c, a) in enumerate((('#c9853b', .1), ('#7a3b8f', -.08))): box((.38, .27, .08), (.02, -.24, .9+i*.085), mat(c, .7), .015, (0, 0, a))
        mushroom((.48, -.24, .86), .3, mat('#c4763f', .6)); mushroom((.36, -.3, .86), .19, mat('#c4763f', .6))
        for i, (c, h) in enumerate((('#caa24a', .5), ('#7a3b8f', .55), ('#7a3b8f', .55), ('#3d7a58', .46), ('#b5483c', .52), ('#2f7f86', .48))): box((.09, .3, h), (-.62+i*.1, -.2, 2.555+h/2), mat(c, .7), .015)
        sph(.17, (.32, -.24, 2.76), mat('#a9d8ff', .03, glass=.85, coat=1)); torus(.12, .035, (.32, -.24, 2.6), BRASS)
        candle((-.4, -.24, 3.315), .22)
        for s in (-1, 1): box((.62, .02, .36), (s*0, -d-.0, 1.07), DARK, 0) if 0 else None
    with at('drawer_shut', 'N', SHELF_X):
        box((1.38, .4, .4), (0, -.24, 1.52), HONEY, .025); drawer_face((0, -.45, 1.52))
    with at('drawer_open', 'N', SHELF_X):
        box((1.4, .02, .42), (0, -.05, 1.52), BLACK, 0)
        for s in (-1, 1): box((.04, .42, .34), (s*.67, -.4, 1.5), WOOD, .01)
        box((1.34, .42, .03), (0, -.4, 1.35), WOOD, .01); box((1.38, .06, .4), (0, -.64, 1.49), HONEY, .025); drawer_face((0, -.67, 1.49))
    with at('crankitem', 'N', SHELF_X): crank((-.12, -.42, 1.43), 1.25, (rad(-50), 0, rad(-20)))
    for i, (c, sym) in enumerate(BOTTLES):
        with at(f'bottle{i}', 'N', SHELF_X):
            x = -.57+i*.19; y = -.25; z = SHELF_Z+.035; g = mat(c, .08, glass=.35, coat=1, sss=.1); L = (x, y, z)
            pr = [[(0, 0), (.075, 0), (.085, .03), (.085, .2), (.03, .3), (.03, .4), (.04, .41), (0, .41)],
                  [(0, 0), (.05, 0), (.088, .07), (.088, .13), (.03, .24), (.028, .42), (.038, .43), (0, .43)],
                  [(0, 0), (.082, 0), (.082, .02), (.05, .2), (.03, .27), (.03, .36), (.04, .37), (0, .37)]][i % 3]
            lathe(pr, L, g); cyl(.03, .06, (x, y, z+pr[-1][1]+.02), HONEY)
            if sym: sph((.062, .02, .062), (x, y-.075, z+.105), CREAM); icon3d(sym, mat('#3a2350', .6), (x, y-.09, z+.105), .042)

def drawer_face(loc):
    x, y, z = loc; sph((.13, .06, .1), (x, y, z), GREEN)
    for s in (-1, 1): eye((x+s*.07, y-.02, z+.1), .042)
    tube([(x-.09, y-.05, z), (x, y-.065, z-.03), (x+.09, y-.05, z)], .008, BLACK)

# ---------- east wall
DX = .6
def door():
    with at('doorframe', 'E', DX):
        for s in (-1, 1): box((.2, .34, 3.05), (s*.86, .02, 1.52), WOOD, .05)
        box((2.1, .4, .26), (0, .02, 3.16), WOOD, .06, (0, rad(-1.5), 0))
        with thing('+k', (0, -.2, 3.3)): bat((0, 0, .1), 0, 1.15)
    def leaf():
        for i in range(5): box((.292, .12, 2.96), (-.6+i*.3, .0, 1.5), mat('#7d4f86', .6, wood=.2), .03)
        for z in (.45, 2.6): box((1.35, .05, .13), (0, -.075, z), IRON, .02); [sph(.03, (-.55+i*.275, -.1, z), IRON, seg=12) for i in range(5)]
        skin = mat('#8a5a94', .6, noise=.1)
        blob([((0, -.1, 1.7), (.15, .16, .17)), ((0, -.26, 1.56), (.2, .2, .17)), ((-.16, -.2, 1.5), (.1, .11, .09)), ((.16, -.2, 1.5), (.1, .11, .09))], skin, voxel=.02)
        for s in (-1, 1):
            sph((.04, .03, .03), (s*.1, -.4, 1.44), BLACK)
            blob(limb((s*.13, -.12, 2.16), (s*.5, -.12, 2.23+.02*s), .075, .05), mat('#6f9a3e', .95, noise=.25), voxel=.018, smooth=3)
    with at('door', 'E', DX): leaf(); torus(.1, .025, (.52, -.12, 1.28), BRASS, (rad(90), 0, 0))
    lid = mat('#7a4c86', .6)
    def face(kind):
        for s in (-1, 1):
            p = (s*.28, -.06, 1.92)
            if kind == 'yuck':
                for a in (.8, -.8): box((.26, .03, .045), (s*.28, -.11, 1.92), BLACK, .01, (0, a, 0))
            else: eye(p, .17, (0, -1, -.1) if kind == 'awake' else (.0, -1, -.5), .28 if kind == 'awake' else .66, lid, .48)
        if kind == 'sleepy': tube([(-.3, -.1, 1.14), (-.1, -.12, 1.1), (.1, -.12, 1.12), (.3, -.1, 1.18)], .03, BLACK)
        if kind == 'awake':
            sph((.3, .05, .13), (0, -.07, 1.12), BLACK); box((.12, .04, .08), (-.08, -.11, 1.21), WHITE, .015); box((.1, .04, .07), (.1, -.11, 1.03), WHITE, .015)
        if kind == 'yuck':
            sph((.24, .05, .17), (0, -.07, 1.08), BLACK); blob(limb((0, -.1, 1.02), (.03, -.2, .74), .09, .08), PINK, voxel=.02)
    for k in ('sleepy', 'awake', 'yuck'):
        with at('face_'+k, 'E', DX): face(k)
    with at('mat', 'E', DX, tag=False):
        box((1.3, .75, .03), (0, -.62, .02), mat('#5f8f4a', .95, noise=.2), .012); box((1.12, .57, .032), (0, -.62, .023), mat('#89b65a', .95, noise=.2), .01)
    with at('pumpdoor', 'E', 1.95, .4, tag=False): pumpkin((0, 0, 0), .27, -.2)

STRIPES = ['drop', 'heart', 'star', 'moon', 'bolt']   # top to bottom: the order for the bottles
COL = {s: c for c, s in BOTTLES if s}
def pegs():
    with at('pegs', 'E', -1.75):
        box((1.7, .07, .2), (0, -.035, 2.95), WOOD, .03)
        for x in (-.6, .1, .68): cyl(.028, .2, (x, -.13, 2.94), BRASS, rot=(rad(80), 0, 0)); sph(.045, (x, -.235, 2.955), BRASS)
        # stripy stocking, two hand spans long so the stripes read well
        x = .1; zt = 2.86; h = .27
        for i, s in enumerate(STRIPES):
            m = mat(COL[s], .9, noise=.08)
            lathe([(0, 0), (.15, 0), (.163, .03), (.163, h-.03), (.15, h), (0, h)], (x, -.2, zt-(i+1)*h), m, scale=(1, .55, 1))
            sph((.105, .02, .1), (x, -.29, zt-(i+.5)*h), CREAM); icon3d(s, mat('#3a2350', .6), (x, -.307, zt-(i+.5)*h), .075)
        z = zt-5*h
        blob(limb((x, -.2, z), (x, -.2, z-.12), .13, .14, 3)+limb((x, -.2, z-.14), (x-.3, -.22, z-.2), .13, .11), mat('#3a3350', .9), voxel=.02)
        torus(.15, .03, (x, -.2, zt), CREAM); tube([(x, -.2, zt), (x, -.23, 2.98)], .012, CREAM, spline=False)
        # broom
        tube([(.68, -.2, .55), (.7, -.2, 1.6), (.66, -.2, 2.92)], .035, HONEY)
        for i in range(26):
            a = i*2.4; r = .12*math.sqrt(i/26); tube([(.68+r*.3*cos(a), -.2+r*.3*sin(a), .62), (.68+r*1.2*cos(a), -.2+r*.9*sin(a), .35), (.68+r*1.7*cos(a), -.2+r*1.1*sin(a), .06)], .018, ROPE)
        torus(.065, .02, (.68, -.2, .6), PURPLE); torus(.075, .02, (.68, -.2, .55), PURPLE)
        hat((-.6, -.24, 2.72), .5)
    with at('feather', 'E', -1.75): feather((-.6, -.42, 2.83), 1, (rad(-10), rad(38), 0))

def hat(loc, s=1, m=None, rot=(0, 0, 0)):
    m = m or mat('#4a2f86', .75, noise=.1)
    with thing('+hat', loc, 0, s, rot=rot):
        lathe([(0, .02), (.62, -.03), (.66, 0), (.62, .035), (.36, .07), (0, .07)], (0, 0, 0), m)
        blob(limb((0, 0, .08), (0, 0, .5), .33, .22, 8)+limb((0, 0, .5), (.12, 0, .85), .21, .12, 8)+limb((.12, 0, .85), (.38, 0, .98), .11, .05, 7), m, voxel=.025, smooth=8)
        lathe([(.34, .06), (.355, .08), (.34, .19), (.325, .2), (.3, .12)], (0, 0, 0), mat('#ff9a3c', .7))
        for a, b, c, d in ((-.08, 0, .025, .15), (.08, 0, .025, .15), (0, .065, .18, .025), (0, -.065, .18, .025)): box((c, .025, d), (a, -.355, .13+b), BRASS, .005)

def feather(loc, s=1, rot=(0, 0, 0)):
    with thing('+f', loc, 0, s, rot=rot):
        m = mat('#3bb6d8', .7); pts = [(.0, .02), (.07, .1), (.09, .25), (.06, .42), (0, .52), (-.06, .42), (-.09, .25), (-.03, .22), (-.075, .12)]
        slab(pts, .016, m, (0, 0, 0), bev=.006); slab([(x*.55, z*.8+.07) for x, z in pts], .022, mat('#9fe8f5', .7), (0, .003, 0), bev=.004)
        tube([(0, -.008, -.12), (0, -.02, .2), (0, -.008, .48)], .009, CREAM)

def chest():
    P = mat('#3f8f86', .55, wood=.12); w, d, h = 1.3, .8, .62
    loc = dict(side='E', x=-1.75, d=.5, tag=False)
    with at('chest', **loc):
        box((w, d, h), (0, 0, h/2+.03), P, .04)
        for s in (-1, 1): box((.09, d+.04, h+.03), (s*(w/2-.06), 0, h/2+.03), BRASS, .015)
        box((w+.05, d+.05, .07), (0, 0, .05), WOOD, .02)
        for i in (-1, 0, 1):
            box((.27, .03, .5), (i*.34, -d/2-.01, .35), HONEY, .03)
            lathe([(0, 0), (.095, 0), (.105, .01), (.105, .03), (.09, .035), (0, .03)], (i*.34, -d/2-.02, .47), CREAM, rot=(rad(90), 0, 0))
            box((.17, .04, .21), (i*.34, -d/2-.02, .23), BRASS, .015); box((.135, .045, .17), (i*.34, -d/2-.024, .23), WHITE, .01)
    def lid():
        n = 7
        for i in range(n):
            a = pi*(i+.5)/n
            box((w, .02+d*pi/2/n*1.02, .07), (0, -cos(a)*(d/2-.03), sin(a)*.27), P, .015, (-(a-pi/2)*.82, 0, 0))
        for s in (-1, 0, 1):
            tube([(s*(w/2-.06), -cos(pi*k/10)*(d/2+.01), sin(pi*k/10)*.312) for k in range(11)], .032, BRASS)
        for s in (-1, 1): box((.05, d-.1, .22), (s*(w/2-.03), 0, .1), P, .02)
        with thing('+m', (0, -d/2-.03, .06)): sph((.07, .04, .07), (0, 0, 0), BRASS)
    with at('chest_shut', **loc):
        with thing('+lid', (0, 0, h+.03)): lid()
    with at('chest_open', **loc):
        with thing('+lid', (0, .38, h+.05), 0, rot=(rad(-46), 0, 0)):
            with thing('+lid2', (0, -.38, 0)): lid()
        box((w-.12, d-.1, .02), (0, 0, h+.028), mat('#2a1d35', 1), 0)
        blob([((x, y, h+.02), (.2, .16, .06)) for x in (-.4, -.1, .2, .42) for y in (-.18, .15)], mat('#8a5fc0', .95, noise=.1), voxel=.025)
    with at('bellows', **loc): bellows((-.28, -.05, h+.16), .95, (rad(35), 0, rad(18)))
    with at('halfA', **loc):
        with thing('+pa', (.36, -.1, h+.19), 0, rot=(rad(-35), 0, rad(-10))): paper()

def paper():
    slab([(-.14, -.2), (.1, -.2), (.06, -.12), (.13, -.03), (.07, .06), (.12, .13), (.08, .2), (-.14, .2)], .012, CREAM, bev=0)
    for z in (.1, .02, -.06): box((.13, .004, .012), (-.04, -.015, z), mat('#e07a3a', .9), 0, (0, .15, 0))

def bellows(loc, s=1, rot=(0, 0, 0)):
    with thing('+bel', loc, 0, s, rot=rot):
        o = [(.24*sin(t)*(1-.25*cos(t)), -.28*cos(t)+.02) for t in [2*pi*i/28 for i in range(28)]]
        slab(o, .045, HONEY, (0, .09, 0)); slab(o, .045, HONEY, (0, -.05, 0))
        for k in range(3): slab([(x*.92, z*.92) for x, z in o], .02, mat('#c8456a', .7), (0, .05-k*.03, 0), bev=.008)
        cyl(.055, .2, (0, .01, -.36), BRASS, r2=.025, rot=(pi, 0, 0))
        for y in (.07, -.075): tube([(0, y, .28), (0, y*1.3, .4), (0, y*1.8, .52)], .032, HONEY)
        slab([(sin(a)*(.1 if i % 2 == 0 else .045), cos(a)*(.1 if i % 2 == 0 else .045)) for i, a in enumerate([k*pi/5 for k in range(10)])], .015, BRASS, (0, -.095, .03), bev=.003)

def basket():
    loc = dict(side='E', x=2.55, d=.55, tag=False)
    with at('basket', **loc):
        lathe([(0, .02), (.3, .02), (.36, .1), (.42, .4), (.4, .41), (.33, .1), (0, .08)], (0, 0, 0), mat('#b98442', .8, noise=.25))
        for k in range(5): torus(.325+k*.02, .035, (0, 0, .07+k*.08), mat(['#c99350', '#a8763a'][k % 2], .85))
        torus(.42, .045, (0, 0, .42), mat('#8f6230', .85))
        torus(.36, .03, (0, .1, .42), mat('#8f6230', .85), (rad(80), 0, 0), 0, pi)
    with at('blanket', **loc):
        blob([((0, -.02, .5), (.37, .34, .14)), ((-.2, .1, .53), (.18, .18, .12)), ((.22, -.05, .54), (.17, .2, .11)), ((0, -.36, .38), (.2, .08, .16)), ((.12, -.38, .28), (.12, .06, .13))], mat('#d8577f', .95, noise=.12), voxel=.025)
        for i in range(9):
            a = i*2.4; r = .3*math.sqrt((i+.5)/9); sph((.045, .045, .02), (cos(a)*r, sin(a)*r-.02, .64-r*r*.45), CREAM)
    with at('blanket_off', **loc):
        blob([((.0, -.55, .06), (.36, .16, .06)), ((-.22, -.5, .09), (.16, .15, .09)), ((.18, -.6, .08), (.18, .13, .08))], mat('#d8577f', .95, noise=.12), voxel=.025)
        for x, y in ((-.05, -.57), (.12, -.53), (-.25, -.5), (.27, -.62)): sph((.045, .045, .02), (x, y, .14), CREAM)
    with at('logitem', **loc): log((0, -.02, .42), .62, rad(25))
    with at('twigs', **loc):
        for i in range(8): tube([(R.uniform(-.2, .2), R.uniform(-.2, .2), .1), (R.uniform(-.22, .22), R.uniform(-.2, .2), .34)], .016, mat('#5e3f2c', .9), spline=False)

# ---------- south wall
def window():
    with at('window', 'S', -.9):
        for s in (-1, 1): box((.13, .3, 2.0), (s*.88, 0, 2.27), WOOD, .04)
        box((2.05, .46, .12), (0, -.06, 1.3), WOOD, .04); box((2.0, .32, .16), (0, 0, 3.26), WOOD, .05)
        tube([(-1.12, -.24, 3.42), (0, -.24, 3.44), (1.12, -.24, 3.42)], .03, BRASS)
        for s in (-1, 1):
            sph(.06, (s*1.14, -.24, 3.42), BRASS)
            for i in range(5):
                x = s*(.98-i*.075); tube([(x, -.22-(i % 2)*.05, 3.42), (x+s*.02, -.23-(i % 2)*.05, 2.5), (x+s*.1*(1-i*.1), -.2-(i % 2)*.05, 1.62)], .062, mat('#7a4bb8', .9, noise=.1))
            torus(.13, .025, (s*.86, -.24, 2.2), BRASS, (0, 0, 0))
        with thing('+k', (.3, -.27, 3.42)): bat((0, 0, .15), 0, 1.1)
    with at('pane', 'S', -.9):
        box((1.62, .02, 1.75), (0, .08, 2.27), mat('#2a4478', .55), 0)
        box((.05, .06, 1.78), (0, .03, 2.27), WOOD, .015) if 0 else None

BOX_LOC = dict(side='S', x=-1.0, d=.5, tag=False)
def desk():
    with at('desk', **BOX_LOC):
        box((2.0, .86, .09), (0, 0, .86), HONEY, .03)
        for x in (-.88, .88):
            for y in (-.33, .33): lathe([(0, 0), (.045, 0), (.06, .1), (.045, .2), (.07, .6), (.05, .8), (0, .8)], (x, y, 0), WOOD)
        box((1.7, .05, .18), (0, -.33, .72), WOOD, .02)
        candle((.78, .16, .905), .3)
        lathe([(0, 0), (.07, 0), (.09, .06), (.04, .12), (.05, .13), (0, .13)], (-.78, .15, .905), mat('#33304a', .3)); feather((-.77, .13, 1.08), .75, (0, rad(-20), 0)) if 0 else None
        box((.32, .24, .05), (-.76, -.18, .93), mat('#7a3b8f', .7), .012, (0, 0, .3)); box((.28, .2, .045), (-.75, -.17, .975), mat('#2f7f86', .7), .012, (0, 0, -.1))
    P = mat('#5a3aa0', .5, noise=.08)
    with at('starbox', **BOX_LOC):
        box((.86, .66, .3), (0, -.02, 1.055), P, .03)
        for x in (-1, 1):
            for y in (-1, 1): box((.09, .09, .32), (x*.4, -.02+y*.3, 1.055), BRASS, .02)
    def lid():
        box((.9, .7, .07), (0, 0, .035), P, .025)
        box((.62, .56, .02), (0, 0, .075), mat('#1e1848', .5), .01)
        for i in range(3):
            for j in range(3): sph((.045, .045, .03), ((i-1)*.2, (1-j)*.18, .085), BRASS)
    with at('starlid', **BOX_LOC):
        with thing('+l', (0, -.02, 1.205)): lid()
    with at('starlid_open', **BOX_LOC):
        with thing('+l', (0, .37, 1.52), 0, rot=(rad(100), 0, 0)): lid()
        box((.78, .58, .02), (0, -.02, 1.2), mat('#2a1d35', 1), 0)
        blob([((x, y-.02, 1.2), (.17, .14, .05)) for x in (-.22, 0, .22) for y in (-.13, .13)], mat('#e8c45a', .9, noise=.08), voxel=.02)
    with at('bean', **BOX_LOC):
        with thing('+tilt', (0, 0, 1.31), 0, rot=(rad(-52), 0, 0)): bean((0, -.03, 0), 1.0)

def bean(loc, s=1):
    with thing('+bean', loc, 0, s, rot=(0, 0, rad(20))):
        blob([((-.12, 0, .02), (.1, .09, .1)), ((0, 0, .055), (.1, .085, .09)), ((.12, 0, .02), (.1, .09, .1))], mat('#cfe8ff', .2, coat=1, emit=.35), voxel=.012, smooth=14)
        for s2 in (-1, 1): eye((s2*.05, -.085, .07), .026)
        tube([(-.03, -.09, .025), (0, -.095, .012), (.03, -.09, .025)], .005, BLACK)

CLOCK_Z = 2.35
def clock():
    with at('clock', 'S', 2.12, .3):
        C = mat('#3d7a70', .55, wood=.14)
        box((1.0, .55, .3), (0, 0, .15), C, .04); box((.78, .44, 1.35), (0, 0, .95), C, .04)
        box((.5, .02, 1.0), (0, -.23, .95), mat('#1c1630', .4), .01); box((.6, .03, .05), (0, -.235, 1.47), BRASS, .01); box((.6, .03, .05), (0, -.235, .43), BRASS, .01)
        tube([(0, -.25, 1.42), (0, -.25, .75)], .012, BRASS, spline=False); cyl(.13, .03, (0, -.26, .7), BRASS, rot=(rad(90), 0, 0))
        box((1.06, .56, 1.5), (0, 0, 2.38), C, .06)
        for s in (-1, 1): lathe([(0, 0), (.05, 0), (.06, .1), (.04, .2), (.04, 1.0), (.06, 1.1), (.05, 1.2), (0, 1.2)], (s*.5, -.27, 1.75), HONEY)
        lathe([(0, 0), (.44, 0), (.44, .03), (.4, .05), (.385, .03), (0, .03)], (0, -.28, CLOCK_Z), BRASS, rot=(rad(90), 0, 0), seg=64)
        cyl(.39, .02, (0, -.315, CLOCK_Z), mat('#fbf0d2', .5), rot=(rad(90), 0, 0), bev=0, seg=64)
        for i in range(12):
            a = i*pi/6; big = i % 3 == 0; r = .335
            box((.028 if big else .016, .012, .075 if big else .045), (sin(a)*r, -.33, CLOCK_Z+cos(a)*r), BLACK, 0, (0, a, 0))
        hat((0, 0, 3.16), .78)
    with at('hatch_shut', 'S', 2.12, .3): box((.5, .03, .3), (0, -.29, 1.83), HONEY, .02); sph(.03, (.18, -.32, 1.83), BRASS)
    with at('hatch_open', 'S', 2.12, .3):
        box((.48, .03, .28), (0, -.275, 1.83), BLACK, .01); box((.04, .3, .3), (-.27, -.42, 1.83), HONEY, .015)
        box((.44, .36, .04), (0, -.42, 1.7), WOOD, .015)
        mouse((-.12, -.42, 1.72), .8)
    with at('cheese', 'S', 2.12, .3): cheese((.1, -.5, 1.725), .8)

def mouse(loc, s=1):
    with thing('+mouse', loc, rad(15), s):
        m = mat('#b8b4cc', .8); blob([((0, 0, .09), (.09, .1, .1)), ((0, -.04, .2), (.075, .08, .07)), ((0, -.11, .185), (.035, .05, .035))], m, voxel=.01, smooth=6)
        for k in (-1, 1): sph((.055, .02, .055), (k*.075, -.02, .28), m); sph((.038, .012, .038), (k*.075, -.036, .28), PINK); sph(.014, (k*.032, -.1, .225), PUPIL)
        sph(.016, (0, -.165, .19), PINK)

def cheese(loc, s=1):
    with thing('+ch', loc, rad(-25), s):
        def f(bm):
            v = [bm.verts.new(p) for p in ((-.16, .1, 0), (.16, .1, 0), (0, -.2, 0), (-.16, .1, .17), (.16, .1, .17), (0, -.2, .17))]
            for q in ((2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)): bm.faces.new([v[i] for i in q])
        from kit import _bm, _add
        bevel(_add(_bm(f), mat('#ffd24a', .5, sss=.2), (0, 0, 0), smooth=True), .02)
        for p, r in (((.09, -.04, .1), .035), ((.05, -.12, .06), .022), ((-.08, -.05, .11), .03), ((-.03, -.02, .17), .035), ((.05, .05, .17), .028)): sph(r, p, mat('#d99a22', .7))
        sph((.06, .05, .02), (.02, -.09, .17), SLIME); sph((.018, .018, .05), (.05, -.13, .14), SLIME)

# ---------- west wall
def kitchen():
    G = mat('#4a7f9a', .55, wood=.12)
    with at('counter', 'W', 1.72, .42, tag=False):
        box((2.6, .78, .82), (0, 0, .43), G, .03); box((2.72, .88, .1), (0, 0, .9), STONE, .035)
        for i in range(4): box((.58, .03, .62), (-.96+i*.64, -.395, .45), mat('#5b93ae', .55, wood=.1), .02); sph(.03, (-.96+i*.64+(.2 if i % 2 == 0 else -.2), -.43, .6), BRASS)
        # bucket
        lathe([(0, 0), (.26, 0), (.31, .36), (.29, .36), (.25, .05), (0, .05)], (-.45, -.05, .95), mat('#a8713f', .7, wood=.2)); torus(.285, .022, (-.45, -.05, 1.12), IRON); torus(.305, .022, (-.45, -.05, 1.27), IRON)
        for i in range(9): box((.1, .1, .08), (-.45+R.uniform(-.17, .17), -.05+R.uniform(-.17, .17), 1.19), mat('#cfefff', .05, glass=.6, coat=1), .015, (R.random(), R.random(), R.random()))
        candle((.98, .08, .95), .24)
        lathe([(0, 0), (.1, 0), (.08, .04), (.15, .18), (.16, .22), (.13, .22), (.08, .08), (0, .07)], (.42, -.08, .95), STONE2); tube([(.42, -.06, 1.05), (.52, -.02, 1.3)], .03, STONE2, spline=False)
        lathe([(0, 0), (.13, 0), (.16, .1), (.13, .22), (.07, .26), (0, .26)], (-1.05, .08, .95), mat('#c8456a', .3, coat=.6)); tube([(-1.17, .08, 1.13), (-1.28, .08, 1.12), (-1.2, .08, 1.0)], .022, mat('#c8456a', .3, coat=.6)); tube([(-.93, .08, 1.03), (-.82, .08, 1.08), (-.78, .08, 1.18)], .025, mat('#c8456a', .3, coat=.6)); sph(.03, (-1.05, .08, 1.23), BRASS)
    with at('cupboard', 'W', 1.72, .24):
        w, h, d, z = 1.7, 1.12, .44, 2.55
        for s in (-1, 1): box((.07, d, h), (s*w/2, 0, z), G, .02); box((w+.12, d+.06, .07), (0, 0, z+s*h/2), WOOD, .02)
        box((w, .03, h), (0, .2, z), mat('#33304a', .9), 0)
        with thing('+k', (-.45, -.02, 3.18)): bat((0, 0, .12), 0, 1.15)
        for x, r in ((.35, .1), (.6, .08)): lathe([(0, 0), (r, 0), (r*1.2, r), (r*.8, r*2), (r*.8, r*2.2), (0, r*2.2)], (x, 0, 3.145), mat('#e0a24a', .5) if x < .5 else TEAL)
        # rail with ladle and herbs
        tube([(-.8, .05, 1.72), (.85, .05, 1.72)], .02, BRASS, spline=False)
        for x in (-.62, .1, .6):
            for i in range(9): a = i*2.4; sph((.03, .03, .07), (x+.05*cos(a), .0+.04*sin(a), 1.58-.025*i), R.choice([LEAF, GREEN]), rot=(.3*cos(a), .3*sin(a), 0), seg=12)
        tube([(-.25, .02, 1.72), (-.25, 0, 1.4)], .014, IRON, spline=False); lathe([(0, 0), (.06, .02), (.075, .07), (0, .07)], (-.25, 0, 1.3), IRON)
    D = mat('#5b93ae', .55, wood=.1)
    with at('cup_shut', 'W', 1.72, .24):
        for s in (-1, 1): box((.82, .05, 1.0), (s*.415, -.235, 2.55), D, .025); box((.58, .02, .76), (s*.415, -.262, 2.55), G, .015)
        sph(.035, (.09, -.28, 2.6), BRASS)
        lathe([(0, 0), (.085, 0), (.085, .02), (0, .02)], (0, -.265, 2.38), BRASS, rot=(rad(90), 0, 0), scale=(1, 1.3, 1)); sph((.022, .01, .022), (0, -.29, 2.4), BLACK); box((.02, .012, .06), (0, -.287, 2.36), BLACK, 0)
    with at('cup_open', 'W', 1.72, .24):
        for s in (-1, 1):
            with thing('+d', (s*.83, -.23, 2.55), s*rad(112)): box((.8, .05, 1.0), (-s*.4, 0, 0), D, .025); box((.58, .02, .76), (-s*.4, -.03, 0), G, .015)
        box((1.6, .38, .04), (0, 0, 2.62), WOOD, .01)
        lathe([(0, 0), (.12, 0), (.24, .05), (.23, .065), (0, .03)], (-.3, -.05, 2.06), CREAM)
        for x, c in ((-.5, '#c8456a'), (-.22, '#e0a24a'), (.5, '#6b3fa0')): lathe([(0, 0), (.1, 0), (.12, .1), (.11, .2), (.08, .24), (0, .24)], (x, .03, 2.64), mat(c, .4, coat=.4))
    with at('cauli', 'W', 1.72, .24): cauli((-.3, -.06, 2.13), .95)
    with at('longhand', 'W', 1.72, .24): clockhand((.3, -.1, 2.13), 1.0, (rad(-8), rad(14), 0))
    with at('ice', 'W', 1.72, .42, tag=False): ice((-.45, -.05, 1.36), 1, (0, 0, .3))

def ice(loc, s=1, rot=(0, 0, 0)):
    with thing('+ice', loc, 0, s, rot=rot):
        box((.32, .26, .26), (0, 0, 0), mat('#c4ecff', .06, glass=.88, emit=.12), .04); key((0, 0, -.01), .8, (0, rad(60), 0))

def key(loc, s=1, rot=(0, 0, 0)):
    with thing('+key', loc, 0, s, rot=rot):
        torus(.055, .017, (0, 0, .1), BRASS, (rad(90), 0, 0)); cyl(.014, .2, (0, 0, -.05), BRASS, bev=0)
        for z in (-.13, -.09): box((.055, .02, .022), (.03, 0, z), BRASS, .003)

def cauli(loc, s=1):
    with thing('+c', loc, 0, s):
        W = mat('#fdf3dc', .8, sss=.2)
        pts = []
        for i in range(34):
            t = (i+.5)/34; ph = math.acos(1-t*1.15); a = i*2.39996
            pts.append(((.17*sin(ph)*cos(a), .17*sin(ph)*sin(a), .13+.13*cos(ph)), .052))
        blob(pts+[((0, 0, .1), .13)], W, voxel=.011, smooth=2)
        for i in range(7):
            a = i*2*pi/7; sph((.1, .02, .13), (cos(a)*.19, sin(a)*.19, .1), GREEN, rot=(0, rad(28), 0) if 0 else (rad(-22)*sin(a), rad(22)*cos(a), a+pi/2))
        cyl(.05, .06, (0, 0, 0), GREEN)

def clockhand(loc, s=1, rot=(0, 0, 0)):
    with thing('+h', loc, 0, s, rot=rot):
        slab([(-.02, -.06), (.02, -.06), (.03, .1), (.012, .24), (.045, .27), (0, .4), (-.045, .27), (-.012, .24), (-.03, .1)], .018, BRASS, bev=.004); torus(.03, .012, (0, -.01, 0), RED, (rad(90), 0, 0))

TOADS = ['#e84a4a', '#ff9a3c', '#f2d230', '#5fc94f', '#3fa7e8', '#a45be0']   # C D E F G A
def toad(c, s=1, rz=0, loc=(0, 0, 0)):
    m = mat(c, .45, coat=.35, sss=.08); belly = mat('#fff0c8', .6)
    with thing('+toad', loc, rz, s):
        blob([((0, .02, .15), (.2, .18, .15)), ((0, -.03, .27), (.165, .15, .1)), ((-.1, -.02, .355), .062), ((.1, -.02, .355), .062),
              ((-.18, .05, .08), (.08, .12, .08)), ((.18, .05, .08), (.08, .12, .08)), ((-.13, -.16, .025), (.06, .08, .025)), ((.13, -.16, .025), (.06, .08, .025)),
              ((-.12, -.13, .09), (.035, .035, .07)), ((.12, -.13, .09), (.035, .035, .07))], m, voxel=.014, smooth=7)
        sph((.13, .09, .1), (0, -.095, .14), belly)
        for k in (-1, 1): eye((k*.1, -.055, .37), .05, (0, -1, .1), .35, m)
        tube([(-.125, -.13, .275), (-.06, -.178, .25), (.06, -.178, .25), (.125, -.13, .275)], .009, BLACK)
        for x, y, z in ((-.13, .1, .27), (.12, .11, .26), (.03, .13, .31), (-.03, .17, .24)): sph(.022, (x, y, z), belly, seg=12)
        for k in (-1, 1): slab([(0, 0), (k*.06, .035), (k*.06, -.035)], .025, PURPLE, (0, -.18, .19), bev=.006)
        sph(.016, (0, -.195, .19), BRASS)

TT = dict(side='W', x=-1.3, d=.45)
def tpos(i): return ((i % 3-1)*.58, .17-.42*(i//3), 1.12-.3*(i//3))
def music():
    with at('toadstand', tag=False, **TT):
        box((1.86, .84, .42), (0, 0, .25), WOOD, .03); box((1.92, .46, .08), (0, -.21, .78), HONEY, .025); box((1.92, .46, .08), (0, .19, 1.08), HONEY, .025)
        box((1.86, .4, .3), (0, .2, .9), DARK, .02); box((1.86, .8, .34), (0, 0, .59), DARK, .02)
        for i in range(6): x, y, z = tpos(i); cyl(.21, .035, (x, y, z+.012), mat(TOADS[i], .8), bev=.012)
    with at('tdrawer_shut', tag=False, **TT):
        box((1.1, .05, .32), (0, -.42, .28), HONEY, .025); sph(.04, (0, -.47, .28), BRASS)
        for s in (-1, 1): box((.3, .05, .32), (s*.74, -.42, .28), HONEY, .025)
    with at('tdrawer_open', tag=False, **TT):
        for s in (-1, 1): box((.3, .05, .32), (s*.74, -.42, .28), HONEY, .025); box((.03, .42, .26), (s*.52, -.6, .27), WOOD, .01)
        box((1.06, .02, .3), (0, -.43, .28), BLACK, 0); box((1.05, .42, .03), (0, -.6, .15), mat('#8a5fc0', .9), .01)
        box((1.1, .05, .32), (0, -.82, .28), HONEY, .025); sph(.04, (0, -.87, .28), BRASS)
    with at('stinkcap', tag=False, **TT): stinkcap((0, -.6, .17), .95)
    for i in range(6):
        with at(f'toad{i}', tag=False, **TT): x, y, z = tpos(i); toad(TOADS[i], 1.02, (1-i % 3)*rad(8), (x, y, z+.03))
    with at('musicbox', 'W', -1.3, .2):
        box((1.25, .4, .07), (0, 0, 1.98), WOOD, .025)
        for s in (-1, 1): slab([(0, 0), (0, -.25), (.03, -.25), (.28, 0)], .05, WOOD, (s*.48+.025, .19, 1.95), rot=(0, 0, rad(-90)), bev=.01)
        box((.86, .34, .42), (0, 0, 2.23), mat('#b5386a', .45, coat=.4), .035); box((.92, .38, .06), (0, 0, 2.04), BRASS, .02); box((.92, .38, .06), (0, 0, 2.45), BRASS, .02)
        for i in range(6): cyl(.065, .02, ((i % 3-1)*.24, -.175, 2.33-.18*(i//3)), BRASS, rot=(rad(90), 0, 0), bev=.006); sph((.05, .022, .05), ((i % 3-1)*.24, -.188, 2.33-.18*(i//3)), mat(TOADS[i], .1, coat=1))
        cyl(.035, .05, (.46, 0, 2.25), BRASS, rot=(0, rad(90), 0))
        # dancer: tiny witch hat on a star
        cyl(.012, .16, (0, 0, 2.55), BRASS, bev=0); hat((0, 0, 2.63), .22, PURPLE)
    with at('crank', 'W', -1.3, .2): crank((.5, 0, 2.25))
    with at('pumpmusic', 'W', -.02, .38, tag=False): pumpkin((0, 0, 0), .24, .3)

def crank(loc, s=1, rot=(0, 0, 0)):
    with thing('+cr', loc, 0, s, rot=rot):
        cyl(.02, .1, (.03, 0, 0), BRASS, rot=(0, rad(90), 0)); box((.03, .035, .2), (.08, 0, .08), BRASS, .01); cyl(.018, .1, (.13, 0, .165), BRASS, rot=(0, rad(90), 0)); sph((.055, .04, .04), (.19, 0, .165), RED)

def stinkcap(loc, s=1):
    with thing('+sc', loc, 0, s):
        lathe([(0, 0), (.08, 0), (.06, .1), (.065, .18), (0, .18)], (0, 0, 0), CREAM)
        lathe([(0, .13), (.17, .13), (.2, .16), (.18, .24), (.1, .31), (0, .33)], (0, 0, 0), mat('#8fae2e', .4, coat=.4))
        for a, r, z in ((0, .16, .25), (1.6, .15, .26), (3, .17, .23), (4.4, .1, .31), (5.4, .165, .24)): sph((.03, .03, .018), (cos(a)*r, sin(a)*r, z), mat('#e9f59a', .4))
        for k in (-1, 1): eye((k*.028, -.065, .1), .02)

# ---------- the two sleepyheads
def witch(kind):
    skin = mat('#f3b99a', .55, sss=.25); dress = mat('#51307f', .8, noise=.1); hair = mat('#e8752c', .85, noise=.15)
    with thing('witch_'+kind, WITCH_LOC, WITCH_RZ):
        # legs
        for s in (-1, 1):
            pts = [(s*.14, -.3, .62), (s*.15, -.55, .58), (s*.16, -.62, .35), (s*.16, -.62, .16)]
            for i in range(9):
                t = i/9; k = t*3; j = min(2, int(k)); f = k-j; a, b = Vector(pts[j]), Vector(pts[j+1]); p = a.lerp(b, f)
                sph((.085, .085, .06), tuple(p), CREAM if i % 2 else BLACK, seg=20) if j else sph((.09, .07, .085), tuple(p), CREAM if i % 2 else BLACK, seg=20)
            blob([((s*.16, -.64, .12), (.085, .1, .09)), ((s*.17, -.78, .09), (.08, .13, .065)), ((s*.18, -.92, .13), (.04, .06, .04))], BLACK, voxel=.014); box((.07, .02, .06), (s*.165, -.735, .165), BRASS, .008, (rad(-40), 0, 0))
        blob([((0, -.02, .72), (.3, .26, .2)), ((0, .04, 1.0), (.25, .2, .26)), ((0, .04, 1.22), (.19, .15, .14)), ((0, -.26, .64), (.28, .16, .13)), ((-.2, .02, 1.22), .1), ((.2, .02, 1.22), .1)], dress, voxel=.022)
        blob([((0, .0, 1.32), (.2, .17, .06))], mat('#ff9a3c', .8), voxel=.015)
        for s in (-1, 1):
            blob(limb((s*.23, .0, 1.2), (s*.31, -.12, .95), .085, .085, 5)+limb((s*.31, -.12, .95), (s*.17, -.32, .86), .085, .1, 5), dress, voxel=.018); sph((.07, .06, .065), (s*.12, -.38, .87), skin)
        # head, tipped back a little
        with thing('+head', (0, -.03, 1.55), 0, rot=(rad(-4), rad(9), 0)):
            blob([((0, 0, .04), (.24, .22, .24)), ((-.1, -.1, -.05), (.12, .1, .1)), ((.1, -.1, -.05), (.12, .1, .1)), ((0, -.13, -.14), (.08, .08, .07))], skin, voxel=.018)
            blob([((0, -.24, .03), (.045, .06, .05)), ((0, -.31, .0), (.045, .06, .045)), ((0, -.37, -.03), .035)], mat('#ee9f86', .55, sss=.25), voxel=.012, smooth=6); sph(.017, (.03, -.36, .02), mat('#a8553f', .6), seg=12)
            for s in (-1, 1):
                sph((.05, .015, .03), (s*.145, -.195, -.05), PINK)
                tube([(s*.05, -.225, .07), (s*.095, -.23, .045), (s*.145, -.2, .075)] if kind == 'sleep' else [(s*.05, -.225, .05), (s*.095, -.235, .095), (s*.145, -.2, .055)], .013, BLACK)
                tube([(s*.04, -.225, .15), (s*.1, -.23, .17), (s*.16, -.19, .14)], .016, hair)
                blob([((s*(.22+.03*(i % 2)), .02+.03*(i % 3), .1-i*.075), .085-.004*i) for i in range(6)], hair, voxel=.018, smooth=3); 
            if kind == 'sleep': sph((.045, .02, .032), (.01, -.2, -.115), BLACK)
            else: sph((.085, .03, .055), (0, -.19, -.115), BLACK); sph((.05, .02, .02), (0, -.205, -.145), PINK); box((.03, .012, .025), (-.02, -.215, -.08), WHITE, .003)
            hat((0, .05, .2), .62, rot=(rad(8), 0, 0))
    if kind == 'sleep':
        with thing('jar_lap', WITCH_LOC, WITCH_RZ): jar((0, -.4, .82), 1.0)

WITCH_LOC, WITCH_RZ = (1.45, .75, 0), rad(-14)
def chair():
    with thing('chair', WITCH_LOC, WITCH_RZ):
        for s in (-1, 1):
            tube([(s*.36, -.62, .12), (s*.36, -.2, .035), (s*.36, .25, .035), (s*.36, .68, .16)], .035, WOOD)
            tube([(s*.36, -.32, .05), (s*.36, -.32, .85)], .032, WOOD, spline=False); tube([(s*.36, .27, .05), (s*.36, .33, .9), (s*.34, .45, 1.95)], .036, WOOD)
            box((.09, .72, .05), (s*.37, -.04, .87), HONEY, .02); sph(.055, (s*.34, .455, 1.98), HONEY)
        box((.78, .7, .07), (0, -.02, .48), HONEY, .03, (rad(-3), 0, 0))
        for i in range(4): x = -.21+i*.14; tube([(x, .3, .52), (x, .36, 1.2), (x, .44, 1.82)], .02, WOOD)
        box((.72, .06, .18), (0, .45, 1.83), HONEY, .04, (rad(-8), 0, 0))
        blob([((0, -.02, .53), (.34, .3, .06))], mat('#c8456a', .9, noise=.1), voxel=.025)

def jar(loc, s=1, gas=None, potion=False):
    with thing('+jar', loc, 0, s):
        if gas: sph((.095, .095, .12), (0, 0, .15), mat('#b6f03c', .3, emit=1.0))
        if potion: lathe([(0, .015), (.108, .02), (.115, .05), (.115, .2), (0, .2)], (0, 0, 0), mat('#8ee01e', .2, emit=.7))
        lathe([(0, 0), (.12, 0), (.13, .03), (.13, .24), (.09, .29), (.09, .33), (0, .33)], (0, 0, 0), mat('#dff6f4', .04, glass=.95)); cyl(.095, .06, (0, 0, .345), HONEY)

GUS_SIT = ((-1.25, .1, 0), rad(18))
GUS_STAND = (-.15, -.6, 0)
def gus(name, loc, rz, pose='stand', face='hungry'):
    sk = mat('#93c572', .6, sss=.15); shirt = mat('#e6d9b8', .85, noise=.1); vest = mat('#7a4a2c', .85, noise=.12); tr = mat('#3f5a8a', .85, noise=.1); hair = mat('#2f2740', .8)
    with thing(name, loc, rz):
        z = 0 if pose == 'stand' else -.13
        if pose == 'stand':
            for s in (-1, 1):
                blob(limb((s*.13, 0, .62), (s*.15, 0, .16), .125, .1), tr, voxel=.02); cyl(.115, .05, (s*.15, 0, .13), tr, r2=.105, bev=.01)
                blob([((s*.16, -.02, .06), (.1, .13, .065)), ((s*.17, -.13, .06), (.1, .1, .06))], BLACK, voxel=.016)
            sph((.05, .01, .05), (.16, -.105, .36), mat('#c8456a', .9))
        else:
            for s in (-1, 1):
                blob(limb((s*.14, .0, .56), (s*.17, -.38, .52), .125, .11)+limb((s*.17, -.38, .52), (s*.17, -.42, .16), .11, .09), tr, voxel=.02)
                blob([((s*.17, -.43, .06), (.1, .13, .065)), ((s*.18, -.55, .06), (.1, .1, .06))], BLACK, voxel=.016)
        blob([((0, 0, .72+z), (.24, .19, .16)), ((0, 0, .92+z), (.23, .175, .2)), ((-.19, 0, 1.06+z), .085), ((.19, 0, 1.06+z), .085)], shirt, voxel=.02)
        blob([((-.17, 0, .86+z), (.1, .195, .24)), ((.17, 0, .86+z), (.1, .195, .24)), ((0, .09, .86+z), (.2, .11, .24))], vest, voxel=.02)
        slab([(0, .13), (-.05, .08), (-.03, .02), (-.055, -.16), (0, -.22), (.055, -.16), (.03, .02), (.05, .08)], .02, RED, (0, -.18, .93+z), rot=(rad(4), 0, 0), bev=.006)
        # arms
        if pose == 'stand':
            blob(limb((-.24, 0, 1.06), (-.52, -.05, 1.08), .075, .062), shirt, voxel=.016); blob([((-.58, -.05, 1.09), (.07, .055, .06))]+limb((-.62, -.06, 1.1), (-.78, -.07, 1.12), .026, .022, 5)+[((-.56, -.05, 1.15), .025)], sk, voxel=.01, smooth=4)
            blob(limb((.24, 0, 1.06), (.36, -.1, .84), .075, .065)+limb((.36, -.1, .84), (.2, -.22, .8), .065, .06), shirt, voxel=.016); sph((.07, .06, .06), (.15, -.24, .8), sk)
        else:
            for s in (-1, 1): blob(limb((s*.24, 0, 1.05+z), (s*.33, -.14, .84+z), .075, .062)+limb((s*.33, -.14, .84+z), (s*.2, -.34, .76+z), .062, .055), shirt, voxel=.016); sph((.065, .07, .055), (s*.17, -.38, .76+z), sk)
        cyl(.075, .12, (0, 0, 1.14+z), sk)
        with thing('+head', (0, -.02, 1.44+z), 0, rot=(rad(3), rad(-6), 0)):
            puff = face == 'strain'
            blob([((0, 0, .06), (.27, .24, .25)), ((0, -.02, -.13), (.23, .2, .13)), ((-.27, .02, 0), (.05, .035, .07)), ((.27, .02, 0), (.05, .035, .07))]+([((-.17, -.12, -.1), .13), ((.17, -.12, -.1), .13)] if puff else []), sk, voxel=.02)
            for i, (x, y, h) in enumerate(((-.1, 0, .16), (-.03, -.03, .22), (.05, 0, .19), (.12, .03, .13))): cyl(.045, h, (x, y, .31+h*.3), hair, r2=.004, rot=(0, (x)*2.5, 0), bev=0)
            sph((.045, .05, .04), (0, -.25, -.02), mat('#7fb25e', .6, sss=.15))
            if puff:
                for s in (-1, 1):
                    for q in (1, -1): tube([(s*.16, -.215, .07+q*.045), (s*.07, -.25, .07)], .014, BLACK, spline=False)
                tube([(-.05, -.25, -.14), (0, -.265, -.13), (.05, -.25, -.14)], .016, BLACK)
                for s in (-1, 1): sph((.05, .02, .04), (s*.19, -.225, -.08), PINK)
            else:
                eye((-.1, -.19, .08), .085, (.1, -1, -.05), .38, sk, .42); eye((.11, -.19, .09), .068, (-.1, -1, 0), .3, sk, .45)
                tube([(-.17, -.2, .17), (-.1, -.235, .215), (-.03, -.235, .225)], .016, hair); tube([(.05, -.235, .24), (.11, -.235, .225), (.18, -.19, .17)], .016, hair)
                if face == 'happy': sph((.12, .03, .06), (0, -.2, -.14), BLACK); sph((.06, .02, .02), (0, -.218, -.175), PINK)
                else: tube([(-.12, -.19, -.13), (-.04, -.215, -.15), (.05, -.215, -.14), (.12, -.19, -.16)], .015, BLACK)
                box((.035, .015, .045), (-.05, -.225, -.125), WHITE, .006); box((.03, .015, .035), (.06, -.225, -.12), WHITE, .006)
            for i in range(4): box((.05, .008, .01), (.17, -.215+.01*i, .2-.03*i) if 0 else (.2, -.16, .17-.03*i), BLACK, 0, (0, .5, .6))
        # flower in the vest pocket: he is a softie
        for i in range(5): a = i*2*pi/5; sph((.022, .012, .022), (.15+.025*cos(a), -.21, 1.0+z+.025*sin(a)), PINK, seg=12)
        sph(.015, (.15, -.222, 1.0+z), BRASS, seg=12)

def crate():
    with thing('crate', (GUS_SIT[0][0], GUS_SIT[0][1]+.1, 0), GUS_SIT[1]):
        for z in (.08, .22, .36):
            for s in (-1, 1): box((.62, .035, .12), (0, s*.28, z), HONEY, .012); box((.035, .56, .12), (s*.3, 0, z), HONEY, .012)
        for x in (-1, 1):
            for y in (-1, 1): box((.06, .06, .44), (x*.27, y*.25, .22), WOOD, .01)
        for i in range(4): box((.15, .62, .035), (-.24+i*.16, 0, .45), HONEY, .012)
    with thing('halfB', (GUS_SIT[0][0], GUS_SIT[0][1], .478), GUS_SIT[1]+pi, rot=None):
        with thing('+pb', (0, -.05, 0), 0, 1.05, rot=(rad(-90), 0, 0)): paper()

def extras():
    with thing('stringlights'): pass

# ---------- outside view for the title and the ending
def outside():
    with thing('out_roof'):
        shin = [mat('#4b2f73', .8, noise=.12), mat('#5a3a88', .8, noise=.12), mat('#43296a', .8, noise=.12)]
        rise = 3.1; half = H+.75; L = math.hypot(half, rise); a = math.atan2(rise, half); rows = 11
        for s in (-1, 1):
            for i in range(rows):
                t = (i+.5)/rows; x = s*half*(1-t); z = WH-.35+rise*t+.12+.05*sin(t*3); y = -H-.7
                while y < H+.7:
                    w = R.uniform(.5, .85); w = min(w, H+.75-y)
                    box((L/rows*1.35, w-.02, .09), (x, y+w/2, z+R.uniform(-.015, .015)), R.choice(shin), .03, (0, s*(a-.1), R.uniform(-.03, .03))); y += w
        for y in (-H-.1, H+.1):
            for i in range(8):
                t = i/8; z = WH+.0+t*(rise-.45); w = 2*(half-.75)*(1-t)+.1; box((w, .2, .36), (0, y, z+.14), PLANK, .03)
        blob([((0, -H-.72+i*.3, WH-.2+rise+.05*sin(i)), (.2, .22, .13)) for i in range(28)], MOSS, voxel=.05)
        for i in range(12): x = R.uniform(.6, 3.4)*R.choice([-1, 1]); y = R.uniform(-3.4, 3.4); blob([((x+R.uniform(-.2, .2), y+R.uniform(-.25, .25), WH-.35+rise*(1-abs(x)/half)+.22), (.2, .2, .08)) for _ in range(4)], MOSS, voxel=.05)
    with thing('out_chimney'):
        z = 4.6
        for k in range(8):
            for x in (-1, 1):
                for y in (-1, 1): box((.37, .37, .3), (1.6+x*.19+.03*sin(k), 1.6+y*.19, z+k*.31), R.choice([STONE, STONE2]), .06, (0, 0, R.uniform(-.06, .06)))
        box((1.0, 1.0, .16), (1.6, 1.6, z+8*.31-.05), STONE2, .05)
    with thing('out_step'):
        for i, w in enumerate((1.9, 1.6)): box((.4, w, .16), (H+.62-i*.28, -DX, -.02+i*.14), STONE, .05)
    with at('out_window', 'S', -.9):
        box((1.62, .02, 1.75), (0, .1, 2.27), mat('#ffb84a', emit=2.2), 0); 
        for v in ((.07, .08, 1.75, 0, 2.27), (1.62, .08, .07, 0, 2.27)): box(v[:3], (v[3], .16, v[4]), DARK, .02)
    with at('out_dark', 'E', DX): box((1.6, .02, 3.0), (0, -.35, 1.5), mat('#ffc45c', emit=2.5), 0)
    with thing('out_ground'):
        lathe([(0, -1.6), (2.5, -1.5), (5, -.9), (6.1, -.35), (6.2, -.12), (6.0, -.03), (0, -.03)], (0, 0, -.05), MOSS, seg=80)
        for i in range(120):
            a = R.uniform(0, 2*pi); r = R.uniform(4.3, 5.9); x, y = r*cos(a), r*sin(a)
            if abs(y+DX) < .8 and x > 0: continue
            k = i % 9
            if k == 0: mushroom((x, y, -.09), R.uniform(.25, .6), R.choice([mat('#b04fc4', .5), mat('#3fb0c4', .5), mat('#f06a9a', .5), RED]))
            elif k in (1, 2): box([R.uniform(.15, .35)]*3, (x, y, -.07), STONE, .09, (R.random(), R.random(), R.random()))
            else:
                for j in range(5): cyl(.028, .3, (x+R.uniform(-.09, .09), y+R.uniform(-.09, .09), .04), mat('#8fbf4a', .9), r2=.002, bev=0, rot=(R.uniform(-.4, .4), R.uniform(-.4, .4), 0))
        for i in range(5): box((.55, .5, .06), (H+1.15+i*.52, -DX+.12*sin(i*2), -.07), STONE, .06, (0, 0, R.random()))
        # crooked tree
        T = mat('#4a3550', .9, noise=.2)
        blob(limb((3.6, -4.3, -.1), (3.5, -4.35, 1.2), .24, .15, 9)+limb((3.5, -4.35, 1.2), (3.9, -4.3, 2.3), .15, .1, 9)+limb((3.9, -4.3, 2.3), (4.6, -4.3, 2.8), .09, .04, 9)+limb((3.5, -4.35, 1.3), (2.9, -4.4, 2.2), .1, .05, 9)+limb((3.9, -4.3, 2.3), (3.8, -4.3, 3.2), .08, .03, 9), T, voxel=.04, smooth=4)
        # fence
        for a in [rad(d) for d in (-62, -54, -46, -38, 14, 22, 30, 38)]: box((.14, .06, .8), (5.6*cos(a), 5.6*sin(a), .3), WOOD, .02, (R.uniform(-.08, .08), R.uniform(-.1, .1), a+pi/2))
        for g in ((-62, -38), (14, 38)): tube([(5.6*cos(rad(d)), 5.6*sin(rad(d)), .42) for d in range(g[0]-2, g[1]+3, 3)], .035, WOOD)

def witch_fly():
    """Witch on her broom, for the ending."""
    global WITCH_LOC, WITCH_RZ
    with thing('flybroom', (0, 0, 0)):
        tube([(-1.0, 0, 0), (0, 0, .03), (1.1, 0, .0)], .035, HONEY)
        for i in range(26): a = i*2.4; r = .14*math.sqrt(i/26); tube([(-.85, r*.3*cos(a), r*.3*sin(a)), (-1.2, r*1.3*cos(a), r*1.2*sin(a)), (-1.6, r*1.8*cos(a), r*1.6*sin(a))], .02, ROPE)
        torus(.075, .025, (-.88, 0, 0), PURPLE, (0, rad(90), 0))
        skin = mat('#f3b99a', .55, sss=.25); dress = mat('#51307f', .8, noise=.1); hair = mat('#e8752c', .85, noise=.15)
        blob([((-.1, 0, .22), (.28, .2, .2)), ((-.02, 0, .5), (.2, .19, .28)), ((-.35, 0, .16), (.28, .18, .13)), ((-.6, 0, .18), (.18, .13, .08))], dress, voxel=.025)
        blob(limb((0, -.18, .62), (.42, -.12, .1), .08, .07)+limb((0, .18, .62), (.45, .1, .1), .08, .07), dress, voxel=.02); sph(.075, (.46, -.08, .07), skin); sph(.075, (.5, .08, .07), skin)
        for s in (-1, 1):
            for i in range(6): sph(.075, (.05+i*.05, s*.14, .06-i*.07), CREAM if i % 2 else BLACK, seg=16)
            blob([((.36, s*.14, -.38), (.12, .07, .06)), ((.47, s*.14, -.36), (.07, .05, .04))], BLACK, voxel=.015)
        with thing('+head', (.1, 0, .98), rad(62)):
            blob([((0, 0, .04), (.24, .22, .24)), ((-.1, -.1, -.05), (.12, .1, .1)), ((.1, -.1, -.05), (.12, .1, .1)), ((0, -.13, -.14), (.08, .08, .07))], skin, voxel=.018)
            blob([((0, -.24, .03), (.045, .06, .05)), ((0, -.31, .0), (.045, .06, .045)), ((0, -.37, -.03), .035)], mat('#ee9f86', .55, sss=.25), voxel=.012, smooth=6)
            for s in (-1, 1): eye((s*.095, -.18, .08), .06, (0, -1, 0), .15, skin); blob([((s*(.22+.03*(i % 2)), .02+.03*(i % 3), .1-i*.075), .085-.004*i) for i in range(6)], hair, voxel=.018, smooth=3); sph((.05, .015, .03), (s*.145, -.195, -.05), PINK)
            sph((.1, .03, .065), (0, -.19, -.115), BLACK); box((.03, .012, .03), (-.02, -.215, -.075), WHITE, .003)
            hat((0, .05, .2), .62, rot=(rad(8), 0, 0))

def build():
    shell(); fireplace(); lectern(); shelf(); door(); pegs(); chest(); basket(); window(); desk(); clock(); kitchen(); music(); chair()
    witch('sleep'); witch('giggle')
    gus('gus_sit', *GUS_SIT, pose='sit'); gus('gus_eat', *GUS_SIT, pose='sit', face='happy')
    crate()
    for i, a in enumerate((0, 90, 180, 270)): gus(f'gus{i}', GUS_STAND, rad(a)); gus(f'gus{i}s', GUS_STAND, rad(a), 'stand', 'strain')
    outside(); witch_fly()
    gus('iconface', (0, 60, 0), 0, 'stand', 'strain')
    with thing('iconface', (0, 60, 0)): hat((.02, .02, 1.7), .62, rot=(rad(8), rad(-6), 0))

def items():
    """One of each thing you can carry, far from the room, for the inventory pictures."""
    base = (0, 40, 0)
    I = {
        'bellows': lambda: bellows((.03, 0, -.02), .7, (0, rad(-35), 0)), 'log': lambda: log((0, 0, 0), .6, rad(-25)), 'crank': lambda: crank((-.08, 0, -.08), 1.6, (0, 0, rad(-25))),
        'ice': lambda: ice((0, 0, 0), 1.3, (0, 0, .5)), 'key': lambda: key((0, 0, 0), 1.6, (0, rad(35), 0)), 'feather': lambda: feather((0, 0, -.2), 1, (0, rad(30), 0)),
        'cauli': lambda: cauli((0, 0, -.1), 1.2), 'hand': lambda: clockhand((0, 0, -.15), 1.1, (0, rad(35), 0)), 'jar': lambda: jar((0, 0, -.18), 1.1),
        'toot': lambda: jar((0, 0, -.18), 1.1, gas=1), 'potion': lambda: jar((0, 0, -.18), 1.1, potion=True), 'bean': lambda: bean((0, 0, -.03), 1.6),
        'stinkcap': lambda: stinkcap((0, 0, -.18), 1.25), 'cheese': lambda: cheese((0, 0, -.08), 1.4)}
    for k, f in I.items():
        with thing('item_'+k, base): f()
    return list(I)
