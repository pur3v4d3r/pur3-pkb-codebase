#!/usr/bin/env python
"""Regenerate the 36 depth blocks (1 model + 35 items) of Strike King KVD 2.5 that echoed the template phrase 'larger shad'
(judge_v2 rule template-phrase-larger-shad). Same writer/judge/firewall/survivor rules as 11_llm_depth.py; extra writer rule added.
Backup first; applies only when >=60% of entries survive AND the phrase rule no longer fires. ASCII-only."""
import importlib.util, json, os, shutil, sys, time
here = os.path.dirname(os.path.abspath(__file__))
def load(name, fn):
    sp = importlib.util.spec_from_file_location(name, os.path.join(here, fn)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
d11 = load("d11", "11_llm_depth.py")
bake = d11.bake
REPORT = json.load(open(os.path.join(d11.DATA, "judge_v2_report.json"), encoding="utf8"))
want = set()  # scan current data (slugs in the old report predate the unconfirmed-rename)
for kind_, sub_ in (("model", "models"), ("item", "items")):
    for fn_ in os.listdir(os.path.join(d11.DATA, sub_)):
        dd_ = json.load(open(os.path.join(d11.DATA, sub_, fn_), encoding="utf8"))
        if any("larger shad" in e["text"].lower() for e in (dd_.get("depth") or {}).get("entries", [])):
            want.add((kind_, fn_[:-5]))
EXTRA = ("\n\nEXTRA RULE: Do not write the words 'larger shad'. If the input lists shad as forage, say 'shad' and describe only the color, "
         "belly, back or markings visible in the input. Do not repeat the same sentence shape across entries.")
tg = [(k, s, inp) for k, s, inp in d11.targets(None) if (k, s) in want]
print("targets", len(tg))
bk = os.path.join(d11.PIPE, "scratch", "data_backup_kvd25_%s" % time.strftime("%Y%m%d%H%M%S")); os.makedirs(bk)
applied = kept_total = ent_total = 0
for n, (kind, slug, inp) in enumerate(tg, 1):
    ents = []
    try:
        for t in d11.task_names(kind):
            user = "TASK: %s\n\nINPUT:\n%s" % (d11.TASKS[t], json.dumps(inp, indent=1)) + EXTRA
            raw, _ = bake.chat(d11.WRITER, d11.SYSTEM, user, bake.SCHEMA)
            for e in json.loads(raw)["entries"]:
                e["text"] = d11.sanitize(e["text"]); e["heading"] = d11.sanitize(e["heading"]); ents.append(e)
        ents = [e for e in ents if "larger shad" not in e["text"].lower()]
        fw = d11.firewall(ents, inp)
        v, _ = bake.judge(d11.JUDGE, inp, ents)
        by = {}
        for x in v: by.setdefault(x["heading"], x)
        rec = {"entries": ents, "fw": fw, "verdicts": [by.get(e["heading"]) for e in ents]}
        keep, drops = d11.survivors(rec)
    except Exception as ex:
        print("ERR", slug, str(ex)[:100]); continue
    ent_total += len(ents); kept_total += len(keep)
    ok = keep and len(keep) >= d11.MIN_KEEP * len(ents)
    if ok:
        path = os.path.join(d11.DATA, "models" if kind == "model" else "items", slug + ".json")
        shutil.copy2(path, os.path.join(bk, os.path.basename(path)))
        d = json.load(open(path, encoding="utf8"))
        d["depth"] = {"entries": keep, "meta": {"writer": d11.WRITER, "judge": d11.JUDGE, "prompt_version": d11.PROMPT_VERSION + "+kvd25",
                      "generated_at": time.strftime("%Y-%m-%d")}}
        json.dump(d, open(path, "w", encoding="utf8"), indent=1, ensure_ascii=False); applied += 1
    print("%d/%d %s kept %d/%d %s" % (n, len(tg), slug[:55], len(keep), len(ents), "APPLIED" if ok else "SKIPPED(old kept)")); sys.stdout.flush()
print("applied", applied, "entries kept", kept_total, "of", ent_total, "backup", bk)
