#!/usr/bin/env python3
"""
CONTENT SEA GENERATOR
Turns seeds x lenses into a scored concept pool.

Usage:
  python3 generate.py                      # 40 concepts, mixed
  python3 generate.py --n 80 --region all  # more, whole sea
  python3 generate.py --region south_asia  # SA seeds only
  python3 generate.py --lens 6             # one lens only
  python3 generate.py --exclude-used       # skip ids in out/used_ideas.txt
Exports: out/concept_pool.csv and out/concept_pool.md
"""
import argparse, csv, random, hashlib, re
from pathlib import Path

HERE = Path(__file__).parent
SEEDS = HERE / "data" / "seeds.csv"
HOOKS = HERE / "data" / "hooks.csv"
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

# lens_id, name, series, type, question, verb, verb_sa, evidence_floor, payoff, forbidden
LENSES = [
    (1,"Raaz Jo Reh Gaya","Mysteries History Left Behind","FACTS ONLY",
     "What happened?","investigates","ke saamne rakhta hai",
     "A","Establishes where the record stops","aliens|curses|invented detail|'no explanation'"),
    (2,"Jab Dimaag Ne Maan Liya","When the Mind Believes","FACTS ONLY",
     "Why did they believe it?","reads the psychology of","par belief kaise bani",
     "A/B","Shows the belief was the real mystery","retro-diagnosis|mass hysteria cliche"),
    (3,"Agar Sach Kuch Aur Hota","What If Reality Was Different?","FICTION (flagged)",
     "What if reality worked differently?","invents a scenario around","ke saath ek kalpanik kahani",
     "none","A twist that re-reads the opening","fake 'true events' framing"),
    (4,"Ateet Jo Nahi Hua","The Impossible Past","REAL + 20% FICTION (labelled)",
     "What if something impossible had happened?","adds one impossibility to","mein ek ashambhav cheez jodta hai",
     "A/B","The invention loops back to the real record","unlabelled fake archaeology"),
    (5,"Bhoola Hua Case File","Forgotten Crime Files","FACTS ONLY",
     "Who was responsible, and what does the record show?","reconstructs the case of","ka case file kholta hai",
     "A","Solved-and-how, or the popular theory fails","graphic detail|victim-as-content"),
    (6,"Vigyan Se Jaanchta Hai","Science Investigates History","FACTS ONLY",
     "What can science actually establish?","tests","ko science se test karta hai",
     "A","A precise result or an honest limit","overstated conclusions|correlation-as-cause"),
    (7,"Aisa Kyun Hota Hai","Curiosity Explained","FACTS ONLY",
     "Why does this actually work this way?","explains the mechanism of","ka asli mechanism samjhata hai",
     "B","A mechanism the viewer can never unsee","hand-waving|'scientists believe'|no mechanism"),
]


# YOUR ORIGINAL SIX-WAY GENRE MIX, preserved verbatim.
# Every concept carries both its genre pairing (what the user imagined)
# and its lens question (how it is executed). Neither replaces the other.
GENRE_MIX = {
    1: ("Mystery Stories × Historical Mysteries", "Investigating unexplained things from the past."),
    2: ("Historical Mysteries × Psychological Twists", "How minds, beliefs and biases shaped historical events."),
    3: ("Psychological Twists × Science Fiction", "Fictional stories that challenge perceptions of reality."),
    4: ("Science Fiction × Historical Mysteries", "Real historical settings with futuristic possibilities."),
    5: ("Historical Crime × Mystery", "Historical crimes, criminals, disappearances, unresolved cases."),
    6: ("History × Mystery × Science", "Real scientific methods used to investigate the past."),
    7: ("Everyday Object × Hidden Mechanism", "Why something ordinary works the way it does — causal visual explanation."),
}

# Pillar numbers from the original playbook, kept so the mix reads as six genres not six lenses.
PILLAR_NO = {1:"01",2:"02",3:"03",4:"04",5:"05",6:"06",7:"07"}

# Pillar 07 is the channel's native mode (see CHANNEL-AUDIT.md). It is explainer,
# not mystery: the payoff is a mechanism, never an open question.
EXPLAINER_DOMAINS = {"everyday_physics","engineering_design","materials","biology_function",
                     "perception_phenomenon","maths_visual"}

TONE = {1:"atmospheric investigation",2:"suspenseful documentary",3:"surreal, cold",
        4:"cinematic, grounded",5:"serious, quiet",6:"curious, precise",
        7:"curious, warm, one clear mechanism"}

# difficulty = base effort by lens, adjusted by status (LEGEND/DISPUTED costs more research)
def difficulty(seed_status, lens_id, has_anchor):
    base = {1:3,2:4,3:2,4:3,5:4,6:5,7:3}[lens_id]
    if seed_status in ("LEGEND","CONTESTED"): base += 2
    if seed_status == "DISPUTED": base += 1
    if not has_anchor: base += 1
    return min(base, 8)

def fit_for_short(seed, lens_id):
    """1-5: how naturally this becomes a 45s Short."""
    score = 3
    if lens_id in (1,3,5): score += 1
    if lens_id in (4,6): score -= 1
    if len(seed["core_mystery"]) > 90: score += 1
    if seed["fiction_ready"]=="yes" and lens_id in (3,4): score += 1
    return max(1, min(5, score))

def make_concept(seed, lens, n):
    lid, sname, series, typ, question, verb, verb_sa, ev_floor, payoff, forbidden = lens
    anchor = seed["evidence_anchor"].strip()
    base = seed.get("hook_hinglish") or seed["core_mystery"]
    if lid == 3:
        hook = f"[FICTION] {base} — lekin ab ye kalpanik hai. Sawal: aap kya karte?"
    elif lid == 4:
        hook = f"{base} — ab ismein ek ashambhav cheez jodi gayi hai, aur wahi sab badal deti hai."
    elif lid == 6:
        hook = f"{base} — sawal ye hai: humein kaise pata? Method pehle, kahani baad mein."
    elif lid == 2:
        hook = f"{base} — asli sawal yahi hai: logon ne ise sach kaise maan liya?"
    elif lid == 5:
        hook = f"Case file: {base} — record ke hisaab se asli mein kya hua?"
    elif lid == 7:
        hook = f"{seed['seed']}? Aisa kyun hota hai — asli mechanism samjho."
    else:
        hook = base

    concept = {
        "concept_id": f"CS{n:03d}",
        "seed_id": seed["id"],
        "seed": seed["seed"],
        "region": seed["region"],
        "lens": lid,
        "pillar": PILLAR_NO[lid],
        "genre_mix": GENRE_MIX[lid][0],
        "genre_intent": GENRE_MIX[lid][1],
        "example_ref": f"EX-L{lid}",
        "series": sname,
        "series_en": series,
        "type": typ,
        "central_question": question,
        "title_en": f"{seed['seed']} — {series}",
        "title_hinglish": f"{seed['seed']}: {sname}",
        "hook_hinglish": hook,
        "story_line_hinglish": seed.get("story_line_hinglish",""),
        "real_foundation": anchor,
        "seed_status": seed["status"],
        "evidence_floor": ev_floor,
        "payoff": payoff,
        "tone": TONE[lid],
        "visual_hook": seed["visual_hook"],
        "difficulty_1_8": difficulty(seed["status"], lid, bool(anchor)),
        "short_fit_1_5": fit_for_short(seed, lid),
        "forbidden": forbidden,
        "claim_sheet_required": "yes" if typ.startswith("FACTS") or typ.startswith("REAL") else "internal only",
    }
    # pre-register a risk flag so nobody writes themselves into a corner
    risk = []
    if seed["status"] in ("LEGEND","CONTESTED"):
        risk.append("evidence may not support a facts-only treatment — verify before scripting")
    if lid in (3,4): risk.append("fiction label must appear on screen")
    if seed["status"]=="DISPUTED": risk.append("present competing interpretations, no verdict")
    concept["risk_flags"] = " | ".join(risk) if risk else "none"
    return concept

def load():
    if not SEEDS.exists():
        raise SystemExit(
            f"generate.py: seed bank missing: {SEEDS}\n"
            "  Provide data/seeds.csv (DictReader columns: id, title, core_mystery, status, region, ...)\n"
            "  and optionally data/hooks.csv (seed_id, hook_hinglish, story_line_hinglish).\n"
            "  The original data files were lost outside the repo — restore from the Drive memory\n"
            "  snapshot or supply a fresh seed bank. This tool will not invent seeds.")
    with open(SEEDS, newline="", encoding="utf-8") as f:
        seeds = list(csv.DictReader(f))
    hooks = {}
    if HOOKS.exists():
        with open(HOOKS, newline="", encoding="utf-8") as f:
            hooks = {r["seed_id"]: r for r in csv.DictReader(f)}
    for s in seeds:
        h = hooks.get(s["id"], {})
        s["hook_hinglish"] = h.get("hook_hinglish", s["core_mystery"])
        s["story_line_hinglish"] = h.get("story_line_hinglish", "")
    return seeds

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--region", choices=["all","south_asia","global"], default="all")
    ap.add_argument("--lens", type=int, default=0)
    ap.add_argument("--seed", default="")
    ap.add_argument("--exclude-used", action="store_true")
    ap.add_argument("--sort", choices=["mix","difficulty","fit"], default="mix")
    ap.add_argument("--rng", type=int, default=7)
    a = ap.parse_args()

    seeds = load()
    if a.region == "south_asia": seeds = [s for s in seeds if s["id"].startswith("I")]
    if a.region == "global": seeds = [s for s in seeds if s["id"].startswith("G")]
    if a.seed: seeds = [s for s in seeds if s["id"] == a.seed]
    lenses = [l for l in LENSES if (not a.lens or l[0] == a.lens)]

    used = set()
    if a.exclude_used and (OUT/"used_ideas.txt").exists():
        used = {l.strip() for l in open(OUT/"used_ideas.txt") if l.strip()}

    random.seed(a.rng)
    pairs = [(s,l) for s in seeds for l in lenses]
    random.shuffle(pairs)

    # seed-status guard: Lens 3 needs no evidence, everything else needs a real anchor
    concepts, seen = [], {}
    for s, l in pairs:
        if l[0] != 3 and not s["evidence_anchor"]: continue
        if l[0] in (1,5,6) and s["status"] == "LEGEND": continue      # never build a facts-only video on a legend
        if l[0] in (1,5) and s["status"] == "CONTESTED": continue    # politically charged: psychology or label-fiction only
        # Pillar 07 guard: explainer seeds belong to lens 7 only; mystery/crime seeds never use lens 7
        if s["domain"] in EXPLAINER_DOMAINS and l[0] != 7: continue
        if l[0] == 7 and s["domain"] not in EXPLAINER_DOMAINS: continue
        key = (s["id"], l[0])
        if key in seen or f"{s['id']}-L{l[0]}" in used: continue
        seen[key] = 1
        concepts.append(make_concept(s, l, len(concepts)+1))
        if len(concepts) >= a.n: break

    if a.sort == "difficulty": concepts.sort(key=lambda c: c["difficulty_1_8"])
    if a.sort == "fit": concepts.sort(key=lambda c: -c["short_fit_1_5"])

    fields = list(concepts[0].keys())
    with open(OUT/"concept_pool.csv","w",newline="",encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(concepts)

    md = ["# Concept Pool\n", f"`{len(concepts)} concepts` · generated from {len(seeds)} seeds x {len(lenses)} lenses\n"]
    by_lens = {}
    for c in concepts: by_lens.setdefault(c["lens"], []).append(c)
    for lid in sorted(by_lens):
        c0 = by_lens[lid][0]
        md.append(f"\n## Pillar {c0['pillar']} — {c0['genre_mix']}\n")
        md.append(f"**Series:** {c0['series']} ({c0['series_en']}) · **Type:** {c0['type']} · **Worked example:** {c0['example_ref']}\n")
        md.append(f"**Theme:** {c0['genre_intent']} · **Question asked:** {c0['central_question']}\n")
        for c in by_lens[lid]:
            md.append(f"\n**{c['concept_id']} · {c['seed']}**  ·  diff {c['difficulty_1_8']}/8 · fit {c['short_fit_1_5']}/5")
            md.append(f"\n- Hook: {c['hook_hinglish']}")
            md.append(f"\n- Evidence floor: {c['evidence_floor']} · seed status: {c['seed_status']}")
            md.append(f"\n- Payoff: {c['payoff']} · Tone: {c['tone']}")
            if c["risk_flags"] != "none": md.append(f"\n- ⚠ {c['risk_flags']}")
            md.append("\n")
    (OUT/"concept_pool.md").write_text("\n".join(md), encoding="utf-8")

    print(f"{len(concepts)} concepts -> out/concept_pool.csv, out/concept_pool.md")
    from collections import Counter
    print("per lens:", dict(sorted(Counter(c['lens'] for c in concepts).items())))
    print("per region:", dict(Counter('south_asia' if c['seed_id'].startswith('I') else 'global' for c in concepts)))

if __name__ == "__main__":
    main()
