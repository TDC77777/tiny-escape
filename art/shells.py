"""Floors, walls and ground for the newer rooms. Same size as the first room, so the same cameras fit."""
from cast import *
from kit import _bm, _add
DOOR_HOLE = (-.22, 1.42, 0, 3.1)

def ground(col='#6f9a3e', caps=('#b04fc4', '#3fb0c4', '#f06a9a'), grass='#8fbf4a', seed=3, extra=None):
    Q = random.Random(seed); G = mat(col, .95, noise=.2)
    with thing('ground'):
        def f(bm):
            n = 96; vs = []
            for i in range(n):
                a = 2*pi*i/n; c, s = cos(a), sin(a); k = (abs(c)**5+abs(s)**5)**(-1/5); r = 4.15*k*(1+.018*sin(a*7+seed)+.012*sin(a*11+1)); vs.append(bm.verts.new((r*c, r*s, 0)))
            fc = bm.faces.new(vs); q = bmesh.ops.extrude_face_region(bm, geom=[fc]); bmesh.ops.translate(bm, vec=(0, 0, -.5), verts=[v for v in q['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bevel(_add(_bm(f), G, (0, 0, -.06)), .16, 5)
        for i in range(70):
            a = Q.uniform(0, 2*pi); k = (abs(cos(a))**5+abs(sin(a))**5)**(-1/5); r = Q.uniform(3.62, 3.95)*k; x, y = r*cos(a), r*sin(a)
            if abs(x) < 3.6 and abs(y) < 3.6: continue
            if extra and i % 5 == 0: extra(x, y, Q)
            elif i % 7 == 1: mushroom((x, y, -.07), Q.uniform(.16, .3), mat(Q.choice(caps), .5))
            elif i % 3 == 0: box([Q.uniform(.12, .3)]*3, (x, y, -.06), STONE, .07, (Q.random(), Q.random(), Q.random()))
            else:
                for j in range(4): cyl(.02, .2, (x+Q.uniform(-.06, .06), y+Q.uniform(-.06, .06), .02), mat(grass, .9), r2=.002, bev=0, rot=(Q.uniform(-.4, .4), Q.uniform(-.4, .4), 0))

def floor_check(c1, c2, n=9, rough=.3, base='#4a2f45', jitter=0, bev=.012):
    a, b = mat(c1, rough, noise=.06, coat=.3), mat(c2, rough, noise=.06, coat=.3); w = 2*H/n
    with thing('floor'):
        box((2*H+.34, 2*H+.34, .1), (0, 0, -.08), mat(base, .7), .02)
        for i in range(n):
            for j in range(n): box((w-.016, w-.016, .07), (-H+w*(i+.5), -H+w*(j+.5), -.035+R.uniform(-jitter, jitter)), a if (i+j) % 2 else b, bev, (R.uniform(-jitter, jitter)*.6, R.uniform(-jitter, jitter)*.6, 0))
def floor_flags(cols, base='#2f3a35', seed=2):
    """Uneven stone slabs."""
    Q = random.Random(seed); ms = [mat(c, .85, noise=.16) for c in cols]
    with thing('floor'):
        box((2*H+.34, 2*H+.34, .1), (0, 0, -.1), mat(base, .95), .02); y = -H
        while y < H-.02:
            h = min(Q.uniform(.6, .95), H-y); h = H-y if H-y-h < .35 else h; x = -H
            while x < H-.02:
                w = min(Q.uniform(.7, 1.4), H-x); w = H-x if H-x-w < .4 else w
                box((w-.035, h-.035, .1), (x+w/2, y+h/2, -.05+Q.uniform(-.012, .012)), Q.choice(ms), .035, (Q.uniform(-.01, .01), Q.uniform(-.01, .01), 0)); x += w
            y += h

def walls(face, holes=None, post=None, sill='#4a2f45', skirt=None):
    """face(side, holes) builds one wall in wall coordinates. Doorway is always in the east wall."""
    holes = holes or {}; PM = mat(post, .55, wood=.1) if post else WOOD; SM = mat(sill, .6, wood=.1)
    for s in 'NESW':
        hs = tuple(holes.get(s, ()))+((DOOR_HOLE,) if s == 'E' else ())
        with at('wall'+s, s):
            face(s, hs)
            for a, b in ([(-H, H)] if s != 'E' else [(-H, -.25), (1.45, H)]): box((b-a, .06, .16), ((a+b)/2, -.03, .08), mat(skirt, .5) if skirt else SM, .02)
        with at('sill'+s, s, tag=False):
            for a, b in ([(-H-.1, H+.1)] if s != 'E' else [(-H-.1, -.22), (1.42, H+.1)]): box((b-a, .2, .14), ((a+b)/2, .1, .05), SM, .03)
    for nm, x, y in (('postNE', 1, 1), ('postNW', -1, 1), ('postSE', 1, -1), ('postSW', -1, -1)):
        TAG[nm] = nm[4:]
        with thing(nm): box((.3, .3, WH+.12), (x*(H+.1), y*(H+.1), WH/2+.04), PM, .05)
def spans(z, h, holes, a=-H-.1, b=H+.1):
    sp = [(a, b)]
    for x0, x1, lo, hi in holes:
        if z+h*.5 > lo and z+h*.5 < hi: sp = [t for q in sp for t in ((q[0], min(q[1], x0)), (max(q[0], x1), q[1])) if t[1]-t[0] > .04]
    return sp
def wall_tiled(tile, tile2, upper, stripe, rail, cut=1.75):
    """Shiny tiles below, striped wallpaper above."""
    a, b, u, st, rl = mat(tile, .18, coat=.6, noise=.05), mat(tile2, .18, coat=.6), mat(upper, .85, noise=.04), mat(stripe, .85), mat(rail, .3, coat=.5)
    def f(s, holes):
        n = 6; h = cut/n
        for i in range(n):
            for (x0, x1) in spans(i*h, h, holes):
                k = max(1, round((x1-x0)/.36)); w = (x1-x0)/k
                for j in range(k): box((w-.014, .16, h-.014), (x0+w*(j+.5), .1, h*(i+.5)), b if i == n-2 else a, .014)
        h = .3; z = cut+.08
        for (x0, x1) in spans(cut, .1, holes): box((x1-x0, .24, .1), ((x0+x1)/2, .09, cut+.04), rl, .03)
        z0 = cut+.09
        for (x0, x1) in spans(z0+.5, .1, holes): box((x1-x0, .14, 3.1-z0), ((x0+x1)/2, .1, (z0+3.1)/2), u, .01)
        box((2*H+.2, .14, WH-3.1), (0, .1, (WH+3.1)/2), u, .01)
        n = 15; w = (2*H)/n
        for i in range(n):
            x = -H+w*(i+.5); lo = z0
            for x0, x1, zl, zh in holes:
                if x0-.06 < x < x1+.06: lo = max(lo, zh)
            box((w*.42, .01, WH-lo-.05), (x, .027, (WH+lo)/2), st, 0)
        box((2*H+.2, .24, .12), (0, .08, WH-.02), rl, .03)
    return f
def wall_stone(cols, moss='#5f8a4a', seed=5):
    ms = [mat(c, .9, noise=.16) for c in cols]; Q = random.Random(seed); MM = mat(moss, .95, noise=.25); MB = mat('#1f2130', .95)
    def f(s, holes):
        rows = 9; h = WH/rows
        for i in range(rows):
            for (x0, x1) in spans(i*h, h, holes):
                box((x1-x0, .06, h+.005), ((x0+x1)/2, .16, h*(i+.5)), MB, 0)      # mortar behind the gaps
                x = x0; first = i % 2
                while x < x1-.02:
                    w = min(Q.uniform(.5, .95)*(.6 if first else 1), x1-x); w = x1-x if x1-x-w < .25 else w; first = 0
                    box((w-.03, .22+Q.uniform(-.02, .03), h-.03), (x+w/2, .1, h*(i+.5)), Q.choice(ms), .05, (0, Q.uniform(-.008, .008), 0)); x += w
        for k in range(7):
            x = Q.uniform(-H, H); z = Q.choice([.1, .2, 3.9, 4.1, 1.4, 2.6]); 
            if any(a-.2 < x < b+.2 and z < d for a, b, c, d in holes): continue
            blob([((x+Q.uniform(-.2, .2), -.02, z+Q.uniform(-.08, .08)), (.16, .05, .08)) for _ in range(3)], MM, voxel=.03)
    return f
def wall_glass(frame, pane, brick='#b0674a', low=.9):
    """Greenhouse: a low brick wall with tall panes on top."""
    F, P, Bk, B2 = mat(frame, .4, coat=.3), mat(pane, .1, coat=.6), mat(brick, .85, noise=.15), mat('#9a5540', .85, noise=.15); MB = mat('#5a4038', .95)
    def f(s, holes):
        rows = 4; h = low/rows
        for i in range(rows):
            for (x0, x1) in spans(i*h, h, holes):
                box((x1-x0, .1, h+.005), ((x0+x1)/2, .1, h*(i+.5)), MB, 0)
                k = max(1, round((x1-x0)/.42)); w = (x1-x0)/k
                for j in range(k): box((w-.02, .2, h-.02), (x0+w*(j+.5), .1, h*(i+.5)), R.choice([Bk, B2, Bk]), .02)
        for (x0, x1) in spans(low, .1, holes): box((x1-x0, .3, .1), ((x0+x1)/2, .08, low+.04), F, .03)
        for lo, hi in ((low+.1, 2.55), (2.55, WH)):
            for (x0, x1) in spans((lo+hi)/2, .01, holes):
                box((x1-x0, .03, hi-lo), ((x0+x1)/2, .12, (lo+hi)/2), P, 0)
                k = max(1, round((x1-x0)/.82))
                for j in range(k+1): box((.07, .14, hi-lo), (x0+(x1-x0)*j/k, .09, (lo+hi)/2), F, .015)
            for (x0, x1) in spans(hi-.06, .01, holes): box((x1-x0, .16, .08), ((x0+x1)/2, .09, hi-.02), F, .02)
        box((2*H+.22, .22, .1), (0, .09, WH+.03), F, .02)
    return f
def wall_panels(cols, top, trim, cut=1.5, bands=()):
    """Smooth painted panels with a trim line."""
    ms = [mat(c, .45, coat=.3, noise=.03) for c in cols]; tp, tr = mat(top, .7, noise=.03), mat(trim, .25, metal=.5)
    def f(s, holes):
        for (x0, x1) in spans(cut/2, .01, holes):
            k = max(1, round((x1-x0)/.5)); w = (x1-x0)/k
            for j in range(k): box((w-.012, .18, cut), (x0+w*(j+.5), .1, cut/2), ms[j % len(ms)], .03)
        for (x0, x1) in spans(cut+.1, .01, holes): box((x1-x0, .15, 3.1-cut), ((x0+x1)/2, .1, (cut+3.1)/2), tp, .01)
        box((2*H+.2, .15, WH-3.1), (0, .1, (WH+3.1)/2), tp, .01)
        for z in (cut, cut+.09, WH-.02)+tuple(bands):
            for (x0, x1) in spans(z-.02, .04, holes): box((x1-x0, .22, .05), ((x0+x1)/2, .08, z), tr, .015)
    return f
def wall_wood(cols, rows=9, upright=False):
    ms = [mat(c, .65, wood=.18) for c in cols]; MB = mat('#2f1f22', .95)
    def f(s, holes):
        for (x0, x1) in spans(0, .1, holes): box((x1-x0, .06, WH-.02), ((x0+x1)/2, .16, WH/2), MB, 0)      # dark behind the gaps
        for x0, x1, lo, hi in holes: box((x1-x0, .06, WH-hi-.02), ((x0+x1)/2, .16, (WH+hi)/2), MB, 0)
        if upright:
            n = 16; w = (2*H+.2)/n
            for i in range(n):
                x = -H-.1+w*(i+.5); lo = 0
                for x0, x1, zl, zh in holes:
                    if x0 < x < x1: lo = zh
                box((w-.014, .18, WH-lo), (x, .1, (WH+lo)/2), ms[i % len(ms)], .03)
            return
        h = WH/rows
        for i in range(rows):
            for (x0, x1) in spans(i*h, h, holes): box((x1-x0-.01, .2, h-.018), ((x0+x1)/2, .1, h*(i+.5)), ms[i % len(ms)], .035)
    return f
def doorframe(m=None, top=None):
    m = m or WOOD
    with at('doorframe', 'E', DX):
        for s in (-1, 1): box((.2, .34, 3.05), (s*.86, .02, 1.52), m, .05)
        box((2.1, .4, .26), (0, .02, 3.16), m, .06)
        if top: top()
def W3(side, x, d, z):
    """Wall coordinates to world."""
    a = RZ[side]; bx, by = {'N': (0, H), 'E': (H, 0), 'S': (0, -H), 'W': (-H, 0)}[side]; return (bx+x*cos(a)+d*sin(a), by+x*sin(a)-d*cos(a), z)
