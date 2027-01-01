#!/usr/bin/env python3
"""54_build_llm_pack.py - build the upload bundle for an LLM that cannot read this PC.

Writes markdown files to D:\\01-projects\\fishing-inventory\\llm_pack\\ (outside Git: it holds app source).
Never includes: _private/, phone backups, private-water notes, local.properties, keys, images, databases.

  python 54_build_llm_pack.py                          core set (start, state, app source, vault samples)
  python 54_build_llm_pack.py --scripts                also the PC pipeline scripts
  python 54_build_llm_pack.py --knowledge locations seasons
                                                       also those note folders, for fishing questions
ASCII-only prints.
"""
import argparse
import importlib.util
import re
import subprocess
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAULT_ROOT = HERE.parent.parent
VAULT = VAULT_ROOT / "9999-fishing-inventory"
PROJ = Path(r"D:\01-projects\fishing-inventory")
PIPE, APP, OUT = PROJ / "pipeline", PROJ / "app", PROJ / "llm_pack"
STARTER = VAULT / "_scripts" / "starter-external-llm.md"
KNOWLEDGE = ["techniques", "locations", "guides", "seasons", "models", "catalog", "lures", "permanent-notes", "mocs"]
PART_CHARS = 350_000  # split point, roughly 90k tokens
EMAIL = re.compile(r"[\w.+-]+@(?:gmail|outlook|hotmail|yahoo|icloud|proton)\.\w+")
SECRET = re.compile(r"(?:ghp_|github_pat_|sk-|AIza)[A-Za-z0-9_-]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def private_waters():
    """Slugs from region_notes.PRIVATE, so this list cannot drift from the generator's."""
    spec = importlib.util.spec_from_file_location("region_notes", HERE / "region_notes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return set(mod.PRIVATE)


def block(path, label, text=None):
    text = read(path) if text is None else text
    lang = {".py": "python", ".kt": "kotlin", ".kts": "kotlin", ".sql": "sql", ".sh": "bash",
            ".xml": "xml", ".json": "json", ".md": "markdown"}.get(path.suffix, "")
    fence = "`" * max(4, 1 + max((len(m) for m in re.findall(r"`{3,}", text)), default=0))
    return f"## FILE: {label}\n\n{fence}{lang}\n{text.rstrip()}\n{fence}\n\n"


def trim_note(text):
    """Drop generated visuals and styling, which cost tokens and carry no new facts."""
    text = re.sub(r"<!-- VISUALS-START -->.*?<!-- VISUALS-END -->", "", text, flags=re.S)
    text = re.sub(r"^```(?:dataviewjs|dataview|meta-bind|mermaid|chart)[^\n]*\n.*?^```\s*?$", "", text, flags=re.S | re.M)
    text = re.sub(r"</?span[^>]*>|<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", text)


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip() if r.returncode == 0 else "(git failed)"


def emit(name, title, blocks, manifest):
    """Write blocks to one or more files, keeping each under PART_CHARS where possible."""
    parts, cur = [], ""
    for b in blocks:
        if cur and len(cur) + len(b) > PART_CHARS:
            parts.append(cur)
            cur = ""
        cur += b
    if cur:
        parts.append(cur)
    for i, body in enumerate(parts, 1):
        fname = f"{name}.md" if len(parts) == 1 else f"{name}-part{i}.md"
        body = EMAIL.sub("[email removed]", body)
        if SECRET.search(body):
            raise SystemExit(f"STOPPED: possible secret in {fname}. Nothing more written.")
        text = f"# {title}{'' if len(parts) == 1 else f' (part {i} of {len(parts)})'}\n\n{body}"
        (OUT / fname).write_text(text, encoding="utf-8", newline="\n")
        manifest.append((fname, len(text) // 4))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scripts", action="store_true")
    ap.add_argument("--knowledge", nargs="+", choices=KNOWLEDGE, default=[])
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("[0-9][0-9]-*.md"):  # only files this script made
        old.unlink()
    manifest, skip = [], private_waters()

    state = [PIPE / n for n in ("PROJECT_PLAN_PHASE7.md", "PROJECT_PLAN_PHASE6.md", "DECISIONS.md",
                                "PROGRESS.md", "BATCH_INTAKE_GUIDE.md")]
    emit("01-project-state", "Project state: plans, decisions, history",
         [block(p, f"pipeline/{p.name}") for p in state if p.exists()], manifest)

    src = sorted(p for p in (APP / "app" / "src").rglob("*") if p.suffix in {".kt", ".xml"} and "drawable" not in p.parts)
    src += [APP / "settings.gradle.kts", APP / "build.gradle.kts", APP / "app" / "build.gradle.kts",
            HERE / "app_schema.sql"]
    emit("02-app-source", "Android app source",
         [block(p, p.relative_to(APP).as_posix() if APP in p.parents else f"99-scripts/fishing-inventory/{p.name}")
          for p in src], manifest)

    tree = ["| Folder | Notes |", "|---|---|"]
    tree += [f"| {d.name}/ | {len(list(d.rglob('*.md')))} |" for d in sorted(VAULT.iterdir())
             if d.is_dir() and not d.name.startswith("_")]
    samples = ["moc-fishing-tackle-inventory.md"]
    for d in ("lures", "models", "techniques", "locations", "permanent-notes"):
        found = next((p for p in sorted((VAULT / d).rglob("*.md")) if p.stem not in skip), None)
        if found:
            samples.append(found.relative_to(VAULT).as_posix())
    emit("03-vault-map-and-samples", "Mini-vault map and one sample of each note type",
         ["\n".join(tree) + "\n\n"] + [block(VAULT / s, s) for s in samples], manifest)

    if args.scripts:
        files = [p for d in (HERE, HERE.parent / "fishing-rag") for p in sorted(d.glob("*"))
                 if p.suffix in {".py", ".sh"}]
        emit("04-pc-scripts", "PC pipeline and RAG scripts",
             [block(p, p.relative_to(VAULT_ROOT).as_posix()) for p in files], manifest)

    for n, folder in enumerate(args.knowledge, 10):
        notes = [p for p in sorted((VAULT / folder).rglob("*.md")) if p.stem not in skip]
        emit(f"{n}-knowledge-{folder}", f"Mini-vault notes: {folder}",
             [block(p, p.relative_to(VAULT).as_posix(), trim_note(read(p))) for p in notes], manifest)

    head = (f"Snapshot built {date.today().isoformat()}. Vault commit {git(VAULT_ROOT, 'log', '-1', '--format=%h %ad', '--date=short')}. "
            f"App commit {git(APP, 'log', '-1', '--format=%h %ad', '--date=short')}. "
            f"Uncommitted app files: {len(git(APP, 'status', '--porcelain').splitlines())}.\n\n"
            "Files uploaded with this one (anything not listed was left out on purpose or not requested):\n\n"
            + "".join(f"- `{f}` (about {t:,} tokens)\n" for f, t in manifest))
    start = read(STARTER).replace("<!-- SNAPSHOT -->", head)
    (OUT / "00-START-HERE.md").write_text(start, encoding="utf-8", newline="\n")

    for f, t in [("00-START-HERE.md", len(start) // 4)] + manifest:
        print(f"{f:44} ~{t:>8,} tokens")
    print(f"total ~{len(start) // 4 + sum(t for _, t in manifest):,} tokens in {OUT}")


if __name__ == "__main__":
    main()
