#!/bin/sh
# Render a room (10 to 25 minutes on 4 cores): sh run.sh RAW_DIR [ROOM]. Without a room it renders the first one. Then: python pack.py RAW_DIR [ROOM]
O=${1:?folder for the raw renders}; mkdir -p "$O"
if [ -n "$2" ]; then
  export ROOM=room_$2; C=$(python -c "import ast,sys; t=ast.parse(open('room_$2.py').read()); print(*[k.value for n in t.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'CAMS' for k in n.value.keys])"); set -- $C; H=$(( ($# + 1) / 2 )); A=$(echo $C | cut -d' ' -f1-$H); B=$(echo $C | cut -d' ' -f$((H + 1))-)
  python roombake.py "$O" .85 12 $A > "$O/t1.log" 2>&1 &
  python roombake.py "$O" .85 12 $B items > "$O/t2.log" 2>&1 &
  (python roombake.py "$O" 1.2 12 o0 o1 o2 o3; python roombake.py "$O" 1 14 spin) > "$O/t3.log" 2>&1 &
  wait; exit
fi
python bake.py "$O" .85 12 fire shelf door pegs chest basket window box > "$O/t1.log" 2>&1 &
python bake.py "$O" .85 12 clock kitchen music witch gusA gusB items icon > "$O/t2.log" 2>&1 &
(python bake.py "$O" 1.2 12 o0 o1 o2 o3; python bake.py "$O" 1 14 out spin) > "$O/t3.log" 2>&1 &
wait
