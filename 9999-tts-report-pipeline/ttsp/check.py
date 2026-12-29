"""Listen back to rendered clips with Whisper and flag likely faults."""
from __future__ import annotations

import difflib
import re


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.lower())


def compare(wanted: str, heard: str, watch: dict[str, list[str]]) -> list[str]:
    """Problems in one clip: large additions or losses, and watched words said wrongly."""
    x, y = _words(wanted), _words(heard)
    problems, matched = [], {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        if (j2 - j1) - (i2 - i1) >= 4:
            problems.append(f"extra words: {' '.join(y[j1:j2])}")
        if (i2 - i1) - (j2 - j1) >= 4:
            problems.append(f"missing words: {' '.join(x[i1:i2])}")
        for k in range(i2 - i1):
            matched[i1 + k] = y[min(j1 + k, j2 - 1)] if j2 > j1 else ""
    for i, word in enumerate(x):
        if matched.get(i) in watch.get(word, []):
            problems.append(f"'{word}' sounded like '{matched[i]}'")
    return problems


def transcriber():
    import torch
    from transformers import pipeline
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo",
                   device="cuda:0", dtype=torch.float16)

    def hear(path) -> str:
        import soundfile as sf
        audio, sr = sf.read(path, dtype="float32")
        return asr({"raw": audio, "sampling_rate": sr}, return_timestamps=True,
                   generate_kwargs={"language": "en", "task": "transcribe"})["text"]
    return hear
