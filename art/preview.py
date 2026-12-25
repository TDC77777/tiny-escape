import sys, time
from studio import *
t = time.time(); st = Studio(); print('build', time.time()-t, len(bpy.data.objects))
st.res(float(sys.argv[2]), int(sys.argv[3])); out = sys.argv[1]
for a in sys.argv[4:]:
    t = time.time()
    if a[0] == 'o' and a[1:].isdigit(): st.over(int(a[1]))
    else: st.view(a)
    st.render(f'{out}/{a}.png'); print(a, round(time.time()-t, 1), flush=True)
