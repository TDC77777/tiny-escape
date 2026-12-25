"""Turn the raw renders into the game's pictures: python pack.py RAW_DIR [ROOM]. Without a room it packs the first one; ROOM cast packs the gang."""
import sys, json, glob, os
from PIL import Image
import numpy as np
raw = sys.argv[1]; room = sys.argv[2] if len(sys.argv) > 2 else ''; root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = root+'/art'+('/'+room if room else ''); os.makedirs(out, exist_ok=True); BG = (27, 17, 54, 255)
M = {}
for f in glob.glob(raw+'/meta-*.json'):
    for v, d in json.load(open(f)).items(): M[v] = d
def save(im, n, q=82): im.save(f'{out}/{n}.webp', quality=q, method=6, alpha_quality=90, exact=False)
def flat(im): b = Image.new('RGBA', im.size, BG); b.alpha_composite(im); return b.convert('RGB')
total = 0
for f in sorted(glob.glob(raw+'/*.png')):
    n = os.path.basename(f)[:-4]; im = Image.open(f).convert('RGBA'); v, _, part = n.partition('__')
    if room == 'cast': save(im.resize((560, 560), Image.LANCZOS), n, 86); continue
    if n == 'icon':
        g = Image.new('RGBA', (1024, 1024)); a = np.zeros((1024, 1024, 4), np.uint8); y, x = np.mgrid[0:1024, 0:1024]; d = np.clip(np.hypot(x-512, y-470)/760, 0, 1)[..., None]
        a[..., :3] = (np.array([182, 234, 76])*(1-d)+np.array([70, 40, 130])*d).astype(np.uint8); a[..., 3] = 255; bg = Image.fromarray(a); full = bg.copy(); full.alpha_composite(im); full = full.convert('RGB')
        os.makedirs(root+'/icons', exist_ok=True)
        for s in (180, 192, 512): full.resize((s, s), Image.LANCZOS).save(f'{root}/icons/icon-{s}.png', optimize=True)
        m = bg.copy(); k = im.resize((800, 800), Image.LANCZOS); m.alpha_composite(k, (112, 224)); m.convert('RGB').resize((512, 512), Image.LANCZOS).save(root+'/icons/icon-maskable-512.png', optimize=True)
        save(im.resize((512, 512), Image.LANCZOS), 'icon'); continue
    if part in ('glow', 'glow2'): M[v][part] = 1; b = Image.new('RGBA', im.size, (0, 0, 0, 255)); b.alpha_composite(im); save(b.convert('RGB'), n, 68); continue
    if n.startswith('spin'): save(im, n, 66); continue
    if n.startswith('item_x_'): save(im.resize((640, 640), Image.LANCZOS), n, 86); continue
    if n.startswith('item_'): save(im.resize((320, 320), Image.LANCZOS), n, 86); continue
    if part and part in M.get(v, {}).get('swap', {}):
        a = np.array(im if v[0] == 'o' or v == 'out' else flat(im).convert('RGBA')).astype(float); h, w = a.shape[:2]; e = max(3, int(min(h, w)*.05)); b = M[v]['swap'][part]
        ry = np.minimum(np.arange(h) if b[1] > 0 else np.full(h, 1e9), np.arange(h)[::-1] if b[3] < 1500 else np.full(h, 1e9))/e; rx = np.minimum(np.arange(w) if b[0] > 0 else np.full(w, 1e9), np.arange(w)[::-1] if b[2] < 1080 else np.full(w, 1e9))/e
        a[..., 3] *= np.clip(ry, 0, 1)[:, None]*np.clip(rx, 0, 1)[None, :]; save(Image.fromarray(a.astype(np.uint8)), n); continue
    if part or n == 'fly' or v[0] == 'o': save(im, n, 84)
    else: save(flat(im), n, 82)
# the small picture for the list of rooms
os.makedirs(root+'/art/thumb', exist_ok=True)
if room != 'cast' and os.path.exists(raw+'/o0.png'):
    im = Image.open(raw+'/o0.png').convert('RGBA'); w, h = im.size; y = np.linspace(0, 1, h)[:, None, None]; g = np.concatenate([np.broadcast_to(np.array([26, 17, 64])*(1-y)+np.array([96, 56, 150])*y, (h, w, 3)), np.full((h, w, 1), 255)], 2).astype(np.uint8)
    bg = Image.fromarray(g, 'RGBA'); bg.alpha_composite(im); cw = int(w*.98); ch = int(cw/1.15); cy = int(h*.53); bg.convert('RGB').crop(((w-cw)//2, cy-ch//2, (w+cw)//2, cy+ch//2)).resize((460, 400), Image.LANCZOS).save(f"{root}/art/thumb/{room or 'hut'}.webp", quality=80, method=6)
rnd = lambda q: [rnd(x) for x in q] if isinstance(q, list) else round(q, 1) if isinstance(q, float) else {k: rnd(x) for k, x in q.items()} if isinstance(q, dict) else q
if room != 'cast': open(root+('/js/rooms/'+room+'.scenes.js' if room else '/js/scenes.js'), 'w').write('// Made by art/pack.py: where everything is in each picture (1080 x 1500).\nexport const META = {\n'+',\n'.join(f'  {json.dumps(k)}: {json.dumps(rnd(M[k]))}' for k in sorted(M))+'\n};\n')
print(len(glob.glob(out+'/*.webp')), 'pictures', round(sum(os.path.getsize(p) for p in glob.glob(out+'/*.webp'))/1e6, 2), 'MB')
