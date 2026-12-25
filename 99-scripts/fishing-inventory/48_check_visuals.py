#!/usr/bin/env python3
"""48_check_visuals.py - static checks on the visual blocks: chart YAML, dataviewjs syntax (node --check), Mermaid parse,
text-diagram width. Meta-Bind fields are checked by 24_check_metabind.py. Cannot prove a block renders in Obsidian."""
import re, subprocess, sys, tempfile
from pathlib import Path

import yaml

import visuals

CHECKER = Path(r"D:\01-projects\fishing-inventory\tools\mermaid-check")
errs, counts, mer = [], {}, []
files = [f for f in visuals.VAULT.rglob("*.md") if visuals.START in f.read_text(encoding="utf-8")]
with tempfile.TemporaryDirectory() as d:
    for n, f in enumerate(files):
        block = f.read_text(encoding="utf-8").split(visuals.START)[1].split(visuals.END)[0]
        for i, (lang, code) in enumerate(re.findall(r"(?ms)^```([\w-]*)\n(.*?)^```$", block)):
            counts[lang] = counts.get(lang, 0) + 1
            if lang == "chart":
                y = yaml.safe_load(code)
                if any(len(s["data"]) != len(y["labels"]) for s in y["series"]):
                    errs.append(f"{f.stem}: chart series length differs from labels")
            elif lang == "dataviewjs":
                p = Path(d) / f"{n}-{i}.js"
                p.write_text("async () => {\n" + code + "\n}\n", encoding="utf-8")
                r = subprocess.run(["node", "--check", str(p)], capture_output=True, text=True)
                if r.returncode:
                    errs.append(f"{f.stem}: dataviewjs syntax {r.stderr[:150]}")
            elif lang == "text" and max(map(len, code.splitlines())) > 80:
                errs.append(f"{f.stem}: text diagram wider than 80")
            elif lang == "mermaid":
                mer.append(f"# {f.stem}\n```mermaid\n{code}```\n")
    (Path(d) / "m").mkdir()
    for i, m in enumerate(mer):
        (Path(d) / "m" / f"{i}.md").write_text(m, encoding="utf-8")
    r = subprocess.run(["node", "check.mjs", str(Path(d) / "m")], cwd=CHECKER, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout.strip().encode("ascii", "replace").decode())
    if " failed 0 " not in r.stdout:
        errs.append("mermaid parse failures, see check.mjs failed.json")
print("files", len(files), "blocks", counts, "errors", len(errs))
for e in errs:
    print(" -", e.encode("ascii", "replace").decode())
sys.exit(1 if errs else 0)
