"""Room 4: the greenhouse."""
from shells import *
from kit import _bm, _add
from cast import *
import scene
TAG = scene.TAG; TAG.clear()
TERRA = mat('#c0683f', .7, noise=.1); TERRA2 = mat('#a85532', .7, noise=.1); SOIL = mat('#4a3228', .98, noise=.3); STEM = mat('#5f9a3c', .6, noise=.1); LF = [mat(c, .55, noise=.1, coat=.15) for c in ('#4f9a4a', '#6fb23c', '#3f8a5a', '#83c04a')]; FR = mat('#e9efe2', .4, coat=.3); STEEL = mat('#c8d0d8', .25, metal=.9); GOLD = mat('#e2ab3a', .28, metal=.9); POTW = mat('#9a6a45', .6, wood=.18)
FLOW = [('#e84a4a', 5), ('#ffc83a', 8), ('#4aa3f0', 3), ('#b45cf0', 6)]    # colour and number of petals

def leaf(loc, L=.4, w=.12, az=0, tilt=-.5, m=None, curl=0):
    with thing('+lf', loc, 0, 1, rot=(tilt, curl, az)): sph((w, L/2, .018), (0, -L/2, 0), m or R.choice(LF), seg=20)
def tuft(loc, n=8, L=.45, w=.1, up=.7, ms=None):
    for k in range(n): leaf(loc, L*R.uniform(.75, 1.1), w, k*2*pi/n+R.uniform(-.2, .2), -up*R.uniform(.6, 1.2), R.choice(ms or LF))
def planter(loc, r=.2, h=.26, m=None): lathe([(0, 0), (r*.72, 0), (r*.95, h*.78), (r*1.08, h*.78), (r*1.08, h), (r*.9, h), (r*.86, h*.86), (0, h*.86)], loc, m or TERRA); sph((r*.87, r*.87, .03), (loc[0], loc[1], loc[2]+h*.88), SOIL)
def bloom(loc, n, col, s=1, mid='#6a3f1a', rot=(0, 0, 0), long=1):
    with thing('+bl', loc, 0, s, rot=rot):
        m = mat(col, .55, sss=.08, coat=.15)
        for k in range(n):
            a = pi/2+k*2*pi/n; r = .15*long
            with thing('+p', (0, 0, 0), 0, rot=(0, -a, 0)): sph((.12*long, .026, min(.095, .42/n)), (r, -.01*(k % 2), 0), m, seg=24)
        sph((.075, .05, .075), (0, -.03, 0), mat(mid, .7, noise=.2))
def vine(pts, r=.035, m=None, every=1):
    tube(pts, r, m or STEM)
    for i, p in enumerate(pts[1:]):
        if i % every == 0: leaf(p, .22, .07, R.uniform(0, 6.3), R.uniform(-.8, .6))
# ---------- things to carry
def snips(loc, s=1, rot=(0, 0, 0)):
    with thing('+snips', loc, 0, s, rot=rot):
        for k in (-1, 1):
            with thing('+b', (0, k*.012, 0), 0, rot=(0, k*rad(13), 0)): slab([(-.025, 0), (.03, 0), (.035, .16), (0, .27), (-.02, .2)], .014, STEEL, bev=.003); tube([(0, 0, 0), (k*.02, 0, -.1), (k*.075, 0, -.2), (k*.05, 0, -.3)], .026, RED)
        sph(.024, (0, -.02, .01), GOLD)
def magicbean(loc, s=1, rot=(0, 0, 0)):
    with thing('+mb', loc, 0, s, rot=rot):
        blob([((-.09, 0, .05), (.1, .075, .09)), ((0, 0, -.0), (.09, .072, .08)), ((.09, 0, .05), (.1, .075, .09))], mat('#8fe03a', .2, coat=.8, emit=.25, sss=.2), voxel=.012); tube([(-.02, -.02, .08), (.0, -.02, .16), (.06, -.02, .19), (.07, -.02, .15)], .012, STEM); leaf((.02, -.02, .17), .12, .04, 1.2, .4)
        for x, z, r in ((-.1, .08, .012), (.1, .02, .014), (.06, .09, .01)): sph((r, .006, r), (x, -.074, z), CREAM, seg=12)
def mirror(loc, s=1, rot=(0, 0, 0)):
    with thing('+mir', loc, 0, s, rot=rot): torus(.15, .025, (0, 0, .1), GOLD, (rad(90), 0, 0)); cyl(.145, .02, (0, 0, .1), mat('#dff4ff', .04, metal=.6, coat=1, emit=.12), rot=(rad(90), 0, 0), bev=0); lathe([(0, 0), (.028, 0), (.022, .06), (.03, .12), (.02, .2), (0, .2)], (0, 0, -.26), GOLD); sph(.024, (0, -.01, -.06), RED)
def trowel(loc, s=1, rot=(0, 0, 0)):
    with thing('+tr', loc, 0, s, rot=rot): slab([(-.07, .02), (.07, .02), (.075, -.14), (0, -.27), (-.075, -.14)], .018, STEEL, bev=.006); tube([(0, -.01, .02), (0, .02, .08), (0, -.01, .13)], .014, STEEL); lathe([(0, 0), (.026, 0), (.034, .05), (.027, .12), (.036, .19), (0, .2)], (0, -.01, .12), mat('#3f8fd0', .4, coat=.5))
def sock(loc, s=1, rot=(0, 0, 0)):
    with thing('+so', loc, 0, s, rot=rot):
        for i in range(8): z = .2-i*.036; torus(.062+.004*(i == 0), .021, (0, 0, z), CREAM if i % 2 else mat('#e0553a', .9, noise=.1))
        blob([((0, 0, -.06), (.072, .072, .08)), ((.07, -.01, -.1), (.09, .062, .055)), ((.16, -.02, -.105), (.065, .055, .05))], mat('#e0553a', .9, noise=.1), voxel=.012); sph((.034, .012, .026), (.14, -.074, -.1), mat('#7fae4a', .7)); sph(.02, (.225, -.02, -.1), mat('#7fae4a', .7))
def chilli(loc, s=1, rot=(0, 0, 0)):
    with thing('+ch', loc, 0, s, rot=rot): n = 12; tube([(math.sin(k/n*1.6)*.12-.04, 0, .16-k/n*.42) for k in range(n+1)], .062, mat('#e8261a', .12, coat=1), radii=[.75, 1, 1.05, 1, .95, .86, .78, .68, .56, .44, .32, .2, .05]); sph((.055, .055, .03), (-.04, 0, .18), STEM); tube([(-.04, 0, .18), (-.05, 0, .25), (-.1, 0, .28)], .016, STEM)
def grow(loc, s=1, rot=(0, 0, 0)):
    with thing('+gr', loc, 0, s, rot=rot):
        lathe([(0, 0), (.1, 0), (.11, .02), (.11, .2), (.04, .27), (.04, .32), (0, .32)], (0, 0, 0), mat('#58c84a', .12, coat=1, emit=.15)); lathe([(0, .315), (.052, .315), (.052, .37), (0, .37)], (0, 0, 0), RED); box((.15, .02, .13), (0, -.104, .11), CREAM, .006)
        tube([(0, -.12, .07), (0, -.12, .13)], .009, STEM); [sph((.03, .008, .016), (k*.028, -.121, .14), STEM, (0, -k*.5, 0), seg=14) for k in (-1, 1)]
def ladybird(loc, s=1, rot=(0, 0, 0)):     # seen from above, walking up the picture
    with thing('+lb', loc, 0, s, rot=rot):
        sph((.17, .1, .2), (0, 0, 0), mat('#e8302a', .15, coat=1)); sph((.1, .08, .07), (0, -.02, .2), BLACK); box((.012, .05, .37), (0, -.08, .0), BLACK, .004)
        for x, z in ((-.08, .09), (.09, .1), (-.1, -.03), (.1, -.05), (-.05, -.13), (.055, -.14)): sph((.03, .015, .03), (x, -.09*math.sqrt(max(0, 1-(x/.17)**2-(z/.2)**2)), z), BLACK, seg=14)
        for k in (-1, 1): sph((.03, .02, .03), (k*.045, -.085, .225), EYE, seg=16); sph((.014, .01, .014), (k*.045, -.105, .235), BLACK, seg=12); tube([(k*.03, -.02, .25), (k*.06, -.02, .3), (k*.1, -.02, .31)], .008, BLACK); [tube([(k*.13, 0, z), (k*.2, 0, z+.02), (k*.23, 0, z-.03)], .011, BLACK) for z in (.1, 0, -.1)]
# ---------- places
BX = -1.95
def bench():
    with at('bench', 'N', BX, .5, tag=False):
        box((2.4, .86, .09), (0, 0, .95), POTW, .03); [box((.12, .12, .92), (x, y, .46), POTW, .02) for x in (-1.08, 1.08) for y in (-.33, .33)]; box((2.2, .7, .06), (0, 0, .32), POTW, .02)
        for x in (-.75, -.2, .5): planter((x, 0, .35), .19, .24, R.choice([TERRA, TERRA2])); tuft((x, 0, .57), 7, .26, .06, .9)
        # barrel with the tap
        for i in range(14): a = i*2*pi/14; box((.135, .05, .78), (-.78+cos(a)*.27, .06+sin(a)*.27, 1.4), POTW, .02, (0, 0, a+pi/2))
        [torus(.3, .018, (-.78, .06, z), IRON) for z in (1.14, 1.66)]; cyl(.27, .03, (-.78, .06, 1.77), mat('#3f8fb8', .1, coat=1), bev=0); tube([(-.78, -.22, 1.2), (-.78, -.38, 1.2), (-.78, -.4, 1.12)], .035, GOLD, spline=False); cyl(.014, .14, (-.78, -.32, 1.28), GOLD, rot=(0, rad(90), 0), bev=0); cyl(.012, .1, (-.78, -.32, 1.25), GOLD, bev=0)
    for i, (x, h, c) in enumerate(((-.12, .74, '#3f7fc4'), (.36, .5, '#e07a3a'))):
        with at(f'jug{i}', 'N', BX, .5, tag=False):
            m = mat(c, .25, coat=.8); r = .2; lathe([(0, 0), (r*.95, 0), (r, .02), (r, h-.03), (r*1.07, h), (r*.97, h), (r*.93, h-.05), (0, h-.12)], (x, -.12, .995), m); box((.13, .03, h-.14), (x, -.12-r+.004, .995+h/2-.01), mat('#20303a', .5), .012); tube([(x+r*.95, -.12, 1.0+h*.8), (x+r*1.6, -.12, 1.0+h*.75), (x+r*1.6, -.12, 1.0+h*.35), (x+r*.95, -.12, 1.0+h*.25)], .024, m); [sph((.025, .012, .035), (x+k*.13, -.12-r*.84, 1.0+h-.12), BLACK, seg=14) for k in ()]
    with at('wilt', 'N', BX, .5, tag=False): planter((.86, -.05, .995), .23, .3, TERRA2); tube([(.86, -.05, 1.27), (.84, -.07, 1.55), (.72, -.12, 1.62), (.62, -.16, 1.46)], .022, mat('#a8945a', .8)); bloom((.6, -.18, 1.36), 7, '#b0906a', .75, '#5a4a3a', (rad(60), 0, 0)); [leaf((.86, -.05, 1.35), .3, .06, a, .9, mat('#a8945a', .8)) for a in (.4, 2.4, 4.2)]
    with at('perk', 'N', BX, .5, tag=False): planter((.86, -.05, .995), .23, .3, TERRA2); tube([(.86, -.05, 1.27), (.88, -.06, 1.6), (.84, -.07, 1.9)], .026, STEM); bloom((.84, -.12, 2.0), 9, '#ff7ab8', 1.35, '#ffd23a', (rad(-8), 0, 0)); [leaf((.86, -.05, 1.4+k*.12), .32, .08, k*2.1, -.5) for k in range(4)]; [sph((.02, .012, .03), (.84+k*.04, -.205, 2.03), BLACK, seg=12) for k in (-1, 1)]; tube([(.8, -.205, 1.98), (.84, -.21, 1.965), (.88, -.205, 1.98)], .008, BLACK)
FX = .55
def flowers():
    with at('flowers', 'N', FX):
        for z in (1.02,): box((1.9, .42, .08), (0, -.21, z), POTW, .02); [box((.08, .36, .3), (x, -.18, z-.18), POTW, .02) for x in (-.75, .75)]
        for i, (c, n) in enumerate(FLOW):
            x = -.69+i*.46; h = (.62, .92, .7, .98)[i]; planter((x, -.22, 1.06), .16, .22, (TERRA, TERRA2)[i % 2]); tube([(x, -.22, 1.26), (x+.03, -.23, 1.26+h*.5), (x, -.25, 1.26+h)], .018, STEM); bloom((x, -.3, 1.26+h), n, c, 1.12, '#6a3f1a' if i != 0 else '#ffd23a', (rad(-6), 0, 0)); [leaf((x, -.22, 1.3+k*.1), .22, .055, k*2.6+i, -.5) for k in range(3)]
        for x in (-.55, .1, .6): planter((x, -.3, 0), .2, .27); tuft((x, -.3, .24), 8, .4, .08, .9)
LX = 2.4
def locker():
    M = mat('#4a8f7a', .4, coat=.4); M2 = mat('#3a7565', .4, coat=.4)
    with at('locker', 'N', LX, .32, tag=False): box((1.2, .56, 2.2), (0, 0, 1.2), M, .05); box((1.28, .62, .1), (0, 0, 2.33), M2, .03); [box((.12, .12, .14), (s*.48, 0, .07), M2, .02) for s in (-1, 1)]; planter((-.25, 0, 2.38), .17, .2); tuft((-.25, 0, 2.56), 9, .42, .07, .4)
    with at('lock_shut', 'N', LX, .32, tag=False): box((1.04, .06, 2.0), (0, -.29, 1.2), M2, .03); box((.94, .06, .4), (0, -.33, 1.35), mat('#e9efe2', .5), .025); [box((.18, .03, .24), (-.33+i*.22, -.355, 1.32), mat('#20303a', .5), .01) for i in range(4)]; sph(.04, (.4, -.35, .85), GOLD); [box((.6, .02, .03), (0, -.325, z), M, .005) for z in (1.9, 1.98, 2.06)]
    with at('lock_open', 'N', LX, .32, tag=False): box((1.04, .02, 2.0), (0, -.28, 1.2), mat('#1d2f30', .9), 0); box((1.04, .3, .04), (0, -.3, .75), M2, .01); box((1.04, .3, .04), (0, -.3, 1.45), M2, .01); box((.06, .9, 2.0), (.56, -.72, 1.2), M2, .03); [tube([(x, -.36, 2.15), (x, -.38, 1.95)], .01, IRON, spline=False) for x in (-.3, .1)]
def vines():
    with at('vines', 'E', DX, 0):
        for k in range(7):
            z = .3+k*.44; s = 1 if k % 2 else -1; vine([(-s*1.0, -.18, z-.2), (-s*.6, -.3, z+R.uniform(.1, .5)), (-s*.2, -.38, z-R.uniform(.1, .4)), (s*.25, -.34, z+R.uniform(.1, .5)), (s*.65, -.3, z-R.uniform(0, .3)), (s*1.0, -.18, z+.25)], .06, R.choice((STEM, LF[2], LF[1])), 1)
        for k in range(4): x = -.75+k*.5; vine([(x, -.2, 3.15), (x+.3, -.36, 2.5), (x-.25, -.3, 1.9), (x+.2, -.38, 1.25), (x-.2, -.32, .7), (x+.1, -.24, .05)], .05, R.choice((STEM, LF[2], LF[0])), 1)
        for k in range(26): leaf((R.uniform(-.8, .8), -.4, R.uniform(.2, 3.0)), R.uniform(.26, .42), .1, R.uniform(-.9, .9), R.uniform(.2, 1.2))
def gdoor():
    doorframe(FR)
    with at('door', 'E', DX):
        box((1.5, .1, 3.0), (0, .02, 1.5), mat('#cfe8e0', .1, coat=.6), .02); [box((.12, .16, 3.0), (s*.69, 0, 1.5), FR, .02) for s in (-1, 1)]; [box((1.27, .13, .12), (0, 0, z), FR, .02) for z in (.08, 1.0, 2.93)]; box((1.26, .13, .82), (0, 0, .54), mat('#8fb8a0', .5), .03); sph(.055, (.55, -.14, 1.2), GOLD); box((.86, .05, .56), (0, -.1, 1.95), CREAM, .02); tube([(-.35, -.1, 2.22), (0, -.12, 2.5), (.35, -.1, 2.22)], .012, ROPE, spline=False); sph(.03, (0, -.12, 2.5), IRON)
def quibspot():
    X = -1.95
    with at('sacks', 'E', X, .85, tag=False):
        for x, y, z, r in ((-.28, 0, .17, .03), (.3, .02, .17, -.05), (.0, -.02, .46, .02)): blob([((x+a, y, z+b), (.24, .3, .14)) for a, b in ((-.18, 0), (0, .02), (.18, 0))], mat('#c9a06a', .95, noise=.12), voxel=.03)
        box((.4, .02, .16), (0, -.315, .46), mat('#5f8a3a', .9), .005)
    quokka('quibble', W3('E', X, .85, .6), RZ['E']+rad(12), .95, face='puff')
def easel():
    with at('easel', 'S', 1.0, .75, tag=False):
        [tube([(s*.75, .1, 0), (s*.32, .0, 2.75)], .045, POTW, spline=False) for s in (-1, 1)]; tube([(0, .8, 0), (0, .04, 2.6)], .045, POTW, spline=False); box((1.9, .16, .07), (0, -.08, .78), POTW, .02)
        o = [(-.86, 0), (.86, 0), (.86, 1.72), (-.86, 1.72)]; slab(o, .07, mat('#6fae4a', .7, noise=.08), (0, -.02, .82), bev=.04); [leaf((x, -.1, z), .4, .13, az, .1, None) for x, z, az in ((-.9, 2.5, 2.2), (.9, 2.5, -2.2), (-.92, .9, 1.0), (.92, .95, -1.0))]
def flytrap():
    T0 = (2.25, -2.2, 0)
    def jaw(a, dn):
        with thing('+j', (0, .42, 0), 0, rot=(rad(a), 0, 0)):
            k = -1 if dn else 1; sph((.56, .6, .26), (0, -.42, k*.19), mat('#6fb23c', .4, coat=.4, noise=.06)); sph((.5, .55, .07), (0, -.43, k*.0), mat('#e0486a', .3, coat=.6))
            for i in range(9): t = pi*(1.08+i*.105); x, y = cos(t)*.53, -.42+sin(t)*.57; cyl(.042, .17, (x, y, -k*.06), WHITE, r2=.004, rot=(pi if not dn else 0, 0, 0), bev=0)
    with thing('trap', T0, rad(38)):
        planter((0, 0, 0), .52, .62, mat('#7a5aa8', .5, coat=.3)); [leaf((0, 0, .56), .75, .2, a, -.25) for a in (.3, 1.3, 2.5, 3.6, 4.7, 5.6)]; tube([(0, 0, .5), (.12, .1, .95), (-.1, .2, 1.4), (0, .12, 1.72)], .11, STEM, radii=[1.2, 1, .95, 1.1])
    for nm, u, d, z in (('trap_shut', 4, -4, 0), ('trap_open', 34, -26, 0)):
        with thing(nm, (T0[0], T0[1], 1.88), rad(38)):
            jaw(-u, False); jaw(-d, True)
            with thing('+e', (0, .42, 0), 0, rot=(rad(-u), 0, 0)):
                for s in (-1, 1): eye((s*.2, -.45, .47), .13, (s*.05, -1, -.1), .3, mat('#5a9a34', .5)); tube([(s*.08, -.53, .62), (s*.32, -.51, .66)], .025, mat('#3f7a2a', .6))
PG = (-1.0, -.25, 0)
def guspot():
    with thing('bigpot', PG): lathe([(0, 0), (.56, 0), (.72, .72), (.82, .72), (.82, .95), (.7, .95), (.67, .84), (0, .84)], (0, 0, 0), TERRA); box((.5, .03, .24), (0, -.74, .42), CREAM, .01, (rad(-12), 0, 0))
    with thing('soil', PG): blob([((0, 0, .8), (.66, .66, .16)), ((.3, .2, .9), (.2, .2, .09)), ((-.3, -.2, .88), (.2, .2, .09))], SOIL, voxel=.03)
    gus('gus_pot', (PG[0], PG[1], .04), rad(10), 'stand', 'hungry')
    with thing('gus_flower', (PG[0], PG[1], .04), rad(10)): tube([(0, 0, 1.75), (.02, 0, 2.0)], .016, STEM); bloom((.02, -.03, 2.06), 7, '#ffd23a', .7, '#6a3f1a')
    gus('gus_free', (2.0, 1.0, 0), rad(60), 'stand', 'hungry')
BD = (.75, .75, 0)
def bed():
    with thing('bed', BD):
        for x, y, w, d in ((0, -.52, 1.7, .1), (0, .52, 1.7, .1), (-.8, 0, .1, 1.0), (.8, 0, .1, 1.0)): box((w, d, .36), (x, y, .18), POTW, .025)
        blob([((x*.25, y*.25, .26), (.24, .24, .12)) for x in range(-2, 3) for y in (-1, 0, 1)], SOIL, voxel=.035)
        with thing('+s', (.62, -.36, .3), rad(-8)): box((.05, .05, .62), (0, .02, .3), POTW, .01); box((.5, .04, .32), (0, -.02, .62), CREAM, .015)
    with thing('stalk', (BD[0], BD[1], .3)):
        for q in (0, pi): tube([(cos(q+k*.55)*(.2-.004*k), sin(q+k*.55)*(.2-.004*k), k*.17) for k in range(32)], .1, mat('#6fb23c', .5, coat=.3, noise=.08), radii=[1.25-.012*k for k in range(32)])
        for k in range(20): leaf((cos(k*1.9)*.2, sin(k*1.9)*.2, .25+k*.23), .62, .17, k*1.9+pi/2, R.uniform(-.7, -.1))
WXB = .75
def beam():
    with at('beam', 'W', WXB): box((2.6, .12, 2.3), (0, -.05, 2.15), mat('#2c3f52', .6, noise=.05), .03); [box((2.7, .18, .1), (0, -.08, z), FR, .02) for z in (1.0, 3.3)]; [box((.1, .18, 2.4), (s*1.32, -.08, 2.15), FR, .02) for s in (-1, 1)]
    with at('moonpot', 'W', -1.75, .5, tag=False): planter((0, 0, 0), .34, .5, mat('#4a7fb8', .5, coat=.4)); tuft((0, 0, .45), 9, .5, .1, .7, [LF[2]]); tube([(0, 0, .45), (.06, -.02, 1.0), (0, -.05, 1.45)], .035, STEM)
    with at('moon_shut', 'W', -1.75, .5, tag=False): blob([((0, -.05, 1.6), (.13, .13, .22)), ((0, -.05, 1.84), (.05, .05, .1))], mat('#cfd8ff', .5, sss=.1), voxel=.018); [leaf((0, -.05, 1.44), .26, .07, a, -1.3) for a in (0, 1.6, 3.1, 4.7)]
    with at('moon_open', 'W', -1.75, .5, tag=False): bloom((0, -.14, 1.68), 10, '#e6ecff', 1.9, '#ffe98a', (rad(-12), 0, 0)); bloom((0, -.18, 1.68), 7, '#cfd8ff', 1.3, '#ffe98a', (rad(-12), 0, 0))
def gnomes():      # three otters who think nobody has noticed
    for i, (x, c) in enumerate(((-.15, '#d8413a'), (.75, '#3f7fc4'), (1.65, '#6fb23c'))):
        p = W3('W', x, .55, 0); otter(f'otter{i}', p, RZ['W']+rad((i-1)*10), .82, i=i)
        with at(f'gnomehat{i}', 'W', x, .55, tag=False): cyl(.17, .42, (0, -.02, 1.02), mat(c, .8, noise=.08), r2=.012, bev=0)
def decor():
    with at('decoN', 'N', 0): vine([(-3.2, -.12, 4.1), (-2.2, -.16, 3.6), (-1.1, -.12, 3.95), (0, -.16, 3.45), (1.1, -.12, 3.9), (2.2, -.14, 3.6), (3.2, -.12, 4.05)], .03)
    with at('decoS', 'S', 0): vine([(-3.2, -.12, 4.0), (-1.9, -.16, 3.55), (-.6, -.12, 3.9), (.8, -.16, 3.5), (2.0, -.12, 3.9), (3.2, -.12, 3.6)], .03); [(planter((x, -.4, 0), .24, .34), tuft((x, -.4, .3), 9, .7, .11, .8)) for x in (2.6, 3.0)]
    with at('decoW', 'W', 0): vine([(-3.2, -.12, 3.8), (-1.9, -.16, 3.95), (-.6, -.12, 3.65), (.8, -.16, 3.95), (2.2, -.12, 3.7), (3.2, -.12, 4.0)], .03); (planter((-2.75, -.42, 0), .26, .34), tuft((-2.75, -.42, .3), 10, .8, .12, .7))
    with at('decoE', 'E', 0): vine([(-3.2, -.12, 4.0), (-1.9, -.16, 3.6), (-.7, -.12, 3.9), (.6, -.16, 3.6), (1.9, -.12, 3.95), (3.2, -.12, 3.7)], .03); (planter((2.0, -.36, 0), .22, .3), tuft((2.0, -.36, .27), 8, .55, .1, .8), bloom((2.02, -.42, .95), 6, '#ff9a3c', .8), tube([(2.0, -.36, .3), (2.02, -.4, .95)], .015, STEM))
    with thing('path', (0, 0, 0)):
        for x, y in ((2.6, -.6), (1.9, -.75), (1.15, -.95), (.35, -1.15), (-.4, -1.5)): lathe([(0, 0), (.32, 0), (.3, .025), (0, .03)], (x, y, .0), mat('#a8b09a', .9, noise=.15), scale=(1, .85, 1))
def cloud():
    C = mat('#f4f0ff', .95, sss=.15); Q = random.Random(4)
    with thing('cloud', (0, 80, 0)):
        blob([((Q.uniform(-3.6, 3.6), Q.uniform(-2.2, 2.0), -.5+Q.uniform(-.1, .1)), (Q.uniform(.8, 1.2), Q.uniform(.7, 1), Q.uniform(.5, .62))) for _ in range(34)]+[((x, 0, -.45), (1.1, 1.8, .55)) for x in (-2, -1, 0, 1, 2)]+[((x, 2.3, -.1+Q.uniform(0, .35)), (.85, .6, .75)) for x in (-3.2, -2.2, -1.1, 1.0, 2.1, 3.1)], C, voxel=.07, smooth=14)
        for q in (0, pi): tube([(-.1+cos(q+k*.6)*.2, .9+sin(q+k*.6)*.2, -.3+k*.17) for k in range(17)]+[(.25, .7, 2.75), (.6, .6, 2.8), (.75, .6, 2.55)] if q == 0 else [(-.1+cos(q+k*.6)*.2, .9+sin(q+k*.6)*.2, -.3+k*.17) for k in range(16)]+[(-.6, .7, 2.55), (-.95, .6, 2.45), (-.95, .6, 2.2)], .1, mat('#6fb23c', .5, coat=.3, noise=.08))
        for k in range(12): leaf((-.1+cos(k*1.9)*.2, .9+sin(k*1.9)*.2, .3+k*.19), .75, .2, k*1.9+pi/2, R.uniform(-.6, 0))
        for x, z, a in ((.75, 2.5, .1), (-.95, 2.15, -.1)): blob([((x, .6, z-k*.13), (.1, .09, .1)) for k in range(5)], mat('#8fd04a', .35, coat=.5), voxel=.02)
def build():
    ground('#6f9a4e', ('#ff7ab8', '#ffc83a', '#4aa3f0'), '#9acf5a', 6); floor_check('#d9c9a0', '#b98f68', 8, .7, '#5a4a3a', .012); walls(wall_glass('#e9efe2', '#7fc4c0', '#b0674a', .9), post='#e9efe2', sill='#8a5540', skirt='#8a5540')
    bench(); flowers(); locker(); gdoor(); vines(); quibspot(); easel(); flytrap(); guspot(); bed(); beam(); gnomes(); decor(); cloud()
HIDE0 = ['perk', 'lock_open', 'trap_open', 'gus_free', 'stalk', 'moon_open', 'cloud']
def lights(point, area):
    point('moon', 40, .8, '#a8c8ff', W3('W', 0, 1.3, 3.4)); point('warm', 30, .4, '#ffcf8a', W3('N', 0, 1.2, 3.2)); point('grow', 16, .4, '#b8ff7a', (1.0, .2, 1.8)); point('trap', 12, .4, '#ff9ad0', (1.7, -1.5, 1.4)); point('fire', 0, .2, '#ff7a22', (0, 0, 9)); point('fire2', 0, .2, '#ff7a22', (0, 0, 9))
def items():
    I = {'snips': lambda: snips((0, 0, .0), 1.0, (0, rad(28), 0)), 'mbean': lambda: magicbean((0, 0, -.05), 1.35, (0, rad(-16), 0)), 'mirror': lambda: mirror((0, 0, .0), 1.15, (0, rad(24), 0)), 'trowel': lambda: trowel((0, 0, 0), 1.0, (0, rad(-30), 0)), 'sock': lambda: sock((-.06, 0, 0), 1.15, (0, rad(8), 0)),
         'chilli': lambda: chilli((0, 0, .02), 1.15, (0, rad(-24), 0)), 'grow': lambda: grow((0, 0, -.22), 1.2, (0, rad(8), 0)), 'ladybird': lambda: ladybird((0, 0, -.03), 1.25)}
    for n, f in I.items():
        with thing('item_'+n, (0, 40, 0)): f()
    return list(I)
GP = ('bigpot', 'soil', 'gus_pot', 'gus_flower'); TR = ('trap', 'trap_shut'); QB = ('sacks', 'quibble')
CAMS = {
 'bench':  ((BX+.02, 2.75, 1.5), 0, 9, 2.55, (*GP, 'bed')),
 'flowers':((FX, 3.0, 1.62), 0, 4, 2.1, (*GP, 'bed')),
 'locker': ((LX, 2.9, 1.35), 0, 5, 1.75, ('bed', *QB)),
 'door':   ((3.2, -.6, 1.6), 90, 5, 2.5, (*GP, 'bed', 'vines')),
 'quibble':((2.45, 1.95, 1.25), 90, 9, 2.1, ('quibble', 'bed', 'locker', 'lock_shut', *GP)),
 'easel':  ((-1.0, -2.6, 1.62), 180, 3, 2.35, (*GP, 'bed')),
 'trap':   ((2.2, -2.2, 1.35), 142, 7, 2.6, ('bed', *GP)),
 'guspot': ((PG[0], PG[1], 1.2), 8, 10, 2.7, ('bed', 'easel', 'moonpot', 'moon_shut')),
 'bed':    ((BD[0], BD[1]-.2, 1.75), 0, 14, 3.4, (*GP, 'easel', *TR)),
 'beam':   ((-3.2, -.1, 1.7), -90, 4, 4.5, (*GP, 'bed', 'easel')),
 'out':    ((0, 80, 1.1), 0, 9, 5.2, ()),
}
OVER_PTS = dict(gus=(PG[0], PG[1], 2.2), gus2=(2.0, 1.0, 1.95), bum=(1.8, .9, .8), quib=W3('E', -1.95, 1.1, 1.2), trap=(2.0, -1.9, 1.95), moon=W3('W', -1.75, .6, 1.7), bed=(BD[0], BD[1], .5), easel=W3('S', 1.0, .9, 1.6))
ZONES = {'bench': ['bench'], 'flowers': ['flowers'], 'locker': ['locker'], 'door': ['door'], 'quibble': ['quibble'], 'easel': ['easel'], 'trap': ['trap'], 'guspot': ['bigpot'], 'bed': ['bed'], 'beam': ['beam']}
def owner(n): return {'bench': 'bench', 'jug0': 'bench', 'jug1': 'bench', 'wilt': 'bench', 'perk': 'bench', 'flowers': 'flowers', 'locker': 'locker', 'lock_shut': 'locker', 'door': 'door', 'doorframe': 'door', 'vines': 'door', 'sacks': 'quibble', 'quibble': 'quibble', 'easel': 'easel', 'trap': 'trap', 'trap_shut': 'trap', 'bigpot': 'guspot', 'soil': 'guspot', 'gus_pot': 'guspot', 'gus_flower': 'guspot', 'bed': 'bed', 'beam': 'beam', 'moonpot': 'beam', 'moon_shut': 'beam', **{f'{a}{i}': 'beam' for a in ('otter', 'gnomehat') for i in range(3)}}.get(n, '')
SWAPS = [('perk', ['perk', '-wilt'], ['perk', 'wilt']), ('lock', ['lock_open', '-lock_shut'], ['lock_open', 'lock_shut']), ('vines', ['-vines'], ['vines']), ('gus', ['-gus_pot', '-gus_flower'], ['gus_pot', 'gus_flower']), ('gus2', ['gus_free'], ['gus_free']), ('moon', ['moon_open', '-moon_shut'], ['moon_open', 'moon_shut'])]
def close(v, b):
    P = lambda x, d, z, side='N': W3(side, x, d, z)
    if v == 'bench':
        b.full(v); b.swap(v, 'perk', ['perk', '-wilt'], ['perk', 'wilt']); g = lambda x, h: [P(BX+x-.055, .84, .995+h-.1), P(BX+x+.055, .84, .995+.06)]
        b.pts(v, g0=g(-.12, .74), g1=g(.36, .5), top0=P(BX-.12, .62, 1.75), top1=P(BX+.36, .62, 1.52), tap=P(BX-.78, .9, 1.15), tapin=P(BX-.78, .9, 1.02), wilt=P(BX+.86, .55, 1.35), pot=P(BX+.86, .78, 1.12), perk=P(BX+.84, .62, 2.0), drain=P(BX-.45, .95, .95)); b.rects(v, jug0='jug0', jug1='jug1', bench='bench', wilt='wilt', perk='perk')
    if v == 'flowers': b.full(v); b.rects(v, flowers='flowers'); b.pts(v, f=[P(FX-.69+i*.46, .34, 1.26+(.62, .92, .7, .98)[i]) for i in range(4)])
    if v == 'locker': b.full(v); b.swap(v, 'open', ['lock_open', '-lock_shut'], ['lock_open', 'lock_shut']); b.pts(v, w=[P(LX-.33+i*.22, .7, 1.32) for i in range(4)], wa=P(LX-.42, .7, 1.44), wb=P(LX-.24, .7, 1.2), dot=[P(LX-.33+i*.22, .68, 1.505) for i in range(4)], shelf=P(LX, .5, 1.0), hook=P(LX-.1, .5, 1.85)); b.rects(v, door='lock_shut', locker='locker')
    if v == 'door': b.full(v); b.rects(v, door='door'); b.pts(v, sign=P(DX, .14, 1.95, 'E'), sa=P(DX-.43, .14, 2.23, 'E'), sb=P(DX+.43, .14, 1.67, 'E'), a=P(DX-.8, .1, 3.0, 'E'), b=P(DX+.8, .1, .05, 'E'), foot=P(DX, .3, .1, 'E'))
    if v == 'quibble': b.full(v); b.pts(v, seat=P(-1.95, .85, .61, 'E'), mouth=P(-1.95, 1.15, 1.25, 'E'))
    if v == 'easel': b.full(v); b.pts(v, a=P(1.0-.78, .88, 2.46, 'S'), b=P(1.0+.78, .88, .9, 'S')); b.rects(v, easel='easel')
    if v == 'trap': b.full(v); b.swap(v, 'open', ['trap_open', '-trap_shut'], ['trap_open', 'trap_shut']); b.pts(v, mouth=(2.25-.5, -2.2+.55, 1.85), belly=(2.25, -2.2, .4)); b.rects(v, trap='trap', head='trap_shut')
    if v == 'guspot':
        b.full(v); b.cut(v, 'gus', ['gus_pot', 'gus_flower']); b.swap(v, 'empty', ['-gus_pot', '-gus_flower'], ['gus_pot', 'gus_flower']); b.cut(v, 'front', ['bigpot'], ['-gus_pot', '-gus_flower', '-soil']); b.pts(v, soil=(PG[0], PG[1]-.4, .95), sign=(PG[0], PG[1]-.78, .42), feet=(PG[0], PG[1], .04), rim=(PG[0], PG[1]-.75, .95)); b.rects(v, pot='bigpot')
    if v == 'bed': b.full(v); b.cut(v, 'stalk', ['stalk']); b.pts(v, soil=(BD[0], BD[1], .36), sign=(BD[0]+.62, BD[1]-.4, .92), gus=(BD[0]-1.15, BD[1]-.75, 0), top=(BD[0], BD[1], 4.0)); b.rects(v, bed='bed')
    if v == 'beam': b.full(v); b.swap(v, 'open', ['moon_open', '-moon_shut'], ['moon_open', 'moon_shut']); b.pts(v, a=P(WXB-1.2, .12, 3.2, 'W'), b=P(WXB+1.2, .12, 1.1, 'W'), flower=P(-1.75, .65, 1.68, 'W'), otter=[P(x, .6, .55, 'W') for x in (-.15, .75, 1.65)]); b.rects(v, beam='beam', pot='moonpot')
    if v == 'out':
        b.st.show('cloud'); 
        for n in ('key', 'rim'): b.st.lights[n].location.y += 80
        b.full(v); b.pts(v, floor=(0, 79, .1), stalk=(0, 80.9, 2.4))
