# WW1 LONG-FORM v2 — PRODUCTION BIBLE (Claude → arena) · 2026-12-14
Self-contained. 16:9, 1920×1080, 30 fps, plates ≥3840×2160. Curiosity Explained, Hinglish, female narrator.

## 0. Status — read first
- Script **v2.5 is a PROPOSAL** (file script-v2.5-proposed.txt). User approves it, then records. Do not record/build from v2.3.
- All times below are **ESTIMATES** (word count at 2.35 words/s). After the VO: `python build_sheet.py words.json` → real times, then re-run motion.py. Real audio always wins.
- VO untouched. User publishes. Drive stays private. Every on-screen block = one spoken phrase span. SNAP = hard cut.

## 1. Decisions for the user (honest flags)
1. **Runtime ≈ 7:40** (969 words), not 8:30–9:00. It reaches 8:54 only at 2.0 words/s. Recommendation: accept 7:20–8:10, do not pad.
2. **v2.3 error fixed:** Belgium was invaded on **4 August**, not 3. Old VO and the "3 Aug → France + Belgium" label were wrong.
3. **Added:** Russia mobilisation (30 July) and "France, Russia ka saathi". Without them the chain has holes.
4. **Changed:** invented generals' quote removed; 13 lakh now "fauji aur mazdoor dono"; navy line no longer says "England jitni badi"; "poori generation" softened; hook says "aage" not "end mein" (textbook payoff is in CH4); Battisti is the documented nationalism case.
5. 1914 borders come from aourednik/historical-basemaps (**GPL-3.0**, approximate borders). Credit it in the description; if the user is not comfortable, swap the source.
6. World and India maps are **coastline-only on purpose** — no border lines, so no boundary-depiction problem for an India audience.

## 2. Look
- Paper warm ivory #F1E7CE · ink sepia #3A2818 · charcoal #221E1B · rust #A4472B (emphasis, arrows) · teal #1F6F6B (Britain arrow, water).
- Country washes: Germany ochre-red · Austria-Hungary amber · Russia dusty blue-grey · France faded blue · Britain grey-gold · Serbia green · Belgium brick.
- Type: Anton (headline/date) · EB Garamond (maps, sources) · Caveat (hand notes). All OFL.
- Art: fine engraved ink + dimensional watercolour. Two registers: sepia evidence spine; photo-collage caricature ONLY for the sandwich gag (max one more, for a leader's ego). No generated text in any image. Faceless plates + public-domain archival heads for real people.
- Tone: no jokes about the dead, assassination, Battisti, CH5 or Amritsar. Humour only: sandwich, textbook, train/diplomats.

## 3. Motion grammar
- **Depth (2.5D):** background 0.85 · plate 1.0 · subject 1.25 · foreground 1.6 with 4–8 px blur. Push max 1.5×.
- **Contact shadow** on every card/sprite: offset 8/12 px, blur 9, ~30%.
- **Camera by meaning:** push = a decision tightening · pull-out = consequences · truck = movement/time · drift = memory · stillness = death/aftermath. No two neighbouring beats with the same move.
- **Easing:** moves in-out quart; entries out quart ≤0.8 s; no bounce except the sandwich. Stamp/seal: scale 1.35→1.00 in 5 frames + 8 px shake 0.18 s.
- **Transitions:** dissolve 0.32–0.36 s smoothstep (default) · HARD CUT on payoff words · zoom-through 0.40–0.45 s for map↔place · ink wipe 0.50 s only at chapter seams. Zoom-through and wipes are my proposal beyond the approved dissolve; keep them inside VO pauses. Never move audio.
- **Persistent layers:** vignette + 4.5% grain everywhere. Timeline rail (y=950) and date card (top-left) in CH1–CH3, fade out for CH4; CH5 shows only a small year 1914→1918.
- **Safe zones:** text ≥90 px from edges; captions ≤2 lines at y≈860 above the rail; last 20 s keep the end-screen area (right 40%) clean.

## 4. Sound (stem under VO; VO itself never processed)
Motifs: clock tick = time pressure (hook, CH2) · seal thud = declaration · two dry knocks = the shots (no gunfire) · silence = deaths · ship horn = India. Bed very low, ducked; drop to room tone at B "Do goli", CH5 opening and Amritsar. Use only licensed/CC0 audio and log each file.

## 5. Beat by beat (73 beats)

### HOOK

**B01** · 0:00.0–0:01.5
VO: Europe ki garmi.
- Picture: P01 engraved clock face; A10 hour+minute hands separate; warm light sweep L→R; dust
- Motion: push 1.00→1.08; both hands racing to XI; 3f motion blur on hands
- In: cold open (frame 1 is already moving) · SFX: clock tick, accelerating

**B02** · 0:01.5–0:03.5 · TEXT: **28 June 1914**
VO: Sadak par ek gaadi.
- Picture: P02 Sarajevo Appel Quay, engraved; car sprite (depth 1.25) + crowd silhouettes (1.6, soft blur) + buildings (0.85)
- Motion: truck right with the car, ease-in-out; wheels blur
- In: zoom-through from clock centre 0.40s · SFX: engine putter

**B03** · 0:03.5–0:05.4 · TEXT: **Ek galat mod.**
VO: Aur ek galat mod.
- Picture: same plate; rust ink line draws the car's turn on the cobbles; car rotates into side street
- Motion: snap punch 1.08→1.18 in 6f, then hold
- In: none (same scene) · SFX: ink scratch + one low thud

**B04** · 0:05.4–0:09.5
VO: Us din jo hua — usne poori duniya badal di.
- Picture: M_base atlas: ink spreads from a red pin at Sarajevo across Europe
- Motion: inverse zoom: street → pin → whole Europe, 1.2s power4
- In: inverse zoom-through 0.45s · SFX: paper rumble rising

**B05** · 0:09.5–0:13.4 · TEXT: **Nahi.**
VO: Aapko lagta hai bas ek ladai thi? Nahi.
- Picture: old textbook page plate P03 (blank ruled lines, no text); rust cross stroke
- Motion: slow push; on 'Nahi' the page tears in two
- In: dissolve 0.32s · SFX: paper rip ON 'Nahi'

**B06** · 0:13.4–0:19.6 · TEXT: **Time-table · Promise · Do goli**
VO: Yeh kahani hai ek time-table ki, ek promise ki, aur do goli ki.
- Picture: three wax-seal cards: clock (A10), handshake silhouette, two brass casings
- Motion: each card slams on its own noun (scale 1.35→1.00, 5f) with contact shadow
- In: hard cut · SFX: stamp x3 on the nouns

**B07** · 0:19.6–0:28.6
VO: Main aapko batati hoon — shuru se. Aur haan — jo aapki textbook ne likha, woh bhi main aage hawa uda dungi.
- Picture: cards slide to a corner; textbook half-page returns and flutters away off-frame
- Motion: drift + paper flutter with rotation
- In: hard cut · SFX: page flutter

### CH1 · Sarajevo

**B08** · 0:30.2–0:35.8 · TEXT: **Franz Ferdinand | Uttaradhikari**
VO: Franz Ferdinand. Austria-Hungary ka ghoshit uttaradhikari — yaani raja banne wala tha.
- Picture: chapter card A08 (1s, over silence before speech); PD portrait FF in torn photo card; map pin Vienna; wax seal Austria-Hungary
- Motion: card drops with -3° settle; push 1.0→1.06
- In: ink wipe 0.50s (chapter seam, in pause) · SFX: soft paper slap

**B09** · 0:35.8–0:38.2 · TEXT: **Sophie**
VO: Saath thi unki biwi Sophie.
- Picture: PD portrait Sophie slides beside him
- Motion: second card enters from right; both parallax 1.0/1.25
- In: none · SFX: paper slide

**B10** · 0:38.2–0:47.8 · TEXT: **28 June · Vidovdan**
VO: Woh dono Sarajevo gaye — ek army inspection ke liye — aur woh bhi Vidovdan ke din, jo Serbs ke liye bahut khaas tha.
- Picture: M_balkans: rail route Vienna→Sarajevo draws; calendar leaf P04 shows date
- Motion: camera follows the drawing nib (truck), ends pushing on Sarajevo
- In: zoom-through 0.40s · SFX: pen scratch, train far off

**B11** · 0:47.8–0:54.1 · TEXT: **Franz Joseph · 83**
VO: Upar baitha tha ek purana emperor — Franz Joseph. 83 saal ka. Thaka hua.
- Picture: PD portrait FJ, tall oval frame; candle light flicker; papers on desk (foreground, blurred)
- Motion: very slow push + 0.3° tilt (tired)
- In: dissolve 0.32s · SFX: clock tick, slow

**B12** · 0:54.1–0:57.6
VO: Aur phir? Ek group ne plan banaya.
- Picture: P05 cellar table, faceless silhouettes, lamp; city map on table
- Motion: dolly-in over shoulders (foreground 1.6)
- In: dissolve 0.32s · SFX: match strike

**B13** · 0:57.6–1:01.7 · TEXT: **Black Hand**
VO: Peeche ek secret society ki madad thi — 'Black Hand'.
- Picture: a gloved-hand silhouette stamps a black seal on the map
- Motion: stamp slam + ink splat mask
- In: none · SFX: heavy stamp

**B14** · 1:01.7–1:10.9 · TEXT: **Young Bosnia ← ? → Black Hand**
VO: Par Princip khud Young Bosnia ka tha, aur aaj bhi itihaaskar debate karte hain ki yeh plan asal mein kiska tha.
- Picture: PD photo/faceless card Princip; two rust strings to two tags; question mark drawn in ink
- Motion: evidence-board truck left→right
- In: hard cut · SFX: string twang

**B15** · 1:10.9–1:13.2 · TEXT: **Fail.**
VO: Pehla bomb fail ho gaya.
- Picture: P06 street: cartoon-strip panel 1 of 2: small dud puff BEHIND the car (no injuries shown)
- Motion: quick whip pan, panel shake 4f
- In: whip pan 0.20s · SFX: dull pop

**B16** · 1:13.2–1:16.5 · TEXT: **Galat mod**
VO: Phir gaadi ne ek galat mod liya.
- Picture: overhead street diagram A11: planned route dotted, actual route solid rust branching wrong
- Motion: top-down; route draws; camera rotates 8° with the turn
- In: zoom-through 0.40s · SFX: brake squeal soft

**B17** · 1:16.5–1:21.4
VO: Gaadi ruki — bilkul us mod par jahan Gavrilo Princip khada tha.
- Picture: P07 corner by shopfront (no signage text), stalled car; lone silhouette steps into light
- Motion: everything freezes (stillness); push 1.0→1.12 over the line
- In: dissolve 0.32s · SFX: engine dies → silence

**B18** · 1:21.4–1:22.5 · TEXT: **Do goli.**
VO: Do goli.
- Picture: black frame, two ink blots land one after the other; NO gun, NO bodies
- Motion: no camera move
- In: HARD CUT · SFX: two dry knocks, not gunfire

**B19** · 1:22.5–1:25.3 · TEXT: **28 June 1914**
VO: Ferdinand aur Sophie dono chal base.
- Picture: the two photo cards, side by side, lose colour; thin black ribbon draws across
- Motion: slow pull-out; silence
- In: dissolve 0.36s · SFX: room tone only

**B20** · 1:25.3–1:31.5 · TEXT: **Sandwich?**
VO: Yahan ek famous kahani milti hai — ki Princip us waqt sandwich kha raha tha.
- Picture: ego-collage register: huge paper-cutout sandwich rises with a halo of rays
- Motion: sandwich rotates in 3D (card flip), bouncy settle — the ONE cartoon gag
- In: hard cut · SFX: cheap fanfare, 1s

**B21** · 1:31.5–1:37.5 · TEXT: **MYTH · 2001 ke ek novel se**
VO: Yeh bilkul jhooth hai. Sandwich wali baat kisi asli record mein nahi milti.
- Picture: big rust X / 'MYTH' stamp; small honest source card: Smithsonian, Mike Dash
- Motion: stamp slam, sandwich tilts
- In: HARD CUT on 'jhooth' · SFX: stamp

**B22** · 1:37.5–1:41.2
VO: Ek bechare sandwich ko badnaam kar diya gaya.
- Picture: lonely sandwich on a tiny stool under a spotlight
- Motion: slow sad push; deadpan hold 0.5s
- In: none · SFX: single violin pluck

### CH2 · Mobilization ghadi

**B23** · 1:42.8–1:45.6 · TEXT: **CH 2 · Ghadi**
VO: Ab gussa Austria-Hungary ka tha.
- Picture: M_europe: AH wash floods amber from Vienna; chapter card 2
- Motion: map push toward Vienna
- In: HARD CUT (SNAP from sandwich, per script) · SFX: drum hit

**B24** · 1:45.6–1:53.5 · TEXT: **23 July · Ultimatum**
VO: 23 July ko Serbia ko ek aisa ultimatum bheja gaya jo koi poora maan hi nahi sakta tha.
- Picture: sealed letter P08 travels Vienna→Belgrade along dotted line; unfolds (blank ruled lines)
- Motion: camera rides the letter; unfold in 3 hinge steps
- In: dissolve 0.32s · SFX: wax crack

**B25** · 1:53.5–1:57.6 · TEXT: **Zyaadatar ✓ · Sab nahi**
VO: Serbia ne zyaadatar baatein maan li, par sab nahi.
- Picture: checklist of 10 ticks-boxes, no words; most tick green-ink, last ones stay empty
- Motion: ticks pop one by one 3f apart
- In: hard cut · SFX: pen ticks

**B26** · 1:57.6–2:02.5 · TEXT: **28 Jul · Austria → Serbia**
VO: 28 July ko Austria ne Serbia pe yudh ghoshit kar diya.
- Picture: map: arrow AH→Serbia; Serbia wash darkens; wax seal lands; rail marker → 28 Jul
- Motion: arrow draws 0.8s; 4px map shake on landing
- In: dissolve 0.32s · SFX: seal thud

**B27** · 2:02.5–2:06.6 · TEXT: **Mobilization**
VO: Aur yahan se shuru hota hai asli khel — mobilization.
- Picture: title word card over engraved rail yard P09 (3 depth layers)
- Motion: push through foreground signal posts (1.6)
- In: zoom-through 0.45s · SFX: steam hiss

**B28** · 2:06.6–2:13.3 · TEXT: **Fauj · Train · Border**
VO: Mobilization matlab: fauj taiyaar, trains bhari, border pe bheji. Sunne mein simple. Hai nahi.
- Picture: three icon cards: helmet rack, loaded wagon, border post — then they jam
- Motion: cards pop on each phrase; on 'Hai nahi' all tilt and collide
- In: hard cut · SFX: 3 clicks, then clunk

**B29** · 2:13.3–2:17.0 · TEXT: **Time-table**
VO: Kyunki 1914 ki railways ek time-table thi.
- Picture: ledger page P10 becomes a grid; rail lines grow along grid rows
- Motion: top-down, grid draws L→R
- In: dissolve 0.32s · SFX: pencil, ticking

**B30** · 2:17.0–2:21.9 · TEXT: **Rukna = bahut mushkil**
VO: Yeh plans aise the ki rukna bahut mushkil ho gaya tha.
- Picture: side view engraved train (layers: sky 0.85, train 1.25, poles 1.6); brake lever that does not move
- Motion: long lateral truck, poles whip past (parallax)
- In: hard cut · SFX: train rhythm up

**B31** · 2:21.9–2:26.4
VO: Agar aap ruke aur dushman nahi ruka — aap haar gaye.
- Picture: split screen: two trains; one halts, the other keeps going and fills frame
- Motion: split wipes, right side pushes left side out
- In: hard cut · SFX: rhythm on one side only

**B32** · 2:26.4–2:31.3 · TEXT: **Train nikal chuki**
VO: Toh generals ke liye baat saaf thi — train nikal chuki hai.
- Picture: PD portrait Moltke; behind him arrows keep crawling on map
- Motion: he stays still, map moves (visual irony)
- In: dissolve 0.32s · SFX: departure whistle

**B33** · 2:31.3–2:38.4
VO: Ab diplomats side mein the — orders ek baar jaari hue, toh wapas lena bahut mushkil tha.
- Picture: telegraph desk P11, papers pile; top-hat silhouettes pushed to frame edge
- Motion: slow slide of diplomats out of the light
- In: dissolve 0.32s · SFX: telegraph taps

**B34** · 2:38.4–2:44.6 · TEXT: **30 Jul · Russia mobilize**
VO: 30 July ko Russia ne bhi apni fauj mobilize karne ka hukm de diya.
- Picture: map: Russia dusty-blue wash + slow broad arrows creeping west; rail → 30 Jul
- Motion: arrows creep (slow = vast army); pull-out to reveal size
- In: zoom-out 0.45s · SFX: low brass swell

**B35** · 2:44.6–2:54.7
VO: July Crisis mein ek mahina laga. Par Europe ki har country ek ghadi ke saamne khadi thi. Aur ghadi kabhi ruki nahi.
- Picture: hero clock returns; six country seals arranged round the dial; hand sweeps past each
- Motion: orbit-like 2.5D: seals 1.25, dial 1.0; hand hits XII on last word
- In: zoom-through 0.45s · SFX: tick… tick… BONG

### CH3 · Vaadon ki chain

**B36** · 2:56.3–3:00.9 · TEXT: **Alliance = dosti nahi**
VO: Alliances. Shabd sun ke lagta hai dosti hai. Nahi.
- Picture: chapter card 3; two paper figures shaking hands; handshake turns into a clasped chain link
- Motion: push; hands lock on 'Nahi'
- In: ink wipe 0.50s (chapter seam) · SFX: chain clink

**B37** · 3:00.9–3:08.4 · TEXT: **Vaada — ladne ka**
VO: Alliances mein kuch aise wade the — ki main tumhare liye ladunga, chahe mujhe kyun na ladna pade.
- Picture: five country seals in a row linked by chain links, drawn one by one
- Motion: truck along the chain
- In: dissolve 0.32s · SFX: clink x5

**B38** · 3:08.4–3:12.0
VO: Aur yeh promises ab ek chain ban gaye.
- Picture: chain becomes engraved dominoes each topped by a seal (our redraw of the friendship-chain idea)
- Motion: low-angle dolly along dominoes; first one starts to tilt
- In: hard cut · SFX: wooden creak

**B39** · 3:12.0–3:16.1 · TEXT: **1 Aug · Germany → Russia**
VO: 1 August: Germany ne Russia pe yudh ghoshit kiya.
- Picture: map M_europe + arrow Germany→Russia; seal; rail marker → 1 Aug; domino 1 falls (inset)
- Motion: arrow 0.7s, shake, wash darkens
- In: HARD CUT · SFX: domino + seal

**B40** · 3:16.1–3:21.3 · TEXT: **Russia = Serbia ka bada bhai**
VO: Russia, Serbia ka bada bhai tha. France, Russia ka saathi tha.
- Picture: seals Russia–Serbia joined, then Russia–France joined by dotted lines
- Motion: dotted lines draw; gentle push
- In: dissolve 0.32s · SFX: soft link

**B41** · 3:21.3–3:25.4 · TEXT: **3 Aug · Germany → France**
VO: 3 August: Germany ne France pe yudh ghoshit kiya.
- Picture: arrow Germany→France; France wash darkens; rail → 3 Aug
- Motion: arrow + seal; push west
- In: HARD CUT · SFX: domino + seal

**B42** · 3:25.4–3:30.3 · TEXT: **4 Aug · Belgium · Schlieffen Plan**
VO: Agle din subah, 4 August — German fauj Belgium mein ghus gayi.
- Picture: zoom into Belgium; wide Schlieffen arc sweeps THROUGH Belgium toward Paris
- Motion: camera chases arrow head; 12° map tilt (3D card)
- In: zoom-through 0.40s · SFX: marching swell

**B43** · 3:30.3–3:38.6 · TEXT: **1839 · Belgium ki guarantee**
VO: Belgium ke peeche tha 1839 ka Treaty of London — jisme Britain ne Belgium ki neutrality ki guarantee di thi.
- Picture: yellowed treaty sheet P12 with seals slides under the Belgium shape
- Motion: treaty rises from below (depth 1.25), dust puff
- In: dissolve 0.32s · SFX: old paper

**B44** · 3:38.6–3:44.0 · TEXT: **4 Aug · Britain → Germany**
VO: Aur usi din, 4 August: Britain ne Germany pe yudh ghoshit kiya.
- Picture: Britain grey-gold wash; arrow across the sea; 4th domino
- Motion: pull out to full Europe; all washes now visible
- In: HARD CUT · SFX: bong + domino

**B45** · 3:44.0–3:50.8 · TEXT: **Chaar din.**
VO: Chaar din. Ek gali se shuru hui chingari... poori Europe jala rahi thi.
- Picture: tiny red dot at Sarajevo burns outward as a paper-burn mask across the map
- Motion: pin → full map; burn edge glows
- In: none (same map) · SFX: fire crackle

**B46** · 3:50.8–3:57.9 · TEXT: **Promise nibhana hai?**
VO: Us hafte 'yeh sahi hai kya?' peeche reh gaya. Aage tha — 'promise nibhana hai kya?'
- Picture: fallen domino row, silence; one seal rolls and stops
- Motion: slow pull, stillness before chapter
- In: dissolve 0.36s · SFX: coin roll, stop

### CH4 · Eendhan (M.A.I.N.)

**B47** · 3:59.5–4:07.5 · TEXT: **M · A · I · N**
VO: Toh sach mein kaaran kya tha? Textbook bolta hai — Militarism, Alliances, Imperialism, Nationalism. Exam ke liye perfect.
- Picture: chapter card 4; four giant letters M A I N as rubber stamps on exam paper
- Motion: letters stamp on each word; on 'perfect' a tick
- In: ink wipe 0.50s · SFX: stamp x4, school bell

**B48** · 4:07.5–4:14.9 · TEXT: **M.A.I.N. = fuel, answer nahi**
VO: Sach ke liye? Yeh chaar cheezein kaaran nahi thi. Yeh FUEL thi. Machine alag thi.
- Picture: letters flip into four brass gauges (A12 + needles) feeding one machine of gears
- Motion: card flip 3D; needles rise
- In: hard cut · SFX: gauge hiss

**B49** · 4:14.9–4:20.0 · TEXT: **Militarism — fauj ka race**
VO: Militarism. Europe ke mulk har saal fauj badhaye ja rahe the.
- Picture: rows of small soldier silhouettes multiplying on a parade ground; gauge 1 inset
- Motion: pull-back reveals more rows (count never ends)
- In: dissolve 0.32s · SFX: boots, growing

**B50** · 4:20.0–4:27.5 · TEXT: **Britain 29 · Germany 17**
VO: Germany, England ki navy ko takkar dene ke liye jahaaz bana raha tha — par peeche hi raha.
- Picture: two shipyard rows; A13 bar card 29 vs 17 dreadnoughts + battlecruisers (Aug 1914)
- Motion: bars grow together, Britain's keeps going
- In: hard cut · SFX: riveting

**B51** · 4:27.5–4:37.3
VO: Naye guns, naye ships, naye plans. Jab sab ke paas loaded gun ho... toh ek chingari ka intezaar hota hai.
- Picture: three cards, then a match head held near a fuse in a dark frame
- Motion: cards on beats; then extreme slow push on match; hold
- In: hard cut · SFX: match hiss, cut to silence

**B52** · 4:37.3–4:44.2 · TEXT: **Imperialism — duniya ka race**
VO: Imperialism. Europe ke mulk poori duniya par raaj kar rahe the — Africa se Asia tak.
- Picture: M_world (coastlines only, NO borders) with empire-colour dots and seals
- Motion: globe-like pan Europe→Africa→Asia
- In: dissolve 0.32s · SFX: ship horn

**B53** · 4:44.2–4:56.3 · TEXT: **India — yaad rakhna**
VO: Aur jab ghar mein jagah khatam... toh bahar ladai shuru hoti hai. India bhi usi system ka hissa tha. Yeh baat end mein yaad rakhna.
- Picture: dots jostle; ship route to India glows; small knot ties on that route
- Motion: push to India coast; knot = visual bookmark
- In: none (same map) · SFX: rope knot creak

**B54** · 4:56.3–5:07.3 · TEXT: **Nationalism — pehchaan ka race**
VO: Aur nationalism. Yeh chapter nahi tha. Log apni pehchaan badal rahe the — school mein nayi zabaan, ghar pe naya jhanda, sadak pe nayi fauj.
- Picture: three engraved vignettes: school slate, a plain flag raised at a window, marching street
- Motion: one per phrase, lateral slide like a triptych
- In: dissolve 0.32s · SFX: chalk, cloth, boots

**B55** · 5:07.3–5:13.7 · TEXT: **Cesare Battisti**
VO: Ek case lo: Cesare Battisti. Austria ki parliament ka member — par dil se Italian.
- Picture: Vienna parliament engraving + PD portrait Battisti; two seals: Austria / Italy
- Motion: he sits between; light shifts from amber to green
- In: dissolve 0.36s · SFX: quiet

**B56** · 5:13.7–5:24.4 · TEXT: **1915 · 1916**
VO: Jab Italy jung mein utra, usne Italy ki vardi pehen li. 1916 mein pakda gaya, aur Austria ne gaddaar maan kar phaansi de di.
- Picture: alpine cap on a table; mountain plate; then the parliament chair, EMPTY. NO execution imagery (archive photos of it exist: do not use)
- Motion: slow push on empty chair
- In: dissolve 0.36s · SFX: wind

**B57** · 5:24.4–5:31.1 · TEXT: **Ek aadmi, do jhande**
VO: Ek aadmi, do jhande. Yeh forces kitaabon mein band nahi thi. Yeh zinda thi.
- Picture: two flags of plain colour cross their shadows over a crowd
- Motion: pull-out from chair to crowd
- In: hard cut · SFX: heartbeat x2

**B58** · 5:31.1–5:46.4 · TEXT: **Galat mod + Time-table + Promise**
VO: Toh haan — M.A.I.N. exam ka answer hai. Asli answer? Ek galat mod. Ek time-table. Ek promise. Aur yeh chaar fuel jo machine ko jala rahe the.
- Picture: MAIN paper flutters off; car turn, clock, chain reassemble into the machine; four gauges feed it
- Motion: three recalls hard-cut on each phrase, then gears start
- In: hard cut · SFX: 3 callbacks then machine

### CH5 · Asli duniya

**B59** · 5:48.0–5:55.1 · TEXT: **1.5–2 crore**
VO: Phir kya hua? Chaar saal. Dedh se do crore log — fauji aur civilian dono — khatam.
- Picture: chapter card 5; field of small ink strokes (tally) filling the whole frame; no bodies
- Motion: strokes accumulate; very slow pull-out; NO jokes in this block
- In: ink wipe 0.60s · SFX: wind only

**B60** · 5:55.1–5:58.8 · TEXT: **Char samrajya khatam**
VO: Char samrajya khatam — German, Austro-Hungarian, Ottoman, Russian.
- Picture: four empire washes drain to blank paper one by one
- Motion: hold map; wash dissolves on each name
- In: dissolve 0.36s · SFX: low drum x4

**B61** · 5:58.8–6:02.0 · TEXT: **Naya naksha**
VO: Europe ka naksha phir se banaya gaya.
- Picture: borders erase and redraw (use a 1920 layer if added; else scissors cut and re-paste paper pieces)
- Motion: torn-paper pieces slide apart
- In: none · SFX: scissors

**B62** · 6:02.0–6:06.1
VO: Aur ek poori generation ke lakhon jawan maare gaye.
- Picture: village street, doors closed, coats on pegs
- Motion: slow dolly past empty doorways
- In: dissolve 0.36s · SFX: church bell far

**B63** · 6:06.1–6:13.9 · TEXT: **Ghar aur kaam badal gaye**
VO: Aur jo bache, unki zindagi badal gayi. Bahut saari auratein ab factories mein kaam kar rahi thi.
- Picture: munitions factory engraving (3 layers), women at benches
- Motion: truck along bench; sparks foreground
- In: dissolve 0.32s · SFX: factory rhythm

**B64** · 6:13.9–6:21.1
VO: Puri ek generation ke kai ghar khaali the. Duniya waisi nahi rahi jo 1914 mein thi.
- Picture: table set for four, two chairs empty
- Motion: push in, hold
- In: dissolve 0.36s · SFX: clock, single

**B65** · 6:21.1–6:28.9 · TEXT: **India ka turn · 13 lakh+**
VO: Aur India? India ne is ladai mein 13 lakh se zyada log bheje — fauji aur mazdoor dono.
- Picture: knot from CH4 returns and unties into ship routes: Bombay/Karachi → Marseilles, Basra, East Africa (coastlines only)
- Motion: three routes draw; counter counts to 13 lakh+
- In: zoom-through 0.45s · SFX: ship horn, harbour

**B66** · 6:28.9–6:33.4
VO: Wapas aaye toh waisa India nahi mila jise chhoda tha.
- Picture: returning silhouettes on a dock, kit bags, evening
- Motion: parallax: ship 0.85, men 1.25, ropes 1.6
- In: dissolve 0.36s · SFX: gulls

**B67** · 6:33.4–6:40.0 · TEXT: **Amritsar · 1919**
VO: Kuch saal baad Amritsar hua — aur phir azadi ki ladai ne ek nayi raftaar pakdi.
- Picture: calendar leaf 13 April 1919; narrow walled passage, empty, dusk. NO violence depicted
- Motion: slow push down passage, then light opens
- In: dissolve 0.36s · SFX: silence, then one tanpura note

**B68** · 6:40.0–6:47.0
VO: 1914 ki goli Europe mein chali thi... par uski goonj yahan bhi sunayi di.
- Picture: ripple ring travels from Sarajevo pin to India on the world map
- Motion: single ripple, camera follows
- In: dissolve 0.32s · SFX: echo of the first knock

**B69** · 6:47.0–6:51.7
VO: Aur Ferdinand aur Sophie ke bachche? Unke teen bachche the.
- Picture: PD family photo if available, else three small empty chairs
- Motion: very slow push
- In: dissolve 0.36s · SFX: room tone

**B70** · 6:51.7–7:05.5 · TEXT: **von Hohenberg**
VO: Unhone apna sab kho diya — na maa, na baap, na woh rajya jiska woh hissa the. Unka naam — von Hohenberg. Yeh kahani sirf generals ki nahi hai. Ghar ki hai.
- Picture: name card A14 'von Hohenberg' written in ink; family silhouette on a doorway
- Motion: name writes on in sync; hold 1s
- In: hard cut · SFX: pen on paper

### CLOSE

**B71** · 7:07.1–7:17.0 · TEXT: **Ek galat mod.**
VO: Toh agli baar jab koi kahe 'war ek din mein shuru hota hai' — bata dena. Ek galat mod se shuru hota hai.
- Picture: the hook's car and turn line, redrawn (loop closes)
- Motion: same move as beat 3, reversed to start
- In: ink wipe 0.50s · SFX: thud callback

**B72** · 7:17.0–7:28.2 · TEXT: **Sahi mod leta... toh?**
VO: Aap batao — agar woh driver sahi mod leta... kya yeh ladai ruk jaati? Ya Europe koi aur rasta dhoond leta? Comment mein batao.
- Picture: fork road: two drawn routes, one solid, one dotted fading into fog
- Motion: camera hesitates left then right
- In: dissolve 0.32s · SFX: tick

**B73** · 7:28.2–7:37.9
VO: Aur agar yeh kahaniyan pasand hain — subscribe kar dena. Main har hafte ek nayi kahani laati hoon. Milte hain agli baar.
- Picture: fork road holds; green-screen sub sprite blended on a signpost; right 40% and lower area kept clean for YouTube end screen
- Motion: gentle drift; end-screen zone static
- In: none · SFX: ding on click

## 6. Frame 1, thumbnail, titles
- Frame 1 = clips/B01 (clock, hands already moving). 
- Thumbnail A (draft PNG in pack): Europe + clock + "EK GALAT MOD." B: vintage car at a forked road, rust line taking the wrong branch, "GALAT MOD." User picks.
- Titles (options, user picks): "Ek galat mod, aur 4 saal ki jung" · "World War 1: ek driver ki galti thi?" · "Textbook ne WW1 ka poora sach nahi bataya".
- Chapters for description (re-time after VO): Ek galat mod · Sarajevo · Mobilization ki ghadi · Vaadon ki chain · Textbook ka jawab · Asli duniya · Aapka sawaal.

## 7. What I made vs what arena makes
**Made (in ww1-pack.zip):** 1914 Europe layers (paper, linework, 7 country washes, labels, city pins), coastline world + Indian Ocean maps, arrow route coordinates, 7 nation seals + Black Hand seal, stamps, 8 date cards, 5 chapter cards, name/source cards, dreadnought bar card, timeline rail + marker, clock face + hands, 4 gauges + needle, ink-wipe and paper-burn mattes, grain, vignette, motion.py (easing, camera, transitions, arrows) and 3 rendered shots: clock, 1–4 August chain (~32 s), India routes.
Story-row names → files: M_base/M_europe/M_balkans = maps/eu_* · M_world = maps/world_coast · A08 = ui/chapter_* · A10 = ui/clock_* · A12 = ui/gauge_* · A13 = ui/bars_dreadnought · A14 = ui/name_hohenberg. A11 (street diagram) is arena's.

**Arena makes — plates.** Prefix every prompt: "fine engraved ink and layered watercolour on warm ivory paper, sepia with muted rust and teal, 16:9, 3840x2160, separate foreground / subject / background, no text, no letters, no logos". Negative: faces of real people, gore, weapons firing, skulls, modern objects.
- P02 Sarajevo riverside street 1914, open vintage car (separate sprite, separate wheels), crowd silhouettes.
- P03 old textbook page with blank ruled lines, torn-ready. P04 blank calendar leaf. P05 cellar table, lamp, faceless conspirators seen from behind.
- P06 comic panel: small dust puff behind a car, nobody hurt. P07 quiet street corner, stalled car, one silhouette.
- A11 top-down street diagram, two branches. P08 sealed diplomatic letter, three fold states. P09 rail yard, 3 depth layers. P10 blank ledger grid. Side-view troop train + signal poles.
- P11 telegraph desk, paper pile. P12 aged treaty sheet with wax seals. Dominoes (engraved, blank tops for seal overlay). Treasury of small props: helmet rack, wagon, border post, brass casings, chain links, match and fuse.
- CH4: parade ground rows, two shipyards, school slate, window with plain flag, marching street, Vienna parliament, alpine cap on table, empty chair.
- CH5: tally-stroke field, village street with coats, munitions factory with women at benches (3 layers), table for four with two empty chairs, evening dock with returning men (backs), empty walled passage at dusk, forked road into fog.
- Portraits (public-domain only, record file page + licence): Franz Ferdinand, Sophie, Franz Joseph, Princip, Moltke, Battisti (portrait, never the execution photos), family photo.

**Arena skills (use where they help, none is mandatory):** anidoodle = main ink-and-wash plates and the sandwich/stick-free comic panels · cinematic-skill = evidence-board camera for the Princip/Black Hand beat and the CH4 recap · algorithmic-art = tally strokes, ink spread. Skip stick-scene, anatomy, huashu-art-motion and chalkboard styles for this video: they break the paper identity.

## 8. Build order
1. User approves v2.5 → records VO. 2. Arena: word timestamps (faster-whisper) → words.json → `python build_sheet.py words.json`; check any "CHECK BY HAND" line.
3. Arena generates plates + portraits (meanwhile, before VO is fine). 4. Run fetch.sh, build_assets.py, `python motion.py all`.
5. Compose beats chapter by chapter (reelforge or ffmpeg), one chunk per chapter, low-res review each. 6. Add SFX stem, VO untouched. 7. QC. 8. Private draft → user.

## 9. QC gates
Every text block on its spoken span (check ≥16 samples) · payoff beats hard-cut · all maps labelled where borders show · no text inside generated art · last word not clipped, 4 s tail · VO audio checksum unchanged · no gore/execution imagery · end screen zone clear · licences logged.

## 10. Claim sheet (status 2026-12-14)
| ID | Claim | Verdict | Source |
|---|---|---|---|
|C6|Sandwich story is a myth, traced to a 2001 novel|VERIFIED, 2 sources|smithsonianmag.com/history/gavrilo-princips-sandwich-79480741 ; historytoday.com/archive/history-matters/gavrilo-princip-sarajevos-elusive-assassin|
|C11b|Belgium invaded 4 Aug (v2.3 wrong)|VERIFIED|ww1.nam.ac.uk/timeline|
|new|Russia ordered mobilisation 30 July|VERIFIED (full mobilisation often dated 31 July)|iwm.org.uk/history/first-world-war/outbreak|
|C12b|29 British vs 17 German dreadnoughts+battlecruisers, Aug 1914|VERIFIED|encyclopedia.1914-1918-online.net/article/dreadnought-hms/|
|C12c|Colonial rivalry framing; India part of the empire|OK as general framing, not separately searched|—|
|C13b|Battisti: Austrian MP, joined Italian army 1915, executed 12 July 1916|VERIFIED|encyclopedia.1914-1918-online.net/article/battisti-cesare/|
|C15b|Women moved into munitions/factory work in large numbers|VERIFIED (strongest evidence is British; many lost jobs after)|iwm.org.uk/history/first-world-war/home-front/12-things-you-didn%E2%80%99t-know-about-women|
|C15c|~1.3 million+ from undivided India, combatants AND non-combatants|VERIFIED with wording fix|gov.uk/government/news/india-and-uk-commemorate-fallen-soldiers-in-world-war-1|
|C15d|Amritsar, 13 April 1919|Standard fact, not re-searched today|—|
Other IDs (C1–C5, C7–C11, C14, C16) keep the verdicts already recorded in the v2.3 script; I did not re-check them.
