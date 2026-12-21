#!/usr/bin/env python3
import time
print('probe: kernel alive t=%.1f' % time.time(), flush=True)
import os
print('probe: handdrawn dir =', os.listdir('/content/handdrawn') if os.path.isdir('/content/handdrawn') else 'absent', flush=True)
