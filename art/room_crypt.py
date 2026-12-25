"""Room 3: the crypt."""
from shells import *
from kit import _bm, _add
import scene
TAG = scene.TAG; TAG.clear()
BONE = mat('#efe6cc', .6, noise=.06, sss=.1); SLAB = mat('#8b93a8', .85, noise=.14); SLAB2 = mat('#6d758f', .85, noise=.14); GOLD = mat('#e2ab3a', .28, metal=.9); VELVET = mat('#8a2f5a', .9, noise=.08); LID = mat('#5a3a4a', .6, wood=.18); PEW = mat('#6b4a5a', .6, wood=.18)
ORG = ['#e84a4a', '#ff9a3c', '#5fc94f', '#3fa7e8', '#a45be0']; HEIGHTS = [3, 1, 5, 2, 4]

def bone(a, b, r=.035):
    tube([a, b], r, BONE, spline=False); a, b = Vector(a), Vector(b); d = (b-a).normalized(); s = d.orthogonal().normalized()
    for p in (a, b):
        for k in (-1, 1): sph(r*1.45, tuple(p+s*k*r*1.0), BONE, seg=16)
def skull(loc, s=1, rz=0, jaw=.0):
    with thing('+skull', loc, rz, s):
        blob([((0, 0, .16), (.15, .16, .14)), ((0, -.08, .06), (.1, .08, .07))], BONE, voxel=.012)
        for k in (-1, 1): sph((.045, .03, .05), (k*.058, -.135, .15), BLACK, seg=20); sph(.013, (k*.058, -.165, .155), SLIME, seg=12)
        slab([(-.02, 0), (.02, 0), (0, .04)], .02, BLACK, (0, -.145, .075), bev=0); box((.13, .05, .03), (0, -.1, -.0-jaw), BONE, .01)
        for k in range(5): box((.02, .012, .028), (-.05+k*.025, -.152, .032), WHITE, .003)
def teeth(loc, s=1, rot=(0, 0, 0), gap=.05):
    with thing('+teeth', loc, 0, s, rot=rot):
        G = mat('#f0708a', .35, coat=.5)
        for up in (-1, 1):
            with thing('+j', (0, .1, 0), 0, rot=(rad(up*14), 0, 0)):
                torus(.13, .045, (0, -.1, up*(.045+gap/2)), G, (0, 0, 0), pi*.95, pi*2.05)
                for k in range(7): a = pi*1.02+k*pi*.16; box((.044, .035, .07), (cos(a)*.13, -.1+sin(a)*.13, up*(.012+gap/2)), WHITE, .01, (0, 0, a+pi/2))
        for k in (-1, 1): blob([((k*.07, -.12, -.12), (.045, .08, .03))], mat('#e0453a', .4), voxel=.012)
        tube([(.17, .02, 0), (.23, .02, 0)], .012, GOLD, spline=False); torus(.035, .011, (.255, .02, .0), GOLD, (rad(90), 0, 0))
def net(loc, s=1, rot=(0, 0, 0)):
    with thing('+net', loc, 0, s, rot=rot):
        cyl(.018, .62, (0, 0, -.12), HONEY); torus(.16, .014, (0, 0, .34), GOLD, (rad(90), 0, 0)); M = mat('#e8f4ff', .6)
        for k in range(9): a = k*2*pi/9; tube([(cos(a)*.16, 0, .34+sin(a)*.16), (cos(a)*.12, .14, .32+sin(a)*.11), (.0, .26, .26)], .004, M)
        for r, y, z in ((.145, .07, .335), (.115, .15, .315), (.07, .21, .29)): torus(r, .004, (0, y, z), M, (rad(90), 0, 0))
def peas(loc, s=1, open_=False, rot=(0, 0, 0)):
    with thing('+peas', loc, 0, s, rot=rot):
        lathe([(0, 0), (.13, 0), (.135, .01), (.13, .02), (.13, .26), (.135, .27), (.13, .28), (.118, .275), (0, .26)], (0, 0, 0), mat('#c8ccd8', .25, metal=.9)); lathe([(0, .04), (.1325, .04), (.1325, .24), (0, .24)], (0, 0, 0), mat('#3f8a4a', .6))
        sph((.075, .01, .06), (0, -.13, .14), CREAM)
        for x, z in ((-.03, .13), (.03, .13), (0, .17), (0, .1)): sph((.026, .012, .026), (x, -.138, z), mat('#8fdc3a', .4), seg=14)
        if open_:
            for k in range(26): a = k*2.4; r = .1*math.sqrt(k/26); sph(.032, (cos(a)*r, sin(a)*r, .285+.03*(1-k/26)), mat('#8fdc3a', .35, coat=.4, sss=.1), seg=14)
            cyl(.125, .008, (.1, .12, .36), mat('#d8dce6', .2, metal=.9), rot=(rad(-70), rad(20), 0), bev=0)
def opener(loc, s=1, rot=(0, 0, 0)):
    with thing('+opener', loc, 0, s, rot=rot):
        box((.36, .06, .11), (0, 0, 0), mat('#c8302a', .3, coat=.6), .045); sph((.03, .012, .03), (-.1, -.034, 0), CREAM)
        st = mat('#d8dce6', .2, metal=.95); tube([(.14, 0, .03), (.2, 0, .16), (.17, 0, .24)], .013, st); tube([(math.sin(k*.9)*.022+.02, math.cos(k*.9)*.022, .06+k*.011) for k in range(22)], .008, st); slab([(-.17, .04), (-.12, .04), (-.09, .2), (-.14, .25), (-.16, .16)], .012, st, bev=.003)
def armbone(loc, s=1, rot=(0, 0, 0)):
    with thing('+arm', loc, 0, s, rot=rot):
        bone((-.2, 0, 0), (.06, 0, 0), .026); sph(.036, (.1, 0, 0), BONE)
        for k in range(4): bone((.11, 0, -.03+k*.02), (.21+.02*(k in (1, 2)), 0, -.055+k*.037), .0095)
        bone((.1, 0, .04), (.14, 0, .1), .0095)
def organkey(loc, s=1, rot=(0, 0, 0)):
    with thing('+okey', loc, 0, s, rot=rot):
        torus(.07, .02, (0, 0, .16), GOLD, (rad(90), 0, 0)); sph((.032, .02, .032), (0, 0, .16), RED); cyl(.02, .3, (0, 0, -.05), GOLD, bev=0); [box((.075, .024, .03), (.04, 0, z), GOLD, .004) for z in (-.18, -.12)]

def organ():
    with at('organ', 'N', .1):
        box((2.7, .95, .3), (0, -.47, .15), SLAB2, .05); box((2.5, .75, .85), (0, -.42, .7), PEW, .04); box((2.62, .5, .9), (0, -.27, 1.5), PEW, .04)
        for k, z in ((-.72, 1.17), (-.6, 1.3)):
            box((1.9, .26, .05), (0, k, z), mat('#3a2436', .5), .01)
            for i in range(15): box((.115, .23, .035), (-.84+i*.12, k-.01, z+.03), CREAM, .008)
            for i in range(14):
                if i % 7 not in (2, 6): box((.06, .13, .045), (-.78+i*.12, k+.045, z+.05), BLACK, .008)
        for s in (-1, 1):
            box((.24, .5, 2.6), (s*1.27, -.27, 2.2), PEW, .04); sph(.15, (s*1.27, -.27, 3.6), GOLD); lathe([(0, 0), (.13, 0), (.08, .08), (.1, .14), (0, .16)], (s*1.27, -.27, 3.42), GOLD); skull((s*1.27, -.53, 2.0), .8)
        box((2.4, .06, 2.2), (0, -.05, 2.9), mat('#33233a', .8), 0)
        for i in range(9):    # small pipes behind
            h = .9+.75*math.sin(pi*(i+.5)/9); lathe([(0, 0), (.03, 0), (.075, .16), (.075, h), (.06, h), (0, h-.05)], (-1.0+i*.25, -.12, 1.95), mat('#9aa0b8', .25, metal=.85))
        for i in (-1, 1): candle((i*1.05, -.62, 1.36), .2)
    for i in range(5):
        with at(f'pipe{i}', 'N', .1):
            x = -.8+i*.4; m = mat('#d9a63a', .2, metal=.95); lathe([(0, 0), (.045, 0), (.135, .26), (.135, 1.62), (.15, 1.64), (.15, 1.72), (.12, 1.72), (.11, 1.6), (0, 1.55)], (x, -.42, 1.95), m); torus(.137, .03, (x, -.42, 3.3), mat(ORG[i], .3, coat=.6)); sph((.07, .03, .035), (x, -.54, 2.33), BLACK)
    with at('stops', 'N', .1):   # the board that hides the pipes until it's unlocked
        box((2.2, .06, 1.0), (0, -.56, 2.36), PEW, .03); box((2.0, .03, .8), (0, -.59, 2.36), mat('#7a566a', .6, wood=.15), .02); lathe([(0, 0), (.1, 0), (.1, .025), (0, .025)], (0, -.6, 2.34), GOLD, rot=(rad(90), 0, 0)); sph((.026, .012, .026), (0, -.63, 2.36), BLACK); box((.024, .014, .07), (0, -.628, 2.31), BLACK, 0)
    with at('bench', 'N', .1, 1.35, tag=False):
        box((1.1, .42, .1), (0, 0, .62), VELVET, .045); box((1.14, .46, .06), (0, 0, .55), GOLD, .02); [box((.12, .36, .5), (s*.42, 0, .27), PEW, .03) for s in (-1, 1)]
def quibpost():
    with at('post', 'N', 2.45, .95, tag=False):
        lathe([(0, 0), (.42, 0), (.42, .1), (.32, .16), (.26, .3), (.26, .62), (.34, .74), (.42, .78), (.42, .88), (0, .88)], (0, 0, 0), SLAB)
    quokka('quibble', W3('N', 2.45, .95, .88), rad(-14), .95, face='puff')
    with thing('cork', W3('N', 2.45, .95, .88), rad(-14), .95): cyl(.05, .11, (0, -.33, .655), mat('#c99350', .9, noise=.2), rot=(rad(90), 0, 0), bev=.012)
def tony():
    with at('sarc', 'N', -2.35):
        o = [(-.5, 0), (.5, 0), (.62, 1.75), (.36, 2.45), (-.36, 2.45), (-.62, 1.75)]; slab(o, .5, SLAB, (0, -.0, .05), bev=.04); slab([(x*.82, z*.93+.07) for x, z in o], .06, mat('#33233a', .9), (0, -.47, .05), bev=0)
    with at('tony', 'N', -2.35, .62):
        skull((0, 0, 1.72), 1.05); bone((0, 0, 1.6), (0, .02, .95), .035)
        for k in range(5): z = 1.45-k*.105; w = .2-.014*abs(k-1); tube([(-.01, .04, z), (-w, .02, z-.01), (-w*.8, -.14, z-.05), (-.02, -.17, z-.05)], .018, BONE); tube([(.01, .04, z), (w, .02, z-.01), (w*.8, -.14, z-.05), (.02, -.17, z-.05)], .018, BONE)
        blob([((-.1, 0, .92), (.1, .07, .09)), ((.1, 0, .92), (.1, .07, .09))], BONE, voxel=.014)
        for s in (-1, 1): bone((s*.11, 0, .88), (s*.13, -.03, .5), .034); bone((s*.13, -.03, .46), (s*.12, 0, .14), .028); blob([((s*.12, -.07, .09), (.05, .11, .035))], BONE, voxel=.012)
        bone((-.2, 0, 1.52), (.2, 0, 1.52), .022); bone((-.24, 0, 1.5), (-.34, -.05, 1.2), .028); bone((-.34, -.05, 1.17), (-.24, -.22, 1.0), .023); sph(.045, (-.22, -.25, .99), BONE)
        lathe([(0, 0), (.17, 0), (.2, .02), (.14, .05), (.13, .2), (0, .2)], (0, 0, 2.04), BLACK); torus(.135, .02, (0, 0, 2.1), RED)
        for k in (-1, 1): slab([(0, 0), (k*.12, .07), (k*.12, -.07)], .03, mat('#5fc94f', .6), (0, -.12, 1.57), bev=.008)
    with at('tonyarm', 'N', -2.35, .62): bone((.24, 0, 1.5), (.42, -.06, 1.62), .028); armbone((.52, -.08, 1.82), 1.05, (0, rad(-68), 0))
PLAQ = [(-.62, 2.55), (.02, 2.55), (.66, 2.55), (-.3, 1.72), (.36, 1.72)]
def plaques():
    with at('plaques', 'E', -1.85):
        for x, z in PLAQ: box((.58, .08, .72), (x, -.03, z), mat('#a9b0c4', .7, noise=.08), .03); [sph(.018, (x+i*.245, -.075, z+j*.315), GOLD, seg=12) for i in (-1, 1) for j in (-1, 1)]
        box((1.95, .3, .09), (.02, -.13, 3.05), SLAB, .03); box((1.95, .34, .09), (.02, -.15, 1.24), SLAB, .03); candle((-.8, -.2, 1.29), .2); mushroom((.85, -.2, 1.29), .2, mat('#5fbfae', .5, emit=.25))
        for i in range(3): sph((.03, .03, .03), (-.45+i*.1, -.24, 1.32), PURPLE, seg=12)
    with at('niche_shut', 'E', -1.85): box((.8, .1, .5), (.02, -.04, .85), SLAB2, .03); skull((.02, -.1, .72), .75)
    with at('niche_open', 'E', -1.85): box((.8, .02, .5), (.02, -.02, .85), BLACK, 0); box((.8, .3, .05), (.02, -.17, .58), SLAB2, .02)
def slabdoor():
    M = mat('#7f889f', .85, noise=.14)
    with at('doorframe', 'E', DX):
        for s in (-1, 1): box((.26, .42, 3.0), (s*.9, -.02, 1.5), SLAB2, .06); lathe([(0, 0), (.16, 0), (.12, .08), (.12, .3), (0, .3)], (s*.9, -.14, 3.0), SLAB)
        box((2.2, .5, .3), (0, -.02, 3.2), SLAB2, .07); skull((0, -.28, 3.32), 1.1)
        for s in (-1, 1): bone((s*.35, -.24, 3.42), (s*.75, -.22, 3.62), .04)
    with at('door', 'E', DX):
        cyl(1.0, .3, (0, .02, 1.62), M, rot=(rad(90), 0, 0), bev=.05, seg=64).scale = (.86, 1.6, 1); 
        # a stone face with its nose in the air
        blob([((0, -.2, 1.72), (.16, .2, .18)), ((0, -.42, 1.8), (.15, .16, .13)), ((-.12, -.34, 1.7), (.08, .09, .08)), ((.12, -.34, 1.7), (.08, .09, .08))], M, voxel=.022)
        for s in (-1, 1):
            sph((.17, .08, .13), (s*.32, -.15, 2.05), mat('#c5cbd9', .8)); sph((.06, .03, .06), (s*.29, -.215, 2.03), BLACK, seg=20); blob(limb((s*.14, -.18, 2.24), (s*.52, -.16, 2.3), .06, .045), M, voxel=.02); sph((.03, .03, .025), (s*.075, -.5, 1.71), BLACK, seg=14)
        tube([(-.34, -.18, 1.25), (-.1, -.2, 1.33), (.12, -.2, 1.32), (.34, -.18, 1.22)], .035, BLACK)
        for z in (.5, .8): box((1.1, .02, .05), (0, -.17, z), mat('#5f8a4a', .95, noise=.25), .01, (0, .06, 0))
    with at('doormat', 'E', DX, tag=False): box((1.3, .7, .03), (0, -.75, .02), mat('#5a6a4a', .95, noise=.2), .012)
def altar():
    with at('altar', 'W', 1.35, .5, tag=False):
        box((2.3, .85, .16), (0, 0, .08), SLAB2, .05); box((1.9, .62, .7), (0, 0, .5), SLAB, .05); box((2.15, .8, .13), (0, 0, .9), SLAB2, .04)
        box((.62, .84, .015), (0, 0, .972), VELVET, 0); box((.62, .02, .42), (0, -.41, .76), VELVET, .006); 
        for i in range(5):
            x = -.8+i*.4; lathe([(0, 0), (.13, 0), (.14, .02), (.05, .05), (.045, .16), (.11, .2), (.11, .22), (0, .22)], (x, .0, .965), GOLD); lathe([(0, 0), (.068, 0), (.066, .26), (.072, .3), (.05, .34), (0, .32)], (x, 0, 1.18), WAX); cyl(.007, .06, (x, 0, 1.54), BLACK, bev=0)
    with at('adraw_shut', 'W', 1.35, .5, tag=False): box((.86, .06, .34), (0, -.32, .42), PEW, .025); sph(.04, (0, -.37, .42), GOLD)
    with at('adraw_open', 'W', 1.35, .5, tag=False): box((.86, .02, .34), (0, -.32, .42), BLACK, 0); box((.8, .45, .03), (0, -.52, .28), VELVET, .01); [box((.03, .45, .26), (s*.4, -.52, .4), PEW, .01) for s in (-1, 1)]; box((.86, .06, .34), (0, -.77, .42), PEW, .025); sph(.04, (0, -.82, .42), GOLD)
WX = -1.35
def glasswin():
    with at('window', 'W', WX):
        n = 13; arch = [(-.95, 0), (.95, 0)]+[(.95*cos(a), 1.35+.95*sin(a)) for a in [pi*k/n for k in range(n+1)]]
        slab(arch, .1, SLAB2, (0, .02, 1.2), bev=.03); slab([(x*.87, z*.93+.07) for x, z in arch], .03, mat('#2a3f7a', .15, emit=.5), (0, -.07, 1.2), bev=0)
        for i in range(5):      # five ghosts, each its own height and colour
            x = -.62+i*.31; h = .28+HEIGHTS[i]*.2; c = mat(ORG[i], .25, emit=.9); o = [(-.115, 0), (-.04, .06), (.04, 0), (.115, .06)]; slab([(-.12, .03), (-.06, 0), (0, .05), (.06, 0), (.12, .03)]+[(.12*cos(a), h-.12+.12*sin(a)) for a in [pi*k/9 for k in range(10)]], .02, c, (x, -.1, 1.42), bev=0); [sph((.018, .01, .026), (x+k*.042, -.125, 1.42+h-.13), BLACK, seg=12) for k in (-1, 1)]
        for x in (-.47, -.155, .155, .47): tube([(x, -.105, 1.32), (x, -.105, 3.25)], .011, IRON, spline=False)
        for z in (1.38, 2.75): tube([(-.8, -.105, z), (.8, -.105, z)], .011, IRON, spline=False)
        cyl(.16, .02, (0, -.1, 3.05), mat('#ffe9a8', emit=1.4), rot=(rad(90), 0, 0), bev=0)
def coffin():
    with at('coffin', 'S', 1.15, .85, tag=False):
        with thing('+c', (0, 0, .04), 0, rot=(rad(-10), 0, 0)):
            o = [(-.42, 0), (.42, 0), (.72, 1.5), (.4, 2.35), (-.4, 2.35), (-.72, 1.5)]
            for a, b in zip(o, o[1:]+o[:1]): p = (Vector((a[0], 0, a[1]))+Vector((b[0], 0, b[1])))/2; d = Vector((b[0]-a[0], 0, b[1]-a[1])); box((d.length+.06, .62, .07), (p.x, 0, p.z), LID, .02, (0, -math.atan2(d.z, d.x), 0))
            slab([(x*.98, z) for x, z in o], .05, LID, (0, .32, 0), bev=.01); slab([(x*.9, z*.95+.05) for x, z in o], .04, VELVET, (0, .27, 0), bev=0); blob([((0, .18, 2.0), (.34, .1, .17))], CREAM, voxel=.025)
    with at('coffinlid', 'S', 2.35, .35):
        with thing('+l', (0, 0, .04), 0, rot=(rad(-9), rad(7), 0)): slab([(-.38, 0), (.38, 0), (.66, 1.45), (.36, 2.2), (-.36, 2.2), (-.66, 1.45)], .1, LID, (0, .1, 0), bev=.03); box((.09, .04, .9), (0, -.03, 1.35), GOLD, .01); box((.5, .04, .09), (0, -.03, 1.5), GOLD, .01)
    g = W3('S', 1.15, .85, .16)
    with thing('gus_coffin'): pass
    gus('gus_coffin', g, pi, 'stand', 'strain')
    with thing('nightcap', g, pi): hat((0, -.02, 1.68), .5, mat('#c8456a', .8), (rad(6), 0, 0))
TX = -1.75
def tomb():
    with at('tomb', 'S', TX, .62, tag=False):
        box((2.3, 1.0, .14), (0, 0, .07), SLAB2, .05); box((2.05, .8, .62), (0, 0, .43), SLAB, .05); box((2.3, 1.02, .14), (0, 0, .8), SLAB2, .05)
        for i in range(3): torus(.2, .02, (-.6+i*.6, -.42, .45), SLAB2, (rad(90), 0, 0))
        candle((-1.02, .32, .87), .2)
    for i in range(3):
        with at(f'pot{i}', 'S', TX, .62, tag=False): pot((-.62+i*.62, -.05, .87))
def pot(loc, s=1):
    with thing('+pot', loc, 0, s):
        T_ = mat('#a8653f', .7, noise=.1); lathe([(0, .5), (.12, .5), (.21, .42), (.26, .24), (.235, .06), (.25, 0), (.22, 0), (0, .02)], (0, 0, 0), T_); torus(.222, .022, (0, 0, .36), mat('#5fbfae', .5)); torus(.252, .022, (0, 0, .2), mat('#e2ab3a', .5))
        for k in (-1, 1): sph((.03, .02, .04), (k*.07, -.255, .285), BLACK, seg=14)
        tube([(-.06, -.255, .17), (0, -.27, .15), (.06, -.255, .17)], .01, BLACK)
def urn():
    U = (-2.45, -2.0, 0)
    with thing('urn', U):
        V_ = mat('#4a8f8a', .35, coat=.5, noise=.06); lathe([(0, 0), (.32, 0), (.34, .06), (.26, .12), (.44, .4), (.56, .75), (.52, 1.05), (.36, 1.22), (.34, 1.3), (.44, 1.36), (.4, 1.36), (.3, 1.28), (0, 1.0)], (0, 0, 0), V_)
        for z, r in ((.75, .565), (.5, .485)): torus(r, .018, (0, 0, z), GOLD)
        for k in (-1, 1): tube([(k*.36, 0, 1.22), (k*.68, 0, 1.15), (k*.7, 0, .9), (k*.54, 0, .82)], .04, GOLD)
    with thing('legs', (U[0], U[1], 1.12), rad(-40)):
        lathe([(0, -.05), (.33, -.05), (.4, .16), (.44, .3), (.38, .26), (.3, .1), (0, .12)], (0, 0, 0), mat('#51307f', .8, noise=.1))
        for s in (-1, 1):
            p0, p1, p2 = Vector((s*.12, 0, .1)), Vector((s*.2, -.06, .55)), Vector((s*(.34 if s > 0 else .2), -.12 if s > 0 else .1, .92))
            for i in range(9): f = i/8*2; q = p0.lerp(p1, f) if f < 1 else p1.lerp(p2, f-1); sph((.088, .088, .068), tuple(q), CREAM if i % 2 else BLACK, seg=18)
            blob([(tuple(p2+Vector((0, 0, .07))), (.09, .1, .08)), (tuple(p2+Vector((s*.02, -.12, .13))), (.07, .12, .07)), (tuple(p2+Vector((s*.03, -.24, .17))), (.04, .07, .04))], BLACK, voxel=.014)
def rug():
    with thing('rug', (-.1, -.35, .005)):
        for i, (r, c) in enumerate(((1.25, '#3a4a5a'), (1.12, '#8a2f5a'), (.98, '#3a4a5a'))): lathe([(0, 0), (r, 0), (r, .018+i*.005), (0, .024+i*.005)], (0, 0, 0), mat(c, .95, noise=.12), seg=64)
        slab([(.05*x, .05*z) for x, z in ((-6, 8), (6, 8), (9, 3), (9, -3), (5, -6), (5, -11), (-5, -11), (-5, -6), (-9, -3), (-9, 3))], .012, mat('#d9d2bb', .95, noise=.08), (0, .05, .045), rot=(-pi/2, 0, 0), bev=0)
        for k in (-1, 1): sph((.13, .15, .008), (k*.2, .12, .06), mat('#3a4a5a', .95))
    with thing('teethitem', (.55, -.75, .2)): teeth((0, 0, 0), 1.0, (0, 0, rad(-30)))
def grave(x, y, Q):
    k = Q.uniform(.6, 1)
    with thing('+g', (x, y, -.08), Q.uniform(-.4, .4), k, rot=None): slab([(-.17, 0), (.17, 0), (.17, .32)]+[(.17*cos(a), .32+.17*sin(a)) for a in [pi*q/8 for q in range(1, 8)]]+[(-.17, .32)], .1, SLAB, rot=(Q.uniform(-.15, .1), Q.uniform(-.12, .12), 0), bev=.02)
def build():
    ground('#5a7a4a', ('#5fbfae', '#8a6fd0', '#5fbfae'), '#7f9f5a', 8, grave); floor_flags(['#7d8598', '#6a7288', '#8b93a6', '#737b90']); walls(wall_stone(['#6f7790', '#5f6780', '#7d859c', '#666e86']), post='#4a5068', sill='#3f4458', skirt='#4a5068')
    organ(); quibpost(); tony(); plaques(); slabdoor(); altar(); glasswin(); coffin(); tomb(); urn(); rug()
    with at('webN', 'N', 0): cobweb((-3.1, -.05, 4.05), .8, -1); cobweb((3.15, -.05, 4.05), .6)
    with at('webS', 'S', 0): cobweb((3.15, -.05, 4.05), .8)
    with at('webE', 'E', 0): cobweb((3.15, -.05, 4.05), .8)
HIDE0 = ['tonyarm', 'niche_open', 'adraw_open']
def lights(point, area):
    for i, l in enumerate((W3('N', -.95, .75, 1.75), W3('N', 1.15, .75, 1.75), W3('E', -2.65, .35, 1.7), W3('S', TX-1.02, .3, 1.25))): point(f'c{i}', 13, .08, '#ffb04a', l)
    point('glass', 26, .5, '#8fb0ff', W3('W', WX, .8, 2.4)); point('moss', 14, .5, '#5fffc0', (-2.3, .2, .8)); point('altar', 9, .4, '#ffcf8a', W3('W', 1.35, .7, 1.9)); point('fire', 0, .2, '#ff7a22', (0, 0, 9)); point('fire2', 0, .2, '#ff7a22', (0, 0, 9))
def items():
    I = {'net': lambda: net((-.08, 0, -.08), .72, (0, rad(30), 0)), 'teeth': lambda: teeth((0, 0, 0), 1.35, (0, 0, rad(-20))), 'opener': lambda: opener((0, 0, -.08), 1.2, (0, rad(-12), 0)), 'peas': lambda: peas((0, 0, -.2), 1.4), 'openpeas': lambda: peas((0, 0, -.24), 1.35, True, (rad(14), 0, 0)),
         'bone': lambda: armbone((0, 0, 0), 1.35, (0, rad(-38), 0)), 'okey': lambda: organkey((0, 0, 0), 1.25, (0, rad(32), 0)), 'pot': lambda: pot((0, 0, -.27), 1.1)}
    for n, f in I.items():
        with thing('item_'+n, (0, 40, 0)): f()
    return list(I)
CO = ('coffin', 'coffinlid', 'gus_coffin', 'nightcap'); QB = ('quibble', 'cork', 'post')
CAMS = {
 'organ':  ((.1, 2.8, 2.0), 0, 6, 3.0, ('bench', *QB)),
 'bench':  ((.1, 2.2, 1.55), 0, 10, 3.4, QB),
 'quibble':((2.45, 2.4, 1.45), 0, 7, 1.9, ('quibble', 'cork')),
 'tony':   ((-2.35, 2.8, 1.35), 0, 5, 2.1, ('urn', 'legs')),
 'plaques':((3.2, 1.85, 1.85), 90, 3, 2.4, QB),
 'altar':  ((-2.7, 1.35, 1.05), -90, 14, 2.5, ()),
 'window': ((-3.2, WX, 2.35), -90, 3, 2.3, ('urn', 'legs')),
 'coffin': ((-1.15, -2.7, 1.25), 180, 8, 2.4, ('gus_coffin', 'nightcap', 'teethitem')),
 'tomb':   ((1.75, -2.65, 1.15), 180, 20, 2.5, ('pot0', 'pot1', 'pot2')),
 'urn':    ((-2.45, -2.0, 1.15), 235, 10, 2.4, ('legs', *CO)),
 'rug':    ((-.1, -.35, .1), 20, 48, 2.7, ('teethitem', *CO)),
 'door':   ((3.2, -.6, 1.75), 90, 5, 2.7, ()),
 'out':    ((2.4, -.6, 1.25), 90, 9, 4.3, ('door', 'teethitem', 'tomb', 'pot0', 'pot1', 'pot2')),
}
OVER_PTS = dict(flames=[W3('N', -.95, .62, 1.72), W3('N', 1.15, .62, 1.72), W3('E', -2.65, .2, 1.65), W3('S', TX-1.02, .3, 1.23)], alt=[W3('W', 1.35-.8+i*.4, .5, 1.62) for i in range(5)], gus=(-1.15, -2.6, 2.1), quib=W3('N', 2.45, 1.2, 1.7), legs=(-2.45, -2.0, 2.2), teeth=(.55, -.75, .4), bum=(-1.0, -2.3, .9), bench=(.1, 1.95, .7), pots=[W3('S', TX-.62+i*.62, .6, 1.4) for i in range(3)])
ZONES = {'organ': ['organ'], 'bench': ['bench'], 'quibble': ['quibble'], 'tony': ['sarc'], 'plaques': ['plaques'], 'altar': ['altar'], 'window': ['window'], 'coffin': ['coffin'], 'tomb': ['tomb'], 'urn': ['urn'], 'rug': ['rug'], 'door': ['door']}
def owner(n):
    if n.startswith('pipe'): return 'organ'
    if n.startswith('pot') and n[3:].isdigit(): return 'tomb'
    return {'organ': 'organ', 'stops': 'organ', 'bench': 'bench', 'post': 'quibble', 'quibble': 'quibble', 'cork': 'quibble', 'sarc': 'tony', 'tony': 'tony', 'plaques': 'plaques', 'niche_shut': 'plaques', 'altar': 'altar', 'adraw_shut': 'altar', 'window': 'window', 'coffin': 'coffin', 'gus_coffin': 'coffin', 'nightcap': 'coffin', 'coffinlid': 'coffin', 'tomb': 'tomb', 'urn': 'urn', 'legs': 'urn', 'rug': 'rug', 'teethitem': 'rug', 'door': 'door', 'doorframe': 'door', 'doormat': 'door'}.get(n, '')
SWAPS = [('stops', ['-stops'], ['stops']), ('niche', ['niche_open', '-niche_shut'], ['niche_open', 'niche_shut']), ('drawer', ['adraw_open', '-adraw_shut'], ['adraw_open', 'adraw_shut']), ('teeth', ['-teethitem'], ['teethitem']), ('legs', ['-legs'], ['legs']), ('arm', ['tonyarm'], ['tonyarm']), ('cork', ['-cork'], ['cork']), ('gus', ['-gus_coffin', '-nightcap'], ['gus_coffin', 'nightcap'])]
def close(v, b):
    P = lambda x, d, z, side='N': W3(side, x, d, z)
    if v == 'organ':
        b.ghost(*[f'pipe{i}' for i in range(5)]); b.full(v); b.swap(v, 'open', ['-stops'], ['stops'], 8)
        for i in range(5): b.cut(v, f'pipe{i}', [f'pipe{i}'], ['-stops'])
        b.pts(v, base=[P(.1-.8+i*.4, .42, 2.0) for i in range(5)], up=P(.1, .42, 2.1), lock=P(.1, .63, 2.34), slot=[P(.1-.8+i*.4, .5, 1.98) for i in range(5)], flames=[P(-.95, .62, 1.66), P(1.15, .62, 1.66)]); b.rects(v, stops='stops', organ='organ')
    if v == 'bench': b.full(v); b.swap(v, 'open', ['-stops'], ['stops'], 8); b.pts(v, seat=P(.1, 1.35, .67), floor=P(.1, 1.35, 0), pipes=[P(.1-.8+i*.4, .42, 3.6) for i in range(5)], flames=[P(-.95, .62, 1.66), P(1.15, .62, 1.66)]); b.rects(v, bench='bench', organ='organ')
    if v == 'quibble': b.full(v); b.pts(v, seat=P(2.45, .95, .88), mouth=P(2.42, 1.27, 1.5))
    if v == 'tony': b.full(v); b.swap(v, 'arm', ['tonyarm'], ['tonyarm']); b.pts(v, hand=P(-2.35+.42, .7, 1.6), skull=P(-2.35, .8, 1.9), other=P(-2.57, .87, 1.0)); b.rects(v, tony='tony', sarc='sarc')
    if v == 'plaques': b.full(v); b.swap(v, 'open', ['niche_open', '-niche_shut'], ['niche_open', 'niche_shut']); b.pts(v, p=[P(-1.85+x, .08, z, 'E') for x, z in PLAQ], a=P(-1.85+PLAQ[0][0]-.29, .08, 2.91, 'E'), b=P(-1.85+PLAQ[0][0]+.29, .08, 2.19, 'E'), niche=P(-1.83, .2, .72, 'E'), title=P(-1.83, .3, 3.05, 'E'), flames=[P(-2.65, .2, 1.65, 'E')]); b.rects(v, niche='niche_shut')
    if v == 'altar': b.full(v); b.swap(v, 'open', ['adraw_open', '-adraw_shut'], ['adraw_open', 'adraw_shut']); b.pts(v, wick=[P(1.35-.8+i*.4, .5, 1.57, 'W') for i in range(5)], foot=[P(1.35-.8+i*.4, .5, 1.0, 'W') for i in range(5)], drawer=P(1.35, 1.0, .45, 'W')); b.rects(v, drawer='adraw_shut', altar='altar')
    if v == 'window': b.full(v); b.rects(v, window='window'); b.pts(v, moon=P(WX, .1, 3.05, 'W'))
    if v == 'coffin': b.full(v); b.cut(v, 'gus', ['gus_coffin', 'nightcap']); b.pts(v, mouth=P(1.15, .9, 1.45, 'S'), bum=P(1.15, .7, .8, 'S')); b.rects(v, coffin='coffin')
    if v == 'tomb': b.full(v); b.pts(v, pot=[P(TX-.62+i*.62, .67, .87, 'S') for i in range(3)], m=[P(TX, .67, .87, 'S'), P(TX+1, .67, .87, 'S')], flames=[P(TX-1.02, .3, 1.23, 'S')]); b.rects(v, tomb='tomb')
    if v == 'urn': b.full(v); b.cut(v, 'legs', ['legs']); b.pts(v, rim=(-2.45, -2.0, 1.36), feet=(-2.45, -2.0, 2.15)); b.rects(v, urn='urn')
    if v == 'rug': b.full(v); b.pts(v, c=(-.1, -.35, .08), r=(1.05, -.35, .08), n=(-.1, .75, .08)); b.rects(v, rug='rug')
    if v == 'door': b.full(v); b.pts(v, nose=P(DX, .5, 1.75, 'E'), mouth=P(DX, .2, 1.28, 'E'), eyes=[P(DX-.32, .15, 2.05, 'E'), P(DX+.32, .15, 2.05, 'E')]); b.rects(v, door='door')
    if v == 'out': b.full(v); b.pts(v, floor=(1.2, -.6, 0), door=(3.3, -.6, 1.4), path=(4.2, -.6, 0))
