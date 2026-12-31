#!/usr/bin/env python3
"""55_llm_protocols.py - Phase 8: application protocols. Writer qwen3.8:27b expands hand-written seed JSON (plus verified cited claims)
into six guides per topic; a deterministic gate rejects unknown numbers, regulations and places; judge gemma4:26b rates each guide.
Runs in passes (write all, judge all, repeat for failures) so only one large model is loaded at a time. Resumable.
Input  pipeline/data/protocols/seeds/*.json   Output pipeline/data/protocols/out/<slug>.json
Usage: python 55_llm_protocols.py [--only slug ...] [--rounds N]. ASCII-only prints."""
import argparse
import json
import re
import time
import urllib.request
from pathlib import Path

DATA = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
SEEDS, OUT, TECH = DATA / "protocols" / "seeds", DATA / "protocols" / "out", DATA / "techniques"
OLLAMA = "http://localhost:11434/api/chat"
WRITER, JUDGE = "qwen3.8:27b", "gemma4:26b"
CALLS = [("quick_card", "protocol", "checklist"), ("tree", "playbook", "sop")]
GUIDES = [g for c in CALLS for g in c]

S = {"type": "string"}


def obj(**p):
    return {"type": "object", "properties": p, "required": list(p)}


def arr(item, lo, hi):
    return {"type": "array", "items": item, "minItems": lo, "maxItems": hi}


STEP = obj(title=S, text=S)
SCHEMAS = {
    "quick_card": obj(tie_on=S, where=S, cadence=S, bite_and_set=S, if_nothing=S),
    "protocol": obj(purpose=S, steps=arr(STEP, 8, 10), use_cases=S, example=S),
    "checklist": obj(purpose=S, items=arr(STEP, 5, 7), use_cases=S, example=S),
    "tree": obj(purpose=S, branches=arr(obj(**{"if": S, "then": S}), 5, 7), use_cases=S, example=S),
    "playbook": obj(rows=arr(obj(situation=S, setup=S, presentation=S), 6, 6)),
    "sop": obj(purpose=S, steps=arr(STEP, 6, 8)),
}
BRIEF = {
    "quick_card": "a glance card for the phone. tie_on = the exact bait or rig with weight or size, color for tannic water and line; where = the spot and depth; cadence = how to move it; bite_and_set = what a bite feels like and how to set; if_nothing = the first change to make. One short sentence each",
    "protocol": "a field calibration protocol: an ordered sequence for the first part of a trip that narrows down location, depth, size or weight, color and cadence FOR THIS TOPIC, says how many tries or how long before changing only when the notes give that, and ends by logging what worked. No safety, landing or fish care steps (they are in other guides). Each step 1-2 sentences",
    "checklist": "a pre-launch checklist of the tackle and rigging details that fail for THIS topic (rod, line, knot, hooks, weights, trailers, spares, colors). At most one safety item, and only one that matters specifically for this topic. Each item title short, text one sentence",
    "tree": "an on-water troubleshooting decision tree; 'if' is a specific observation on the water (no strikes, short strikes, fouling, lost fish, weather or water change), 'then' is one concrete action that logically fixes that observation; do not start the strings with 'If' or 'then'",
    "playbook": "a conditions playbook with exactly these six situations in this order: Cold front aftermath; Winter warming trend; Pre-spawn and spawn; Post-spawn; Summer heat; Fall. Judge by water temperature and cover in FLORIDA, not by a northern calendar. Call a situation a poor choice only when water temperature, fish mood or cover truly rules it out, and then name the better option. Every cell must still be about THIS topic (never switch to an unrelated bait except when naming the better option for a poor situation). Each cell says something specific and under 25 words",
    "sop": "a kayak execution procedure specific to this topic: where to put the kayak relative to the target, approach, how to cast or present from a seat, working it, hookset, steering the fish, landing with this hook type; each step 1-2 sentences",
}
SYS_W = ("You write a field manual for one angler who fishes for largemouth bass in Northeastern Florida, usually from a kayak. Write concrete, "
         "practical, cause-and-effect instructions specific to the topic; no generic filler that would fit any lure. Use only the facts in the "
         "TOPIC BRIEF, SHARED CONTEXT and CITED CLAIMS, plus ordinary fishing reasoning that follows from them. Any number (weight, size, depth, "
         "temperature, line strength, time, count) must appear in that input; otherwise use words. Never mention regulations, licences or "
         "limits, anglers' names, tournaments, or any water that is not in public_waters. No markdown, no pipe characters. Write ASCII only. Every sentence must make physical sense: state a reason only if it really follows. "
         "Return JSON.")
SYS_J = ("You are a strict bass-fishing reviewer. You get the input notes and several guides written from them. Give each guide a verdict. "
         "'unsupported' = it contains a number, product, place or factual claim not in the notes and not ordinary reasoning from them, "
         "contradicts the notes, gives physically wrong or illogical fishing advice (including a reason that does not follow, or calling a warm Florida season a poor time for a warm-water method), or gives unsafe kayak advice. Otherwise 'supported'. In 'problem' quote "
         "the offending phrase and say why (empty when supported).")
BANNED = re.compile(r"\b(bag limit|creel|size limit|slot limit|licen[sc]e|closed season|regulation|tournament|kingsley|asbury)\b", re.I)
UNIT = re.compile(r"\s*(?:-\s*)?(?:oz|ounce|lb|pound|ft|foot|feet|in\b|inch|f\b|degree|:1|/0)", re.I)
NUM = re.compile(r"\d+(?:[./]\d+)?")


def load_topics():
    ctx = json.loads((SEEDS / "_context.json").read_text(encoding="utf8"))
    topics = []
    for f in sorted(SEEDS.glob("[a-z]*.json")):
        fam = json.loads(f.read_text(encoding="utf8"))
        topics += [{**t, "family": fam["family"], "family_name": fam["name"]} for t in fam["topics"]]
    slugs = [t["slug"] for t in topics]
    assert len(slugs) == len(set(slugs)), "duplicate topic slug"
    return ctx, topics


def claims(topic, cap=36):
    """Verified cited claims from the listed technique records, taken evenly across sources and fields."""
    pools = []
    for s in topic["src"]:
        r = json.loads((TECH / (s + ".json")).read_text(encoding="utf8"))
        for k in ("retrieve", "gear", "mistakes", "rigging", "conditions_claims", "north_florida"):
            pool = [c["text"] + (" [%s %s]" % (c["value"], c["unit"]) if c.get("value") not in (None, "") and c.get("unit") else "") for c in r.get(k, [])]
            if pool:
                pools.append(pool)
    out, i = [], 0
    while len(out) < cap and any(len(p) > i for p in pools):
        out += [p[i] for p in pools if len(p) > i]
        i += 1
    return list(dict.fromkeys(out))[:cap]


def notes(ctx, t):
    brief = {k: v for k, v in t.items() if k not in ("src", "slug", "family")}
    return ("TOPIC BRIEF:\n" + json.dumps(brief) + "\n\nSHARED CONTEXT:\n" + json.dumps(ctx) +
            "\n\nCITED CLAIMS:\n" + "\n".join("- " + c for c in claims(t)))


def chat(model, system, user, schema, seed, num_predict, temp):
    body = {"model": model, "stream": False, "format": schema, "think": False, "keep_alive": "10m",
            "options": {"temperature": temp, "seed": seed, "num_ctx": 16384, "num_predict": num_predict},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        return json.loads(json.loads(r.read())["message"]["content"])


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def gate(data, blob, waters):
    text = " \n".join(strings(data))
    known = set(NUM.findall(blob))
    for m in NUM.finditer(text):
        n = m.group(0)
        if n not in known and not (n in ("1", "2", "3", "4", "5") and not UNIT.match(text, m.end())):
            return "number %s is not in the notes" % n
    m = BANNED.search(text)
    if m:
        return "forbidden term: " + m.group(0)
    for name in re.findall(r"\bLake [A-Z][a-z]+(?: [A-Z][a-z]+)?|\b[A-Z][a-z]+ (?:Lake|River|Reservoir|Creek)\b", text):
        if not any(name in w or w in name for w in waters):
            return "water not in the public list: " + name
    return ""


def load_out(slug):
    f = OUT / (slug + ".json")
    return json.loads(f.read_text(encoding="utf8")) if f.exists() else {"writer": WRITER, "judge": JUDGE, "guides": {}}


def save_out(slug, rec):
    (OUT / (slug + ".json")).write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf8")


def write_pass(ctx, topics, rnd):
    done = 0
    for n, t in enumerate(topics, 1):
        rec = load_out(t["slug"])
        blob = notes(ctx, t)
        for call in CALLS:
            want = [g for g in call if g not in t.get("skip", []) and rec["guides"].get(g, {}).get("status") not in ("draft", "supported")]
            if not want:
                continue
            fix = "".join("\nPrevious %s was rejected: %s. Fix that." % (g, rec["guides"][g]["problem"]) for g in want if g in rec["guides"])
            user = blob + "\n\nWrite these guides:\n" + "\n".join("- %s: %s" % (g, BRIEF[g]) for g in want) + fix
            start = time.time()
            try:
                data = chat(WRITER, SYS_W, user, obj(**{g: SCHEMAS[g] for g in want}), 11 + 100 * rnd, 5000, 0.45)
            except (ValueError, OSError) as e:
                print("  write error %s: %s" % (t["slug"], str(e)[:80]), flush=True)
                continue
            for g in want:
                problem = gate(data[g], blob, ctx["public_waters"])
                rec["guides"][g] = {"status": "rejected" if problem else "draft", "problem": problem, "data": data[g]}
                if problem:
                    print("  gate %s/%s: %s" % (t["slug"], g, problem), flush=True)
            save_out(t["slug"], rec)
            done += 1
            print("write r%d %d/%d %s %s %.0fs" % (rnd, n, len(topics), t["slug"], "+".join(want), time.time() - start), flush=True)
    return done


def judge_pass(ctx, topics, rnd):
    for n, t in enumerate(topics, 1):
        rec = load_out(t["slug"])
        blob = notes(ctx, t)
        for call in CALLS:
            want = [g for g in call if g not in t.get("skip", []) and rec["guides"].get(g, {}).get("status") == "draft"]
            if not want:
                continue
            user = blob + "".join("\n\nGUIDE %s:\n%s" % (g, json.dumps(rec["guides"][g]["data"])) for g in want)
            verdict = obj(verdict={"type": "string", "enum": ["supported", "unsupported"]}, problem=S)
            try:
                v = chat(JUDGE, SYS_J, user, obj(**{g: verdict for g in want}), 5 + 100 * rnd, 1200, 0.1)
            except (ValueError, OSError) as e:
                print("  judge error %s: %s" % (t["slug"], str(e)[:80]), flush=True)
                continue
            for g in want:
                ok = v[g]["verdict"] == "supported"
                rec["guides"][g].update(status="supported" if ok else "rejected", problem="" if ok else v[g]["problem"][:300])
                if not ok:
                    print("  judge %s/%s: %s" % (t["slug"], g, v[g]["problem"][:120].encode("ascii", "replace").decode()), flush=True)
            save_out(t["slug"], rec)
        print("judge r%d %d/%d %s" % (rnd, n, len(topics), t["slug"]), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--rounds", type=int, default=3)
    a = ap.parse_args()
    ctx, topics = load_topics()
    for t in topics:
        claims(t)  # fail early on a bad source slug
    if a.only:
        topics = [t for t in topics if t["slug"] in a.only]
    OUT.mkdir(parents=True, exist_ok=True)
    for rnd in range(a.rounds):
        write_pass(ctx, topics, rnd)
        judge_pass(ctx, topics, rnd)
        left = [(t["slug"], g) for t in topics for g in GUIDES if g not in t.get("skip", []) and load_out(t["slug"])["guides"].get(g, {}).get("status") != "supported"]
        print("ROUND %d done: %d of %d guides not yet supported" % (rnd, len(left), sum(len(GUIDES) - len(t.get("skip", [])) for t in topics)), flush=True)
        if not left:
            break
    print("FINISHED. Unsupported: " + (", ".join("%s/%s" % x for x in left) or "none"), flush=True)


if __name__ == "__main__":
    main()
