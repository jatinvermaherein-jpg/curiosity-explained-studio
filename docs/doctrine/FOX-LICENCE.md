# THE FOX — OpenPets licence check

**Checked 2026-12-08** via openpets.dev and the OpenPetsHQ repository.

---

## What I confirmed

- The fox in your static pages is from **OpenPets** (`openpets.dev`) — the library you named is correct. Your memory file records you corrected an earlier wrong assumption (Open Peeps); that correction holds.
- A fox-shaped candidate exists in the catalogue: **Fable**, a Winter Workshop pet — verified install command:
  ```
  npx -y install-pet winter-workshop-fable
  ```
  So your "npx browse" description is right — OpenPets distributes pets as one-command installs.
- Fable ships a 9-state spritesheet with named rows: Idle, Run Right, Run Left, Waving, Jumping, Failed, Waiting, Running, Review.

## The licence position — and the trap

**OpenPets the *software* is MIT licensed.** [1](https://github.com/OpenPetsHQ/openpets)

**That does NOT automatically license the pet artwork.**

OpenPets' own submission rules state they publish "art you made or hold a license for," accepting:
- your own original characters and designs
- **licensed or CC0 / public-domain art, with the license noted**
- *(and rejecting)* copyrighted characters, logos, or traced art without permission
[3](https://openpets.dev/submit-pet)

And critically: *"Every published pet gets its own page with your name, handle, and links. Wherever the pet goes, the credit goes with it."* [3]

**What this means for you:**

| Item | Status |
|---|---|
| OpenPets app code | MIT — free to use |
| The **Fable fox artwork** | ❌ **Not covered by MIT.** Needs its own licence check. |
| Community pets | May be uploaded by third parties with unclear rights |
| Credit requirement | Attaching attribution to the pet is part of their model |

The single most important line in their docs, from the sibling OpenPet project but the same principle:

> *"Imported pets may include artwork, characters, trademarks, or fan art owned by third parties. Only import pets you have the right to use."* [5](https://github.com/X-T-E-R/OpenPet)

**MIT on the repo is not a licence for the art in the catalogue.** This is the same trap as "the object is ancient so the photo must be free" — the tool's licence and the asset's licence are different things.

## What to do before monetisation

1. **Open Fable's page and find the licence field.** The pet page I fetched showed animation states, install command and download links — **no licence statement**. Absence of a licence is not permission.
2. If no licence is stated, **ask via the submission/community channel** and keep the reply.
3. If you can't get a clear licence: **make your own fox.** The format is open and documented (9 rows, 8 frames per row, WebP/PNG spritesheet). The style is not the moat — your paper/engraving treatment is. A generic fox redrawn in your own idiom removes the risk entirely and looks more like *your* channel.
4. **Log it in `data/asset_licences.csv`** (created alongside this note). Every third-party asset in a monetised video needs a row: asset, source, licence, where stated, checked-on date.

## One more thing worth knowing

Since you're using Fable as a **recurring mascot on static pages**, it is simultaneously:

- your strongest anti-static device (a small moving element that keeps the frame alive — exactly the fix in `BUILD-CHECKS.md` §8), **and**
- your only third-party art asset inside an otherwise fully-owned frame.

That makes it the highest-value thing to clear, or the highest-value thing to replace. Either way, decide it before you scale, not after.


---

# ADDENDUM — ELARA (the actual fox you linked)

**Checked 2026-12-08** · https://openpets.dev/pets/elara-fox-openpets

## What is confirmed

| Field | Value |
|---|---|
| Name | **Elara** |
| Description | *"An elegant, curious orange fox researcher with a cream scarf and a dark navy jacket."* |
| Install command | `npx -y install-pet elara-fox` |
| Package contents | `pet.json` + `spritesheet.webp` (1.99 MB zip) |
| Animation states | Idle (6 fr, 1100 ms loop), Run Right (8), Run Left (8), Waving (4), Jumping (5), Failed (8), Waiting (6), Running (6), Review (6), Look Around (16) |

This is the fox on your static pages. The "researcher with a scarf" description fits the character in your frames.

## The licence finding — and it is worse than "unclear"

I downloaded the actual package and read the manifest:

```json
{
  "id": "elara-fox",
  "displayName": "Elara",
  "description": "An elegant, curious orange fox researcher with a cream scarf and a dark navy jacket.",
  "spriteVersionNumber": 2,
  "spritesheetPath": "spritesheet.webp"
}
```

**There is no licence field. There is no author field. There is no attribution field.**

- The pet page: no licence shown.
- The `pet.json`: no licence, no author.
- OpenPets' own submission rules require licences to be *"noted"* for licensed/CC0 art — this pet notes nothing.
- OpenPets the platform is MIT. **That covers the app, not this spritesheet.**

**Verdict: Elara is unlicensed-in-practice. There is no licence to comply with because none was declared.** That is not the same as "free to use" — it means you have no grant of rights.

## What that means in practice

| Situation | Use Elara? |
|---|---|
| Personal/unmonetised videos | Low risk in practice, but still unresolved |
| Monetised videos | ❌ Do not, until cleared |
| Ads or sponsored content | ❌ Do not |
| Paired with a claim of ownership | ❌ Never |

## Three ways to resolve, in order of cost

1. **Ask.** OpenPets has a submission/community channel and a Pet Studio profile system. Message the creator or OpenPets directly, state that you use Elara as a recurring mascot in monetised educational videos, and ask for written permission. Keep the reply in `data/asset_licences.csv`. This is usually free and takes one message.
2. **Redraw.** The sprite format is open and documented — 9 animation rows, up to 8 frames, WebP spritesheet. A fox redrawn in your own engraved/paper idiom would match your channel *better* than a pixel-art desktop pet does, and it removes the dependency permanently.
3. **Replace with a generated mascot** in the same style as your illustrations. Zero rights exposure, but loses the ready-made animation states.

## One thing worth noticing

Elara is simultaneously **your best anti-static device** (a small element that keeps the frame alive — exactly the fix in `BUILD-CHECKS.md` §8) **and your only third-party art asset** in an otherwise fully-owned frame. As your channel grows, that asymmetry gets more expensive, not less. Decide it now, while it is one email or one afternoon of drawing.
