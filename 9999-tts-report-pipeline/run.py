"""Command line for the report-to-audiobook pipeline.

    python run.py script  [report ...]   build the spoken script only (no audio)
    python run.py render  [report ...]   script, then audio (.m4b)
    python run.py check   [report ...]   listen back to rendered clips and list faults
    python run.py audition               the same passage in every voice

Reports are file names or paths; leave them out to process the whole reports folder.
"""
from __future__ import annotations

import argparse
import functools
import json
import os
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
VAULT = HERE.parent
SETTINGS = yaml.safe_load((HERE / "config/settings.yaml").read_text(encoding="utf-8"))
DATA = Path(SETTINGS["paths"]["data"])
os.environ.setdefault("HF_HOME", str(DATA / "models"))     # before any model import

from ttsp.llm import Narrator                              # noqa: E402
from ttsp.script import ScriptBuilder, Segment, readable   # noqa: E402

AUDITION_TEXT = (
    "Definition. Suspending hard jerkbait. When the water drops to 58 degrees Fahrenheit, a Florida bass "
    "will rarely chase a fast lure. Twitch a four and a half inch bait twice on 10 to 12 pound "
    "fluorocarbon, then let it hang, perfectly still, for eight seconds. Why does that work? "
    "Because in the Saint Johns River, stillness looks like an easy meal."
)


def voices() -> dict:
    return yaml.safe_load((HERE / "config/voices.yaml").read_text(encoding="utf-8"))


def find_reports(names: list[str]) -> list[Path]:
    folder = (HERE / SETTINGS["paths"]["reports"]).resolve()
    if not names:
        return sorted(folder.glob("*.md"))
    found = []
    for name in names:
        path = Path(name) if Path(name).exists() else folder / name
        if path.is_dir():
            found += sorted(path.glob("*.md"))
        elif path.exists():
            found.append(path)
        else:
            sys.exit(f"Report not found: {name}")
    return found


def build_scripts(reports: list[Path], use_llm: bool) -> list[tuple[Path, list[Segment]]]:
    lexicon = yaml.safe_load((HERE / "config/lexicon.yaml").read_text(encoding="utf-8"))
    narrator = Narrator(SETTINGS["llm"], DATA / "work/llm-cache", use_llm)
    builder = ScriptBuilder(SETTINGS, lexicon, narrator)
    results = []
    for report in reports:
        segments = builder.build(report)
        out = DATA / "work/scripts" / report.stem
        out.parent.mkdir(parents=True, exist_ok=True)
        out.with_suffix(".txt").write_text(readable(segments), encoding="utf-8")
        out.with_suffix(".json").write_text(
            json.dumps([s.to_dict() for s in segments], indent=1, ensure_ascii=False), encoding="utf-8")
        words = sum(len(s.text.split()) for s in segments)
        print(f"{report.stem}: {words:,} spoken words, about {words / 150 / 60:.1f} h")
        results.append((report, segments))
    narrator.unload()
    for warning in narrator.warnings:
        print("WARNING:", warning)
    return results


def respellings(name: str) -> dict:
    table = yaml.safe_load((HERE / "config/pronounce.yaml").read_text(encoding="utf-8"))
    return table["kokoro" if voices()[name]["engine"] == "kokoro" else "qwen"]


def engine_loader(name: str):
    from ttsp import engines
    spec = voices()[name]
    return functools.cache(lambda: engines.load(name, spec, SETTINGS["speed"], DATA / "voices", VAULT,
                                                SETTINGS["primer"], respellings(name)))


def clip_store(name: str):
    from ttsp.audio import ClipStore
    return ClipStore(DATA / "work/clips" / name, json.dumps([voices()[name], SETTINGS["speed"], SETTINGS["primer"], respellings(name)]))


def render(reports: list[Path], voice: str, use_llm: bool) -> None:
    from ttsp.audio import assemble, split_text
    load = engine_loader(voice)
    retake = SETTINGS["watch_words"] and voices()[voice]["engine"] != "kokoro"   # Kokoro repeats itself exactly
    for number, report in enumerate(reports, 1):
        [(_, segments)] = build_scripts([report], use_llm)
        store = clip_store(voice)
        texts = [p for s in segments for p in split_text(s.text, SETTINGS["max_clip_chars"])]
        suspect = store.render(texts, load)
        if retake:
            from ttsp.check import transcriber
            for text in store.repair(texts, load, transcriber(), SETTINGS["watch_words"], SETTINGS["retries"]):
                print("WARNING: a watched word still sounds wrong in:", text[:100])
        for text in suspect:
            print("WARNING: check this clip by ear:", text[:100])
        out = DATA / "output" / voice / f"{number:02d}-{report.stem}.m4b" if len(reports) > 1 else DATA / "output" / voice / f"{report.stem}.m4b"
        seconds = assemble(segments, store, SETTINGS, segments[0].text.rstrip("."), "Report narration", out)
        print(f"wrote {out}  ({seconds / 60:.1f} min)")


def check(reports: list[Path], voice: str) -> None:
    from ttsp.audio import split_text
    from ttsp.check import compare, transcriber
    store, hear, watch = clip_store(voice), transcriber(), SETTINGS["watch_words"]
    for report in reports:
        script = DATA / "work/scripts" / f"{report.stem}.json"
        if not script.exists():
            print(f"{report.stem}: not rendered yet")
            continue
        texts = [p for s in json.loads(script.read_text(encoding="utf-8"))
                 for p in split_text(s["text"], SETTINGS["max_clip_chars"])]
        flagged = 0
        for text in texts:
            path = store.path(text)
            problems = compare(text, hear(path), watch) if path.exists() else ["not rendered"]
            if problems:
                flagged += 1
                print(f"- {'; '.join(problems)}\n    in: {text[:110]}\n    file: {path.name}")
        print(f"{report.stem}: {flagged} of {len(texts)} clips flagged")


def audition(only: list[str]) -> None:
    import soundfile as sf
    from ttsp.audio import split_text
    from ttsp.engines import _free_gpu
    folder = DATA / "output/audition"
    folder.mkdir(parents=True, exist_ok=True)
    for name in only or voices():
        try:
            store = clip_store(name)
            pieces = split_text(AUDITION_TEXT, SETTINGS["max_clip_chars"])
            store.render(pieces, engine_loader(name))
            audio = [sf.read(store.path(p))[0] for p in pieces]
            import numpy as np
            sf.write(folder / f"{name}.wav", np.concatenate(audio), 24000)
            print("wrote", folder / f"{name}.wav")
        except Exception as exc:                            # one bad voice shouldn't stop the rest
            print(f"FAILED {name}: {type(exc).__name__}: {exc}")
        _free_gpu()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["script", "render", "check", "audition"])
    parser.add_argument("reports", nargs="*", help="reports (or voice names for 'audition')")
    parser.add_argument("--voice", default=SETTINGS["voice"])
    parser.add_argument("--no-llm", action="store_true", help="read tables row by row, skip diagrams")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    if args.command == "audition":
        audition(args.reports)
    elif args.command == "script":
        build_scripts(find_reports(args.reports), not args.no_llm)
    elif args.command == "check":
        check(find_reports(args.reports), args.voice)
    else:
        render(find_reports(args.reports), args.voice, not args.no_llm)


if __name__ == "__main__":
    main()
