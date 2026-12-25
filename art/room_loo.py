"""Room 2: the bathroom."""
from shells import *
from kit import _bm, _add
import scene
TAG = scene.TAG; TAG.clear()
PORC = mat('#f4f1ea', .12, coat=1); GOLD = mat('#e8b23a', .22, metal=.95); WATER = mat('#8fd6c0', .05, coat=1, emit=.12); COPPER = mat('#c9743f', .3, metal=.9, noise=.08); MINT = mat('#7fc9b0', .3, coat=.4)

def duck(loc, s=1, rz=0):
    with thing('+duck', loc, rz, s):
        Y = mat('#ffd23a', .25, coat=.6, sss=.1); blob([((0, .02, .1), (.14, .17, .1)), ((0, .15, .15), (.05, .07, .06)), ((0, -.07, .25), .095)], Y, voxel=.012)
        sph((.045, .05, .022), (0, -.17, .235), PUMP)
        for k in (-1, 1): eye((k*.04, -.135, .285), .024); sph((.03, .09, .06), (k*.135, .03, .12), Y)
        hat((0, -.07, .32), .16)
def boot(loc, s=1, rot=(0, 0, 0)):
    with thing('+boot', loc, 0, s, rot=rot):
        G = mat('#4f8a5a', .3, coat=.5, noise=.1); blob(limb((0, .06, .08), (0, .08, .42), .1, .115, 8)+limb((0, .04, .075), (0, -.16, .07), .09, .085, 6), G, voxel=.015); torus(.112, .02, (0, .08, .43), CREAM)
        box((.18, .36, .035), (0, -.05, .015), BLACK, .015); cyl(.1, .01, (0, .08, .43), BLACK, bev=0); sph((.05, .03, .02), (.06, -.12, .15), SLIME)
def plunger(loc, s=1, rot=(0, 0, 0)):
    with thing('+plunger', loc, 0, s, rot=rot):
        cyl(.024, .62, (0, 0, .43), HONEY); sph(.035, (0, 0, .75), HONEY); lathe([(0, .16), (.05, .15), (.1, .1), (.125, .02), (.135, 0), (.115, 0), (.09, .08), (0, .12)], (0, 0, 0), mat('#c8453a', .4, coat=.4))
def soap(loc, s=1, rot=(0, 0, 0)):
    with thing('+soap', loc, 0, s, rot=rot):
        box((.3, .19, .1), (0, 0, .05), mat('#ff9ac4', .15, coat=1, sss=.3), .045); slab([(-.05, -.035), (.05, -.035), (.05, .035), (-.05, .035)], .012, mat('#ffc4de', .3), (0, 0, .096), rot=(-pi/2, 0, 0), bev=.004)
        for x, y, r in ((-.1, -.05, .045), (-.03, -.09, .03), (.12, .03, .035), (.09, -.07, .05)): sph(r, (x, y, .11), mat('#eaf6ff', .02, glass=.9, coat=1), seg=20)
def fizz(loc, s=1, rot=(0, 0, 0)):
    with thing('+fizz', loc, 0, s, rot=rot):
        lathe([(0, 0), (.085, 0), (.1, .025), (.1, .27), (.085, .3), (0, .3)], (0, 0, 0), mat('#5fbf3a', .25, metal=.4, coat=.5)); cyl(.086, .012, (0, 0, .303), mat('#d8d8e4', .25, metal=.9)); torus(.026, .006, (0, -.03, .314), mat('#d8d8e4', .25, metal=.9))
        torus(.101, .016, (0, 0, .05), PURPLE); 
        for x, z, r in ((-.03, .19, .035), (.035, .22, .025), (.02, .13, .03), (-.04, .11, .018)): sph((r, .012, r), (x, -.098, z), CREAM)
def valve(loc, s=1, rot=(0, 0, 0)):
    with thing('+valve', loc, 0, s, rot=rot):
        RR = mat('#e0453a', .3, coat=.6); torus(.15, .028, (0, 0, 0), RR, (rad(90), 0, 0)); [tube([(0, 0, 0), (cos(a)*.15, 0, sin(a)*.15)], .018, RR, spline=False) for a in (.3, .3+2*pi/3, .3+4*pi/3)]; sph((.045, .035, .045), (0, 0, 0), GOLD)
def booster(loc, s=1):
    with thing('+booster', loc, 0, s):
        lathe([(0, .02), (.075, .02), (.092, .2), (0, .2)], (0, 0, 0), mat('#8fcf3a', .2, emit=.6)); lathe([(0, 0), (.08, 0), (.1, .27), (.09, .27), (.075, .02), (0, .02)], (0, 0, 0), mat('#dff6f4', .04, glass=.95))
        for x, y, z in ((.02, -.03, .22), (-.03, .02, .24), (.04, .02, .27)): sph(.02, (x, y, z), mat('#d8ff7a', .2, emit=.5), seg=12)

def toilet():
    with at('toilet', 'N', -.35):
        box((1.9, 1.35, .16), (0, -.68, .08), mat('#8a5fc0', .4, coat=.3), .04); box((1.6, 1.15, .12), (0, -.62, .22), mat('#6b3fa0', .4, coat=.3), .03)
        with thing('+t', (0, 0, .28)):
            lathe([(0, 0), (.26, 0), (.28, .05), (.2, .16), (.2, .28), (.38, .48), (.42, .56), (.4, .6), (.33, .6), (.3, .52), (.1, .34), (0, .34)], (0, -.78, 0), PORC, scale=(1, 1.2, 1)); cyl(.31, .012, (0, -.78, .47), mat('#79b84a', .05, coat=1, emit=.15), bev=0).scale = (1, 1.2, 1)
            torus(.36, .05, (0, -.78, .62), GOLD).scale = (1, 1.2, 1)
            box((.9, .36, .62), (0, -.2, 1.0), PORC, .06); box((.98, .42, .07), (0, -.2, 1.33), GOLD, .025)
            with thing('+lid', (0, -.36, .66), 0, rot=(rad(-80), 0, 0)): sph((.37, .42, .04), (0, -.4, 0), PORC); torus(.33, .02, (0, -.4, .02), GOLD).scale = (1, 1.2, 1)
            slab([(-.5, 0), (.5, 0), (.6, .55), (.32, .28), (0, .72), (-.32, .28), (-.6, .55)], .07, GOLD, (0, -.08, 1.36), bev=.02)
            for x, z, c in ((-.6, 1.93, RED), (0, 2.1, SLIME), (.6, 1.93, RED)): sph(.075, (x, -.12, z), c)
            tube([(.56, -.2, 1.25), (.7, -.2, 1.2), (.72, -.2, .95)], .014, GOLD); sph((.05, .05, .07), (.72, -.2, .9), HONEY)
            for k in (-1, 1): eye((k*.17, -.39, 1.08), .07, (0, -1, -.2), .3, PORC)
            tube([(-.14, -.4, .88), (0, -.41, .83), (.14, -.4, .88)], .016, BLACK)
        candle((-.78, -.95, .16), .22); candle((.78, -.95, .16), .16)
    with at('plunger', 'N', -1.62, .55): plunger((0, 0, 0), 1.15)
    with at('roll', 'N', 1.02):
        box((.62, .06, .3), (0, -.03, 1.35), HONEY, .03)
        for k in (-1, 1): tube([(k*.24, -.03, 1.35), (k*.24, -.24, 1.33)], .025, GOLD, spline=False)
        cyl(.02, .5, (0, -.24, 1.33), GOLD, rot=(0, rad(90), 0)); cyl(.16, .36, (0, -.24, 1.33), CREAM, rot=(0, rad(90), 0), bev=.012)
        for i in range(3): cyl(.13, .22, (-.34+i*.29 if i < 2 else -.18, -.26, .12 if i < 2 else .34), CREAM, bev=.015); cyl(.045, .005, (-.34+i*.29 if i < 2 else -.18, -.26, .231 if i < 2 else .451), DARK, bev=0)

PX, PZ, PW_ = 2.2, 2.35, .36     # the pipe board: centre and size of one square
def pipes():
    with at('board', 'N', PX):
        w = PW_*4; box((w+.2, .08, w+.2), (0, -.04, PZ), mat('#3a2350', .8), .03); [box((w+.26, .12, .07), (0, -.06, PZ+k*(w/2+.1)), COPPER, .02) for k in (-1, 1)]; [box((.07, .12, w+.26), (k*(w/2+.1), -.06, PZ), COPPER, .02) for k in (-1, 1)]
        for i in range(4):
            for j in range(4): box((PW_-.025, .03, PW_-.025), ((i-1.5)*PW_, -.09, PZ+(j-1.5)*PW_), mat('#5a4a86', .6), .02)
        # in from the horn at the bottom left, out to the door at the top right
        tube([(-1.5*PW_, -.12, PZ-2*PW_-.02), (-1.5*PW_, -.12, PZ-2*PW_-.35), (-1.5*PW_-.1, -.3, 1.05), (-1.5*PW_-.12, -.62, .9)], .085, COPPER)
        tube([(1.5*PW_, -.12, PZ+2*PW_+.02), (1.5*PW_, -.12, PZ+2*PW_+.35), (1.09, -.12, PZ+2*PW_+.42)], .085, COPPER)
        torus(.1, .03, (-1.5*PW_, -.12, PZ-2*PW_-.06), GOLD); torus(.1, .03, (1.5*PW_, -.12, PZ+2*PW_+.06), GOLD)
    with at('cover', 'N', PX):
        w = PW_*4+.1; box((w, .05, w), (0, -.15, PZ), MINT, .03); box((w-.2, .03, w-.2), (0, -.18, PZ), mat('#93d9c2', .3, coat=.4), .02)
        for x in (-1, 1):
            for z in (-1, 1): sph(.035, (x*(w/2-.07), -.19, PZ+z*(w/2-.07)), GOLD)
        slab([(-.2, -.17), (.2, -.17), (0, .2)], .02, GOLD, (0, -.2, PZ+.12), bev=.01); box((.035, .02, .14), (0, -.225, PZ+.12), BLACK, .005); sph(.022, (0, -.23, PZ), BLACK)
        box((.8, .02, .13), (0, -.2, PZ-.35), CREAM, .01); [box((.1, .01, .02), (-.27+i*.135, -.212, PZ-.35), DARK, 0) for i in range(5)]
    with at('horn', 'N', PX, tag=False):
        with thing('+h', (-1.5*PW_-.12, -.62, .9), 0, rot=(0, rad(90), 0)): lathe([(.085, 0), (.09, .2), (.13, .38), (.24, .52), (.36, .58), (.35, .6), (.22, .54), (.11, .39), (.07, .2)], (0, 0, 0), GOLD)
        for k in (-.05, .3): tube([(-1.5*PW_-.1+k, -.62, .82), (-1.5*PW_-.1+k, -.62, .03)], .025, COPPER, spline=False)
        cyl(.3, .04, (-1.5*PW_+.02, -.62, .02), COPPER)

TUB = dict(side='W', x=-.25, d=.82, tag=False)
def tub():
    with at('tub', **TUB):
        def f(bm):
            n = 60; rings = []
            for (kx, z) in ((.8, .2), (.92, .34), (1, .7), (1.03, .92), (1.07, .95), (1.05, .99), (.98, .98), (.95, .9), (.9, .55), (.8, .4), (.0001, .38)):
                ring = []
                for i in range(n):
                    a = 2*pi*i/n; c, s = cos(a), sin(a); q = (abs(c)**4+abs(s)**4)**(-1/4); ring.append(bm.verts.new((1.55*kx*q*c, .66*kx*q*s, z)))
                rings.append(ring)
            for a, b in zip(rings, rings[1:]):
                for i in range(n): bm.faces.new((a[i], a[(i+1) % n], b[(i+1) % n], b[i]))
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        _add(_bm(f), PORC, (0, 0, 0))
        for x in (-1.15, 1.15):
            for y in (-.4, .4): blob([((x, y, .12), (.09, .09, .12)), ((x, y*1.15, .05), (.1, .13, .05))], GOLD, voxel=.02)
        for x in (-.35, .35): sph((.05, .03, .07), (x-.35, -.72, .62), BLACK) if 0 else None
        tube([(-1.45, .3, .95), (-1.45, .3, 1.3), (-1.3, .15, 1.42), (-1.15, .05, 1.3)], .04, GOLD); [torus(.055, .02, (-1.42+k*.0, .3+k*.16, 1.12), GOLD, (rad(90), 0, 0)) for k in (-1, 1)]
    with at('bathwater', **TUB):
        cyl(1, .02, (0, 0, .8), WATER, bev=0, seg=64).scale = (1.5, .62, 1)
        Q = random.Random(4)
        for i in range(64): a = Q.uniform(0, 6.3); r = math.sqrt(Q.uniform(.5, 1)); sph(Q.uniform(.05, .13), (cos(a)*r*1.42, sin(a)*r*.55, .82), mat('#ffffff', .5, sss=.4), seg=16)
    with at('curtain', 'W', 1.02, .8, tag=False):   # stands around the shower end
        for k in range(13):
            a = -1.95+k*.33; x, y = sin(a)*.62+.05, -cos(a)*.62; r = .085+.02*(k % 2)
            tube([(x, y, 3.05), (x*1.03, y*1.03, 2.2), (x*(1.0+.05*(k % 2)), y*(1.0+.05*(k % 2)), .78)], r, mat('#ff9ac4', .7, noise=.05) if k % 2 else mat('#fff0f6', .7), spline=False)
        torus(.64, .025, (.05, 0, 3.12), GOLD)
        for k in range(8): a = k*pi/4; torus(.03, .008, (sin(a)*.64+.05, -cos(a)*.64, 3.1), GOLD, (rad(90), 0, a))
    with at('showerhat', 'W', 1.02, .8, tag=False): hat((.1, 0, 3.12), .62, rot=(rad(-6), rad(8), 0))
    with at('curtain_open', 'W', 1.02, .8, tag=False):
        for s in (-1, 1):
            for k in range(5): a = s*(1.25+k*.17); x, y = sin(a)*.62+.05, -cos(a)*.62; tube([(x, y, 3.05), (x*1.02, y*1.02, .78)], .09, mat('#ff9ac4', .7, noise=.05) if k % 2 else mat('#fff0f6', .7), spline=False)
        torus(.64, .025, (.05, 0, 3.12), GOLD)
    L = W3('W', 1.05, .8, .62); witch_cheer('mildew_bath', L, rad(-90+0), 1.02, cap=True, face='eek')
    for i, (x, d) in enumerate(((-1.35, .95), (-.85, .72), (-.38, 1.0), (.05, .74), (-1.0, 1.15))):
        otter(f'otter{i}', W3('W', x-.0, d, .5), RZ['W']+rad((i-2)*8), .98, i=i, miss=[('paw',), ('ear',), ('tail',), (), ()][i])
    with thing('ducky', W3('W', -.62, 1.14, .8), RZ['W']): duck((0, 0, 0), 1)

SX = .75
def sink():
    with at('sink', 'S', SX):
        box((1.7, .74, .1), (0, -.37, .98), PORC, .04); box((1.55, .6, .85), (0, -.32, .5), MINT, .03)
        for k in (-1, 1): box((.7, .03, .66), (k*.38, -.63, .5), mat('#93d9c2', .3, coat=.4), .025); sph(.032, (k*.1, -.67, .55), GOLD)
        lathe([(0, .02), (.2, .03), (.3, .1), (.33, .13), (.35, .13), (.35, .1), (0, -.02)], (-.32, -.4, .99), PORC); tube([(-.32, -.1, 1.02), (-.32, -.1, 1.3), (-.32, -.2, 1.38), (-.32, -.3, 1.3)], .03, GOLD); [torus(.05, .016, (-.32+k*.16, -.12, 1.1), GOLD, (rad(90), 0, 0)) for k in (-1, 1)]
        # mirror: a cracked witchy oval
        torus(.62, .06, (0, -.05, 2.4), GOLD, (rad(90), 0, 0)).scale = (1, 1.15, 1); cyl(.6, .02, (0, -.03, 2.4), mat('#b9d8ee', .04, metal=.85), rot=(rad(90), 0, 0), bev=0, seg=64).scale = (1, 1.15, 1)
        for p in ([(-.5, -.05, 2.7), (-.2, -.05, 2.55), (-.05, -.05, 2.75)], [(-.2, -.05, 2.55), (-.25, -.05, 2.3), (-.45, -.05, 2.15)]): tube(p, .006, mat('#4a5a7a', .5), spline=False)
        with thing('+k', (0, -.08, 3.13)): bat((0, 0, .1), 0, 1)
        lathe([(0, 0), (.075, 0), (.08, .2), (.07, .2), (.065, .02), (0, .02)], (-.72, -.3, 1.03), mat('#ff9a3c', .3, coat=.5)); tube([(-.7, -.3, 1.05), (-.64, -.3, 1.38)], .013, PURPLE, spline=False); box((.03, .05, .1), (-.632, -.32, 1.4), WHITE, .008)
    for i, c in enumerate(('#e0453a', '#f2c230', '#2f86c9')):   # ketchup, custard, swamp water
        with at(f'squirt{i}', 'S', SX):
            x = .2+i*.24; m = mat(c, .25, coat=.6, sss=.1); lathe([(0, 0), (.085, 0), (.095, .03), (.095, .24), (.05, .32), (.04, .34), (0, .34)], (x, -.2, 1.03), m); cyl(.028, .07, (x, -.2, 1.4), GOLD); tube([(x, -.2, 1.44), (x, -.34, 1.45), (x, -.36, 1.4)], .018, GOLD); sph((.062, .015, .062), (x, -.292, 1.17), CREAM)
CX = -1.75
def cabinet():
    P = mat('#6f4aa8', .4, coat=.3)
    with at('cabinet', 'S', CX, .22):
        for s in (-1, 1): box((.07, .42, 1.2), (s*.62, 0, 2.2), P, .02)
        for z in (1.62, 2.78): box((1.34, .48, .07), (0, 0, z), GOLD, .02)
        box((1.24, .03, 1.16), (0, .18, 2.2), mat('#33304a', .9), 0); box((1.2, .36, .04), (0, 0, 2.2), WOOD, .01)
        candle((-.42, 0, 2.82), .2); pumpkin((.35, 0, 2.82), .15, .2)
    with at('cab_shut', 'S', CX, .22):
        box((1.24, .06, 1.1), (0, -.2, 2.2), mat('#8a63c4', .4, coat=.3), .03); 
        for i in (-1, 0, 1):
            box((.24, .04, .3), (i*.33, -.235, 1.98), GOLD, .02); box((.18, .045, .22), (i*.33, -.24, 1.98), WHITE, .01)
        # a pair of scales, in brass
        tube([(-.3, -.245, 2.52), (0, -.245, 2.56), (.3, -.245, 2.52)], .016, GOLD); tube([(0, -.245, 2.56), (0, -.245, 2.3)], .016, GOLD, spline=False); box((.26, .02, .03), (0, -.245, 2.29), GOLD, .008)
        for s in (-1, 1): tube([(s*.3, -.245, 2.52), (s*.4, -.245, 2.38)], .006, GOLD, spline=False); tube([(s*.3, -.245, 2.52), (s*.2, -.245, 2.38)], .006, GOLD, spline=False); tube([(s*.42, -.245, 2.38), (s*.3, -.245, 2.33), (s*.18, -.245, 2.38)], .014, GOLD)
    with at('cab_open', 'S', CX, .22):
        for s in (-1, 1):
            with thing('+d', (s*.62, -.2, 2.2), s*rad(115)): box((.6, .05, 1.1), (-s*.3, 0, 0), mat('#8a63c4', .4, coat=.3), .03)
    with thing('scales', (1.55, -1.75, 0), rad(180)):
        box((.8, .8, .12), (0, 0, .07), mat('#ff9ac4', .3, coat=.5), .05); box((.66, .5, .03), (0, .1, .14), mat('#d95f92', .7), .02); [box((.6, .02, .012), (0, -.08+i*.09, .158), mat('#b8437a', .7), 0) for i in range(5)]
        box((.5, .17, .06), (0, -.27, .14), GOLD, .02); box((.42, .11, .02), (0, -.27, .168), mat('#20301f', .3), .01)

def towels():
    with at('rail', 'E', -1.9):
        for k in (-1, 1): sph(.05, (k*.85, -.18, 2.45), GOLD); tube([(k*.85, 0, 2.45), (k*.85, -.18, 2.45)], .025, GOLD, spline=False)
        cyl(.022, 1.75, (0, -.18, 2.45), GOLD, rot=(0, rad(90), 0))
        for x, c, w, l in ((-.55, '#5fbf9a', .4, 1.0), (.48, '#ff9a3c', .42, .85)):
            m = mat(c, .95, noise=.1); box((w, .045, l), (x, -.225, 2.47-l/2), m, .02); box((w, .045, l*.7), (x, -.14, 2.47-l*.35), m, .02); [box((w+.004, .05, .05), (x, -.225, 2.47-l+.1+q*.09), CREAM, .01) for q in range(2)]
    with at('tailtowel', 'E', -1.9): m, b, g = ottermats(2); otter_tail(m, b, (-.03, -.2, 2.44), 1.25)
    with at('stool', 'E', -1.2, .85, tag=False):
        cyl(.36, .09, (0, 0, .62), mat('#c8456a', .7, noise=.06), bev=.035); cyl(.37, .05, (0, 0, .56), GOLD)
        for k in range(3): a = k*2*pi/3+.5; tube([(cos(a)*.24, sin(a)*.24, .56), (cos(a)*.34, sin(a)*.34, .02)], .035, WOOD, spline=False)
    quokka('quibble', W3('E', -1.2, .85, .665), RZ['E']+rad(-8), .95)
def loodoor():
    def top(): 
        with thing('+k', (0, -.2, 3.3)): bat((0, 0, .1), 0, 1.15)
    doorframe(mat('#6f4aa8', .4, coat=.3), top)
    with at('door', 'E', DX):
        D = mat('#3f9a8a', .4, coat=.4); box((1.5, .12, 2.96), (0, 0, 1.5), D, .03)
        for z, h in ((.75, 1.0), (2.05, 1.2)): box((1.15, .03, h), (0, -.07, z), mat('#55b5a3', .4, coat=.4), .03)
        # crescent moon cut in the door, light behind, and a big round lock
        icon3d('moon', mat('#ffd98a', emit=2), (-.02, -.085, 2.35), .24)
        cyl(.3, .12, (0, -.12, 1.5), COPPER, rot=(rad(90), 0, 0), bev=.03); torus(.3, .03, (0, -.18, 1.5), GOLD, (rad(90), 0, 0)); [box((.62, .09, .1), (k*.5, -.12, 1.5), IRON, .02) for k in (-1, 1)]
        tube([(0, -.16, 1.78), (0, -.2, 2.0), (-.45, -.2, 2.15), (-.62, -.16, 2.9)], .05, COPPER)
        cyl(.21, .02, (0, -.19, 1.5), CREAM, rot=(rad(90), 0, 0), bev=0); tube([(0, -.205, 1.5), (-.12, -.205, 1.4)], .012, RED, spline=False)
        box((.66, .03, .2), (0, -.09, 1.02), CREAM, .02); box((.56, .02, .1), (0, -.105, 1.02), RED, .01)
    with at('mat_', 'E', DX, tag=False): box((1.3, .7, .03), (0, -.6, .02), mat('#ff9ac4', .95, noise=.15), .012)
HAMP = (-.75, -1.15, 0)
def hamper():
    with thing('hamper', HAMP, rad(20)):
        w = mat('#c99350', .85, noise=.2); w2 = mat('#a8763a', .85, noise=.2)
        for k in range(9): torus(.46+.012*k, .052, (0, 0, .06+k*.095), w if k % 2 else w2)
        lathe([(0, .03), (.44, .03), (.54, .82), (.5, .82), (.42, .08), (0, .08)], (0, 0, 0), w2); torus(.56, .05, (0, 0, .87), mat('#8f6230', .85))
        blob([((-.38, -.42, .82), (.16, .1, .2)), ((-.3, -.38, .95), (.2, .14, .06))], mat('#ffd98a', .95), voxel=.025); blob([((.42, -.3, .8), (.12, .1, .24)), ((.36, -.26, .94), (.16, .13, .06))], mat('#5fbf9a', .95), voxel=.025)
    gus('gus_stuck', (HAMP[0], HAMP[1], .12), rad(20), 'stand', 'hungry')
    with thing('undies', HAMP, rad(20)): slab([(-.2, .1), (.2, .1), (.22, -.02), (.06, -.12), (-.06, -.12), (-.22, -.02)], .02, CREAM, (.02, -.2, 1.98), rot=(rad(-25), 0, 0), bev=.006); [sph((.025, .012, .025), (x+.02, -.225, z+1.98), RED, seg=10) for x, z in ((-.12, .04), (0, .0), (.12, .05))]
    gus('gus_free', (2.62, 2.5, 0), rad(100), 'stand', 'hungry')
def rugs():
    with thing('rug', (-.2, .75, .005)):
        blob([((cos(a)*.62, sin(a)*.42, .015), (.34, .3, .035)) for a in [i*pi/5 for i in range(10)]]+[((0, 0, .015), (.7, .5, .04))], mat('#fff0f6', .98, noise=.08), voxel=.035)
    for x, y, r in ((.6, -.6, .12), (.85, -.35, .07), (-2.0, 1.9, .1)):
        with thing('puddles'): sph((r*1.6, r*1.2, .012), (x, y, .005), WATER)
def build():
    ground(); floor_check('#eaf4ef', '#4fa594', 9); walls(wall_tiled('#d9efe6', '#c9559a', '#5a3a86', '#6a479a', '#f4f1ea'), post='#6f4aa8', sill='#4a2f6a', skirt='#c9559a')
    toilet(); pipes(); tub(); sink(); cabinet(); towels(); loodoor(); hamper(); rugs()
    with at('cobweb1', 'N', 0): cobweb((3.2, -.08, 4.05), .6)
    with at('webS', 'S', 0): cobweb((-3.15, -.08, 4.05), .55, -1)
HIDE0 = ['curtain_open', 'mildew_bath', 'cab_open', 'gus_free']
def lights(point, area):
    for i, l in enumerate((W3('N', -1.13, .95, .55), W3('N', .43, .95, .5), W3('S', CX-.42, .22, 3.15))): point(f'c{i}', 12, .08, '#ffb04a', l)
    point('door', 10, .3, '#ffd98a', W3('E', DX, .5, 2.4)); point('loo', 7, .25, '#9dff4a', W3('N', -.35, .8, 1.35)); point('tub', 9, .5, '#bff5ff', W3('W', -.3, .9, 1.7)); point('fire', 0, .2, '#ff7a22', (0, 0, 9)); point('fire2', 0, .2, '#ff7a22', (0, 0, 9))

def items():
    I = {'boot': lambda: boot((.03, .02, -.2), .95, (0, 0, rad(-60))), 'plunger': lambda: plunger((-.18, 0, -.2), .72, (0, rad(35), 0)), 'duck': lambda: duck((0, .03, -.17), 1.05, rad(-28)), 'soap': lambda: soap((0, 0, -.06), 1.45, (rad(28), 0, rad(-18))),
         'ear': lambda: otter_ear(*ottermats(1)[:2], (0, 0, -.12), 3.6), 'paw': lambda: otter_paw(*ottermats(0)[:2], (-.08, 0, -.2), 1.5, (0, rad(22), 0)), 'tail': lambda: otter_tail(*ottermats(2)[:2], (-.08, 0, .24), .85, (0, rad(-22), 0)),
         'fizz': lambda: fizz((-.03, 0, -.2), 1.3, (0, rad(10), 0)), 'valve': lambda: valve((0, 0, 0), 1.35, (0, 0, rad(-20))), 'booster': lambda: booster((0, 0, -.2), 1.4)}
    for n, f in I.items():
        with thing('item_'+n, (0, 40, 0)): f()
    return list(I)

CAMS = {
 'toilet': ((-.35, 2.4, 1.15), 0, 17, 2.7, ('hamper', 'gus_stuck', 'undies')),
 'roll':   ((1.02, 3.0, 1.0), 0, 6, 1.6, ()),
 'pipes':  ((PX, 3.2, PZ), 0, 0, 2.05, ('quibble', 'stool')),
 'horn':   ((2.0, 2.4, 1.35), 0, 9, 3.0, ('gus_free', 'quibble', 'stool', 'hamper', 'gus_stuck', 'undies')),
 'tub':    ((-2.4, -.35, 1.15), -90, 20, 2.9, ('ducky', 'otter0', 'otter1', 'otter2', 'otter3', 'otter4', 'hamper', 'gus_stuck', 'undies')),
 'shower': ((-2.5, 1.02, 2.3), -90, 4, 2.6, ('otter3', 'otter2', 'hamper', 'gus_stuck', 'undies')),
 'sink':   ((-.75, -2.9, 1.55), 180, 14, 2.1, ('hamper', 'gus_stuck', 'undies')),
 'cabinet':((1.75, -3.0, 2.2), 180, 4, 1.75, ()),
 'scales': ((1.55, -1.75, .25), 180, 50, 1.5, ('hamper', 'gus_stuck', 'undies')),
 'hamper': ((-.75, -1.15, 1.1), 18, 12, 2.3, ('gus_stuck', 'undies', 'scales')),
 'quibble':((2.6, 1.5, 1.35), 90, 8, 2.1, ('quibble',)),
 'door':   ((3.2, -.6, 1.7), 90, 5, 2.5, ()),
 'out':    ((2.4, -.6, 1.25), 90, 9, 4.3, ('door', 'scales', 'hamper', 'gus_stuck', 'undies', 'tub', 'bathwater', 'ducky', 'curtain', 'showerhat', 'quibble', 'otter0', 'otter1', 'otter2', 'otter3', 'otter4')),
}
FL = [W3('N', -1.13, .95, .5), W3('N', .43, .95, .44), W3('S', CX-.42, .22, 3.1)]
OVER_PTS = dict(flames=FL, bowl=W3('N', -.35, .78, .8), tub=W3('W', -.4, .82, 1.0), gus=(HAMP[0], HAMP[1], 1.6), gus2=(2.62, 2.5, 1.5), bum=(2.4, 2.5, .7), quib=W3('E', -1.2, 1.1, 1.35))
ZONES = {'toilet': ['toilet'], 'roll': ['roll'], 'pipes': ['board'], 'horn': ['horn'], 'tub': ['tub'], 'shower': ['curtain'], 'sink': ['sink'], 'cabinet': ['cabinet'], 'scales': ['scales'], 'hamper': ['hamper'], 'quibble': ['quibble'], 'door': ['door'], 'towels': ['rail']}
def owner(n):
    if n.startswith('otter'): return 'tub'
    if n.startswith('squirt'): return 'sink'
    return {'toilet': 'toilet', 'plunger': 'toilet', 'roll': 'roll', 'board': 'pipes', 'cover': 'pipes', 'horn': 'horn', 'tub': 'tub', 'bathwater': 'tub', 'ducky': 'tub', 'curtain': 'shower', 'showerhat': 'shower', 'sink': 'sink', 'cabinet': 'cabinet', 'cab_shut': 'cabinet', 'scales': 'scales', 'hamper': 'hamper', 'gus_stuck': 'hamper', 'undies': 'hamper', 'rail': 'quibble', 'tailtowel': 'quibble', 'stool': 'quibble', 'quibble': 'quibble', 'door': 'door', 'doorframe': 'door', 'mat_': 'door'}.get(n, '')
SWAPS = [('plunger', ['-plunger'], ['plunger']), ('cover', ['-cover'], ['cover']), ('cab', ['cab_open', '-cab_shut'], ['cab_open', 'cab_shut']), ('gus', ['-gus_stuck', '-undies'], ['gus_stuck', 'undies']), ('gus2', ['gus_free'], ['gus_free']), ('tail', ['-tailtowel'], ['tailtowel'])]
def close(v, b):
    P = lambda x, d, z, side='N': W3(side, x, d, z)
    if v == 'toilet': b.full(v); b.swap(v, 'noplunger', ['-plunger'], ['plunger']); b.pts(v, bowl=P(-.35, .78, .78), bowlx=P(-.35+.3, .78, .78), nose=P(-.35, .4, 1.24), flames=FL[:2], chain=P(.37, .2, 1.2)); b.rects(v, toilet='toilet', plunger='plunger')
    if v == 'roll': b.full(v); b.pts(v, a=P(1.02-.18, .4, 1.33), b=P(1.02+.18, .4, 1.33), spare=P(.98, .3, .2)); b.rects(v, roll='roll')
    if v == 'pipes': b.full(v); b.swap(v, 'off', ['-cover'], ['cover'], 6); b.pts(v, a=P(PX-2*PW_, .1, PZ+2*PW_), b=P(PX+2*PW_, .1, PZ-2*PW_), keyhole=P(PX, .2, PZ+.1)); b.rects(v, board='board')
    if v == 'horn': b.full(v); b.swap(v, 'off', ['-cover'], ['cover'], 6); b.pts(v, mouth=P(PX-1.5*PW_+.5, .62, .9), feet=(2.55, 2.55, 0), top=(2.55, 2.55, 1.9), valve=P(PX+.55, .2, 1.3), a=P(PX-2*PW_, .1, PZ+2*PW_), b=P(PX+2*PW_, .1, PZ-2*PW_)); b.rects(v, board='board', horn='horn')
    if v == 'tub':
        b.full(v); b.cut(v, 'front', ['tub']); b.pts(v, w=[P(x, d, .8, 'W') for x, d in ((-1.35, .78), (-.85, .62), (-.38, .8), (.05, .62), (-1.05, 1.02))], foot=[P(x, d, .5, 'W') for x, d in ((-1.35, .78), (-.85, .62), (-.38, .8), (.05, .62), (-1.05, 1.02))], one=P(-.85, .62, 1.5, 'W'), duck=P(-.6, 1.12, .8, 'W')); b.rects(v, tub='tub')
    if v == 'shower': b.full(v); b.swap(v, 'open', ['curtain_open', '-curtain', '-showerhat', 'mildew_bath'], ['curtain', 'mildew_bath', 'showerhat', 'curtain_open'], 10); b.pts(v, mouth=P(1.05, 1.3, 2.0, 'W'), hat=P(1.1, .8, 3.4, 'W')); b.rects(v, curtain='curtain')
    if v == 'sink':
        b.ghost(*[f'squirt{i}' for i in range(3)]); b.full(v)
        for i in range(3): b.cut(v, f'squirt{i}', [f'squirt{i}'])
        b.pts(v, mug=P(SX-.72, .3, 1.25, 'S'), basin=P(SX-.32, .4, 1.05, 'S'), glass=P(SX+.44, .52, 1.03, 'S'), glasstop=P(SX+.44, .52, 1.33, 'S'), spout=[P(SX+.2+i*.24, .36, 1.4, 'S') for i in range(3)], mirror=P(SX, .05, 2.4, 'S'))
    if v == 'cabinet':
        b.full(v); b.swap(v, 'open', ['cab_open', '-cab_shut'], ['cab_shut', 'cab_open']); b.pts(v, dial=[P(CX+i*.33, .47, 1.98, 'S') for i in (-1, 0, 1)], dialw=[P(CX-.09, .47, 1.87, 'S'), P(CX+.09, .47, 2.09, 'S')], soap=P(CX+.3, .3, 1.7, 'S'), fizz=P(CX-.3, .3, 1.7, 'S'), flames=FL[2:]); b.rects(v, door='cab_shut')
    if v == 'scales':
        a = rad(180); w = lambda x, y, z: (1.55+x*cos(a)-y*sin(a), -1.75+x*sin(a)+y*cos(a), z); b.full(v); b.pts(v, plate=w(0, .1, .17), d0=w(-.21, -.325, .18), d1=w(.21, -.215, .18)); b.rects(v, scales='scales')
    if v == 'hamper': b.full(v); b.cut(v, 'gus', ['gus_stuck', 'undies']); b.cut(v, 'front', ['hamper']); b.pts(v, face=(HAMP[0], HAMP[1]-.2, 1.6), rim=(HAMP[0], HAMP[1], .9), hand=(HAMP[0]-.7, HAMP[1]-.3, 1.25))
    if v == 'quibble': b.full(v); b.cut(v, 'sit', ['quibble']); b.swap(v, 'notail', ['-tailtowel'], ['tailtowel']); b.pts(v, mouth=P(-1.2, 1.1, 1.27, 'E'), seat=P(-1.2, .85, .665, 'E'), tail=P(-1.93, .2, 2.1, 'E'))
    if v == 'out': b.full(v); b.pts(v, floor=(1.2, -.6, 0), door=(3.3, -.6, 1.4), path=(4.2, -.6, 0))
    if v == 'door': b.full(v); b.pts(v, dial=P(DX, .22, 1.5, 'E'), sign=P(DX, .12, 1.02, 'E'), moon=P(DX, .1, 2.35, 'E')); b.rects(v, door='door')
