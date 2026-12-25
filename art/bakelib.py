"""Rendering helpers shared by every room: whole pictures, cut-outs, state changes, measurements and the tap map."""
import sys, json, os, time
from studio import *
out, k, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); parts = sys.argv[4:]
os.makedirs(out, exist_ok=True)
st = Studio(items='items' in parts); st.res(k, spp)
M = {}
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None   # ONLY=fire__spoon,... re-renders just those files
PREV = {}
for f in (f'{out}/meta-{parts[0]}.json',):
    if ONLY and os.path.exists(f): PREV = json.load(open(f))
def log(*a): print(*a, flush=True)
def full(name):
    if ONLY and name not in ONLY: return
    t = time.time(); st.render(f'{out}/{name}.png'); log(name, round(time.time()-t, 1))
def crop(name, things, pad=14, spp2=None):
    """Render only the rectangle around some things. The rectangle goes into the meta file."""
    b = st.bbox(things, pad); b = [int(b[0]), int(b[1]), int(b[2]+1), int(b[3]+1)]
    if b[2]-b[0] < 8 or b[3]-b[1] < 8: return None
    if ONLY and name not in ONLY: return b
    t = time.time(); st.render(f'{out}/{name}.png', [v*k for v in b]); log(' ', name, round(time.time()-t, 1)); return b
def cut(view, name, things, before=()):
    """Cut-out: only `things` are visible, everything else masks them, and all the light stays."""
    vis = {n: not st.th[n][0].hide_render for n in st.th}
    st.show(*things)
    for n in before: st.show(n[1:], on=False) if n[0] == '-' else st.show(n)
    for n, os_ in st.th.items():
        for o in os_: o.is_holdout = n not in things
    seen = {o: o.visible_camera for n in things for o in st.th[n]}
    for o in seen: o.visible_camera = True      # base pictures keep only its shadow
    b = crop(f'{view}__{name}', things, 10)
    for o, was in seen.items(): o.visible_camera = was
    for n, os_ in st.th.items():
        for o in os_: o.is_holdout = False; o.hide_render = not vis[n]
    if b: M.setdefault(view, {}).setdefault('cut', {})[name] = b
def swap(view, name, change, around, pad=26):
    """State change: re-render the area around it (shadows included)."""
    vis = {n: not st.th[n][0].hide_render for n in st.th}
    hidden = {n for n, side in S.TAG.items() if n in st.th and not all(st.vis[c] for c in side)}
    if all(a in hidden for a in around): return
    around = [a for a in around if a not in hidden]
    for n in change: st.show(n.lstrip('-'), on=n[0] != '-' and n not in hidden)
    b = crop(f'{view}__{name}', around, pad)
    for n in st.th: st.show(n, on=vis[n])
    if b: M.setdefault(view, {}).setdefault('swap', {})[name] = b
def ghost(*things):
    for n in things:
        for o in st.th[n]: o.visible_camera = False
def glow(name, scale=.5, part='__glow'):
    if ONLY and name+part not in ONLY: return
    e = {n: l.data.energy for n, l in st.lights.items()}; bg = next(n for n in st.sc.world.node_tree.nodes if n.type == 'BACKGROUND'); s0 = bg.inputs[1].default_value
    for l in st.lights.values(): l.data.energy = 0
    st.lights['fire'].data.energy = 120; st.lights['fire2'].data.energy = 70; bg.inputs[1].default_value = 0
    em = []
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b and b.inputs['Emission Strength'].default_value: em.append((b, b.inputs['Emission Strength'].default_value)); b.inputs['Emission Strength'].default_value = 0
    st.res(k*scale, spp); full(name+part); st.res(k, spp)
    for n, v in e.items(): st.lights[n].data.energy = v
    for b, v in em: b.inputs['Emission Strength'].default_value = v
    bg.inputs[1].default_value = s0
def rects(view, **kw):
    for n, th in kw.items(): M.setdefault(view, {}).setdefault('rect', {})[n] = [round(v) for v in st.bbox([th] if isinstance(th, str) else th)]
def pts(view, **kw):
    for n, p in kw.items(): M.setdefault(view, {}).setdefault('pt', {})[n] = [st.pt(q) for q in p] if isinstance(p, list) else st.pt(p)
def local(side, x, d, z, X=0, D=0):   # wall coordinates to world, same rule as scene.at
    a = S.RZ[side]; bx, by = {'N': (0, S.H), 'E': (S.H, 0), 'S': (0, -S.H), 'W': (-S.H, 0)}[side]; lx, ly = x+X, -(d+D)
    return (bx+lx*cos(a)-ly*sin(a), by+lx*sin(a)+ly*cos(a), z)
def tapmap(v, owner, step=12):
    """Which zone is really visible at each spot, found by shooting rays. Stored run-length encoded."""
    own = {}
    for n, os_ in st.th.items():
        z = owner(n)
        for o in os_: own[o.name] = (z, o)
    dg = bpy.context.evaluated_depsgraph_get(); cam = st.cam; mw = cam.matrix_world; fr = [mw @ c for c in cam.data.view_frame(scene=st.sc)]   # top right, bottom right, bottom left, top left
    O = mw.translation; names = []; runs = []
    for y in range(step//2, HT, step):
        for x in range(step//2, W, step):
            p = fr[3].lerp(fr[0], x/W).lerp(fr[2].lerp(fr[1], x/W), y/HT); d = (p-O).normalized(); o0 = O; z = ''
            for _ in range(40):
                hit, loc, nrm, idx, ob, mx = st.sc.ray_cast(dg, o0, d)
                if not hit: break
                q = own.get(ob.name)
                if q and not q[1].hide_render: z = q[0]; break
                o0 = loc+d*.002
            c = 0 if not z else names.index(z)+1 if z in names else (names.append(z) or len(names))
            if runs and runs[-1][0] == c: runs[-1][1] += 1
            else: runs.append([c, 1])
    return {'step': step, 'names': names, 'runs': [n for r in runs for n in r]}
def spins(k, spp):
    """The in-between pictures while the room turns."""
    st.res(k*.5, 10)
    for q in range(0 if ONLY else 4):
        for j in range(1, 8): st.base(); st.aim((0, 0, 1.25), 45+90*q+90*j/8, 33, 10.3, 90); full(f'spin{q}{j}')
    st.res(k, spp)
def items(k, spp):
    for n in st.items:
        st.base(); [st.hide(x) for x in st.th]; st.show('item_'+n); st.aim((0, 40, .02), -12, 14, .78); st.lights['key'].location.y += 40; st.lights['rim'].location.y += 40
        st.sc.render.resolution_x = st.sc.render.resolution_y = 512; full('item_'+n)
    st.res(k, spp)
