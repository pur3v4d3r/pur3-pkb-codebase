#!/usr/bin/env python3
"""43_phase6_judge.py - drop generated prose that the seed evidence does not support.

The note writer expands on its seed, so a second model checks every paragraph/callout in the factual sections against the
evidence file. Unsupported blocks are removed and logged. Adds ai-generated/certainty/fact-check frontmatter and a Sources
list. Notes already carrying 'fact-check:' are skipped. If most of a note fails it is left intact and marked for review.
Usage: python 43_phase6_judge.py FOLDER     ASCII-only prints.
"""
import importlib, json, re, sys
from pathlib import Path

s = importlib.import_module("41_phase6_seeds")
SECTIONS = {"Core Explanation", "Mechanism", "Practical Implications", "Key Distinctions", "Synthesis", "Evidence"}
SYS = ("You check a fishing note against its evidence. For each numbered block: verdict 'bad' if it states a fact, cause, number "
       "or recommendation that the evidence does not support or contradicts, or drifts off the fishing topic (for example "
       "climate policy). Restating or reasonably summarising the evidence is 'ok'.")
SCHEMA = s.obj({"verdicts": {"type": "array", "items": s.obj({"n": {"type": "integer"},
                "verdict": {"type": "string", "enum": ["ok", "bad"]}, "reason": s.STR})}})


def judge_note(f, log):
    text = f.read_text(encoding="utf-8")
    ev_p = s.P6 / "evidence" / f"{f.stem}.json"
    if "\nfact-check:" in text or not ev_p.exists():
        return "skipped"
    ev = json.loads(ev_p.read_text(encoding="utf-8"))
    head, fm, body = text.split("---\n", 2)
    blocks = re.split(r"\n\n+", body.strip("\n"))
    section, cand = "", []
    for i, b in enumerate(blocks):
        if b.startswith("## "):
            section = b[3:].strip()
        elif section in SECTIONS and not b.startswith(("#", "<!--")):
            cand.append(i)
    bad = {}
    evidence = "\n".join(f"- {e['text']}" for e in ev)
    for start in range(0, len(cand), 8):
        group = cand[start:start + 8]
        ask = f"EVIDENCE:\n{evidence}\n\nBLOCKS:\n" + "\n\n".join(f"BLOCK {n}: {blocks[i]}" for n, i in enumerate(group))
        for v in s.chat(s.JUDGE, SYS, ask, SCHEMA)["verdicts"]:
            if v["verdict"] == "bad" and 0 <= v["n"] < len(group):
                bad[group[v["n"]]] = v["reason"]
    review = len(bad) > 0.6 * max(len(cand), 1)
    for i, why in bad.items():
        log.append({"note": f.stem, "reason": why, "block": blocks[i][:200], "removed": not review})
    if not review:
        blocks = [b for i, b in enumerate(blocks) if i not in bad]
        blocks = [b for i, b in enumerate(blocks)  # drop headings left with nothing under them
                  if not (b.startswith("## ") and (i + 1 == len(blocks) or blocks[i + 1].startswith("## ")))]
    urls = list(dict.fromkeys(e["url"] for e in ev if str(e.get("url", "")).startswith("http")))[:15]
    if urls:
        blocks.append("## Sources\n" + "\n".join(f"- <{u}>" for u in urls))
    status = "needs-review" if review else "judged-against-seed-evidence"
    fm += f"ai-generated: true\ncertainty: provisional\nfact-check: {status}\n"
    f.write_text(head + "---\n" + fm + "---\n\n" + "\n\n".join(blocks) + "\n", encoding="utf-8", newline="\n")
    return f"checked={len(cand)} bad={len(bad)}{' NEEDS-REVIEW' if review else ''}"


if __name__ == "__main__":
    folder, log = Path(sys.argv[1]), []
    logp = s.P6 / "judge_notes_log.json"
    if logp.exists():
        log = json.loads(logp.read_text(encoding="utf-8"))
    for f in sorted(folder.glob("*.md")):
        try:
            res = judge_note(f, log)
        except Exception as e:
            res = f"ERROR {type(e).__name__}: {str(e)[:120]}"
        print(f"{f.stem}: {res}".encode("ascii", "replace").decode(), flush=True)
        logp.write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding="utf-8")
