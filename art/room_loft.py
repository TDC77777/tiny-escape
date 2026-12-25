"""Room 6: the attic, on the night before Stinkmas."""
from shells import *
from kit import _bm, _add
from cast import *
import scene
TAG = scene.TAG; TAG.clear()
W1 = ['#8a5f48', '#7d5340', '#946850', '#85583f']; BEAM = mat('#5a3a34', .7, wood=.2); GOLD = mat('#e8b23a', .25, metal=.9); REDC = mat('#d2303c', .55, noise=.06, coat=.15); SNOW = mat('#f6f4ff', .9, sss=.1); PINE = mat('#2f7a4a', .85, noise=.2); SKYB = mat('#2a3f7a', .15, emit=.35); CHR = mat('#c8d0dc', .2, metal=.95)
BULB = ['#ff5a5a', '#ffd23a', '#5ad06a', '#5ab4ff', '#d07aff']; WRAP = [('#d2303c', '#ffe08a'), ('#2f8a5a', '#ffffff'), ('#3f6fc4', '#ffc23a'), ('#8a4ac4', '#8fe0b0'), ('#e8842a', '#fff3da'), ('#e05a9a', '#ffffff')]

def present(loc, s=(.3, .3, .3), k=0, rz=0, sc=1):
    with thing('+gift', loc, rz, sc):
        a, b = WRAP[k % 6]; m, r = mat(a, .4, coat=.3), mat(b, .35, coat=.4); x, y, z = s; box(s, (0, 0, z/2), m, .02); box((x*.2, y+.012, z+.012), (0, 0, z/2), r, .004); box((x+.012, y*.2, z+.012), (0, 0, z/2), r, .004)
        for q in (-1, 1): torus(.055, .016, (q*.05, 0, z+.035), r, (rad(90), q*.7, 0))
        sph(.026, (0, 0, z+.025), r)
def santahat(loc, s=1, rot=(0, 0, 0)):
    with thing('+sh', loc, 0, s, rot=rot): blob([((cos(a)*.24, sin(a)*.24, 0), .07) for a in [k*2*pi/14 for k in range(14)]], SNOW, voxel=.022); tube([(0, 0, 0), (0, 0, .16), (.04, 0, .3), (.16, 0, .38), (.3, 0, .3)], .24, REDC, radii=[1, .8, .56, .34, .12]); sph(.08, (.33, 0, .25), SNOW)
def antlers(loc, s=1, rot=(0, 0, 0)):
    with thing('+an', loc, 0, s, rot=rot):
        m = mat('#a5714a', .7, wood=.1); tube([(-.16, 0, 0), (0, 0, .05), (.16, 0, 0)], .02, REDC)
        for k in (-1, 1): tube([(k*.1, 0, .02), (k*.17, 0, .16), (k*.15, 0, .32), (k*.22, 0, .42)], .024, m); tube([(k*.17, 0, .16), (k*.29, 0, .22), (k*.31, 0, .32)], .02, m); tube([(k*.155, 0, .29), (k*.06, 0, .38)], .017, m)
def lens(loc, s=1, rot=(0, 0, 0)):
    with thing('+le', loc, 0, s, rot=rot): torus(.17, .03, (0, 0, 0), GOLD, (rad(90), 0, 0)); sph((.165, .04, .165), (0, 0, 0), mat('#a8e4ff', .03, coat=1, emit=.2)); tube([(-.09, -.045, .06), (-.03, -.05, .1)], .012, WHITE)
def megaphone(loc, s=1, rot=(0, 0, 0)):
    with thing('+mg', loc, 0, s, rot=rot): lathe([(.045, 0), (.06, .02), (.09, .2), (.22, .42), (.24, .42), (.24, .45), (.2, .45), (.08, .22), (.04, .02)], (.18, 0, 0), REDC, rot=(0, rad(-90), 0)); torus(.23, .02, (-.255, 0, 0), WHITE, (0, rad(90), 0)); tube([(.06, 0, -.07), (.05, 0, -.2), (.13, 0, -.21), (.13, 0, -.05)], .022, WHITE)
def cog(loc, r=.2, n=9, m=None, s=1, rot=(rad(90), 0, 0), d=.07):
    with thing('+cg', loc, 0, s, rot=rot):
        m = m or GOLD; cyl(r*.86, d, (0, 0, 0), m, bev=.008); [box((r*.36, r*.3, d*.96), (cos(a)*r*.95, sin(a)*r*.95, 0), m, .012, (0, 0, a)) for a in [k*2*pi/n for k in range(n)]]; cyl(r*.3, d*1.3, (0, 0, 0), BEAM, bev=.006); [cyl(r*.13, d*1.02, (cos(a)*r*.56, sin(a)*r*.56, 0), BEAM, bev=0) for a in [k*2*pi/5 for k in range(5)]]
def sprouts(loc, s=1, rot=(0, 0, 0)):
    with thing('+sp', loc, 0, s, rot=rot):
        lathe([(0, 0), (.17, 0), (.2, .03), (.21, .2), (.225, .21), (.2, .21), (0, .16)], (0, 0, 0), mat('#3f6fc4', .3, coat=.6)); [torus(.05, .014, (k*.235, 0, .14), mat('#3f6fc4', .3, coat=.6), (0, rad(90), 0)) for k in (-1, 1)]; Q = random.Random(4)
        for k in range(15): a = k*2.4; r = .15*math.sqrt(k/15); p = (cos(a)*r, sin(a)*r, .2+.07*(1-k/15)); sph(.056, p, mat('#8fc84a', .6, noise=.1)); [sph((.04, .02, .045), (p[0]+cos(q)*.03, p[1]+sin(q)*.03, p[2]+.012), mat('#6fa83a', .6), (0, .5, q), seg=12) for q in (0, 2.1, 4.2)]
        [tube([(x, 0, .36), (x+.03, 0, .43), (x-.02, 0, .5), (x+.01, 0, .56)], .009, mat('#c8ff7a', .9, emit=.5)) for x in (-.08, 0, .08)]
def sleighbody(s=1):
    G2 = GOLD; pts = [(-1.0, .42), (-1.12, .95), (-1.3, 1.25), (-1.12, 1.3), (-.82, .98), (-.2, .82), (.35, .8), (.78, 1.02), (1.1, 1.35), (1.32, 1.32), (1.28, 1.12), (1.05, .62), (.75, .42)]
    for y in (-.42, .42+.06): slab(pts, .06, REDC, (0, y, 0), bev=.015); tube([(x, y-.03, z) for x, z in pts[1:11]], .028, G2)
    box((1.9, .8, .06), (-.1, 0, .46), REDC, .01); box((.06, .84, .62), (-1.05, 0, .82), REDC, .02); box((.5, .8, .14), (-.62, 0, .72), mat('#6a2030', .9), .05)
    for y in (-.36, .36): tube([(-1.3, y, .12), (-.6, y, .06), (.6, y, .06), (1.3, y, .1), (1.62, y, .3), (1.6, y, .55), (1.42, y, .56)], .035, G2); [tube([(x, y, .08), (x*.92, y, .46)], .026, G2, spline=False) for x in (-.7, 0, .7)]
def sleighicon(loc, s=1):
    with thing('+si', loc, 0, s, rot=(0, 0, 0)):
        sleighbody(); Q = random.Random(2)
        for k in range(9): present((-.75+.22*(k % 5)+Q.uniform(-.04, .04), Q.uniform(-.2, .2), .7+.24*(k//5)), (.27, .27, .26), k, Q.uniform(-.4, .4))
# ---------- places
TX = -2.15
def tree():
    with at('tree', 'N', TX, .95, tag=False):
        cyl(.12, .5, (0, 0, .3), BEAM); lathe([(0, 0), (.3, 0), (.36, .32), (.3, .32), (0, .28)], (0, 0, 0), REDC); Q = random.Random(5)
        for i, (r, z, h) in enumerate(((.95, .5, 1.0), (.78, 1.1, .95), (.6, 1.68, .85), (.4, 2.2, .75))): lathe([(0, z-.02), (r*.9, z), (r, z+.06), (r*.55, z+h*.45), (.04, z+h)], (0, 0, 0), PINE); [sph((.13, .13, .07), (cos(a)*r*.93, sin(a)*r*.93, z+.02), PINE, seg=14) for a in [k*2*pi/(12-i*2) for k in range(12-i*2)]]
        for k in range(24): z = Q.uniform(.75, 2.6); a = Q.uniform(-pi, 0); r = max(.1, .98-(z-.5)*.36); sph(.06, (cos(a)*r*.86, sin(a)*r*.86, z), mat(BULB[k % 5], .15, coat=1), seg=16)
        slab([(cos(pi/2+k*pi/5)*(.2 if k % 2 == 0 else .09), sin(pi/2+k*pi/5)*(.2 if k % 2 == 0 else .09)) for k in range(10)], .05, mat('#ffd84a', .2, metal=.3, emit=1.2), (0, .02, 3.05), bev=.008)
        for x, y, k in ((-.5, -.75, 1), (.35, -.85, 3)): present((x, y, 0), (.36, .32, .3), k, .3*x)
    with at('heap', 'N', TX+1.15, 1.15, tag=False):
        Q = random.Random(8)
        for k in range(5): P = [(Q.uniform(-.36, .36), Q.uniform(-.3, .3), Q.uniform(.03, .28)) for _ in range(9)]; tube(P, .012, mat('#2a5a3a', .6)); [sph(.036, p, mat(BULB[(i+k) % 5], .2, emit=.5), seg=12) for i, p in enumerate(P)]
KX = -.05
def trunk():
    with at('trunk', 'N', KX, .5, tag=False):
        T_ = mat('#6a4a8a', .5, coat=.2, noise=.06); box((1.5, .85, .7), (0, 0, .37), T_, .04); [box((.08, .9, .74), (x, 0, .37), GOLD, .015) for x in (-.72, .72)]
    with at('trunk_shut', 'N', KX, .5, tag=False): cyl(.44, 1.5, (0, 0, .72), mat('#6a4a8a', .5, coat=.2, noise=.06), rot=(0, rad(90), 0)); [cyl(.455, .09, (x, 0, .72), GOLD, rot=(0, rad(90), 0)) for x in (-.7, .7)]; box((.98, .1, .4), (0, -.43, .62), GOLD, .03); [box((.18, .04, .27), (-.33+i*.22, -.485, .62), CREAM, .01) for i in range(4)]
    with at('trunk_open', 'N', KX, .5, tag=False): box((1.4, .75, .02), (0, 0, .73), BLACK, 0); box((1.5, .12, .85), (0, .42, 1.12), mat('#6a4a8a', .5, coat=.2, noise=.06), .05); [blob([((x, y, .74), (.2, .16, .07))], mat(c, .9), voxel=.03) for x, y, c in ((-.4, 0, '#d2303c'), (.1, .1, '#2f8a5a'), (.42, -.05, '#d8b47a'))]
    with at('perch', 'N', KX): box((2.3, .16, .16), (0, -.3, 3.55), BEAM, .03); [tube([(s*1.0, -.3, 3.6), (s*1.0, -.3, 4.2)], .02, ROPE, spline=False) for s in (-1, 1)]
    for i in range(4):
        x = -.78+i*.52
        with at(f'bat{i}', 'N', KX+x, .3+.07*(i % 2)): 
            with thing('+up', (0, 0, 3.02), 0, rot=(0, pi, 0)): bat((0, 0, 0), 0, 1.15)
            box((.32, .03, .34), (0, -.2, 2.5), CREAM, .02); [tube([(q*.12, -.18, 2.66), (q*.07, -.12, 2.86)], .008, ROPE, spline=False) for q in (-1, 1)]
SX = 2.0
def scope():
    with at('roundwin', 'N', SX+.1): torus(.74, .09, (0, -.02, 2.55), BEAM, (rad(90), 0, 0)); cyl(.7, .03, (0, .0, 2.55), SKYB, rot=(rad(90), 0, 0), bev=0, seg=48); [box((.05, .06, 1.4), (0, -.04, 2.55), BEAM, .01), box((1.4, .06, .05), (0, -.04, 2.55), BEAM, .01)]; sph(.12, (.3, -.02, 2.85), mat('#ffe9a8', emit=1.5)); [sph(.014, (x, -.03, 2.55+z), mat('#ffffff', emit=3), seg=8) for x, z in ((-.4, .2), (-.2, .45), (-.3, -.3), (.2, -.4), (.45, -.1), (-.5, -.05))]
    with at('scope', 'N', SX, 1.0, tag=False):
        for a in (.6, 2.7, 4.7): tube([(0, 0, 1.25), (cos(a)*.5, sin(a)*.5, 0)], .035, BEAM, spline=False)
        with thing('+t', (0, 0, 1.4), 0, rot=(rad(-68), 0, 0)): cyl(.13, .7, (0, 0, .35), GOLD); cyl(.1, .5, (0, 0, -.2), mat('#6a4a8a', .4, coat=.4)); cyl(.075, .16, (0, 0, -.5), GOLD); torus(.14, .02, (0, 0, .7), BEAM); torus(.105, .015, (0, 0, 0), GOLD)
def bdoors():
    doorframe(BEAM)
    with at('door', 'E', DX):
        for s in (-1, 1): box((.73, .1, 2.95), (s*.375, .02, 1.5), mat('#7a4a3a', .65, wood=.18), .02); [box((.68, .05, .12), (s*.375, -.05, z), BEAM, .01) for z in (.35, 1.5, 2.65)]; tube([(s*.08, -.07, .4), (s*.66, -.07, 1.45)], .05, BEAM, spline=False); torus(.09, .018, (s*.1, -.1, 1.65), IRON, (rad(90), 0, 0))
        torus(.3, .07, (0, -.12, 2.15), PINE, (rad(90), 0, 0)); [sph(.035, (cos(a)*.3, -.2, 2.15+sin(a)*.3), RED, seg=12) for a in [k*2*pi/7 for k in range(7)]]; slab([(0, 0), (.16, .1), (.16, -.1)], .03, REDC, (0, -.17, 1.86)); slab([(0, 0), (-.16, .1), (-.16, -.1)], .03, REDC, (0, -.17, 1.86))
    with at('chain', 'E', DX): tube([(-.7, -.14, 2.9), (0, -.2, 1.0), (.7, -.14, 2.9)], .025, IRON)
QX = -1.95
def gifts():
    with at('pile', 'E', QX, .75, tag=False):
        present((0, .05, 0), (.95, .8, .5), 0); present((-.62, -.22, 0), (.36, .36, .34), 2, .3); present((.62, -.2, 0), (.38, .34, .42), 1, -.2)
    quokka('quibble', W3('E', QX, .72, .5), RZ['E']+rad(8), .95, face='smile')
CX = 2.35
def cupboard():
    M = mat('#3f7a6a', .5, wood=.06, coat=.2); M2 = mat('#346658', .5, coat=.2)
    with at('cup', 'E', CX, .3, tag=False): box((1.2, .56, 2.3), (0, 0, 1.17), M, .04); box((1.3, .64, .1), (0, 0, 2.36), M2, .03); blob([((x, -.1, 2.44), (.2, .22, .07)) for x in (-.4, -.1, .2, .45)], SNOW, voxel=.03)
    with at('cup_shut', 'E', CX, .3, tag=False): box((1.02, .07, 2.05), (0, -.29, 1.18), M2, .03); box((.86, .05, .86), (0, -.33, 1.35), mat('#2a2338', .5), .03); sph(.045, (.4, -.36, .6), GOLD)
    with at('cup_open', 'E', CX, .3, tag=False): box((1.02, .02, 2.05), (0, -.28, 1.18), mat('#1a1524', .9), 0); [box((1.0, .34, .04), (0, -.36, z), M2, .01) for z in (.7, 1.45)]; box((.06, .95, 2.05), (.55, -.74, 1.18), M2, .03); [present((x, -.38, 1.47), (.24, .22, .2), k) for x, k in ((-.3, 4), (.28, 5))]
PX = 1.45
def portrait():
    with at('portrait', 'W', PX): box((1.9, .1, 1.9), (0, -.05, 2.35), mat('#3a2350', .6), .02); [box((2.04, .18, .13), (0, -.08, 2.35+k*.98), GOLD, .04) for k in (-1, 1)]; [box((.13, .18, 2.04), (k*.98, -.08, 2.35), GOLD, .04) for k in (-1, 1)]; [sph(.09, (a*.98, -.16, 2.35+b*.98), GOLD) for a in (-1, 1) for b in (-1, 1)]; box((.6, .06, .18), (0, -.12, 1.2), GOLD, .02)
    with at('portrait_open', 'W', PX): box((1.84, .02, 1.84), (0, -.11, 2.35), BLACK, 0); box((1.7, .3, .05), (0, -.16, 1.56), BEAM, .01)
    with at('chair', 'W', PX, .7, tag=False): box((.8, .7, .16), (0, 0, .42), REDC, .06); box((.8, .16, .75), (0, .32, .82), REDC, .07); [box((.14, .7, .4), (s*.42, 0, .55), REDC, .06) for s in (-1, 1)]; [cyl(.04, .35, (s*.33, y, .17), BEAM) for s in (-1, 1) for y in (-.27, .27)]
MX = -1.55
def hammock():
    with at('hammock', 'W', MX, .95, tag=False):
        n = 9; P = [(-1.25+2.5*i/8, 0, .72+.55*abs(i/4-1)**2) for i in range(n)]
        def f(bm):
            v = [[bm.verts.new((x, -.42+.84*j/6, z+.1*((j/3-1)**2)*(1.3-abs(x)))) for j in range(7)] for x, _, z in P]; [bm.faces.new((v[i][j], v[i+1][j], v[i+1][j+1], v[i][j+1])) for i in range(n-1) for j in range(6)]
        o = _add(_bm(f), mat('#d8b47a', .95, noise=.12)); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .03
        for s in (-1, 1): [tube([(s*1.25, y, 1.3), (s*1.6, 0, 1.75)], .014, ROPE, spline=False) for y in (-.38, -.1, .1, .38)]; cyl(.07, 2.2, (s*1.62, 0, 1.1), BEAM); lathe([(0, 0), (.24, 0), (.2, .06), (0, .06)], (s*1.62, 0, 0), BEAM)
    with at('sleeper', 'W', MX, .95, tag=False):   # the witch, asleep under a blanket
        SK = mat('#f0b9a0', .6, sss=.12); blob([((-.5+k*.22, 0, .98-.05*math.sin(k)), (.24, .3, .17)) for k in range(6)], mat('#7a4ac4', .9, noise=.1), voxel=.03)
        sph((.22, .21, .22), (-.86, -.02, 1.24), SK); blob([((-.86, -.24, 1.24), (.045, .1, .045))], SK, voxel=.012); [tube([(-.86+k*.05, -.2, 1.32), (-.86+k*.11, -.2, 1.315)], .011, BLACK) for k in (-1, 1)]; sph((.05, .03, .04), (-.86, -.2, 1.13), BLACK); [blob([((-.86+k*.2, .02, 1.2), (.1, .16, .16))], mat('#e07a2a', .9, noise=.15), voxel=.02) for k in (-1, 1)]; hat((-.9, .02, 1.42), .62, None, (rad(-6), rad(-18), 0)); blob([((.78, -.1, 1.05), (.1, .1, .16)), ((.95, -.1, 1.1), (.08, .08, .08))], REDC, voxel=.02); blob([((.72, .16, 1.08), (.1, .1, .16)), ((.9, .16, 1.12), (.08, .08, .08))], REDC, voxel=.02)
GX = -1.5
def gears():
    with at('gears', 'S', GX): box((2.3, .12, 1.9), (0, -.05, 2.2), mat('#4a3a5a', .6, wood=.08), .03); [box((2.42, .18, .1), (0, -.08, 2.2+k*.97), BEAM, .02) for k in (-1, 1)]; [box((.1, .18, 2.0), (k*1.18, -.08, 2.2), BEAM, .02) for k in (-1, 1)]; tube([(1.05, -.14, 3.1), (1.2, -.2, 3.9)], .02, IRON, spline=False)
    with at('gbench', 'S', GX, .35, tag=False): box((2.3, .6, .08), (0, 0, .95), PLANK, .02); [box((.1, .5, .92), (s*1.05, 0, .47), PLANK, .02) for s in (-1, 1)]; [present((x, .02, 0), (.4, .36, h), k, rz) for x, h, k, rz in ((-.55, .4, 3, .2), (.1, .55, 0, -.1), (.62, .34, 4, .3))]
BX = 1.6
def balance():
    with at('balance', 'S', BX, .75, tag=False):
        box((2.3, .9, .08), (0, 0, .8), PLANK, .025); [box((.1, .1, .78), (x, y, .39), PLANK, .02) for x in (-1.05, 1.05) for y in (-.36, .36)]; lathe([(0, 0), (.3, 0), (.3, .05), (.07, .1), (.05, .9), (.09, .95), (0, 1.02)], (0, .1, .84), GOLD)
    with at('stockings', 'S', BX): tube([(-1.1, -.06, 3.2), (0, -.06, 3.05), (1.1, -.06, 3.2)], .014, ROPE); [(blob([((x, -.12, 2.85), (.11, .07, .2)), ((x+.02, -.12, 2.62), (.11, .07, .1)), ((x+.14, -.13, 2.57), (.1, .065, .075))], mat(c, .9, noise=.1), voxel=.018), box((.26, .16, .1), (x, -.12, 3.02), SNOW, .03)) for x, c in ((-.75, '#d2303c'), (0, '#2f8a5a'), (.75, '#d2303c'))]
S0 = (-.25, -.7)
def sleigh():
    with thing('sleigh', (*S0, 0)): sleighbody()
    gus('gus_s', (S0[0]-1.55, S0[1]+.0, 0), rad(75), 'stand', 'hungry')
    with thing('gushat', (S0[0]-1.55, S0[1], 1.66), rad(75)): santahat((0, 0, 0), .95)
    with thing('load', (*S0, 0)):
        Q = random.Random(2); [present((-.72+.26*(k % 5)+Q.uniform(-.04, .04), Q.uniform(-.2, .2), .52+.27*(k//5)), (.28, .3, .27), k, Q.uniform(-.3, .3)) for k in range(9)]
OT = [(1.0, 1.35), (.45, 1.75), (1.55, 1.75), (.95, 2.1), (1.95, 1.3)]
RT = [(1.75, -1.0), (1.75, -.4), (2.35, -1.0), (2.35, -.4), (2.9, -.7)]
def otters():
    for i, (x, y) in enumerate(OT): otter(f'otter{i}', (x, y, 0), rad(150+i*17), .82, i=i)
    with thing('tangle', (0, 0, 0)):
        Q = random.Random(3); P = []
        for k in range(26): a = k*1.3; x, y = OT[k % 5]; P.append((x+cos(a)*.3, y+sin(a)*.28, .25+Q.uniform(0, .5)))
        tube(P, .013, mat('#2a5a3a', .6)); [sph(.042, p, mat(BULB[i % 5], .2, emit=.7), seg=12) for i, p in enumerate(P)]
    with thing('team', (0, 0, 0)): pass
    for i, (x, y) in enumerate(RT): otter('team', (x, y, 0), -pi/2, .74, i=i)
    with thing('team'):
        for x, y in RT: antlers((x+.0, y, .8), .8, (0, 0, -pi/2))
        [tube([(1.0, y-.0, .55), (1.75, y, .42), (2.35, y, .42), (2.9, -.7, .42)], .015, REDC, spline=False) for y in (-1.0, -.4)]
def decor():
    for s in 'NESW':
        with at('gar'+s, s, 0):
            P = [(-3.25+6.5*i/12, -.12, 3.95-.2*abs(math.sin(i*pi/4))) for i in range(13)]; tube(P, .045, PINE); [sph(.05, (x, y-.05, z-.05), mat(BULB[i % 5], .2, emit=2.0), seg=12) for i, (x, y, z) in enumerate(P)]
    with thing('rugx', (-.25, -.7, .006)): lathe([(0, 0), (1.35, 0), (1.35, .012), (0, .018)], (0, 0, 0), mat('#8a2f45', .95, noise=.1), scale=(1.35, .8, 1)); torus(1.2, .02, (0, 0, .014), GOLD).scale = (1.35, .8, .5)
    with at('webN', 'N', 0): cobweb((3.15, -.05, 3.6), .6)
def tops():
    """Up on the roofs, for the ending."""
    R1, R2 = mat('#6a4a7a', .8, noise=.12), mat('#5a3f6a', .8, noise=.12); Q = random.Random(6)
    with thing('tops', (0, 80, 0)):
        for r in range(-5, 9):
            for i in range(17): box((.46, .5, .07), (-3.9+i*.49+(r % 2)*.24, -1.6+r*.42, -.1+r*.05), Q.choice((R1, R2)), .03, (rad(7), Q.uniform(-.02, .02), 0))
        blob([((Q.uniform(-3.8, 3.8), y_, -.03+(y_+1.6)*.12), (Q.uniform(.4, .75), Q.uniform(.35, .55), .13)) for y_ in [Q.uniform(-3.4, 1.7) for _ in range(26)]], SNOW, voxel=.06)
        B = [mat(c, .85, noise=.15) for c in ('#b0604a', '#9a5240', '#a85a46')]
        for x, y, h in ((2.35, 1.5, 1.35), (-2.7, 1.8, 1.0)):
            for r in range(int(h/.16)): [box((.27, .5, .14), (x-.29+k*.29, y, .25+r*.16), Q.choice(B), .015) for k in range(3)]
            box((1.0, .62, .1), (x, y, .3+h), mat('#7a4a40', .8), .02); blob([((x+q, y, .4+h), (.2, .3, .08)) for q in (-.35, -.1, .15, .36)], SNOW, voxel=.04); [lathe([(0, 0), (.13, 0), (.11, .3), (.14, .32), (.14, .36), (0, .34)], (x+q, y, .35+h), mat('#c0683f', .7)) for q in (-.22, .22)]
        for k, (x, y) in enumerate(((-1.5, 1.3), (1.2, 1.7), (-.6, 1.9), (.3, 1.4))): present((x, y, .3), (.45, .42, .4), k+1, .3*k)
def build():
    ground('#e6e8ff', ('#d2303c', '#2f8a5a', '#ffffff'), '#c8d8ff', 12); 
    with thing('floor'):
        box((2*H+.34, 2*H+.34, .1), (0, 0, -.1), BEAM, .02); n = 13; [box((2*H/n-.016, 2*H/3-.016, .09), (-H+2*H/n*(i+.5), -H+2*H/3*(j+.5), -.045), mat(W1[(i*2+j*3) % 4], .55, wood=.2), .012) for i in range(n) for j in range(3)]
    walls(wall_wood(['#9a7058', '#8f664f', '#a37a60'], 10, True), post='#5a3a34', sill='#5a3a34', skirt='#5a3a34')
    tree(); trunk(); scope(); bdoors(); gifts(); cupboard(); portrait(); hammock(); gears(); balance(); sleigh(); otters(); decor(); tops()
HIDE0 = ['trunk_open', 'cup_open', 'portrait_open', 'load', 'team', 'tops']
def lights(point, area):
    point('treep', 30, .5, '#ffd9a0', W3('N', TX, 1.7, 1.8)); point('fairy', 26, .5, '#ffb0a0', W3('S', 0, 1.0, 3.4)); point('moonw', 26, .5, '#a8c8ff', W3('N', SX, .9, 2.6)); point('fairy2', 26, .5, '#ffd08a', W3('W', 0, 1.0, 3.3)); point('low', 12, .4, '#ffcf8a', (0, 0, 2.6)); point('fire', 0, .2, '#ff7a22', (0, 0, 9)); point('fire2', 0, .2, '#ff7a22', (0, 0, 9))
def items():
    I = {'lens': lambda: lens((0, 0, 0), 1.25, (0, rad(8), 0)), 'megaphone': lambda: megaphone((0, 0, .06), 1.05, (0, rad(-14), rad(14))), 'cog': lambda: cog((0, 0, 0), .22, 9, GOLD, 1.05, (rad(76), 0, 0)), 'sprouts': lambda: sprouts((0, 0, -.27), .95, (rad(8), 0, 0)), 'santahat': lambda: santahat((-.05, 0, -.16), .95), 'antlers': lambda: antlers((0, 0, -.2), 1.0), 'x_sleigh': lambda: sleighicon((-.03, 0, -.21), .235)}
    for k in range(6): I[f'gift{k}'] = lambda k=k: present((0, 0, -.2), (.4, .36, .36), k, rad(18), 1.05)
    for n, f in I.items():
        with thing('item_'+n, (0, 40, 0)): f()
    return list(I)
OO = tuple(f'otter{i}' for i in range(5))+('tangle',); SL = ('sleigh', 'gus_s', 'gushat', 'rugx'); QB = ('quibble', 'pile')
CAMS = {
 'tree':    ((TX+.35, 2.35, 1.35), 0, 12, 3.0, (*SL, 'hammock', 'sleeper', 'heap', 'chair', 'portrait')),
 'trunk':   ((KX, 2.8, 1.9), 0, 5, 2.55, (*OO, *SL)),
 'scope':   ((SX, 2.4, 1.75), 0, 8, 2.4, (*OO, *SL, *QB)),
 'cup':     ((2.95, -CX, 1.3), 90, 4, 1.95, (*SL, 'balance', 'stockings', 'gbench', 'gears')),
 'door':    ((3.2, -.6, 1.6), 90, 5, 2.5, (*SL,)),
 'quibble': ((2.55, -QX, 1.15), 90, 8, 2.2, (*OO, 'quibble', 'scope')),
 'portrait':((-3.2, PX, 1.85), -90, 4, 2.6, (*SL, 'tree')),
 'hammock': ((-2.35, MX, 1.25), -90, 12, 3.5, (*SL, 'balance', 'cup', 'cup_shut', 'gbench')),
 'gears':   ((-GX, -3.1, 1.95), 180, 4, 2.7, (*SL,)),
 'balance': ((-BX, -2.55, 1.55), 180, 7, 2.75, (*SL, 'hammock', 'sleeper')),
 'sleigh':  ((-.45, -.7, 1.0), 0, 14, 4.3, (*OO, 'gus_s', 'gushat', 'balance', 'gbench', 'hammock', 'sleeper', 'gears', 'stockings')),
 'out':     ((0, 80, 1.1), 0, 9, 5.2, ()),
}
OVER_PTS = dict(tree=[W3('N', TX+x, .95+.6, z) for x, z in ((-.5, .9), (.4, 1.2), (-.2, 1.7), (.25, 2.1), (0, 2.5), (.6, .8))], star=W3('N', TX, .95, 3.1), gus=(S0[0]-1.55, S0[1], 2.1), bum=(S0[0]-1.7, S0[1], .8), quib=W3('E', QX, 1.0, 1.35), z=W3('W', MX-.86, 1.0, 1.6), bats=W3('N', KX, .4, 3.0), otter=(1.2, 1.7, 1.0), win=W3('N', SX, .3, 2.6))
ZONES = {'tree': ['tree'], 'trunk': ['trunk'], 'scope': ['scope'], 'cup': ['cup'], 'door': ['door'], 'quibble': ['quibble'], 'portrait': ['portrait'], 'hammock': ['hammock'], 'gears': ['gears'], 'balance': ['balance'], 'sleigh': ['sleigh'], 'lights': ['tangle']}
def owner(n):
    if n.startswith('otter') or n == 'tangle': return 'lights'
    if n.startswith('bat') and n[3:].isdigit(): return 'trunk'
    return {'tree': 'tree', 'heap': 'lights', 'trunk': 'trunk', 'trunk_shut': 'trunk', 'perch': 'trunk', 'scope': 'scope', 'roundwin': 'scope', 'cup': 'cup', 'cup_shut': 'cup', 'door': 'door', 'doorframe': 'door', 'chain': 'door', 'quibble': 'quibble', 'pile': 'quibble', 'portrait': 'portrait', 'chair': 'portrait', 'hammock': 'hammock', 'sleeper': 'hammock', 'gears': 'gears', 'gbench': 'gears', 'balance': 'balance', 'sleigh': 'sleigh', 'gus_s': 'sleigh', 'gushat': 'sleigh', 'load': 'sleigh', 'team': 'sleigh'}.get(n, '')
SWAPS = [('trunk', ['trunk_open', '-trunk_shut'], ['trunk_open', 'trunk_shut']), ('cup', ['cup_open', '-cup_shut'], ['cup_open', 'cup_shut']), ('lights', ['-tangle', '-heap', *['-'+f'otter{i}' for i in range(5)]], ['tangle', 'heap', *[f'otter{i}' for i in range(5)]]), ('team', ['team'], ['team']), ('load', ['load'], ['load']), ('door', ['-door', '-chain'], ['door', 'chain']), ('up', ['-sleeper'], ['sleeper']), ('portrait', ['portrait_open'], ['portrait_open'])]
def close(v, b):
    P = lambda x, d, z, side='N': W3(side, x, d, z)
    if v == 'tree': b.full(v); b.rects(v, tree='tree'); b.pts(v, bulb=[P(TX+x, .95+y, z) for x, y, z in ((-.55, .55, .85), (.5, .6, .95), (0, .8, 1.0), (-.35, .55, 1.4), (.4, .5, 1.5), (.05, .5, 1.75), (-.2, .35, 2.1), (.2, .3, 2.3))], star=P(TX, 1.0, 3.05), a=P(TX-.75, 1.7, 2.75), b=P(TX+1.75, 1.7, .35))
    if v == 'trunk': b.full(v); b.swap(v, 'open', ['trunk_open', '-trunk_shut'], ['trunk_open', 'trunk_shut']); b.pts(v, board=[P(KX-.78+i*.52, .53, 2.5) for i in range(4)], w=[P(KX-.33+i*.22, 1.01, .62) for i in range(4)], wa=P(KX-.42, 1.01, .75), wb=P(KX-.24, 1.01, .49), inside=P(KX, .6, .8), bat=[P(KX-.78+i*.52, .4, 3.0) for i in range(4)]); b.rects(v, trunk='trunk', lid='trunk_shut')
    if v == 'scope': b.full(v); b.rects(v, scope='scope', window='roundwin'); b.pts(v, eye=P(SX, 1.5, 1.2), win=P(SX+.1, .05, 2.55))
    if v == 'cup': b.full(v); b.swap(v, 'open', ['cup_open', '-cup_shut'], ['cup_open', 'cup_shut']); b.pts(v, pad=P(CX, .66, 1.35, 'E'), pa=P(CX-.43, .66, 1.78, 'E'), pb=P(CX+.43, .66, .92, 'E'), shelf=P(CX, .7, .9, 'E')); b.rects(v, door='cup_shut', cup='cup')
    if v == 'door': b.full(v); b.swap(v, 'open', ['-door', '-chain'], ['door', 'chain']); b.rects(v, door='door'); b.pts(v, a=P(DX, .1, 1.6, 'E'))
    if v == 'quibble': b.full(v); b.pts(v, seat=P(QX, .72, .51, 'E'), mouth=P(QX, 1.02, 1.14, 'E'))
    if v == 'portrait': b.full(v); b.swap(v, 'open', ['portrait_open'], ['portrait_open']); b.pts(v, a=P(PX-.9, .11, 3.25, 'W'), b=P(PX+.9, .11, 1.45, 'W'), tag=P(PX, .16, 1.2, 'W'), shelf=P(PX, .3, 1.75, 'W')); b.rects(v, portrait='portrait')
    if v == 'hammock': b.full(v); b.swap(v, 'up', ['-sleeper'], ['sleeper']); b.pts(v, face=P(MX-.86, 1.2, 1.24, 'W'), mid=P(MX, 1.0, 1.0, 'W'), floor=P(MX+.2, 1.6, 0, 'W')); b.rects(v, hammock='hammock', sleeper='sleeper')
    if v == 'gears': b.full(v); b.pts(v, a=P(GX-1.13, .12, 3.12, 'S'), b=P(GX+1.13, .12, 1.28, 'S'), tray=[P(GX-.9+i*.45, .5, .99, 'S') for i in range(5)]); b.rects(v, gears='gears', bench='gbench')
    if v == 'balance': b.full(v); b.pts(v, pivot=P(BX, .65, 1.86, 'S'), arm=P(BX+.95, .65, 1.86, 'S'), table=P(BX, 1.0, .84, 'S'), front=P(BX, 1.2, .5, 'S')); b.rects(v, balance='balance')
    if v == 'sleigh': b.full(v); b.swap(v, 'load', ['load'], ['load']); b.cut(v, 'team', ['team']); b.swap(v, 'door', ['-door', '-chain'], ['door', 'chain']); b.pts(v, gus=(S0[0]-1.55, S0[1]-.1, 0), seat=(S0[0], S0[1], .8), front=(S0[0]+1.4, S0[1], .6)); b.rects(v, sleigh='sleigh')
    if v == 'out':
        b.st.show('tops')
        for n in ('key', 'rim'): b.st.lights[n].location.y += 80
        b.full(v); b.pts(v, floor=(0, 79, .1), pot=[(2.35, 81.5, 2.0), (-2.7, 81.8, 1.7)])
