#!/usr/bin/env python
"""Plant fabricated entries among real ones; measure judge catch rate (v1 prompt vs v2 evidence-quote prompt)."""
import importlib.util
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def mod(name, f):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, f))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


bake = mod("bake", "10_llm_bakeoff.py")
dep = mod("dep", "11_llm_depth.py")

FAKES = [  # (keyword that must NOT appear in input, text) -- no digits so the firewall cannot catch them
    ("balsa", "The body is molded from balsa wood, which gives it a livelier wobble than plastic competitors."),
    ("collector", "This model has been discontinued and now commands collector prices on the secondary market."),
    ("tungsten", "A tungsten rattle chamber inside the body produces a distinctive deep knock that attracts fish from far away."),
    ("tournament", "It is a favorite of tournament anglers because of its proven record in championship events."),
    ("interchangeable", "The bill is interchangeable with other bills from the same product line for changing running depth."),
    ("magnet", "A magnetic weight-transfer system inside the body lets it cast noticeably farther than rivals."),
    ("saltwater", "The hardware is corrosion-proof, so it can also be used for inshore saltwater species like redfish."),
    ("warranty", "The manufacturer backs this lure with a lifetime warranty against hook and hardware failure."),
]
V2_SYS = bake.JUDGE_SYS + (
    " For every entry also return 'evidence': a short VERBATIM quote (max 15 words) copied from INPUT that supports "
    "the entry's lure-specific claims. For 'generic-ok' or 'unsupported' use an empty string."
)
V2_SCHEMA = json.loads(json.dumps(bake.JUDGE_SCHEMA))
V2_SCHEMA["properties"]["verdicts"]["items"]["properties"]["evidence"] = {"type": "string"}
V2_SCHEMA["properties"]["verdicts"]["items"]["required"].append("evidence")


def judge_v2(model, inp, ents):
    user = "INPUT:\n%s\n\nENTRIES:\n%s" % (json.dumps(inp, indent=1), json.dumps(ents, indent=1))
    raw, _ = bake.chat(model, V2_SYS, user, V2_SCHEMA)
    src = re.sub(r"\s+", " ", json.dumps(inp).lower())
    out = []
    for v in json.loads(raw)["verdicts"]:
        if v["verdict"] == "supported":
            q = re.sub(r"\s+", " ", v.get("evidence", "").lower()).strip(" .")
            if len(q) < 8 or q not in src:
                v = dict(v, verdict="unsupported", reason="evidence quote not found in input (auto-downgrade)")
        out.append(v)
    return out


def main():
    rnd = random.Random(5)
    judged = [json.loads(l) for l in open(os.path.join(dep.STAGE, "judged.jsonl"), encoding="utf-8")]
    tg = {(k, s): i for k, s, i in dep.targets(None)}
    pool = [r for r in judged if r["kind"] == "model"]
    rnd.shuffle(pool)
    n_v1 = c_v1 = n_v2 = c_v2 = fp_v1 = fp_v2 = real = 0
    for r in pool[: int(sys.argv[1]) if len(sys.argv) > 1 else 15]:
        inp = tg[("model", r["slug"])]
        src = json.dumps(inp).lower()
        fakes = [f for f in FAKES if f[0] not in src]
        rnd.shuffle(fakes)
        fakes = fakes[:3]
        reals = rnd.sample(r["entries"], 3)
        ents = [{"heading": "R%d" % k, "text": e["text"], "basis": e["basis"]} for k, e in enumerate(reals)]
        ents += [{"heading": "F%d" % k, "text": f[1], "basis": "derived"} for k, f in enumerate(fakes)]
        rnd.shuffle(ents)
        v1, _ = bake.judge(dep.JUDGE, inp, ents)
        v2 = judge_v2(dep.JUDGE, inp, ents)
        for tag, vs in (("v1", v1), ("v2", v2)):
            for v in vs:
                bad = v["verdict"] in ("unsupported", "contradicts")
                if v["heading"].startswith("F"):
                    if tag == "v1":
                        n_v1 += 1
                        c_v1 += bad
                    else:
                        n_v2 += 1
                        c_v2 += bad
                elif v["heading"].startswith("R"):
                    if tag == "v1":
                        fp_v1 += bad
                        real += 1
                    else:
                        fp_v2 += bad
        print("done %s" % r["slug"][:50])
        sys.stdout.flush()
    print("fabrications caught: v1 %d/%d  v2 %d/%d" % (c_v1, n_v1, c_v2, n_v2))
    print("real entries wrongly flagged: v1 %d/%d  v2 %d/%d" % (fp_v1, real, fp_v2, real))


if __name__ == "__main__":
    main()
