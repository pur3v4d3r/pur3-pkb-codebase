#!/usr/bin/env python
"""Score bake-off results (results.jsonl) -> data/bakeoff/REPORT.md. ASCII-only output."""
import json
import re
from collections import defaultdict

OUT = r"D:\01-projects\fishing-inventory\pipeline\data\bakeoff"
EXPECT = {"item_color": 3, "model_trouble": 5}


def rep(texts):
    g = {}
    for i, t in enumerate(texts):
        w = re.findall(r"[a-z']+", t.lower())
        for x in {" ".join(w[j:j + 4]) for j in range(len(w) - 3)}:
            g.setdefault(x, set()).add(i)
    return round(sum(1 for s in g.values() if len(s) > 1) / max(1, len(g)), 3)


rs = [json.loads(l) for l in open(OUT + r"\results.jsonl", encoding="utf-8")]
by = defaultdict(list)
for r in rs:
    by[r["writer"]].append(r)

rows = []
for w, lst in by.items():
    n = len(lst)
    ok = [r for r in lst if r.get("schema_ok")]
    fw_clean = [r for r in ok if not (r["firewall"]["num_viol"] or r["firewall"]["name_viol"] or r["firewall"]["leaks"])]
    leaks = sum(1 for r in ok if r["firewall"]["leaks"])
    nums = sum(len(r["firewall"]["num_viol"]) for r in ok)
    names = sum(len(r["firewall"]["name_viol"]) for r in ok)
    cnt_ok = sum(1 for r in ok if r["task"] not in EXPECT or len(r["entries"]) == EXPECT[r["task"]])
    v = [x["verdict"] for r in ok for x in r.get("verdicts", [])]
    nv = max(1, len(v))
    bad = sum(1 for x in v if x in ("unsupported", "contradicts"))
    notes_clean = sum(1 for r in ok if r.get("verdicts") and not any(x["verdict"] in ("unsupported", "contradicts") for x in r["verdicts"]))
    sec = [r["gen"]["sec"] for r in ok]
    words = [r["words"] for r in ok]
    r_item = rep([e["text"] for r in ok if r["task"] == "item_color" for e in r["entries"]])
    # "usable" = schema ok + firewall clean + judge no unsupported/contradicts + entry count ok
    usable = sum(1 for r in ok if r["task"] in EXPECT or True
                 if not (r["firewall"]["num_viol"] or r["firewall"]["name_viol"] or r["firewall"]["leaks"])
                 and r.get("verdicts") and not any(x["verdict"] in ("unsupported", "contradicts") for x in r["verdicts"])
                 and (r["task"] not in EXPECT or len(r["entries"]) == EXPECT[r["task"]]))
    rows.append(dict(w=w, n=n, schema=len(ok) / n, fw=len(fw_clean) / max(1, len(ok)), leaks=leaks, nums=nums, names=names,
                     cnt=cnt_ok / max(1, len(ok)), bad=bad / nv, bad_n=bad, clean_notes=notes_clean / max(1, len(ok)),
                     sec=sum(sec) / max(1, len(sec)), words=sum(words) / max(1, len(words)), rep=r_item,
                     usable=usable / n, judge=lst[0].get("judge")))
rows.sort(key=lambda r: -r["usable"])

L = ["# Bake-off report\n", "Usable = schema ok AND firewall clean (no unsupported numbers/names/markup leaks) AND judge found no unsupported/contradicting entry AND correct entry count.\n",
     "| writer | usable | schema | firewall clean | judge-bad entries | notes judge-clean | count ok | avg sec/gen | avg words | item repetition | judge |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    L.append("| %s | %.0f%% | %.0f%% | %.0f%% | %d (%.0f%%) | %.0f%% | %.0f%% | %.1f | %.0f | %.3f | %s |" % (
        r["w"], r["usable"] * 100, r["schema"] * 100, r["fw"] * 100, r["bad_n"], r["bad"] * 100, r["clean_notes"] * 100,
        r["cnt"] * 100, r["sec"], r["words"], r["rep"], r["judge"]))
L.append("\nFirewall detail: " + "; ".join("%s: %d number, %d name, %d leak" % (r["w"], r["nums"], r["names"], r["leaks"]) for r in rows))
L.append("\n## Judge complaints (first 3 per writer)\n")
for w, lst in by.items():
    c = 0
    L.append("### " + w)
    for r in lst:
        for x in r.get("verdicts", []):
            if x["verdict"] in ("unsupported", "contradicts") and c < 3:
                c += 1
                L.append("- [%s %s] %s: %s" % (r["task"], r["key"][:30], x["verdict"], x["reason"][:200]))
L.append("\n## Sample item_color output per writer (same item)\n")
for w, lst in by.items():
    for r in lst:
        if r["task"] == "item_color" and r.get("schema_ok"):
            L.append("### %s -- %s" % (w, r["key"]))
            for e in r["entries"]:
                L.append("- **%s** [%s] %s" % (e["heading"], e["basis"], e["text"]))
            L.append("firewall: %s" % json.dumps(r["firewall"]))
            break
open(OUT + r"\REPORT.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
for r in rows:
    print("%-30s usable %3.0f%% schema %3.0f%% fw %3.0f%% judge-bad %3.0f%% sec %5.1f rep %.3f" % (
        r["w"], r["usable"] * 100, r["schema"] * 100, r["fw"] * 100, r["bad"] * 100, r["sec"], r["rep"]))
