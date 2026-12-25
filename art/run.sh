#!/bin/sh
# Re-render everything (about 25 minutes on 4 cores): sh run.sh RAW_DIR
O=${1:?folder for the raw renders}; mkdir -p "$O"
python bake.py "$O" .85 12 fire shelf door pegs chest basket window box > "$O/t1.log" 2>&1 &
python bake.py "$O" .85 12 clock kitchen music witch gusA gusB items icon > "$O/t2.log" 2>&1 &
(python bake.py "$O" 1.2 12 o0 o1 o2 o3; python bake.py "$O" 1 14 out spin) > "$O/t3.log" 2>&1 &
wait
