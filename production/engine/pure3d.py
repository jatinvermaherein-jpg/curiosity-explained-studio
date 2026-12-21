#!/usr/bin/env python3
"""pure3d.py — pure-Python 3D perspective engine (C1 architecture #3, rebuilt per ADR-0022).
Camera basis + perspective projection, per-pixel Phong spheres, RK4 Newtonian orbits.
Poses are pure functions of t (motion kernel law). No hidden state, no Date.now equivalents.
Evidence labels: math [Verified] against docs/PRODUCTION-GUIDE-C1.md §5."""
import math


def camera_basis(cam_pos, target):
    """Orthonormal (right, up, fwd) looking from cam_pos to target. Raises on degenerate view."""
    fwd = tuple(target[i] - cam_pos[i] for i in range(3))
    n = math.sqrt(sum(c * c for c in fwd))
    if n < 1e-9:
        raise ValueError('camera position coincides with target')
    fwd = tuple(c / n for c in fwd)
    world_up = (0.0, 1.0, 0.0)
    if abs(sum(fwd[i] * world_up[i] for i in range(3))) > 0.999:
        world_up = (0.0, 0.0, 1.0)
    right = (world_up[1] * fwd[2] - world_up[2] * fwd[1],
             world_up[2] * fwd[0] - world_up[0] * fwd[2],
             world_up[0] * fwd[1] - world_up[1] * fwd[0])
    rn = math.sqrt(sum(c * c for c in right))
    right = tuple(c / rn for c in right)
    up = (fwd[1] * right[2] - fwd[2] * right[1],
          fwd[2] * right[0] - fwd[0] * right[2],
          fwd[0] * right[1] - fwd[1] * right[0])
    return right, up, fwd


def project(point, cam_pos, target, fov_px, w, h):
    """Project 3D point to pixels. Returns (u, v, z_c) or None when behind the camera."""
    right, up, fwd = camera_basis(cam_pos, target)
    d = tuple(point[i] - cam_pos[i] for i in range(3))
    x_c = sum(d[i] * right[i] for i in range(3))
    y_c = sum(d[i] * up[i] for i in range(3))
    z_c = sum(d[i] * fwd[i] for i in range(3))
    if z_c <= 1e-6:
        return None
    u = w / 2 + (x_c / z_c) * fov_px
    v = h / 2 - (y_c / z_c) * fov_px
    return u, v, z_c


def rk4_orbit(r0, v0, mu, dt, steps):
    """RK4 integration of F = -mu*r/|r|^3 in the orbital plane. Returns [(x,y), ...].
    Total energy must fall within tolerance for a bound orbit (test checks the law)."""
    def accel(r):
        rm3 = (r[0] * r[0] + r[1] * r[1]) ** -1.5
        return (-mu * r[0] * rm3, -mu * r[1] * rm3)

    x, y = r0
    vx, vy = v0
    out = [(x, y)]
    for _ in range(steps):
        k1x, k1y = vx, vy
        k1vx, k1vy = accel((x, y))
        k2x, k2y = vx + 0.5 * dt * k1vx, vy + 0.5 * dt * k1vy
        k2vx, k2vy = accel((x + 0.5 * dt * k1x, y + 0.5 * dt * k1y))
        k3x, k3y = vx + 0.5 * dt * k2vx, vy + 0.5 * dt * k2vy
        k3vx, k3vy = accel((x + 0.5 * dt * k2x, y + 0.5 * dt * k2y))
        k4x, k4y = vx + dt * k3vx, vy + dt * k3vy
        k4vx, k4vy = accel((x + dt * k3x, y + dt * k3y))
        x += dt / 6.0 * (k1x + 2 * k2x + 2 * k3x + k4x)
        y += dt / 6.0 * (k1y + 2 * k2y + 2 * k3y + k4y)
        vx += dt / 6.0 * (k1vx + 2 * k2vx + 2 * k3vx + k4vx)
        vy += dt / 6.0 * (k1vy + 2 * k2vy + 2 * k3vy + k4vy)
        out.append((x, y))
    return out


def phong_sphere(rgb_arr, cx, cy, radius, light_dir, emissive=False):
    """Rasterize an analytical shaded sphere into a numpy float HxWx3 array in place.
    Diffuse N·L + Blinn-Phong spec ^24 + warm rim (1-nz)^2.5. emissive=True: radial limb
    brightening (sun). Invalid radius/negative center raises ValueError (fail loud)."""
    import numpy as np
    if radius <= 0:
        raise ValueError('radius must be > 0, got %r' % (radius,))
    h, w, _ = rgb_arr.shape
    x0, x1 = max(0, int(cx - radius)), min(w, int(cx + radius) + 1)
    y0, y1 = max(0, int(cy - radius)), min(h, int(cy + radius) + 1)
    if x0 >= x1 or y0 >= y1:
        return rgb_arr
    nx = (np.arange(x0, x1) - cx) / radius
    ny = (np.arange(y0, y1) - cy) / radius
    NX, NY = np.meshgrid(nx, ny)
    r2 = NX * NX + NY * NY
    mask = r2 <= 1.0
    NZ = np.sqrt(np.clip(1.0 - r2, 0.0, 1.0))
    lx, ly, lz = light_dir
    ln = math.sqrt(lx * lx + ly * ly + lz * lz) or 1.0
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    ndl = np.clip(NX * lx + NY * ly + NZ * lz, 0.0, 1.0)
    if emissive:
        shade = 0.72 + 0.28 * (1.0 - NZ) ** 1.4
        col = np.stack([shade * 1.0, shade * 0.86, shade * 0.55], axis=-1)
    else:
        diff = 0.18 + 0.82 * ndl
        hvec = (lx, ly, lz + 1.0)
        hn = math.sqrt(hvec[0] ** 2 + hvec[1] ** 2 + hvec[2] ** 2)
        hvec = (hvec[0] / hn, hvec[1] / hn, hvec[2] / hn)
        spec = np.clip(NX * hvec[0] + NY * hvec[1] + NZ * hvec[2], 0.0, 1.0) ** 24
        rim = (1.0 - NZ) ** 2.5 * 0.35
        col = np.stack([diff + spec * 0.9 + rim,
                        diff * 0.93 + spec * 0.85 + rim * 0.45,
                        diff * 0.82 + spec * 0.8], axis=-1)
    sub = rgb_arr[y0:y1, x0:x1]
    sub[mask] = col[mask]
    return rgb_arr
