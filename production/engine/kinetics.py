#!/usr/bin/env python3
"""kinetics.py — kinetic motion-graphics primitives (C1 architecture #4, rebuilt per ADR-0022).
Elastic easing, impact squash & stretch, bit-card flips, diagonal wipes. Pure f(u) laws."""
import math


def ease_out_back(u, s=1.8):
    """Overshoot easing; u clamped to [0,1]; s<=0 raises (fail loud)."""
    if s <= 0:
        raise ValueError('overshoot s must be > 0, got %r' % (s,))
    u = min(1.0, max(0.0, u))
    u -= 1.0
    return u * u * ((s + 1.0) * u + s) + 1.0


def ease_out_expo(u):
    u = min(1.0, max(0.0, u))
    return 1.0 if u >= 1.0 else 1.0 - 2.0 ** (-10.0 * u)


def impact_squash(dt, amp_x=0.28, amp_y=0.22, width=0.006):
    """Gaussian impact pulse: returns (sx, sy) at time-since-impact dt.
    Width must be > 0 (raises otherwise). sy compresses as sx stretches."""
    if width <= 0:
        raise ValueError('width must be > 0')
    p = math.exp(-(dt * dt) / width)
    return 1.0 + amp_x * p, 1.0 - amp_y * p


def bit_flip_scale(u):
    """Vertical flip scale for a 2-state card; swaps cleanly at u=0.5. u clamped to [0,1]."""
    u = min(1.0, max(0.0, u))
    return max(0.06, abs(math.cos(math.pi * u)))


def wipe_polygon(u, w, h, angle_deg=14.0):
    """Full-screen diagonal wipe at progress u: returns the covered quad as 4 (x,y) tuples.
    u clamped to [0,1]; w/h must be > 0 (raises otherwise)."""
    if w <= 0 or h <= 0:
        raise ValueError('w and h must be > 0')
    u = min(1.0, max(0.0, u))
    a = math.radians(angle_deg)
    span = w * abs(math.cos(a)) + h * abs(math.sin(a))
    edge = -span * (1.0 - u)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    e = (edge * dx, edge * dy)
    far = (e[0] + 4.0 * span * px, e[1] + 4.0 * span * py)
    return [(e[0], e[1]), (far[0], far[1]),
            (far[0] + 4.0 * span * dx, far[1] + 4.0 * span * dy),
            (e[0] + 4.0 * span * dx, e[1] + 4.0 * span * dy)]
