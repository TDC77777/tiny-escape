"""Cameras: every still picture in the game."""
from math import pi
W, HT = 1080, 1500
# name: target, azimuth (deg, 0 = looking north), elevation, width of the picture in metres at the target, hidden things
V = {
 'fire':   ((0, 2.5, 1.5), 0, 14, 3.15, ()),
 'shelf':  ((2.1, 3.0, 1.95), 0, 6, 1.95, ('chair', 'witch_sleep', 'jar_lap')),
 'door':   ((3.2, -.6, 1.72), 90, 6, 2.35, ()),
 'pegs':   ((3.1, 1.75, 2.25), 90, 4, 2.1, ()),
 'chest':  ((2.8, 1.75, .62), 90, 24, 1.75, ()),
 'basket': ((2.7, -2.5, .4), 132, 36, 1.75, ('chair', 'witch_sleep', 'jar_lap')),
 'window': ((.9, -3.2, 2.3), 180, 3, 2.45, ()),
 'box':    ((1.0, -2.82, 1.2), 180, 58, 1.2, ()),
 'clock':  ((-2.12, -3.0, 2.12), 180, 3, 1.75, ()),
 'kitchen':((-3.0, 1.72, 1.85), -90, 12, 2.5, ()),
 'music':  ((-2.85, -1.3, 1.32), -90, 17, 2.15, ()),
 'witch':  ((1.42, .6, 1.15), -14, 11, 2.0, ()),
 'gusA':   ((-1.2, -.05, .85), 20, 10, 1.9, ()),
 'gusB':   ((1.05, -.4, 1.2), 34, 16, 4.2, ('gus_sit', 'jar_lap', 'desk', 'starbox', 'starlid', 'starlid_open', 'bean', 'basket', 'blanket', 'blanket_off', 'logitem', 'twigs', 'crate', 'halfB', 'chair', 'lectern', 'toadstand')),
}
