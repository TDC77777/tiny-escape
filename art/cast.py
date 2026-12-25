"""The gang that turns up in every new room: Quibble the zombie quokka, the Otterbits, and Gus and Madam Mildew in new poses."""
from scene import *
from kit import _bm, _add

FUR = mat('#8f9a6a', .85, noise=.14, sss=.05); FUR2 = mat('#c9cc9a', .85, noise=.08); FURD = mat('#5f6a48', .9, noise=.1); STITCH = mat('#2a2036', .7)

def stitches(pts, m=STITCH, r=.007, k=5, w=.035, nrm=(0, -1, 0)):
    """A scar: a line with little cross stitches."""
    tube(pts, r, m); a, b = Vector(pts[0]), Vector(pts[-1]); d = (b-a).normalized(); s = d.cross(Vector(nrm)).normalized()
    for i in range(k): p = a.lerp(b, (i+.5)/k); mid = Vector(pts[len(pts)//2]); p = p+(mid-a.lerp(b, .5))*(1-abs(2*(i+.5)/k-1)); tube([tuple(p-s*w), tuple(p+s*w)], r*.9, m, spline=False)

def quokka(name, loc, rz=0, s=1, face='smile'):
    """Sits up on big feet. face: smile, puff (cheeks full), burp (mouth wide open), sleep."""
    with thing(name, loc, rz, s):
        blob([((0, .04, .27), (.27, .25, .27)), ((0, .02, .47), (.2, .18, .16)), ((-.15, -.05, .16), (.13, .19, .15)), ((.15, -.05, .16), (.13, .19, .15))], FUR, voxel=.02)
        sph((.18, .1, .2), (0, -.145, .3), FUR2)
        for k in (-1, 1): blob([((k*.17, -.22, .045), (.075, .17, .045)), ((k*.17, -.37, .05), (.06, .06, .04))], FURD, voxel=.013)
        tube([(0, .24, .12), (.05, .42, .05), (.2, .55, .04), (.38, .56, .05)], .05, FURD, radii=[1.2, 1, .7, .35])
        for k in (-1, 1): blob(limb((k*.17, -.06, .44), (k*.13, -.25, .36), .06, .045, 5)+[((k*.11, -.28, .35), (.045, .05, .04))], FUR, voxel=.013)
        # a dickie bow, because standards matter
        for k in (-1, 1): slab([(0, 0), (k*.12, .065), (k*.12, -.065)], .035, mat('#c8456a', .6), (0, -.165, .5), bev=.008)
        sph(.03, (0, -.185, .5), BRASS)
        with thing('+head', (0, -.03, .7), 0, rot=(rad(-3), rad(4), 0)):
            puff = face == 'puff'; c = .15 if puff else .12
            blob([((0, .02, .04), (.21, .2, .19)), ((-.12, -.08, -.03), (c, c, c*.9)), ((.12, -.08, -.03), (c, c, c*.9)), ((0, -.17, .0), (.1, .1, .075))], FUR, voxel=.016)
            sph((.075, .05, .05), (0, -.232, -.02), FUR2); sph((.042, .03, .03), (0, -.275, .025), BLACK)
            for k in (-1, 1):
                sph((.08, .035, .09), (k*.155, .03, .22), FUR, rot=(0, k*.35, 0)); sph((.055, .02, .062), (k*.157, .0, .222), PINK, rot=(0, k*.35, 0))
            box((.05, .05, .05), (.215, .02, .3), WHITE, .01, (0, .5, 0)) if 0 else None
            if face == 'sleep' or puff:
                for k in (-1, 1): tube([(k*.05, -.2, .1), (k*.095, -.2, .125 if puff else .085), (k*.14, -.17, .1)], .012, BLACK)
            else: eye((-.09, -.15, .1), .062, (.1, -1, .1), .22, FUR, .5); eye((.095, -.155, .105), .05, (-.1, -1, .2), .1, FUR, .52)
            if face == 'burp':
                sph((.12, .06, .125), (0, -.225, -.1), BLACK); sph((.07, .035, .04), (0, -.262, -.16), PINK)
                for k in (-1, 1): box((.036, .02, .045), (k*.022, -.28, -.012), WHITE, .006)
            elif puff: tube([(-.03, -.275, -.045), (0, -.285, -.05), (.03, -.275, -.045)], .012, BLACK)
            else:
                tube([(-.12, -.2, -.04), (-.06, -.255, -.075), (0, -.268, -.06), (.06, -.255, -.075), (.12, -.2, -.04)], .01, BLACK)
                for k in (-1, 1): box((.026, .012, .034), (k*.015, -.272, -.082), WHITE, .004)
            for k in (-1, 1): sph((.035, .012, .024), (k*.175, -.165, -.02), PINK)
            stitches([(-.05, -.12, .215), (.0, -.1, .235), (.06, -.07, .245)], k=4, w=.026, nrm=(0, -.6, 1))
        stitches([(.1, -.215, .36), (.12, -.2, .25), (.1, -.215, .16)], k=4, w=.03)
        # a leaf stuck behind one ear
        sph((.03, .008, .07), (.2, .0, .98), LEAF, rot=(0, .5, 0))

OT = [('#8a5a3a', '#e8c79a'), ('#6b5a62', '#d8c8c8'), ('#a8753f', '#f3dcae'), ('#7a4b3a', '#e8c79a'), ('#5d5348', '#d9c9a8')]
def ottermats(i): a, b = OT[i % 5]; return mat(a, .7, noise=.12, sss=.05), mat(b, .75, noise=.06), mat('#7fbf5a', .5)
def otter_ear(m, b, loc=(0, 0, 0), s=1):
    with thing('+ear', loc, 0, s): sph((.05, .025, .055), (0, 0, .035), m); sph((.032, .014, .036), (0, -.016, .036), b); torus(.03, .009, (0, 0, -.012), mat('#7fbf5a', .5))
def otter_paw(m, b, loc=(0, 0, 0), s=1, rot=(0, 0, 0)):
    with thing('+paw', loc, 0, s, rot=rot):
        blob(limb((0, 0, 0), (0, 0, .17), .045, .04, 4)+[((0, -.01, .21), (.055, .04, .055))], m, voxel=.012)
        for k in (-1, 0, 1): sph((.017, .02, .03), (k*.03, -.02, .262), m, seg=12)
        sph((.03, .012, .03), (0, -.045, .205), PINK, seg=16); torus(.035, .011, (0, 0, -.012), mat('#7fbf5a', .5))
def otter_tail(m, b, loc=(0, 0, 0), s=1, rot=(0, 0, 0)):
    with thing('+tail', loc, 0, s, rot=rot):
        tube([(0, 0, 0), (.03, 0, -.14), (-.02, 0, -.3), (.04, 0, -.46), (.12, 0, -.56)], .062, m, radii=[1, 1.05, .9, .65, .25]); torus(.05, .013, (0, 0, .004), mat('#7fbf5a', .5))
def otter(name, loc, rz=0, s=1, i=0, miss=(), face='grin'):
    """Stands up like a skittle. miss: which bits have dropped off (ear, paw, tail, head)."""
    m, b, g = ottermats(i)
    with thing(name, loc, rz, s):
        blob([((0, 0, .2), (.16, .15, .2)), ((0, 0, .42), (.135, .125, .17)), ((0, 0, .56), (.11, .1, .08))], m, voxel=.016)
        sph((.1, .06, .22), (0, -.095, .32), b)
        for k in (-1, 1): blob([((k*.09, -.09, .035), (.06, .11, .035))], m, voxel=.012)
        if 'tail' not in miss: otter_tail(m, b, (.02, .13, .12), 1, (rad(60), 0, rad(160)))
        else: torus(.05, .015, (0, .15, .16), g, (rad(70), 0, 0))
        for k in (-1, 1):
            if k == 1 and 'paw' in miss: sph(.042, (.135, -.03, .46), g); continue
            otter_paw(m, b, (k*.13, -.03, .45), .95, (rad(35), k*rad(42), 0))
        if 'head' in miss: torus(.07, .02, (0, 0, .62), g); return
        with thing('+head', (0, -.02, .72), 0, rot=(0, rad((i % 3-1)*7), 0)):
            blob([((0, 0, .02), (.145, .135, .125)), ((-.05, -.11, -.03), (.062, .055, .05)), ((.05, -.11, -.03), (.062, .055, .05)), ((0, -.1, -.065), (.06, .05, .04))], m, voxel=.012)
            for k in (-1, 1): sph((.055, .04, .045), (k*.045, -.128, -.032), b); 
            sph((.036, .028, .026), (0, -.168, .012), BLACK)
            for k in (-1, 1):
                eye((k*.066, -.108, .06), .036, (0, -1, .1), 0, None, .6)
                for q in (-1, 0, 1): tube([(k*.075, -.155, -.03+q*.014), (k*.19, -.15, -.02+q*.035)], .0035, WHITE, spline=False)
                if not (k == 1 and 'ear' in miss): otter_ear(m, b, (k*.115, .0, .1))
                else: sph(.024, (.115, 0, .11), g)
            if face == 'grin': sph((.045, .02, .03), (0, -.15, -.085), BLACK); sph((.022, .012, .012), (0, -.162, -.098), PINK)

def witch_cheer(name, loc, rz=0, s=1, cap=False, face='grin'):
    """Madam Mildew wide awake, arms up."""
    skin = mat('#f3b99a', .55, sss=.25); dress = mat('#51307f', .8, noise=.1); hair = mat('#e8752c', .85, noise=.15)
    with thing(name, loc, rz, s):
        for k in (-1, 1):
            for i in range(5): sph((.08, .08, .055), (k*.12, 0, .12+i*.09), CREAM if i % 2 else BLACK, seg=18)
            blob([((k*.12, -.03, .07), (.085, .11, .07)), ((k*.13, -.16, .06), (.075, .12, .055)), ((k*.14, -.28, .1), (.04, .06, .04))], BLACK, voxel=.014)
        if cap:   # stripy bathing suit
            for i in range(6): lathe([(0, 0), (.27-.014*i, 0), (.265-.014*i, .125), (0, .125)], (0, 0, .5+i*.12), mat('#6b3fa0', .8) if i % 2 else CREAM, scale=(1, .8, 1))
        else: blob([((0, 0, .72), (.33, .3, .2)), ((0, .02, .98), (.24, .2, .26)), ((0, .02, 1.2), (.19, .15, .14))], dress, voxel=.022); blob([((0, 0, 1.3), (.2, .17, .06))], mat('#ff9a3c', .8), voxel=.015)
        for k in (-1, 1):
            blob(limb((k*.2, 0, 1.18), (k*.42, -.04, 1.4), .085, .075, 5)+limb((k*.42, -.04, 1.4), (k*.5, -.06, 1.68), .075, .07, 5), skin if cap else dress, voxel=.018); sph((.07, .06, .075), (k*.51, -.07, 1.77), skin)
        with thing('+head', (0, -.02, 1.54), 0, rot=(rad(2), rad(-5), 0)):
            blob([((0, 0, .04), (.24, .22, .24)), ((-.1, -.1, -.05), (.12, .1, .1)), ((.1, -.1, -.05), (.12, .1, .1)), ((0, -.13, -.14), (.08, .08, .07))], skin, voxel=.018)
            blob([((0, -.24, .03), (.045, .06, .05)), ((0, -.31, .0), (.045, .06, .045)), ((0, -.37, -.03), .035)], mat('#ee9f86', .55, sss=.25), voxel=.012, smooth=6); sph(.017, (.03, -.36, .02), mat('#a8553f', .6), seg=12)
            for k in (-1, 1):
                eye((k*.095, -.185, .085), .062, (0, -1, 0), .05, skin); tube([(k*.04, -.225, .185), (k*.1, -.23, .215), (k*.16, -.19, .17)], .016, hair); sph((.05, .015, .03), (k*.145, -.195, -.05), PINK)
                blob([((k*(.22+.03*(i % 2)), .02+.03*(i % 3), .1-i*.075), .085-.004*i) for i in range(6)], hair, voxel=.018, smooth=3)
            if face == 'eek': sph((.07, .03, .085), (0, -.2, -.12), BLACK)
            else: sph((.1, .03, .062), (0, -.19, -.115), BLACK); sph((.06, .02, .022), (0, -.207, -.15), PINK)
            if cap: lathe([(0, .3), (.2, .26), (.29, .14), (.29, .06), (.33, .04), (.3, .0), (0, .0)], (0, .03, .1), mat('#ffb0d0', .4, coat=.4)); [sph(.03, (cos(a)*.27, .03+sin(a)*.27, .24), WHITE, seg=12) for a in [i*pi/4 for i in range(8)]]
            else: hat((0, .05, .2), .62, rot=(rad(8), 0, 0))

def gus_pose(name, loc=(0, 0, 0), rz=0, face='hungry'): gus(name, loc, rz, 'stand', face)

SPRITES = {   # name: how to build it (each far from anything else), picture width in metres, target height
    'gus': (lambda n, L: gus(n, L, rad(-16), 'stand', 'hungry'), 2.0, .95), 'gus_strain': (lambda n, L: gus(n, L, rad(-16), 'stand', 'strain'), 2.0, .95), 'gus_happy': (lambda n, L: gus(n, L, rad(-16), 'stand', 'happy'), 2.0, .95),
    'gus_side': (lambda n, L: gus(n, L, rad(118), 'stand', 'hungry'), 2.0, .95), 'gus_side_strain': (lambda n, L: gus(n, L, rad(118), 'stand', 'strain'), 2.0, .95), 'gus_back': (lambda n, L: gus(n, L, rad(158), 'stand', 'strain'), 2.0, .95),
    'quib': (lambda n, L: quokka(n, L, rad(-14)), 1.25, .52), 'quib_puff': (lambda n, L: quokka(n, L, rad(-14), face='puff'), 1.25, .52), 'quib_burp': (lambda n, L: quokka(n, L, rad(-14), face='burp'), 1.25, .52), 'quib_sleep': (lambda n, L: quokka(n, L, rad(-14), face='sleep'), 1.25, .52),
    'mildew': (lambda n, L: witch_cheer(n, L, rad(12)), 2.9, 1.22),
    **{f'otter{i}': ((lambda i: lambda n, L: otter(n, L, rad((i-2)*9), i=i))(i), 1.05, .47) for i in range(5)},
    'otter0_paw': (lambda n, L: otter(n, L, rad(-18), i=0, miss=('paw',)), 1.05, .47), 'otter1_ear': (lambda n, L: otter(n, L, rad(-9), i=1, miss=('ear',)), 1.05, .47), 'otter2_tail': (lambda n, L: otter(n, L, rad(150), i=2, miss=('tail',)), 1.05, .47), 'otter3_head': (lambda n, L: otter(n, L, rad(9), i=3, miss=('head',)), 1.05, .47),
}
