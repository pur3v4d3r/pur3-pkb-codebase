"""Apply chart-verification results to items_staging (Session 4).

- match == confident (chart image viewed, proposed_color set, chart_url http) -> color=<official name>,
  color_confirmed=true, id_confidence=high, needs_human_review=false, evidence gets the chart URL.
- match == candidate -> adds 'color candidates: ...' to review_reasons (stays medium).
- Item slugs are NOT renamed (Session 5 renames when notes are generated).
- Models in --hold are downgraded to candidate handling (cross-model swatch use).
- Every change is appended to data/session4_changes.json.
Usage: python 04_apply_chart_verification.py [--dry-run] [--hold slug,slug]
"""
import argparse
import glob
import json
import os

W = r"D:\01-projects\fishing-inventory\pipeline"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--hold", default="")
    a = ap.parse_args()
    hold = {s for s in a.hold.split(",") if s}

    idx = {}
    for f in glob.glob(os.path.join(W, "data", "items_staging", "*", "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        if isinstance(d, dict) and d.get("item_slug"):
            idx.setdefault(d["item_slug"], []).append(f)

    log, missing = [], []
    for vf in sorted(glob.glob(os.path.join(W, "data", "chart_verification", "*.json"))):
        v = json.load(open(vf, encoding="utf-8"))
        url = v.get("chart_url", "")
        ok_chart = bool(v.get("chart_image_viewed")) and url.startswith("http") and v["model_slug"] not in hold
        for it in v["items"]:
            files = idx.get(it["item_slug"])
            if not files:
                missing.append(it["item_slug"])
                continue
            mt = it["match"]
            if mt == "confident" and not (ok_chart and it.get("proposed_color")):
                mt = "candidate"
            if mt == "none":
                continue
            for f in files:
                d = json.load(open(f, encoding="utf-8"))
                before = (d["color"], d["id_confidence"])
                if mt == "confident":
                    d["color"] = it["proposed_color"]
                    d["color_confirmed"] = True
                    d["id_confidence"] = "high"
                    d["needs_human_review"] = False
                    d["review_reasons"] = [r for r in d.get("review_reasons", [])
                                           if not r.startswith(("color-name-unconfirmed", "color candidates"))]
                    d["review_reasons"].append("chart-matched by agent (session 4); user may re-verify")
                    ev = d["provenance"].get("identification_evidence", "")
                    d["provenance"]["identification_evidence"] = (
                        ev + f" | Session 4 chart match '{it['proposed_color']}': {url} ; {it.get('evidence', '')}")
                else:
                    names = it.get("candidate_names") or ([it["proposed_color"]] if it.get("proposed_color") else [])
                    if not names:
                        continue
                    r = [x for x in d.get("review_reasons", []) if not x.startswith("color candidates")]
                    r.append("color candidates (session 4, unverified): " + ", ".join(names))
                    d["review_reasons"] = r
                log.append({"item_slug": it["item_slug"], "action": mt, "before": before,
                            "after": [d["color"], d["id_confidence"]], "chart_url": url})
                if not a.dry_run:
                    json.dump(d, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    if not a.dry_run:
        json.dump(log, open(os.path.join(W, "data", "session4_changes.json"), "w", encoding="utf-8"),
                  indent=2, ensure_ascii=False)
    c = {}
    for e in log:
        c[e["action"]] = c.get(e["action"], 0) + 1
    print("applied" if not a.dry_run else "dry-run", c, "missing slugs:", len(missing))
    for m in missing:
        print("  missing", m)


if __name__ == "__main__":
    main()
