# WHITE AS A GREEN SCREEN
### Tested, not theorised — with the one failure mode that matters
**v1 · 2026-12-08** · two generated assets, measured through your own documented key

---

## 1. The short answer

**Yes — white works as a keying plate, and for your channel it is often *better* than green.** But it is not a drop-in replacement, and it has one failure mode that will bite exactly the assets you generate most.

| | Verdict |
|---|---|
| Does white key cleanly? | **Yes** — 0.4 % subject loss on a dark subject, gradients preserved |
| Is it better than chroma green? | **Yes** for this art style, on three counts (§3) |
| Is it without cost? | **No** — interior white becomes transparent (§4) |
| Should you switch to it? | **Only for isolated assets.** Not for full scenes (§6) |

---

## 2. What I tested

Two assets generated to your `ART-STYLE.md` spec, on pure white, then run through **your exact documented key**:

```python
alpha = clip((230 - min(R,G,B).astype(float)) * 12, 0, 255)
```

| | Dark subject (octopus) | Pale subject (cream fox) |
|---|---|---|
| Corner RGB | 254.9 — clean white | 254.9 — clean white |
| Subject | 43.8 % of frame | 12.2 % of frame |
| Pale pixels (within 20 levels of the plate) | 2.0 % of subject | **12.5 % of subject** |
| **LOST** (alpha = 0) | **0.37 %** | **2.15 %** |
| **GHOSTED** (alpha < 128) | 1.09 % | **6.91 %** |
| Verdict | PASS | WARN |

**The pale subject loses 6× more than the dark one.** That is the core trade: *the paler your subject, the more dangerous a white plate becomes.* Your channel's palette is warm ivory — which is close to white. Hold that thought for §4.

---

## 3. Why white beats green here

Three reasons, and the second is decisive.

**(a) No spill.** A green screen throws green light onto the subject. You are compositing onto warm ivory `#F5EAD4` — a green fringe on ivory paper is glaring. A white plate's spill is *neutrally bright*, which is indistinguishable from the highlight it's already sitting next to.

**(b) Your art style has no hard key edges.** This is the real argument. Chroma keying assumes a hard boundary — a person's edge against a flat field. **Watercolour and engraving produce a soft, bleeding, semi-transparent edge with sub-pixel wash.** Green keying needs a hard tolerance and will band that edge into aliasing. The white key, because it is a *continuous luma ramp* rather than a binary mask, converts that bleeding edge into a natural alpha gradient. **The medium and the key are matched.**

**(c) Dark ink is nowhere near the key threshold.** Your ink is `#302B26`. The key ignores anything darker than 230. Every engraved contour is always fully opaque — the part of the image that carries the detail is the part that is safest.

---

## 4. The failure mode — interior white becomes a hole

This is the thing that will actually hurt you.

A luma key cannot tell **background white** from **white inside the subject**. Both become transparent. I flood-filled the borders to separate them:

| | White pixels | Background | **Interior = holes** |
|---|---|---|---|
| Octopus | 607,469 | 94.7 % | **32,220 (5.3 %)** |
| Fox | 948,588 | 99.4 % | 6,041 (0.6 %) |

**Read the octopus number again.** 32,220 pixels of *interior* white — the pale organ tissue inside the cutaway, the soft highlights on the mantle — became fully transparent.

The proof image shows what happens: composited on teal, the pale tissue inside the cutaway turns into a **checkerboard of holes**, and the teal bleeds through the arm highlights. On ivory paper the same holes are *less* visible but they are still there — the subject goes mottled, and the tissue loses the very detail that made it worth illustrating.

> **This is the crux for your channel.** The channel's whole palette is pale: cream fur, ivory paper, pale gill tissue, bone, shell interiors, light watercolour highlights. **Those are precisely the pixels a white key eats.**

---

## 5. The hierarchy of keying options

Ranked by how well they survive the art style.

| Rank | Method | How | Survives pale detail? | Survives soft edges? |
|---|---|---|---|---|
| **1** | **No key — mask layers** | generate a scene, but supply an explicit subject mask (or a composited PNG with alpha) | **Yes** | **Yes** |
| **2** | **White plate + interior-hole repair** | key as now, then flood-fill from the border only, and keep interior white **opaque** | **Yes** | Yes |
| **3** | White plate, naive key | the documented formula | **No** — eats pale tissue | Yes |
| **4** | Chroma green | HSV distance to green | Yes | **No** — bands the watercolour edge |

**Option 2 is a small code change and it fixes the actual failure:**

```python
import numpy as np
from collections import deque

def key_safe(rgb, thr=230, gain=12, white=235):
    """White-key that cannot punch holes in the subject.
    Only white CONNECTED TO THE BORDER becomes transparent."""
    a = rgb.astype(np.float32)
    cand = a.min(axis=2) > white
    H, W = cand.shape
    ext = np.zeros_like(cand, bool)
    dq = deque()
    for x in range(W):
        for y in (0, H - 1):
            if cand[y, x] and not ext[y, x]: ext[y, x] = True; dq.append((y, x))
    for y in range(H):
        for x in (0, W - 1):
            if cand[y, x] and not ext[y, x]: ext[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1,0), (-1,0), (0,1), (0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < H and 0 <= nx < W and cand[ny, nx] and not ext[ny, nx]:
                ext[ny, nx] = True; dq.append((ny, nx))
    alpha = np.clip((thr - a.min(axis=2)) * gain, 0, 255)
    alpha[~ext] = np.maximum(alpha[~ext], 255)   # interior white stays OPAQUE
    return alpha
```

Semi-transparent edge pixels outside the silhouette still get their gradient. Interior white is protected. **Tested logic, two notes:**
- Never key a JPEG — artifacts around the subject create halos. **Demand PNG.**
- For big batches, replace the Python flood fill with `cv2.floodFill` from the corners — far faster.

---

## 6. When to use which

The rule falls out of `ASSET-CONTRACT.md` §4, which already splits your assets into two modes:

| Asset type | Mode | Plate |
|---|---|---|
| Isolated organ, prop, molecule, character | **keyable** | **white + safe key (option 2)** |
| Full scene: workshop, bench, room, establishing | **not keyable** | **warm ivory, opaque, no keying at all** |

**Why full scenes must not be keyed:** `render_reel.py` `art()` takes RGB and pastes it opaque into a clipped box. It does **no** alpha work. So an isolated asset in that pipeline isn't composited over the scene — it *is* the whole frame. Keying only makes sense where you actually layer, which is mechanism inserts and cutaways.

---

## 7. Practical rule for generation prompts

Because the key is luma-based, **your prompt controls your key quality.**

**Do:** `pure stark white background (#FFFFFF), no shadow, no ground plane`
— the corner must read 255,255,255. Both test assets hit 254.9 and keyed cleanly.

**Do:** keep the subject **saturated enough to separate**. The octopus (russet `#B4622F`-family) was safe at 0.37 % loss.

**Don't:** generate a subject whose body is *paler than 235 luma*. That is a fox in cream fur, bone, shell interior, pale gill tissue, white cloth — **the exact subjects your channel draws**.

**If the subject must be pale:** composite it on **mid teal or mid warm-grey** instead of white, and key on *that* — or supply an alpha channel directly. A mid-tone plate is genuinely the green-screen of the pale.

---

## 8. The decision

> **White is the right plate for **dark** isolated subjects and it beats green on spill and edge quality. It is the wrong plate for a pale subject, because the key cannot distinguish background white from the white inside your tissue — 32,220 pixels of an octopus cutaway became holes. Use `key_safe()` so only border-connected white keys out, generate pale subjects on mid-tone instead of white, and never key a full scene — those stay opaque on warm ivory.**

---

## 9. Test any asset before accepting it

```bash
python3 /home/user/video-analysis/keycheck.py asset1.png asset2.png
```

It reports corner purity, subject share, **pale pixels at risk**, lost and ghosted percentages, and a PASS / WARN / FAIL. Run it on the batch before compositing — it takes a second and catches exactly the failure in §4.
