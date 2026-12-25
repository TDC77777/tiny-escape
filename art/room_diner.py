"""Room 5: the diner."""
from shells import *
from kit import _bm, _add
from cast import *
import scene
TAG = scene.TAG; TAG.clear()
CHR = mat('#d8dde6', .12, metal=1); REDV = mat('#d8344a', .3, coat=.5); TEALP = mat('#4fb8b0', .35, coat=.5); CRM = mat('#fbf0da', .45, coat=.3); DARKP = mat('#2a2338', .5); MUST = mat('#ffc23a', .4, coat=.5); GLASS = mat('#dff4ff', .05, coat=1); GOLD = mat('#e2ab3a', .28, metal=.9); STOVE = mat('#e8e6ee', .3, coat=.5)

# ---------- things to carry, and the burger one layer at a time
def disc(prof, m, s=1): lathe([(r*s, z*s) for r, z in prof], (0, 0, 0), m)
def layer(k):
    if k == 'bunb': disc([(0, 0), (.24, 0), (.27, .03), (.27, .07), (.25, .09), (0, .09)], mat('#d9923f', .5, noise=.06, coat=.2))
    if k == 'bunt':
        sph((.275, .275, .17), (0, 0, .02), mat('#d9923f', .4, noise=.06, coat=.35)); Q = random.Random(3); [sph((.014, .01, .008), (.2*math.sqrt(q)*cos(j*2.4), .2*math.sqrt(q)*sin(j*2.4), .02+.17*math.sqrt(max(0, 1-(.2*math.sqrt(q)/.275)**2))), CREAM, seg=10) for j, q in ((j, (j+.5)/26) for j in range(26))]
    if k == 'patty': disc([(0, 0), (.25, 0), (.275, .03), (.275, .06), (.25, .085), (0, .085)], mat('#6a3a24', .7, noise=.3))
    if k == 'cheese': box((.44, .44, .028), (0, 0, .03), mat('#ffc22e', .3, coat=.4, sss=.1), .01, (0, 0, rad(45))); [slab([(-.09, .03), (.09, .03), (0, -.07)], .02, mat('#ffc22e', .3, coat=.4), (x, -.24+abs(x)*.6, .015), bev=.004) for x in (0, .2, -.2)]
    if k == 'tomato': [disc([(0, 0), (.135, 0), (.145, .025), (.135, .05), (0, .05)], mat('#e8382a', .2, coat=.7)) for _ in range(1)]; [lathe([(0, 0), (.13, 0), (.14, .025), (.13, .05), (0, .05)], (x, y, z), mat('#e8382a', .2, coat=.7)) for x, y, z in ((-.14, -.03, .006), (.14, -.03, .012), (0, .1, -.006))]
    if k == 'lettuce':
        def f(bm):
            n = 60; c = bm.verts.new((0, 0, .03)); v = [bm.verts.new(((.29+.02*sin(i*1.7))*cos(2*pi*i/n), (.29+.02*sin(i*1.7))*sin(2*pi*i/n), .03+.03*sin(i*1.05))) for i in range(n)]; m = [bm.verts.new((.2*cos(2*pi*i/n), .2*sin(2*pi*i/n), .035)) for i in range(n)]
            for i in range(n): j = (i+1) % n; bm.faces.new((v[i], v[j], m[j], m[i])); bm.faces.new((m[i], m[j], c))
        o = _add(_bm(f), mat('#7fce3a', .5, sss=.1)); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .018
    if k == 'eyeball': [(sph(.062, (x, y, .05), EYE), sph((.03, .018, .03), (x, y-.052, .055), mat('#4a9a3a', .2, coat=1)), sph((.014, .01, .014), (x, y-.068, .057), BLACK)) for x, y in ((-.17, -.1), (0, -.17), (.17, -.1), (-.09, .1), (.09, .1))]
def burger(loc, s=1, rz=0):
    z = 0
    with thing('+bg', loc, rz, s):
        for k, h in (('bunb', .085), ('lettuce', .04), ('patty', .08), ('cheese', .03), ('tomato', .05), ('bunt', .1)):
            with thing('+l', (0, 0, z)): layer(k)
            z += h
def pepper(loc, s=1, rot=(0, 0, 0), m=None):
    with thing('+pp', loc, 0, s, rot=rot):
        blob([((0, 0, .02), (.1, .09, .1)), ((-.045, 0, .05), (.07, .075, .07)), ((.045, 0, .05), (.07, .075, .07)), ((0, 0, -.07), (.065, .06, .07))], m or mat('#ff7a1a', .12, coat=1), voxel=.014); tube([(0, 0, .1), (.01, 0, .15), (.04, 0, .18)], .016, mat('#5f9a3c', .6))
        for k in (-1, 1): sph((.014, .01, .018), (k*.035, -.088, .02), BLACK, seg=12)
def beans(loc, s=1, rot=(0, 0, 0)):
    with thing('+bn', loc, 0, s, rot=rot):
        lathe([(0, 0), (.14, 0), (.145, .01), (.14, .02), (.14, .3), (.145, .31), (.14, .32), (.125, .312), (0, .3)], (0, 0, 0), mat('#c8ccd8', .25, metal=.9)); lathe([(0, .04), (.1425, .04), (.1425, .28), (0, .28)], (0, 0, 0), mat('#3f7fc4', .5)); sph((.085, .012, .07), (0, -.139, .16), CREAM); blob([((-.03, -.15, .165), (.036, .012, .03)), ((.03, -.15, .165), (.036, .012, .03)), ((0, -.15, .145), (.03, .012, .026))], mat('#b5522a', .4), voxel=.008)
def ladle(loc, s=1, rot=(0, 0, 0)):
    with thing('+ld', loc, 0, s, rot=rot): lathe([(0, -.09), (.07, -.07), (.1, 0), (.092, 0), (.06, -.06), (0, -.075)], (0, 0, -.16), CHR); tube([(.095, 0, -.16), (.1, 0, 0), (.09, 0, .22), (.05, 0, .28), (.02, 0, .24)], .014, CHR)
def coin(loc, s=1, rot=(0, 0, 0)):
    with thing('+cn', loc, 0, s, rot=rot): cyl(.17, .035, (0, 0, 0), GOLD, rot=(rad(90), 0, 0), bev=.008); torus(.14, .01, (0, -.02, 0), GOLD, (rad(90), 0, 0)); blob([((0, -.02, .02), (.065, .014, .06)), ((0, -.02, -.045), (.04, .014, .03))], GOLD, voxel=.008); [sph((.018, .008, .02), (k*.026, -.034, .02), DARKP, seg=12) for k in (-1, 1)]
def shake(loc, s=1, rot=(0, 0, 0)):
    with thing('+sk', loc, 0, s, rot=rot):
        lathe([(0, 0), (.1, 0), (.1, .02), (.03, .04), (.03, .07), (.09, .12), (.13, .4), (.135, .42), (0, .42)], (0, 0, 0), mat('#a8e88a', .12, coat=1)); blob([((0, 0, .43), (.12, .12, .05)), ((.03, 0, .48), (.08, .08, .05)), ((0, 0, .53), (.045, .045, .04))], WHITE, voxel=.014); sph(.035, (0, 0, .58), RED); tube([(-.05, .02, .4), (-.09, .02, .72)], .014, mat('#ff7ab8', .4), spline=False); sph(.03, (.09, -.08, .44), EYE); sph((.014, .01, .014), (.1, -.106, .445), BLACK, seg=12)
def bowl(loc, s=1, rot=(0, 0, 0)):
    with thing('+bw', loc, 0, s, rot=rot):
        lathe([(0, 0), (.1, 0), (.11, .03), (.2, .13), (.21, .17), (.19, .17), (0, .14)], (0, 0, 0), TEALP); lathe([(0, .13), (.19, .14), (.17, .165), (0, .175)], (0, 0, 0), mat('#c8451a', .25, coat=.7)); Q = random.Random(2)
        for k in range(22): a = k*2.4; r = .155*math.sqrt(k/22); sph((.034, .026, .022), (cos(a)*r, sin(a)*r, .18), mat('#a83a1a', .3, coat=.6), (0, 0, a), seg=12)
        for x in (-.06, .06, 0): tube([(x, 0, .24), (x+.03, 0, .3), (x-.02, 0, .36), (x+.01, 0, .42)], .008, mat('#ffffff', .9, emit=.4))
# ---------- places
SX = -2.1; BX = -.15; FX = 2.25
def stove():
    with at('stove', 'N', SX, .5, tag=False):
        box((1.5, .92, .95), (0, 0, .5), STOVE, .05); box((1.54, .96, .06), (0, 0, 1.0), DARKP, .02); box((1.2, .03, .5), (0, -.47, .42), DARKP, .03); tube([(-.45, -.53, .72), (.45, -.53, .72)], .022, CHR, spline=False); [cyl(.05, .05, (x, -.48, .88), REDV, rot=(rad(90), 0, 0)) for x in (-.5, -.25, .25, .5)]
        box((1.54, .08, .5), (0, .42, 1.28), STOVE, .03); torus(.26, .02, (0, -.05, 1.045), IRON); torus(.17, .02, (0, -.05, 1.045), IRON)
        for k in range(9): a = k*2*pi/9; cyl(.03, .09, (cos(a)*.2, -.05+sin(a)*.2, 1.05), mat('#5ab0ff', emit=4), r2=.002, bev=0)
        lathe([(0, 0), (.36, 0), (.4, .04), (.4, .46), (.43, .48), (.43, .5), (.385, .5), (.37, .42), (0, .4)], (0, -.05, 1.07), CHR); [torus(.07, .02, (s*.44, -.05, 1.45), DARKP, (0, rad(90), 0)) for s in (-1, 1)]
    with at('hood', 'N', SX, .5): lathe([(0, 0), (.3, .0), (.62, -.5), (.66, -.5), (.34, .06), (.34, .9), (0, .9)], (0, 0, 3.0), CHR)
def burgerbar():
    with at('grill', 'N', BX, .45, tag=False):
        box((2.1, .86, .95), (0, 0, .48), TEALP, .05); box((2.18, .94, .07), (0, 0, 1.0), CRM, .025); [box((2.1, .02, .035), (0, -.44, z), CHR, .008) for z in (.2, .3, .4)]
        lathe([(0, 0), (.34, 0), (.36, .02), (.34, .035), (0, .025)], (0, -.12, 1.04), CRM); box((.62, .03, .82), (.72, .3, 1.5), DARKP, .02); box((.5, .02, .5), (-.78, .33, 1.42), CRM, .02)
        for x, c in ((-.98, '#d8344a'), (-.84, '#ffc23a')): lathe([(0, 0), (.055, 0), (.06, .02), (.055, .2), (.02, .27), (.008, .34), (0, .34)], (x, -.22, 1.035), mat(c, .3, coat=.6))
        lathe([(0, 0), (.11, 0), (.105, .02), (.09, .05), (.05, .085), (0, .095)], (.86, -.24, 1.035), GOLD); sph(.02, (.86, -.24, 1.14), DARKP)
def freezer():
    M = mat('#cfe4f0', .2, coat=.6); M2 = mat('#b4d2e4', .2, coat=.6)
    with at('freezer', 'N', FX, .42, tag=False): box((1.5, .8, 2.5), (0, 0, 1.3), M, .1); box((1.56, .84, .1), (0, 0, .08), DARKP, .02); [sph((.1, .08, .16), (x, -.34, 2.52), WHITE) for x in (-.5, -.2, .1, .45)]; blob([((x, -.3, 2.56), (.2, .16, .08)) for x in (-.55, -.3, 0, .3, .55)], WHITE, voxel=.03)
    with at('fz_shut', 'N', FX, .42, tag=False):
        box((1.36, .1, 2.2), (0, -.43, 1.36), M2, .06); box((.09, .12, .7), (-.56, -.53, 1.0), CHR, .03); box((1.0, .05, .42), (.04, -.49, 1.62), DARKP, .03); [box((.2, .03, .3), (-.32+i*.24, -.52, 1.62), CRM, .015) for i in range(4)]; box((.7, .03, .16), (.04, -.49, 2.15), REDV, .02)
    with at('fz_open', 'N', FX, .42, tag=False):
        box((1.36, .02, 2.2), (0, -.41, 1.36), mat('#1c3448', .7), 0); [box((1.3, .4, .03), (0, -.5, z), CHR, .008) for z in (.75, 1.35, 1.95)]; box((.1, 1.2, 2.2), (.73, -1.0, 1.36), M2, .05)
        for x, z in ((-.45, .78), (.35, .78), (-.4, 1.98), (.1, 1.98)): box((.3, .28, .3), (x, -.5, z+.16), mat('#9adcf5', .08, coat=1), .06, (0, 0, x))
def neon():
    with at('neon', 'W', .15): box((4.6, .12, 1.0), (0, -.06, 3.25), DARKP, .08); [tube([(-2.2, -.15, z), (2.2, -.15, z)], .022, mat(c, emit=3), spline=False) for z, c in ((2.83, '#4fe0ff'), (3.67, '#ff5aa0'))]
def booth():
    with at('booth', 'W', 1.45, .75, tag=False):
        for s in (-1, 1): box((.62, 1.3, .42), (s*1.05, 0, .28), REDV, .08); box((.2, 1.3, 1.2), (s*1.42, 0, .75), REDV, .07); box((.24, 1.34, .07), (s*1.42, 0, 1.37), CHR, .03); [box((.02, .02, .7), (s*1.31, y, .95), CRM, 0) for y in (-.4, 0, .4)]
        box((1.1, 1.2, .07), (0, 0, 1.0), CRM, .03); box((1.12, 1.22, .035), (0, 0, .96), CHR, .01); cyl(.06, .95, (0, 0, .48), CHR); cyl(.28, .05, (0, 0, .03), CHR)
        lathe([(0, 0), (.2, 0), (.24, .02), (0, .015)], (0, -.25, 1.04), WHITE); cyl(.05, .16, (.38, .3, 1.12), REDV); box((.16, .1, .2), (-.36, .32, 1.14), CHR, .02)
    witch_cheer('mildew', W3('W', 1.45-1.05, .8, .32), RZ['W']-rad(38), .82, face='grin')
def juke():
    with at('juke', 'W', -1.9, .45, tag=False):
        n = 10; arch = [(-.72, 0), (.72, 0), (.72, 1.5)]+[(.72*cos(a), 1.5+.72*sin(a)) for a in [pi*k/n for k in range(1, n)]]+[(-.72, 1.5)]
        slab(arch, .7, mat('#8a3a2a', .35, wood=.12, coat=.5), (0, .35, .02), bev=.05); slab([(x*.84, z*.88+.16) for x, z in arch], .05, DARKP, (0, -.34, .02), bev=.02)
        for k, c in enumerate(('#ff5aa0', '#ffc23a', '#4fe0ff')): r = .67-k*.05; tube([(-r, -.4, .2)]+[(-r, -.4, 1.5)]+[(r*cos(a), -.4, 1.5+r*sin(a)) for a in [pi-pi*q/12 for q in range(1, 12)]]+[(r, -.4, 1.5), (r, -.4, .2)], .02, mat(c, emit=2.6), spline=False)
        box((1.0, .06, .5), (0, -.39, .5), REDV, .03); [box((.02, .03, .42), (x, -.43, .5), CHR, 0) for x in (-.4, -.2, 0, .2, .4)]; lathe([(0, 0), (.06, 0), (.06, .02), (0, .02)], (.4, -.39, .88), GOLD, rot=(rad(90), 0, 0)); box((.012, .02, .07), (.4, -.42, .88), BLACK, 0); box((1.0, .02, .1), (0, -.39, .82), CHR, .01)
def bar():
    with at('bar', 'S', -.3, .55, tag=False):
        box((4.4, .8, 1.0), (0, 0, .5), CRM, .05); [box((4.3, .02, .16), (0, -.41, z), REDV, .01) for z in (.3, .6)]; box((4.5, .96, .08), (0, -.02, 1.04), REDV, .035); box((4.52, .98, .03), (0, -.02, .99), CHR, .01)
    TX = 1.25
    with at('till', 'S', TX, .5, tag=False):
        box((.95, .62, .3), (0, 0, 1.23), GOLD, .05); box((.85, .4, .5), (0, .1, 1.6), GOLD, .08); box((.62, .05, .22), (0, -.12, 1.78), DARKP, .02); lathe([(0, 0), (.1, 0), (.03, .05), (.05, .12), (0, .2)], (0, .1, 1.85), GOLD)
        for r in range(3):
            for c in range(3): cyl(.055, .05, (-.18+c*.18, -.14-.0*r, 1.44+r*.0), CRM, bev=.01) if False else None
    with at('till_shut', 'S', TX, .5, tag=False): box((.86, .05, .2), (0, -.33, 1.2), DARKP, .02); sph(.03, (0, -.37, 1.2), CHR)
    with at('till_open', 'S', TX, .5, tag=False): box((.86, .42, .04), (0, -.5, 1.13), DARKP, .01); box((.9, .05, .2), (0, -.72, 1.2), DARKP, .02); sph(.03, (0, -.76, 1.2), CHR); [box((.04, .4, .15), (x, -.5, 1.2), GOLD, .01) for x in (-.42, 0, .42)]
    with at('bills', 'S', TX-.0, 0): box((2.0, .06, 1.25), (0, -.03, 2.75), mat('#b98a5a', .9, noise=.12), .03); [box((.06, .1, 1.35), (s*1.0, -.05, 2.75), CHR, .02) for s in (-1, 1)]; [box((2.06, .1, .06), (0, -.05, z), CHR, .02) for z in (2.1, 3.4)]
    for i, x in enumerate((-1.7, -.6, .2, 1.0)):
        with at(f'stool{i}', 'S', x, 1.5, tag=False): cyl(.24, .05, (0, 0, .03), CHR); cyl(.045, .6, (0, 0, .32), CHR); cyl(.27, .14, (0, 0, .68), REDV, bev=.06); torus(.27, .02, (0, 0, .64), CHR)
    quokka('quibble', W3('S', -1.7, 1.5, .75), RZ['S']+rad(10), .95, face='smile')
def shakes():
    X = -1.95
    with at('shakes', 'E', X, .42, tag=False):
        box((2.1, .8, .95), (0, 0, .48), TEALP, .05); box((2.18, .88, .07), (0, 0, 1.0), CRM, .025); box((2.0, .2, .5), (0, .28, 1.3), CHR, .05); box((2.0, .5, .16), (0, .12, 1.62), REDV, .05)
        for i in range(3): cyl(.09, .26, (-.66+i*.66, .0, 1.86), mat(('#ff9ac0', '#8fe0b0', '#8a5a3a')[i], .2, coat=.8), bev=.03)
def ddoor():
    doorframe(CHR)
    with at('door', 'E', DX):
        for s in (-1, 1): box((.72, .1, 2.95), (s*.37, .02, 1.5), REDV, .03); cyl(.24, .03, (s*.37, -.04, 2.05), CHR, rot=(rad(90), 0, 0)); cyl(.2, .035, (s*.37, -.045, 2.05), mat('#26406a', .1, coat=1, emit=.2), rot=(rad(90), 0, 0)); box((.5, .02, .4), (s*.37, -.04, .4), CHR, .01); box((.06, .06, .4), (s*.1, -.08, 1.25), CHR, .02)
    with at('doorbar', 'E', DX): box((1.5, .08, .12), (0, -.14, 1.5), GOLD, .03); box((.36, .1, .3), (0, -.16, 1.5), GOLD, .04); cyl(.05, .05, (0, -.22, 1.52), DARKP, rot=(rad(90), 0, 0))
    with at('exitsign', 'E', DX): box((1.1, .14, .36), (0, -.12, 3.42), mat('#2f8a4a', .4, emit=.5), .03)
PINS = [(1.55, -.6), (2.0, -.3), (2.0, -.9), (2.45, -.02), (2.45, -.6), (2.45, -1.18)]
def pins():
    for i, (x, y) in enumerate(PINS): otter(f'pin{i}', (x, y, 0), -pi/2+rad((i*37) % 30-15), .72, i=i % 5)
G0 = (-1.15, -.6)
def gusstool():
    with thing('wstool', (*G0, 0)): [tube([(0, 0, .16), (cos(a)*.34, sin(a)*.34, .1)], .03, CHR, spline=False) or sph(.05, (cos(a)*.34, sin(a)*.34, .05), DARKP) for a in [k*2*pi/5 for k in range(5)]]; cyl(.045, .34, (0, 0, .3), CHR); cyl(.3, .12, (0, 0, .5), REDV, bev=.05)
    gus('gus_sit', (G0[0], G0[1], .52), rad(75), 'stand', 'hungry')
    with thing('chefhat', (G0[0], G0[1], .52), rad(75)): cyl(.22, .16, (0, -.02, 1.76), WHITE, bev=.03); blob([((cos(a)*.13, -.02+sin(a)*.13, 1.92), .13) for a in [k*2*pi/6 for k in range(6)]]+[((0, -.02, 1.98), .14)], WHITE, voxel=.03)
def decor():
    with at('decoN', 'N', 0): box((1.3, .05, .5), (BX, -.05, 2.75), DARKP, .03); 
    with at('decoE', 'E', 0): cyl(.42, .05, (-1.95, -.04, 2.85), REDV, rot=(rad(90), 0, 0)); cyl(.36, .06, (-1.95, -.05, 2.85), CRM, rot=(rad(90), 0, 0)); burger((-1.95, -.12, 2.72), .75); (box((.7, .06, .9), (2.4, -.03, 2.3), CHR, .03), box((.6, .07, .8), (2.4, -.035, 2.3), MUST, .02), pepper((2.4, -.12, 2.3), 1.6))
    with at('decoS', 'S', 0): box((1.3, .06, .9), (-1.7, -.03, 2.6), CHR, .03); box((1.18, .07, .78), (-1.7, -.035, 2.6), mat('#8fd6e8', .3, coat=.4), .02); shake((-1.7, -.12, 2.32), .85)
def build():
    ground('#5a6a72', ('#ff7ab8', '#4fe0ff', '#ffc23a'), '#8fae6a', 9); floor_check('#f4ece0', '#2f2a3c', 8, .18, '#2a2338'); walls(wall_panels(['#4fb8b0', '#5cc4bb'], '#f6d8c0', '#dfe4ec', 1.3, (3.3,)), post='#d8344a', sill='#8a2f3f', skirt='#2a2338')
    stove(); burgerbar(); freezer(); neon(); booth(); juke(); bar(); shakes(); ddoor(); pins(); gusstool(); decor()
HIDE0 = ['fz_open', 'till_open']
def lights(point, area):
    point('neonp', 46, .6, '#ff6ab0', W3('W', .15, .8, 3.0)); point('neonb', 24, .5, '#5ae0ff', W3('W', -1.9, 1.2, 1.6)); point('hood', 26, .3, '#ffd9a0', W3('N', SX, .8, 2.2)); point('grillp', 24, .4, '#ffe2b0', W3('N', BX, 1.0, 2.6)); point('barp', 26, .5, '#ffd9a0', W3('S', .4, 1.3, 2.6)); point('ice', 8, .3, '#a8e4ff', W3('N', FX, 1.1, 1.6)); point('fire', 0, .2, '#ff7a22', (0, 0, 9)); point('fire2', 0, .2, '#ff7a22', (0, 0, 9))
def items():
    I = {'patty': lambda: (layer('patty'), box((.3, .3, .03), (.1, -.1, -.03), mat('#9adcf5', .08, coat=1), .01)), 'burger': lambda: burger((0, 0, -.2), 1.05), 'pepper': lambda: pepper((0, 0, -.02), 1.7), 'beans': lambda: beans((0, 0, -.2), 1.2), 'ladle': lambda: ladle((0, 0, 0), .95, (0, rad(28), 0)), 'coin': lambda: coin((0, 0, 0), 1.2, (0, 0, rad(-20))), 'shake': lambda: shake((0, 0, -.27), .78), 'bowl': lambda: bowl((0, 0, -.13), 1.15, (rad(12), 0, 0))}
    for k in ('bunb', 'bunt', 'patty', 'cheese', 'tomato', 'lettuce', 'eyeball'): I['l_'+k] = lambda k=k: layer(k)
    for n, f in I.items():
        with thing('item_'+n, (0, 40, 0)): f()
    return list(I)
PN = tuple(f'pin{i}' for i in range(6)); GS = ('wstool', 'gus_sit', 'chefhat'); ST = tuple(f'stool{i}' for i in range(4))
CAMS = {
 'stove':  ((SX, 2.7, 1.55), 0, 24, 2.2, (*GS, 'booth', 'mildew')),
 'grill':  ((BX, 2.75, 1.75), 0, 8, 2.35, (*GS, *PN)),
 'freezer':((FX, 2.7, 1.45), 0, 4, 2.05, ('shakes', *PN)),
 'shakes': ((2.8, 1.95, 1.75), 90, 9, 2.35, (*PN, 'freezer', 'fz_shut')),
 'door':   ((3.2, -.6, 1.7), 90, 5, 2.6, (*PN, *GS)),
 'lane':   ((1.2, -.6, .75), 90, 27, 3.7, (*PN, *GS, 'booth', 'mildew')),
 'neon':   ((-3.2, .15, 2.55), -90, 3, 4.9, (*GS, 'juke', 'booth', 'mildew')),
 'booth':  ((-2.5, 1.45, 1.05), -90, 14, 3.2, (*GS, 'mildew')),
 'juke':   ((-2.6, -1.9, 1.2), -90, 5, 2.0, (*GS, *ST, 'quibble', 'bar', 'till', 'till_shut')),
 'till':   ((-1.25, -2.8, 2.15), 180, 5, 2.4, (*GS, *ST)),
 'quibble':((1.7, -2.0, 1.3), 180, 8, 2.2, ('quibble', 'stool1', 'stool2', *PN)),
 'out':    ((2.4, -.6, 1.25), 90, 9, 4.3, ('door', 'doorbar', 'booth', 'mildew', 'quibble', *PN, *GS, *ST)),
}
OVER_PTS = dict(pot=W3('N', SX, .55, 1.7), quib=(1.7, -1.7, 1.55), gus=(G0[0], G0[1], 2.55), bum=(G0[0]+.1, G0[1], .8), mil=W3('W', .5, .9, 2.1), juke=W3('W', -1.9, .9, 2.0), neon=[W3('W', .15-2.1, .15, 3.55), W3('W', .15+2.1, .15, 3.55), W3('W', .15+2.1, .15, 2.95), W3('W', .15-2.1, .15, 2.95)])
ZONES = {'stove': ['stove'], 'grill': ['grill'], 'freezer': ['freezer'], 'shakes': ['shakes'], 'door': ['door'], 'neon': ['neon'], 'booth': ['booth'], 'juke': ['juke'], 'till': ['till', 'bills'], 'quibble': ['quibble'], 'lane': ['wstool', 'gus_sit']}
def owner(n):
    if n.startswith('pin') or n in ('wstool', 'gus_sit', 'chefhat'): return 'lane'
    return {'stove': 'stove', 'grill': 'grill', 'freezer': 'freezer', 'fz_shut': 'freezer', 'shakes': 'shakes', 'door': 'door', 'doorframe': 'door', 'doorbar': 'door', 'exitsign': 'door', 'neon': 'neon', 'booth': 'booth', 'mildew': 'booth', 'juke': 'juke', 'till': 'till', 'till_shut': 'till', 'bills': 'till', 'quibble': 'quibble', 'stool0': 'quibble'}.get(n, '')
SWAPS = [('fz', ['fz_open', '-fz_shut'], ['fz_open', 'fz_shut']), ('till', ['till_open', '-till_shut'], ['till_open', 'till_shut'])]
def close(v, b):
    P = lambda x, d, z, side='N': W3(side, x, d, z)
    if v == 'stove': b.full(v); b.rects(v, stove='stove'); b.pts(v, pot=P(SX, .55, 1.52), rx=P(SX+.36, .55, 1.52), ry=P(SX, .91, 1.52), sign=P(SX, .1, 1.3), oven=P(SX, .97, .42))
    if v == 'grill': b.full(v); b.rects(v, grill='grill'); b.pts(v, plate=P(BX, .57, 1.07), order=P(BX, .1, 2.75), oa=P(BX-.63, .1, 2.98), ob=P(BX+.63, .1, 2.52), bell=P(BX+.86, .69, 1.08), board=P(BX+.72, .15, 1.5), left=P(BX-1.05, .57, 1.07), right=P(BX+1.05, .57, 1.07), front=P(BX, .92, .55))
    if v == 'freezer': b.full(v); b.swap(v, 'open', ['fz_open', '-fz_shut'], ['fz_open', 'fz_shut']); b.pts(v, w=[P(FX-.32+i*.24, .97, 1.62) for i in range(4)], wa=P(FX-.42, .97, 1.77), wb=P(FX-.22, .97, 1.47), tag=P(FX+.04, .94, 2.15), shelf=[P(FX-.1, .95, 1.38), P(FX+.35, .95, 1.98)]); b.rects(v, door='fz_shut', freezer='freezer')
    if v == 'shakes': b.full(v); b.rects(v, shakes='shakes'); b.pts(v, foot=[P(-1.95-.85+i*.34, .6, 1.04, 'E') for i in range(6)], top=P(-1.95, .6, 1.62, 'E'), front=P(-1.95, .84, .5, 'E'))
    if v == 'door': b.full(v); b.swap(v, 'free', ['-doorbar'], ['doorbar'], 8); b.rects(v, door='door', bar='doorbar'); b.pts(v, sign=P(DX, .2, 3.42, 'E'))
    if v == 'lane': b.full(v); b.swap(v, 'free', ['-doorbar'], ['doorbar'], 8); b.rects(v, door='door'); b.pts(v, gus=(G0[0]-.1, G0[1], 0), far=(3.0, -.6, 0), near=(-1.4, -.6, 0), nl=(-.6, .75, 0), nr=(-.6, -1.95, 0), fl=(2.6, .75, 0), fr=(2.6, -1.95, 0), pin=[(x, y, 0) for x, y in PINS])
    if v == 'neon': b.full(v); b.pts(v, a=P(.15-2.15, .13, 3.6, 'W'), b=P(.15+2.15, .13, 2.9, 'W')); b.rects(v, neon='neon')
    if v == 'booth': b.full(v); b.cut(v, 'table', ['booth'], ['mildew']); b.pts(v, seat=P(1.45-1.0, .8, .5, 'W'), head=P(1.45-1.0, .8, 1.9, 'W'), plate=P(1.45, 1.0, 1.08, 'W'), under=P(1.45+1.05, 1.42, .16, 'W'), a=P(1.45-1.05, .8, .5, 'W')); b.rects(v, booth='booth')
    if v == 'juke': b.full(v); b.pts(v, a=P(-1.9-.54, .82, 1.86, 'W'), b=P(-1.9+.54, .82, 1.0, 'W'), slot=P(-1.9+.4, .87, .9, 'W'), hatch=P(-1.9, .87, .52, 'W')); b.rects(v, juke='juke')
    if v == 'till': b.full(v); b.swap(v, 'open', ['till_open', '-till_shut'], ['till_open', 'till_shut']); TX = 1.25; b.pts(v, a=P(TX-.95, .08, 3.36, 'S'), b=P(TX+.95, .08, 2.14, 'S'), da=P(TX-.29, .66, 1.87, 'S'), db=P(TX+.29, .66, 1.69, 'S'), keys=P(TX, .72, 1.5, 'S'), kw=P(TX+.42, .72, 1.5, 'S'), drawer=P(TX, 1.02, 1.25, 'S'), bar=P(TX, 1.0, 1.05, 'S')); b.rects(v, till='till', drawer='till_shut')
    if v == 'quibble': b.full(v); b.pts(v, seat=P(-1.7, 1.5, .76, 'S'), mouth=P(-1.75, 1.78, 1.4, 'S'))
    if v == 'out': b.full(v); b.pts(v, floor=(1.2, -.6, 0), door=(3.3, -.6, 1.4), path=(4.2, -.6, 0))
