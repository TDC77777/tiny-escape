"""Render one of the newer rooms: ROOM=room_loo python roombake.py OUT SCALE SAMPLES [part ...]
Parts are the close-ups in the room's CAMS, o0 to o3 (the four corner views), items, spin and out (the ending)."""
from bakelib import *
import bakelib
def over(i):
    v = f'o{i}'; st.over(i); full(v); old = PREV.get(v, {}); M.setdefault(v, {})['tap'] = old.get('tap') or tapmap(v, S.owner)
    M[v]['vis'] = st.vis; hidden = {n for n, side in S.TAG.items() if n in st.th and not all(st.vis[c] for c in side)}
    for z, th in S.ZONES.items():
        th = [t for t in th if t not in hidden and t in st.th]
        if th: rects(v, **{z: th})
    pts(v, **S.OVER_PTS)
    for n, change, around in S.SWAPS: swap(v, n, change, around, 22)
for p in parts:
    if p in V:
        st.view(p); S.close(p, bakelib)
        if p == 'out': S_ = None
    elif p[0] == 'o' and p[1:].isdigit(): over(int(p[1:]))
    elif p.startswith('spin'): spins(k, spp)
    elif p == 'items': items(k, spp)
    json.dump(M, open(f'{out}/meta-{parts[0]}.json', 'w'))
log('done')
