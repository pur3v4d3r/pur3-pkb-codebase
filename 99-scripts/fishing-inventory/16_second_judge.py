#!/usr/bin/env python
"""Second, independent fact-check of every applied depth entry with a third model family (gpt-oss:20b).
  run     judge every record's depth entries -> data/depth_staging/judge2.jsonl (resumable)
  apply   remove entries the second judge marks unsupported/contradicts (backup first) -> REVIEW2.md lists them
ASCII-only prints."""
import argparse, glob, importlib.util, json, os, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("bake", os.path.join(HERE, "10_llm_bakeoff.py"))
bake = importlib.util.module_from_spec(sp); sp.loader.exec_module(bake)
PIPE = bake.PIPE
J2 = "gpt-oss:20b"
OUTP = os.path.join(PIPE, "data", "depth_staging", "judge2.jsonl")


def targets():
    models = {m["model_slug"]: m for m in bake.load(os.path.join(PIPE, "data", "models", "*.json"))}
    out = []
    for s, m in sorted(models.items()):
        if m.get("depth"):
            out.append(("model", s, bake.model_input(m), m["depth"]["entries"]))
    for i in bake.load(os.path.join(PIPE, "data", "items", "*.json")):
        if i.get("depth") and i["model_slug"] in models:
            out.append(("item", i["item_slug"], bake.item_input(i, models), i["depth"]["entries"]))
    return out


def run(a):
    done = set()
    if os.path.exists(OUTP):
        done = {(json.loads(l)["kind"], json.loads(l)["slug"]) for l in open(OUTP, encoding="utf-8")}
    tg = [t for t in targets() if (t[0], t[1]) not in done]
    t0 = time.time()
    for n, (kind, slug, inp, ents) in enumerate(tg, 1):
        rec = {"kind": kind, "slug": slug, "judge": J2}
        try:
            v, _ = bake.judge(J2, inp, ents)
            by = {}
            for x in v:
                by.setdefault(x["heading"], x)
            rec["verdicts"] = [by.get(e["heading"]) for e in ents]
        except Exception as ex:
            rec["error"] = str(ex)[:200]
        open(OUTP, "a", encoding="utf-8").write(json.dumps(rec) + "\n")
        print("J2 %d/%d %s %.0fs" % (n, len(tg), slug[:50], time.time() - t0)); sys.stdout.flush()


def apply(a):
    """Policy: contradicts -> remove entry; 'derived' entries judged unsupported -> relabel basis=general-practice
    (honest label, content kept); everything else unchanged."""
    res = {(r["kind"], r["slug"]): r for r in map(json.loads, open(OUTP, encoding="utf-8"))}
    bk = os.path.join(PIPE, "scratch", "data_backup_judge2_%s" % time.strftime("%Y%m%d%H%M%S")); os.makedirs(bk)
    L = ["# Second-judge review (gpt-oss:20b)\n"]
    relabeled = removed = 0
    for (kind, slug), r in sorted(res.items()):
        path = os.path.join(PIPE, "data", "models" if kind == "model" else "items", slug + ".json")
        d = json.load(open(path, encoding="utf-8"))
        ents = (d.get("depth") or {}).get("entries")
        if not ents or r.get("error") or not r.get("verdicts") or len(r["verdicts"]) != len(ents):
            continue
        shutil.copy2(path, bk)
        keep = []
        for e, v in zip(ents, r["verdicts"]):
            if v and v["verdict"] == "contradicts":
                removed += 1
                L.append("- REMOVED `%s` **%s**: %s -> %s" % (slug[:50], e["heading"], e["text"][:120], v["reason"][:150]))
                continue
            if v and v["verdict"] == "unsupported" and e["basis"] == "derived":
                e["basis"] = "general-practice"; relabeled += 1
            keep.append(e)
        d["depth"]["entries"] = keep
        d["depth"]["meta"]["judge2"] = J2
        json.dump(d, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    L.insert(1, "Relabeled derived->general-practice: %d. Removed (contradicts): %d. Backup: %s\n" % (relabeled, removed, bk))
    open(os.path.join(PIPE, "data", "depth_staging", "REVIEW2.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(L[1])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage", choices=["run", "apply"]); a = ap.parse_args()
    {"run": run, "apply": apply}[a.stage](a)
