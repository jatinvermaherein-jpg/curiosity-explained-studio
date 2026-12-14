#!/usr/bin/env python3
"""
SCRIPT VALIDATOR — mechanical checks from HUMAN-VOICE-RULES.md + SHORT-STRUCTURE.md

Usage:  python3 check_script.py script.txt
A script file = narration only, one beat per line, optionally prefixed '0:00 |' etc.

Checks the things that can be checked without taste:
  word count, sentence-length swing, AI tells, banned phrases,
  conversational markers, question marks, loop (first/last line).
"""
import re, sys, argparse
from pathlib import Path

# word ranges per format — see LONG-FORM-FORMATS.md
# ranges calibrated at 2.60 words/sec, measured from the channel's approved
# 65.12s octopus narration (169 words). Do not use English-narration norms:
# measured Hinglish explainer delivery is slower than assumed.
FORMATS = {
    "s1": ("S1 Short       40-50s", 103, 132),
    "s2": ("S2 Mid         55-75s", 140, 198),
    "s2b": ("S2b Long Short 80-95s", 205, 250),
    "s3": ("S3 Maxi Short  110-170s", 285, 445),
    "m1": ("M1 Mini-doc    6-12min", 1150, 1850),
    "m2": ("M2 Dossier    20-35min", 2900, 4600),
}

AI_TELLS = {
    "sweeping opener": [r"\bthroughout history\b", r"\bfrom the dawn of\b", r"\bhumanity has\b", r"\bsince the beginning of time\b"],
    "balanced clause": [r"\bnot only\b.*\bbut also\b"],
    "narrator delight": [r"\bfascinating\b", r"\bcaptivat", r"\bastonishing\b.*!|\btruly\b"],
    "hedge applause": [r"\bit is important to note\b", r"\bneedless to say\b", r"\barguably one of\b"],
}
BANNED = [r"kya aap jaante", r"namaskar doston", r"aaj hum baat karenge", r"is video mein hum",
          r"chaliye shuru", r"aaj ka topic", r"sochne wali baat", r"like aur subscribe",
          r"duniya hairan", r"scientists (are )?(baffled|stunned|speechless)",
          r"history will remember", r"toh hona hi tha", r"aur haan,? ek aur baat"]
MARKERS = [r"\bto\b", r"\bhi\b", r"\bbas\b", r"\byaani\b", r"\bab\b", r"\bna\b", r"\bdekho\b", r"\bsocho\b"]

def strip_ts(line):
    return re.sub(r"^\s*\d:\d\d\s*[|·]\s*", "", line)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--format", default="s1", choices=list(FORMATS), help="target format (default s1)")
    a = ap.parse_args()
    label, lo, hi = FORMATS[a.format]
    raw = Path(a.script).read_text(encoding="utf-8")
    lines = [strip_ts(l).strip() for l in raw.splitlines() if l.strip() and not l.strip().startswith("#")]
    text = " ".join(lines)

    words = re.findall(r"[A-Za-z\u0900-\u097F']+", text)
    n = len(words)
    sents = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    lens = [len(re.findall(r"[A-Za-z\u0900-\u097F']+", s)) for s in sents]
    lens = [x for x in lens if x > 0]   # ignore fragments like "C-R-O."

    fails, warns, oks = [], [], []
    def chk(cond, ok, fail, hard=True):
        (oks if cond else (fails if hard else warns)).append(ok if cond else fail)

    # 1 word count
    chk(lo <= n <= hi, f"word count {n} in range {lo}-{hi} ({label})",
        f"word count {n} outside {lo}-{hi} for {label}", hard=True)
    # 2 swing
    if lens:
        swing = (min(lens) <= 5) and (max(lens) >= 15)
        chk(swing, f"sentence swing OK (min {min(lens)}, max {max(lens)})",
            f"no rhythm swing (min {min(lens)}, max {max(lens)}) — need one <=5 word and one >=15 word sentence")
        avg = sum(lens)/len(lens)
        chk(avg <= 16, f"avg sentence {avg:.1f} words", f"avg sentence {avg:.1f} words — flat, break it up", hard=False)
    # 3 AI tells
    hits = [name for name, pats in AI_TELLS.items() for p in pats if re.search(p, text, re.I)]
    chk(not hits, "no AI tells", f"AI tells present: {', '.join(sorted(set(hits)))}")
    # 4 banned
    ban = [p for p in BANNED if re.search(p, text, re.I)]
    chk(not ban, "no banned phrases", f"banned phrases: {', '.join(ban)}")
    # 5 markers
    marks = [m for m in MARKERS if re.search(m, text, re.I)]
    chk(3 <= len(marks) <= 5, f"{len(marks)} conversational markers ({', '.join(marks)})",
        f"{len(marks)} conversational markers — need 3-4 (to / hi / bas / yaani / ab / dekho)", hard=False)
    # 6 questions
    q = text.count("?")
    chk(1 <= q <= 3, f"{q} questions", f"{q} questions — should be 1-3 (a Question Stack, not an interrogation)", hard=False)
    # 7 adjective triplets
    tri = re.findall(r"\b(\w+), (\w+) aur (\w+)\b", text)
    chk(len(tri) <= 1, "tricolons within limit", f"{len(tri)} tricolons ('x, y aur z') — cut to two items")
    # 8 middle-section humour hint
    # 9 loop
    if lines:
        f_open = set(re.findall(r"[a-z\u0900-\u097F]{4,}", lines[0].lower()))
        f_close = set(re.findall(r"[a-z\u0900-\u097F]{4,}", lines[-1].lower()))
        shared = f_open & f_close
        chk(len(shared) >= 1, f"loop: closing echoes opening ({', '.join(sorted(shared)[:3])})",
            "loop weak: last line shares no content word with first line", hard=False)

    print(f"\n  SCRIPT CHECK — {Path(a.script).name}  [{label}]")
    print(f"  words {n} · sentences {len(sents)} · questions {q}\n")
    for o in oks:   print(f"  PASS  {o}")
    for w in warns: print(f"  WARN  {w}")
    for f in fails: print(f"  FAIL  {f}")
    print(f"\n  {len(oks)} pass · {len(warns)} warn · {len(fails)} fail")
    print("  RESULT:", "BLOCKED — fix fails before QC" if fails else ("PASS (with warnings)" if warns else "PASS"))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
