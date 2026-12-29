"""Render segments to cached clips and stitch them into a chaptered M4B."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import time
from pathlib import Path

import numpy as np
import soundfile as sf

RATE = 24000


def split_text(text: str, limit: int) -> list[str]:
    """Break a long paragraph into clips at sentence, then clause, boundaries."""
    if len(text) <= limit:
        return [text]
    pieces: list[str] = []
    for sent in re.split(r"(?<=[.?!])\s+(?=[\"'(A-Z0-9])", text):
        while len(sent) > limit:
            cut = max(sent.rfind(mark, limit // 3, limit) for mark in ("; ", ": ", ", "))
            if cut < 0:
                cut = sent.rfind(" ", 0, limit)
            if cut <= 0:
                break
            pieces.append(sent[:cut + 1].strip())
            sent = sent[cut + 1:].strip()
        pieces.append(sent)
    merged = [pieces[0]]
    for piece in pieces[1:]:
        if len(merged[-1]) + len(piece) < limit:
            merged[-1] += " " + piece
        else:
            merged.append(piece)
    return merged


def _plausible(text: str, seconds: float) -> bool:
    """Catch runaway or truncated generations by their length."""
    if len(text) < 40:
        return 0.2 < seconds < 12
    return len(text) / 30 < seconds < len(text) / 7


class ClipStore:
    def __init__(self, clips_dir: Path, voice_key: str):
        self.dir, self.key = clips_dir, voice_key
        clips_dir.mkdir(parents=True, exist_ok=True)

    def path(self, text: str) -> Path:
        return self.dir / (hashlib.sha1(f"{self.key}\n{text}".encode()).hexdigest() + ".wav")

    def repair(self, texts: list[str], load_engine, hear, watch: dict, retries: int, log=print) -> list[str]:
        """Re-record clips where a watched word sounds wrong, keeping the best take."""
        from .check import compare
        verdicts = self.dir / "checked.json"
        seen = json.loads(verdicts.read_text(encoding="utf-8")) if verdicts.exists() else {}

        def faults(text, path):
            return sum(p.startswith("'") for p in compare(text, hear(path), watch))

        watched = [t for t in dict.fromkeys(texts)
                   if set(watch) & set(re.findall(r"[a-z]+", t.lower())) and self.path(t).name not in seen]
        best = {t: faults(t, self.path(t)) for t in watched}
        first = sum(1 for n in best.values() if n)
        trial = self.dir / "trial.tmp"
        for _ in range(retries):
            wrong = [t for t, n in best.items() if n]
            if not wrong:
                break
            engine = load_engine()
            for i in range(0, len(wrong), engine.batch_size):
                batch = wrong[i:i + engine.batch_size]
                for text, (audio, sr) in zip(batch, engine.speak(batch)):
                    if not _plausible(text, len(audio) / sr):
                        continue
                    sf.write(trial, audio, sr, format="WAV", subtype="PCM_16")
                    score = faults(text, trial)
                    if score < best[text]:
                        trial.replace(self.path(text))
                        best[text] = score
        trial.unlink(missing_ok=True)
        seen.update({self.path(t).name: n for t, n in best.items()})
        verdicts.write_text(json.dumps(seen), encoding="utf-8")
        wrong = [t for t, n in best.items() if n]
        if watched:
            log(f"  pronunciation: {first} of {len(watched)} clips needed another take, {len(wrong)} still wrong")
        return wrong

    def render(self, texts: list[str], load_engine, log=print) -> list[str]:
        """Synthesize whatever is not cached. Returns the texts that still sound wrong."""
        todo = sorted({t for t in texts if not self.path(t).exists()}, key=len)
        if not todo:
            return []
        engine, suspect, started, done = load_engine(), [], time.time(), 0
        for i in range(0, len(todo), engine.batch_size):
            batch = todo[i:i + engine.batch_size]
            for text, (audio, sr) in zip(batch, engine.speak(batch)):
                for _ in range(2):
                    if _plausible(text, len(audio) / sr):
                        break
                    audio, sr = engine.speak([text])[0]
                else:
                    if not _plausible(text, len(audio) / sr):
                        suspect.append(text)
                if sr != RATE:
                    raise ValueError(f"engine returned {sr} Hz, expected {RATE}")
                tmp = self.path(text).with_suffix(".tmp")
                sf.write(tmp, audio, sr, format="WAV", subtype="PCM_16")
                tmp.replace(self.path(text))
            done += len(batch)
            if done % 40 < engine.batch_size or done == len(todo):
                log(f"  {done}/{len(todo)} clips, {time.time() - started:.0f}s")
        return suspect


def _silence(ms: float) -> np.ndarray:
    return np.zeros(int(RATE * ms / 1000), dtype=np.float32)


def _earcon() -> np.ndarray:
    t = np.linspace(0, 0.45, int(RATE * 0.45), endpoint=False)
    tone = np.sin(2 * np.pi * 660 * t) + 0.6 * np.sin(2 * np.pi * 990 * t)
    return (0.05 * tone * np.exp(-t * 9)).astype(np.float32)


def _escape(value: str) -> str:
    return re.sub(r"([=;#\\\n])", r"\\\1", value)


def assemble(segments, store: ClipStore, settings: dict, title: str, author: str, out: Path) -> float:
    """Write the M4B and return its length in seconds."""
    out.parent.mkdir(parents=True, exist_ok=True)
    raw, meta = out.with_suffix(".raw.wav"), out.with_suffix(".ffmeta")
    chapters: list[tuple[int, str]] = []
    frames = 0
    with sf.SoundFile(raw, "w", RATE, 1, "PCM_16", format="RF64") as wav:
        def put(audio):
            nonlocal frames
            wav.write(audio)
            frames += len(audio)

        for seg in segments:
            put(_silence(seg.pause_before))
            if seg.chapter:
                chapters.append((frames, seg.chapter))
            if seg.earcon:
                put(_earcon())
                put(_silence(250))
            for i, piece in enumerate(split_text(seg.text, settings["max_clip_chars"])):
                if i:
                    put(_silence(settings["pauses_ms"]["sentence_split"]))
                put(sf.read(store.path(piece), dtype="float32")[0])
        put(_silence(1500))

    lines = [";FFMETADATA1", f"title={_escape(title)}", f"artist={_escape(author)}",
             f"album={_escape(title)}", "genre=Audiobook"]
    for i, (start, name) in enumerate(chapters):
        end = chapters[i + 1][0] if i + 1 < len(chapters) else frames
        lines += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={start * 1000 // RATE}",
                  f"END={end * 1000 // RATE}", f"title={_escape(name)}"]
    meta.write_text("\n".join(lines) + "\n", encoding="utf-8")

    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-i", str(meta),
                    "-map", "0:a", "-map_metadata", "1", "-map_chapters", "1",
                    "-af", f"loudnorm=I={settings['loudness_lufs']}:TP=-1.5:LRA=11", "-ar", "44100",
                    "-c:a", "aac", "-b:a", settings["bitrate"], "-movflags", "+faststart",
                    "-f", "ipod", str(out)], check=True)
    raw.unlink()
    meta.unlink()
    return frames / RATE
