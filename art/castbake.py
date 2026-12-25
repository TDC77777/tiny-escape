"""Render the gang as separate pictures that every room can use: python castbake.py OUT [name ...]"""
import sys, os
os.environ['ROOM'] = 'cast_room'
from studio import *
import cast
out = sys.argv[1]; os.makedirs(out, exist_ok=True); st = Studio(); st.res(1, 24)
for i, (n, (fn, w, h)) in enumerate(cast.SPRITES.items()):
    if sys.argv[2:] and n not in sys.argv[2:]: continue
    L = (i*6-60, 60, 0); have = set(bpy.data.objects); fn(n, L); bpy.context.view_layer.update()
    for o in bpy.data.objects: o.hide_render = o not in have and False or (o in have and o.type != 'LIGHT' and o.type != 'CAMERA')
    st.aim((L[0], L[1], h), 0, 6, w, 80); k = st.lights['key']; k.location.x += L[0]; k.location.y += L[1]; r = st.lights['rim']; r.location.x += L[0]; r.location.y += L[1]
    st.sc.render.resolution_x = st.sc.render.resolution_y = 640; st.render(f'{out}/{n}.png'); print(n, flush=True)
