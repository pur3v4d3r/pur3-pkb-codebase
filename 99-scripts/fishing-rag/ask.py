#!/usr/bin/env python3
"""ask.py - ask the fishing vault a question; the local model answers from retrieved notes + a scored shortlist, with citations.
Usage: python ask.py "What should I throw on a tannic lake in May with docks and wood?"
       python ask.py --model qwen3:8b-q4_K_M "..."      (smaller/faster model)
       python ask.py --no-llm "..."                       (retrieval + shortlist only: shows what the model would see)
Pipeline: (1) LLM extracts conditions (JSON, enum-constrained) -> (2) deterministic shortlist scores OWNED models and techniques from
frontmatter facts -> (3) hybrid retrieval of note chunks -> (4) answer generated with numbered context -> (5) citation gate: unknown [n]
or an answer with no citations is flagged. Output ends with a Sources list of [[wiki-links]]."""
import datetime
import json
import re
import sys
from pathlib import Path

import common as C
from retrieve import Index

PROMPTS = Path(__file__).parent / "prompts"
CSCHEMA = {"type": "object", "properties": {
    "season": {"type": ["string", "null"], "enum": C.SEASONS + [None]}, "clarity": {"type": ["string", "null"], "enum": C.CLARITIES + [None]},
    "cover": {"type": "array", "items": {"type": "string"}}, "temp_f": {"type": ["number", "null"]},
    "time_of_day": {"type": ["string", "null"]}, "water": {"type": ["string", "null"]}}, "required": ["season", "clarity", "cover"]}
MONTH_SEASON = {12: "winter", 1: "winter", 2: "winter", 3: "pre-spawn", 4: "spawn", 5: "post-spawn", 6: "summer", 7: "summer", 8: "summer", 9: "summer", 10: "fall", 11: "fall"}
FIT = {"good": 2, "ok": 1, "poor": -1}


MONTHS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
COVER_WORDS = {"docks": r"\bdocks?\b|\bpiers?\b", "wood": r"\bwood\b|\btimber\b|\bbrush\b", "laydowns": r"\blay ?downs?\b|\bfallen (trees?|logs?)\b", "stumps": r"\bstumps?\b",
               "rock": r"\brocks?\b|\brocky\b", "riprap": r"\briprap\b", "shallow-grass": r"\bshallow grass\b|\bhydrilla\b|\bgrass\b|\bweeds?\b", "submerged-grass": r"\bsubmerged\b|\bhydrilla\b|\bcoontail\b",
               "grass-edges": r"\bgrass edges?\b", "lily-pads": r"\blily|\bpads?\b", "points": r"\bpoints?\b", "ledges": r"\bledges?\b", "flats": r"\bflats?\b", "bluff-walls": r"\bbluff", "open-water": r"\bopen water\b|\bsuspended\b"}


def rule_conditions(q):
    """Deterministic keyword pass: months/seasons, clarity words, cover words. Merged UNDER the LLM extraction (LLM only fills gaps)."""
    ql, c = q.lower(), {"season": None, "clarity": None, "cover": []}
    for k, v in MONTHS.items():
        if re.search(r"\b%s[a-z]*\b" % k, ql) and not (k == "mar" and "mark" in ql) and not (k == "may" and re.search(r"\bmay (i|be|not)\b", ql)):
            c["season"] = MONTH_SEASON[v]; break
    for s in C.SEASONS:
        if re.search(r"\b%s\b" % s.replace("-", "[- ]?"), ql): c["season"] = s
    if re.search(r"tannic|blackwater|black water|tea[- ]colou?red|coffee", ql): c["clarity"] = "tannic"
    elif re.search(r"muddy|chocolate", ql): c["clarity"] = "muddy"
    elif re.search(r"stained|off[- ]color|murky", ql): c["clarity"] = "stained"
    elif re.search(r"\bclear\b|gin", ql): c["clarity"] = "clear"
    c["cover"] = [k for k, rx in COVER_WORDS.items() if re.search(rx, ql)]
    return c


def parse_conditions(question, model):
    try:
        cond = json.loads(C.chat((PROMPTS / "rag_conditions_system.md").read_text(encoding="utf8"), question, model=model, schema=CSCHEMA, temperature=0, num_predict=300))
    except Exception as e:
        print("   condition parse failed:", str(e)[:60]); cond = {"season": None, "clarity": None, "cover": []}
    rc = rule_conditions(question)
    cond["season"] = rc["season"] or cond.get("season")
    cond["clarity"] = rc["clarity"] or cond.get("clarity")
    cond["cover"] = sorted(set(rc["cover"]) | set(cond.get("cover") or []))
    cond["assumed_season"] = False
    if not cond.get("season"):
        cond["season"], cond["assumed_season"] = MONTH_SEASON[datetime.date.today().month], True
    return cond


def shortlist(facts, cond, n_models=5, n_tech=4):
    cl, se, cv = cond.get("clarity"), cond["season"], set(cond.get("cover") or [])
    ms = []
    for m in facts["models"].values():
        if (m.get("owned_qty") or 0) <= 0:
            continue
        s, why = 0, []
        if se in (m.get("seasons") or []): s += 3; why.append("season " + se)
        if cl and cl in (m.get("clarities") or []): s += 2; why.append("clarity " + cl)
        ov = cv & set(m.get("cover") or [])
        if ov: s += min(2, len(ov)); why.append("cover " + ",".join(sorted(ov)))
        if cl in ("tannic", "stained"):
            f = FIT.get(m.get("regional_fit_" + cl)); 
            if f: s += f; why.append("%s fit %s" % (cl, m.get("regional_fit_" + cl)))
        ms.append((s, m, why))
    ms.sort(key=lambda x: (-x[0], -(x[1].get("owned_qty") or 0)))
    ts = []
    for t in facts["techniques"].values():
        s, why = 0, []
        if se in (t.get("seasons") or []): s += 3; why.append("season " + se)
        if cl and cl in (t.get("clarities") or []): s += 2; why.append("clarity " + cl)
        ov = cv & set(t.get("cover") or [])
        if ov: s += min(3, len(ov)); why.append("cover " + ",".join(sorted(ov)))
        if t.get("flagship"): s += 1
        ts.append((s, t, why))
    ts.sort(key=lambda x: -x[0])
    return ms[:n_models], ts[:n_tech]


BUDGET = {"fishing-lure-model": 3, "fishing-technique": 4, "fishing-catalog-bait": 1, "fishing-guide": 1, "guide": 1, "fishing-location": 1}


def build_context(ix, question, cond, ms, ts, k=10):
    """Per-type budget so cheap boilerplate (item notes, locations) cannot crowd out model/technique/guide notes."""
    q = question + " " + " ".join(cond.get("cover") or []) + " " + (cond.get("clarity") or "") + " " + cond["season"]
    out, seen = [], set()
    for typ, n in BUDGET.items():
        for c in ix.search(q, k=n, types={typ}, per_note=2 if typ == "fishing-technique" else 1):
            out.append(c)
    top = [m["note"] for _, m, _ in ms[:3]] + [t_["note"] for _, t_, _ in ts[:2]]
    for c in ix.search(q, k=5, notes=set(top), per_note=1):
        if all(c["path"] != x["path"] or c["heading"] != x["heading"] for x in out):
            out.append(c)
    return out[:k + 5]


def render_prompt(question, cond, ms, ts, chunks):
    short = ["SHORTLIST (computed from note frontmatter; owned lures only):"]
    for s, m, why in ms:
        short.append("- LURE %s | owned %s | colors %s | score %d (%s)" % (m["title"], m.get("owned_qty"), ",".join(m.get("colors") or []) or "n/a", s, "; ".join(why) or "weak match"))
    short.append("TECHNIQUES:")
    for s, t, why in ts:
        short.append("- %s | score %d (%s)" % (t["title"], s, "; ".join(why) or "weak match"))
    ctx = []
    for i, c in enumerate(chunks, 1):
        ai = " [AI-generated, NOT source material]" if re.search(r"AI-generated|NOT source material|AI-supplied", c["text"][:300]) else ""
        ctx.append("[%d] %s (%s) > %s%s\n%s" % (i, c["title"], c["type"], c["heading"] or "top", ai, c["text"][:1500]))
    cd = "Conditions: season=%s%s, clarity=%s, cover=%s, temp_f=%s, time=%s" % (cond["season"], " (ASSUMED from today's month)" if cond["assumed_season"] else "", cond.get("clarity"), cond.get("cover"), cond.get("temp_f"), cond.get("time_of_day"))
    return "QUESTION: %s\n%s\n\n%s\n\nCONTEXT:\n%s\n" % (question, cd, "\n".join(short), "\n\n".join(ctx))


def gate(answer, n_ctx):
    cited = {int(x) for x in re.findall(r"\[(\d+)\]", answer)}
    flags = []
    if not cited: flags.append("answer has NO citations: treat as unverified")
    bad = sorted(x for x in cited if x < 1 or x > n_ctx)
    if bad: flags.append("cites non-existent context %s" % bad)
    if re.search(r"\b(bag limit|creel|size limit|slot limit|licen[sc]e)\b", answer, re.I): flags.append("mentions regulations")
    return cited, flags


VSCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "verdict": {"type": "string", "enum": ["supported", "unsupported"]}}, "required": ["n", "verdict"]}}}, "required": ["verdicts"]}
VERIFY_SYS = ("You check citations. Each numbered LINE from an answer cites context blocks like [3]. verdict 'supported' = every factual claim in the line "
              "(numbers, colors, techniques, conditions) is stated in the cited block(s); 'unsupported' = the cited block does not say it, or says something different. "
              "Lines that only recommend a lure the shortlist scored are supported if the cited block is about that lure or technique. Be strict.")


def verify_answer(answer, chunks, judge="gemma4:26b"):
    """Second-model faithfulness check: marks answer lines whose cited context does not support them. Returns (annotated_answer, n_bad)."""
    lines = [(i, ln) for i, ln in enumerate(answer.split("\n")) if re.search(r"\[\d+\]", ln)]
    if not lines:
        return answer, 0
    blocks = sorted({int(x) for _, ln in lines for x in re.findall(r"\[(\d+)\]", ln) if 1 <= int(x) <= len(chunks)})
    user = "CONTEXT BLOCKS:\n" + "\n".join("[%d] %s > %s\n%s" % (n, chunks[n - 1]["title"], chunks[n - 1]["heading"], chunks[n - 1]["text"][:1200]) for n in blocks)
    user += "\n\nLINES:\n" + "\n".join("%d. %s" % (j + 1, ln.strip()) for j, (_, ln) in enumerate(lines)) + "\nReturn a verdict for every line number."
    try:
        v = {x["n"]: x["verdict"] for x in json.loads(C.chat(VERIFY_SYS, user, model=judge, schema=VSCHEMA, temperature=0, num_predict=700))["verdicts"]}
    except Exception as e:
        return answer + "\n\n(verification failed: %s)" % str(e)[:60], 0
    out, bad = answer.split("\n"), 0
    for j, (i, _) in enumerate(lines):
        if v.get(j + 1) == "unsupported":
            out[i] = out[i] + "  (check: citation may not support this)"; bad += 1
    return "\n".join(out), bad


def ask(question, model=C.ANSWER_MODEL, ix=None, llm=True, verify=False):
    ix = ix or Index()
    if llm:
        cond = parse_conditions(question, model)
    else:
        cond = rule_conditions(question); cond["assumed_season"] = not cond["season"]; cond["season"] = cond["season"] or MONTH_SEASON[datetime.date.today().month]
    ms, ts = shortlist(ix.facts, cond)
    chunks = build_context(ix, question, cond, ms, ts)
    prompt = render_prompt(question, cond, ms, ts, chunks)
    if not llm:
        return {"cond": cond, "prompt": prompt, "answer": None, "sources": chunks, "flags": []}
    ans = C.chat((PROMPTS / "rag_answer_system.md").read_text(encoding="utf8"), prompt, model=model, num_predict=1400).strip()
    cited, flags = gate(ans, len(chunks))
    if verify:
        ans, nbad = verify_answer(ans, chunks)
        if nbad: flags.append("%d line(s) failed the second-model citation check (marked in the answer)" % nbad)
    seen, src = set(), []
    for n in sorted(cited):
        if 1 <= n <= len(chunks) and chunks[n - 1]["note"] not in seen:
            seen.add(chunks[n - 1]["note"]); src.append("- [%d] [[%s]]" % (n, chunks[n - 1]["note"]))
    return {"cond": cond, "prompt": prompt, "answer": ans, "sources": chunks, "flags": flags, "sources_md": "\n".join(src)}


def main():
    a = sys.argv[1:]
    model = C.ANSWER_MODEL
    if "--model" in a:
        i = a.index("--model"); model = a[i + 1]; del a[i:i + 2]
    llm, verify = "--no-llm" not in a, "--verify" in a
    a = [x for x in a if x not in ("--no-llm", "--verify")]
    r = ask(" ".join(a), model=model, llm=llm, verify=verify)
    print("CONDITIONS:", json.dumps(r["cond"]))
    print(r["prompt"][:3500] if not llm else "")
    if llm:
        print("\n" + r["answer"] + "\n\nSources:\n" + r["sources_md"])
        for f in r["flags"]:
            print("GATE FLAG:", f)


if __name__ == "__main__":
    main()
