"""Demo F probe: Pycairo + Gizeh — engraved-look plate at 1920x1080, measured."""
import time
import gizeh as gz
import numpy as np

t0 = time.time()
W, H = 1920, 1080
s = gz.Surface(W, H, bg_color=(0.945, 0.898, 0.808))
cx, cy = W / 2, H / 2
parts = [gz.circle(120, xy=(cx, cy), fill=(0.68, 0.25, 0.20), stroke=(0.15, 0.13, 0.1), stroke_width=6)]
for k in range(24):
    a = k * np.pi / 12
    parts.append(gz.rectangle(22, 110, xy=(cx + 250 * np.cos(a), cy + 250 * np.sin(a)),
                              angle=np.degrees(a), fill=(0.24, 0.17, 0.1), stroke_width=2))
for r in (420, 500):
    parts.append(gz.circle(r, xy=(cx, cy), fill=None, stroke=(0.15, 0.13, 0.1), stroke_width=3))
gz.Group(parts).draw(s)
s.write_to_png('/home/user/curiosity-explained-studio/experiments/lab-probes/demo-f-1920x1080.png')
print('DEMO-F gizeh 1920x1080 %.3fs' % (time.time() - t0))
