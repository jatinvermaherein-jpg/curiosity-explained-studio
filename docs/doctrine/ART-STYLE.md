# ART STYLE
### The visual register of the channel
**v2 · 2026-12-08** · colours **taken from the render source code** (authoritative) after an initial frame-sampling pass proved inaccurate

> **Yes, the docs now tell the art style.** Before this page they did not — it existed as one-line fragments in 14 different files, and the fullest statement anywhere was a single table row. This is the missing document.

---

## 1. The style in one paragraph

**Tactile warm ivory paper. Fine ink and engraved contours, not flat vector lines. Dimensional watercolour shading sitting under the ink, so form reads as painted rather than filled. Detailed natural-history and anatomical illustration in the register of a 19th-century scientific atlas. Cinematic teal for water, depth and light. Brick-red rust for emphasis. One focal action per beat, and every illustration is a *component* — isolated, clean-edged, and able to be moved.**

Your own words, which are the authority here: *"Tactile warm ivory, fine ink/engraved contours, dimensional watercolor shading, detailed natural-history and anatomical artwork. Cinematic teal water and directional light are welcome for context."*

---

## 2. Palettes — measured from the actual frames

Sampled across the art zone (top 68 % of frame, caption band excluded) at four points per reel.

### The real palette — from the source code

```python
INK='#302b26';  RED='#ad4032';  SAGE='#566c5b';  PAPER='#f5ead4'
```

| Token | Hex | Role |
|---|---|---|
| **PAPER** | **`#F5EAD4`** | warm ivory ground — the channel's signature |
| **INK** | **`#302B26`** | contours, statements, caption plate |
| **RED** | **`#AD4032`** | emphasis, the key claim |
| **SAGE** | **`#566C5B`** | badges and quiet labels |
| Caption text | `#FFF1D8` | type on the ink plate |
| Note text | `#786B59` | footnotes |

> **Correction.** An earlier version of this page listed paper `#FAE6D2`, ink `#2F2619`, rust `#873C23` — those came from sampling video frames, where paper is a lit *image* and compression shifts it. The code constants above are the nominal target: **build new artwork to these.** My sampled paper was too light, my ink too warm, and my rust badly undersaturated (`#873C23` vs the real `#AD4032`).

### Why the paper looks different in every reel

`PAPER` is not a flat fill. `render_reel.py` builds the ground from an artwork plate:

```python
base = ims['A09-kernel-macro'].crop((0,0,250,200)).resize((W,H))
```

So the visible paper is a **crop of a real illustration** stretched to frame — which is why it carries visible grain and varies between reels. **The constant is the target; the image is the texture.**

### The accent — octopus diverges

**Octopus has no rust accent at all** — its dominant accent is a near-black teal. Circle and Microwave both use `RED='#ad4032'`.

**Rule: rust `#AD4032` is the emphasis colour. Do not substitute teal for emphasis** — teal means *water, flow, depth, context*, never *this is the important bit*.

**SAGE `#566C5B`** is the badge colour — used for `AMERICA · RADAR WORKSHOP`-style labels. It is quiet on purpose. Do not use it for captions.

---

## 3. Colour semantics

From your style doc §26, and these are **editorial cues, not evidence of biology** — say so if a frame implies otherwise.

| Colour | Means | Never means |
|---|---|---|
| **Charcoal / ink `#302B26`** | statements, structure, contours | emphasis |
| **Rust `#AD4032`** | emphasis, the key claim | decoration |
| **Marine teal** | water, flow, depth, context | importance |
| **Controlled blue** | oxygenated haemocyanin | "metal copper turning blue" |
| **Copper** | the coordination site in the protein | the whole molecule |

That last pair is a factual trap you've already been caught by once: **haemocyanin is a protein; copper is an atom bound inside it.** Blue is an explanatory cue for oxygenation, not the colour of the metal.

---

## 4. Line and texture

| Property | Spec |
|---|---|
| **Contours** | fine ink line, varied weight, **engraved** — hatch shadow, not airbrush gradient |
| **Shading** | dimensional watercolour *under* the ink; form built from washes |
| **Paper** | visible grain, warm; slight vignette; never flat `#FFFFFF` |
| **Edge treatment** | cut cleanly to silhouette — assets must key out (see §6) |
| **Vignette** | subtle, inward, warm — your renderer already uses ~1.06 → 0.85 falloff |
| **Forbidden** | flat vector fills, hard airbrush glow, neon, drop shadows, gradient meshes, 3D-render plastic sheen |

**The "very cheap" standard.** Your style doc records it directly: the V6 nerve box with bare zigzags was rejected as *"very cheap."* The V7 detailed tissue cutaway was accepted. **The lesson is not "add detail" — it's that a primitive shape sitting next to premium illustration destroys the frame.** Either commit to illustration, or use an honest label plate. Never a bare graphic.

---

## 5. Composition

| Rule | Detail |
|---|---|
| **One focal action per beat** | one thing happens; not three |
| **Subject placement** | centre or lower-third; quiet top 15 % for headline |
| **Text-safe space** | never generate text into art; keep quiet zones for the plate |
| **Framing** | 9:16 scene, landscape component, macro contact, wide context — declare which |
| **Depth** | foreground / midground / background separated, so parallax is possible |
| **Scale cues** | include something with known scale when the subject is unfamiliar |

---

## 6. Asset classes — and how each must be generated

This is the most operationally important part. **Each class needs a different prompt ending.**

| Class | What it is | Generation requirement |
|---|---|---|
| **Full scene** | the establishing illustration | 9:16, quiet top and bottom, no text |
| **Isolated subject** | animal, organ, prop, molecule | **pure white background**, clear silhouette, complete shape |
| **Tissue cutaway** | detail view of a structure | cross-section readable, edges clean, no border |
| **Molecular concept** | protein, atom, binding | conceptual only — no implied simulation |
| **Reusable background** | paper, water, room | no focal subject; must survive being held |
| **Text / label** | captions, labels, numbers | **never generated inside an image.** Set in code. |

> **Your own rule:** *"Generate clean no-text assets; do not solve every image by pasting beige rectangles over AI lettering."*
>
> AI-generated lettering is the single fastest way to make a frame look fake. If you see pseudo-text in a generated asset, **reject the asset** — don't patch it.

---

## 7. The prompt template

Six slots. Fill every one. This is the shape that produced your accepted artwork.

```
[SUBJECT AND EXACT EXPLANATORY JOB]
  One sentence naming the thing and what the picture must make clear.
  e.g. "A thin gill exchange interface where oxygen crosses into the blood."

[ANATOMY / STRUCTURE — AND WHAT MUST NOT APPEAR]
  Positive: eight arms, two branchial hearts plus one systemic heart, continuous arm.
  Negative: no red blood cells, no human aorta, no human fingers, no extra arms.

[ART FAMILY]
  "Dimensional watercolour with fine ink engraving, 19th-century scientific
   atlas register, natural-history illustration."

[PALETTE]
  "Warm ivory paper #F5EAD4 ground, charcoal ink #302B26 contours,
   rust #AD4032 for emphasis only, marine teal for water and depth."

[COMPOSITING NEEDS]
  "Pure white background, complete silhouette, clean edges, single
   attachment point at the arm base, no cast shadow."

[FRAMING AND TEXT]
  "9:16, subject centred, quiet space top and bottom.
   No text, no letters, no labels, no decorative frame, no border."
```

**Then:** state the simplification in your production notes. *A well-written prompt is not a correctness test.*

---

## 8. What already went wrong — do not repeat

From your own rejection log and style doc:

| Rejected | Why |
|---|---|
| Human-like aorta on a heart | generated anatomy defaults to human; prompt did not forbid it |
| Cell-like gill inset | wrong scale register |
| Bare zigzag nerve graphic | "very cheap" — primitive shape beside premium art |
| Dark flat cartoon opening | generic, not this channel's register |
| Green/blank display placeholders | user requires the real Mona Lisa wherever it appears |
| AI-generated lettering | always fake; reject the asset |

**Rule that generalises all of them:** *scientific role accuracy does not validate generated geometry.* Inspect the actual shape against a reference. Prompt compliance is not proof.

---

## 9. How to verify a frame is on-style

- [ ] Paper reads warm ivory `#F5EAD4`, not white or grey
- [ ] Contours are **engraved/inked**, not flat vector
- [ ] Shading is **watercolour**, sitting under the line
- [ ] Rust used for **one** emphasis, not scattered
- [ ] Teal used for water/depth/context only
- [ ] No text, lettering, labels or decorative frames **inside** the art
- [ ] Silhouette cuts cleanly on white (if an isolated asset)
- [ ] Quiet top 15 % and bottom 12 % free of subject matter
- [ ] One focal action, not several
- [ ] No primitive shapes sitting beside detailed illustration

---

## 10. The honest limit

**This document cannot make an agent draw like you.**

Every rule above describes the *register*. Matching the actual hand — the specific hatch density, the watercolour granulation, the way your illustrator resolves an octopus sucker — needs **reference images the agent can see**, not adjectives it can read.

If you want fidelity, add **3–5 reference frames per reel** (~100 KB each JPEG) to the agent pack. An agent that can see `#F5EAD4` paper with real engraving will reproduce it. An agent reading "engraved ink" will produce something plausible and slightly wrong.

---

## 11. One line

> **Warm ivory paper `#F5EAD4`, fine engraved ink `#302B26`, dimensional watercolour shading, rust `#AD4032` for the single emphasis and marine teal for water and depth; every asset generated text-free on white so it can be cut out and moved, and never a primitive shape beside a detailed illustration.**
