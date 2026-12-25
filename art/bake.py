"""Render every picture the game uses. Usage: python bake.py OUT SCALE SAMPLES [part ...]
Writes raw PNGs plus meta-*.json (rectangles and points measured from the 3D scene); pack.py turns them into the game's art/."""
from bakelib import *
FLAMES = [(-1.18, 2.85, 2.55), (1.18, 2.85, 2.48), (1.7, 3.06, 3.66), (.22, -2.64, 1.33), (-2.8, 2.7, 1.31)]

def close(v):
    st.view(v)
    if v == 'fire':
        ghost('spoon'); full(v); cut(v, 'spoon', ['spoon']); swap(v, 'log', ['log'], ['log'], 40); [swap(v, f'broth{i}', [f'broth{i}', '-broth'], ['cauldron'], 6) for i in (1, 2, 3, 4)]; glow(v)
        rects(v, cauldron=['cauldron'], bat='fireplace')
        pts(v, broth=(0, 2.48, 1.14), brothx=(.54, 2.48, 1.14), brothy=(0, 1.94, 1.14), fire=(0, 2.6, .28), hearth=(.95, 1.95, .2), portrait=(0, 2.8, 3.1), batp=(-.05, 2.7, 2.35), flames=FLAMES[:2])
    if v == 'shelf':
        n = [f'bottle{i}' for i in range(7)]; ghost(*n); full(v)
        for i in n: cut(v, i, [i])
        swap(v, 'open', ['drawer_open', '-drawer_shut'], ['drawer_open', 'drawer_shut']); cut(v, 'crank', ['crankitem'], ['drawer_open', '-drawer_shut'])
        rects(v, drawer='drawer_shut'); pts(v, ball=(S.SHELF_X+.32, 3.06, 2.76), jar=(S.SHELF_X-.45, 3.05, 1.03))
    if v == 'door':
        full(v); swap(v, 'awake', ['face_awake', '-face_sleepy'], ['face_awake', 'face_sleepy']); swap(v, 'yuck', ['face_yuck', '-face_sleepy'], ['face_yuck', 'face_sleepy'])
        rects(v, door='door', face=['face_sleepy']); pts(v, knob=local('E', S.DX+.52, .12, 1.28), nose=local('E', S.DX, .4, 1.6), bat=local('E', S.DX, .2, 3.5))
    if v == 'pegs': ghost('feather'); full(v); cut(v, 'feather', ['feather']); rects(v, all='pegs'); pts(v, sock=[local('E', -1.65, .3, 2.95), local('E', -1.65, .3, 1.3)], hat=local('E', -2.35, .24, 2.95), broom=local('E', -1.07, .2, 1.6))
    if v == 'chest':
        full(v); swap(v, 'open', ['chest_open', '-chest_shut'], ['chest_open', 'chest_shut', 'bellows'])
        for i in ('bellows', 'halfA'): cut(v, i, [i], ['chest_open', '-chest_shut'])
        rects(v, lid='chest_shut', all=['chest'])
        for n, z in (('icon', .47), ('dial', .23)): pts(v, **{n: [local('E', -1.75+j*.34, .5+.425, z) for j in (-1, 0, 1)]})
        pts(v, dialw=[local('E', -1.75-.0675, .5+.445, .315), local('E', -1.75+.0675, .5+.445, .145)], iconr=[local('E', -1.75, .5+.44, .47), local('E', -1.66, .5+.44, .47)])
    if v == 'basket': full(v); swap(v, 'off', ['blanket_off', '-blanket'], ['blanket_off', 'blanket']); cut(v, 'log', ['logitem'], ['blanket_off', '-blanket']); rects(v, basket=['basket', 'blanket'])
    if v == 'window': full(v); cut(v, 'frame', ['window']); rects(v, pane='pane', box='starbox'); pts(v, bat=local('S', -.6, .27, 3.6), candle=FLAMES[3])
    if v == 'box':
        full(v); swap(v, 'open', ['starlid_open', '-starlid'], ['starlid_open', 'starlid', 'starbox']); cut(v, 'bean', ['bean'], ['starlid_open', '-starlid']); rects(v, lid='starlid')
        pts(v, stud=[local('S', -1.0+(i-1)*.2, .5+.02-(1-j)*.18, 1.31) for j in range(3) for i in range(3)])
    if v == 'clock': full(v); swap(v, 'open', ['hatch_open', '-hatch_shut'], ['hatch_open', 'hatch_shut']); cut(v, 'cheese', ['cheese'], ['hatch_open', '-hatch_shut']); rects(v, hatch='hatch_shut'); pts(v, c=local('S', 2.12, .63, S.CLOCK_Z), r=local('S', 2.12, .63, S.CLOCK_Z+.39))
    if v == 'kitchen':
        ghost('ice'); full(v); cut(v, 'ice', ['ice']); swap(v, 'open', ['cup_open', '-cup_shut'], ['cup_open', 'cup_shut'])
        for i in ('cauli', 'longhand'): cut(v, i, [i], ['cup_open', '-cup_shut'])
        rects(v, cup='cup_shut'); pts(v, tea=local('W', .67, .4, 1.08), bat=local('W', 1.27, .25, 3.35), lock=local('W', 1.72, .5, 2.4), bucket=local('W', 1.27, .45, 1.15), candle=FLAMES[4])
    if v == 'music':
        n = [f'toad{i}' for i in range(6)]; ghost(*n); full(v)
        for i in n: cut(v, i, [i])
        swap(v, 'open', ['tdrawer_open', '-tdrawer_shut'], ['tdrawer_open', 'tdrawer_shut', 'stinkcap']); cut(v, 'stinkcap', ['stinkcap'], ['tdrawer_open', '-tdrawer_shut']); cut(v, 'crank', ['crank'])
        rects(v, box='musicbox', drawer='tdrawer_shut'); pts(v, gem=[local('W', -1.3+(i % 3-1)*.24, .4, 2.33-.18*(i//3)) for i in range(6)], crankc=local('W', -.8, .2, 2.25))
    if v == 'witch':
        ghost('witch_sleep', 'jar_lap'); full(v); cut(v, 'sleep', ['witch_sleep', 'jar_lap']); cut(v, 'empty', ['witch_sleep'], ['-jar_lap']); cut(v, 'giggle', ['witch_giggle'], ['-jar_lap', '-witch_sleep']); cut(v, 'jar', ['jar_lap']); glow(v)
        a = S.WITCH_RZ; L = lambda x, y, z: (S.WITCH_LOC[0]+x*cos(a)-y*sin(a), S.WITCH_LOC[1]+x*sin(a)+y*cos(a), z); pts(v, nose=L(-.03, -.42, 1.52), mouth=L(0, -.25, 1.43), bum=L(.25, .1, .55))
    if v == 'gusA':
        ghost('gus_sit'); full(v); cut(v, 'sit', ['gus_sit']); cut(v, 'eat', ['gus_eat'], ['-gus_sit']); swap(v, 'gone', ['-gus_sit'], ['gus_sit']); cut(v, 'half', ['halfB'], ['-gus_sit']); glow(v); st.hide('gus_sit'); glow(v, part='__glow2')
        a = S.GUS_SIT[1]; L = lambda x, y, z: (S.GUS_SIT[0][0]+x*cos(a)-y*sin(a), S.GUS_SIT[0][1]+x*sin(a)+y*cos(a), z); pts(v, mouth=L(0, -.22, 1.17), bum=L(.1, .3, .55))
    if v == 'gusB':
        full(v)
        for i in range(4): cut(v, f'g{i}', [f'gus{i}']); cut(v, f's{i}', [f'gus{i}s'])
        g = S.GUS_STAND; glow(v); pts(v, feet=(g[0], g[1], .02), head=(g[0], g[1], 1.75), bum=[(g[0]-sin(a)*.2, g[1]+cos(a)*.2, .66) for a in (0, pi/2, pi, 3*pi/2)], finger=[(g[0]-.8*cos(a)+.07*sin(a), g[1]-.8*sin(a)-.07*cos(a), 1.12) for a in (0, pi/2, pi, 3*pi/2)], door=(3.2, -.6, 1.5), nose=(3.0, -.6, 1.6)); rects(v, door=['door'])

ZONES = {'fire': ['cauldron', 'fireplace'], 'shelf': ['shelf'], 'door': ['door'], 'pegs': ['pegs'], 'chest': ['chest', 'chest_shut'], 'basket': ['basket', 'blanket'], 'window': ['window'], 'box': ['starbox', 'starlid'],
         'clock': ['clock'], 'cup': ['cupboard'], 'counter': ['counter', 'ice'], 'music': ['toadstand', 'toad0', 'toad5'], 'mbox': ['musicbox'], 'witch': ['witch_sleep'], 'gus': ['gus_sit'], 'gus2': ['gus1'], 'book': ['lectern'],
         'bats': ['door']}
OWNER = {'broth': 'fire', 'spoon': 'fire', 'ash': 'fire', 'fireplace': 'fire', 'cauldron': 'fire', 'drawer_shut': 'shelf', 'doorframe': 'door', 'door': 'door', 'mat': 'door', 'pegs': 'pegs', 'feather': 'pegs',
         'pane': 'window', 'window': 'window', 'desk': 'box', 'starbox': 'box', 'starlid': 'box', 'hatch_shut': 'clock', 'clock': 'clock', 'cupboard': 'cup', 'cup_shut': 'cup', 'counter': 'counter', 'ice': 'counter',
         'toadstand': 'music', 'tdrawer_shut': 'music', 'musicbox': 'mbox', 'witch_sleep': 'witch', 'jar_lap': 'witch', 'chair': 'witch', 'gus_sit': 'gus', 'crate': 'gus', 'halfB': 'gus', 'gus1': 'gus2', 'lectern': 'book',
         'chest': 'chest', 'chest_shut': 'chest', 'basket': 'basket', 'blanket': 'basket', 'twigs': 'basket', 'shelf': 'shelf'}
def owner(n): return OWNER.get(n) or ('shelf' if n.startswith('bottle') else 'music' if n.startswith('toad') else 'door' if n.startswith('face_') else '')
def over(i):
    v = f'o{i}'; st.over(i); full(v); glow(v)
    old = PREV.get(v, {}); M.setdefault(v, {})['tap'] = old.get('tap') or tapmap(v, owner); st.show('gus1'); st.hide('gus_sit'); M[v]['tap2'] = old.get('tap2') or tapmap(v, owner); glow(v, part='__glow2'); st.show('gus_sit'); st.hide('gus1')
    hidden = {n for n, side in S.TAG.items() if n in st.th and not all(st.vis[c] for c in side)}
    for z, th in ZONES.items():
        th = [t for t in th if t not in hidden]
        if th: rects(v, **{z: th})
    pts(v, flames=[f if (n not in (0, 1, 2) or st.vis['N']) else None for n, f in enumerate(FLAMES)] if 0 else FLAMES, fire=(0, 2.6, .28), broth=(0, 2.48, 1.2), witch=(1.5, .6, 1.75), gus=(-1.25, .1, 1.7), gus2=(-.15, -.6, 1.9), bum=(-.35, -.6, .7))
    M[v]['vis'] = st.vis; swap(v, 'ice', ['-ice'], ['ice'], 12)
    swap(v, 'gus', ['gus1', '-gus_sit'], ['gus1', 'gus_sit'], 30); swap(v, 'gone', ['gus1', '-gus_sit', '-halfB'], ['gus1', 'gus_sit'], 30); [swap(v, n+'j', c+['-jar_lap'], ['gus1', 'gus_sit'], 30) for n, c in (('gus', ['gus1', '-gus_sit']), ('gone', ['gus1', '-gus_sit', '-halfB'])) if i in (0, 2)]; swap(v, 'jar', ['-jar_lap'], ['jar_lap'], 12)
    swap(v, 'chest', ['chest_open', '-chest_shut'], ['chest_open', 'chest_shut']); swap(v, 'basket', ['blanket_off', '-blanket'], ['blanket_off', 'blanket'])
    swap(v, 'drawer', ['drawer_open', '-drawer_shut'], ['drawer_open', 'drawer_shut']); swap(v, 'cup', ['cup_open', '-cup_shut'], ['cup_open', 'cup_shut'])
    swap(v, 'box', ['starlid_open', '-starlid'], ['starlid_open', 'starlid']); swap(v, 'clock', ['hatch_open', '-hatch_shut'], ['hatch_open', 'hatch_shut']); swap(v, 'music', ['tdrawer_open', '-tdrawer_shut'], ['tdrawer_open', 'tdrawer_shut'])

for p in parts:
    if p in V: close(p)
    elif p[0] == 'o' and p[1:].isdigit(): over(int(p[1:]))
    elif p.startswith('spin'): spins(k, spp)
    elif p == 'items': items(k, spp)
    elif p == 'icon':
        for x in st.th: st.hide(x)
        st.show('iconface'); st.aim((.02, 60, 1.78), 10, 4, 1.5); st.lights['key'].location.y += 60; st.lights['rim'].location.y += 60; st.sc.render.resolution_x = st.sc.render.resolution_y = 1024; full('icon'); st.res(k, spp)
    elif p == 'out':
        IN = [n for n in st.th if n.startswith(('out_', 'wall', 'post', 'sill'))]+['door', 'doorframe', 'face_sleepy', 'pegs', 'shelf', 'floor']
        def ext():
            st.base()
            for n in st.th: st.show(n, on=n in IN and n not in ('out_dark', 'pegs', 'shelf'))
            a = (0, 0, 2.3); st.aim(a, -52, 13, 13.4, 80)
            for n in st.th: st.show(n, on=n in IN and n not in ('out_dark', 'pegs', 'shelf'))
            st.lights['key'].location = (9, -9, 10); st.lights['key'].rotation_euler = (Vector((0, 0, 1.5))-Vector((9, -9, 10))).to_track_quat('-Z', 'Y').to_euler(); st.lights['key'].data.energy = 2300; st.lights['key'].data.color = kit.lin('#b9b4ff')[:3]
        ext(); st.bboxall = None; full('out'); pts('out', door=(3.6, -.6, 1.5), chimney=(1.6, 1.6, 7.3), window=(.9, -3.4, 2.3), yard=(5.4, -.6, 0), roof=(0, 0, 7.4))
        st.vis = dict.fromkeys('NESW', True); swap('out', 'open', ['out_dark', '-door', '-face_sleepy'], ['door', 'doorframe', 'out_step'], 40)
        for x in st.th: st.hide(x)
        st.show('flybroom'); st.aim((-.1, 0, .35), 0, 4, 3.4); st.res(k*.6, spp); full('fly'); st.res(k, spp)
    json.dump({q: M[q] for q in M}, open(f'{out}/meta-{parts[0]}.json', 'w'))
log('done')
