"""Speech engines. Each returns (mono float32 audio, sample_rate) per text."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import numpy as np


class Kokoro:
    batch_size = 1

    def __init__(self, spec: dict, speed: float, **_):
        from kokoro import KPipeline
        self.voice, self.speed = spec["voice"], speed
        self.pipe = KPipeline(lang_code=self.voice[0], repo_id="hexgrad/Kokoro-82M")

    def speak(self, texts: list[str]):
        return [(np.concatenate([np.asarray(r.audio) for r in
                                 self.pipe(t, voice=self.voice, speed=self.speed)]), 24000)
                for t in texts]


def _load_qwen(variant: str):
    import torch
    from qwen_tts import Qwen3TTSModel
    return Qwen3TTSModel.from_pretrained(f"Qwen/Qwen3-TTS-12Hz-1.7B-{variant}", device_map="cuda:0",
                                         dtype=torch.bfloat16, attn_implementation="sdpa")


class Clone:
    """Qwen3-TTS voice clone. Speed is fixed by the reference clip."""
    batch_size = 8

    def __init__(self, spec: dict, voices_dir: Path, vault: Path, name: str, primer: str = "", **_):
        ref = Path(spec["ref"])
        ref = ref if ref.is_absolute() else vault / ref
        wav = voices_dir / f"{name}.wav"
        if not wav.exists():
            voices_dir.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-ac", "1", "-ar", "24000",
                            str(wav)], check=True)
        transcript = wav.with_suffix(".txt")
        if not transcript.exists():
            transcript.write_text(_transcribe(wav), encoding="utf-8")
        self.model = _load_qwen("Base")
        self._use(wav, transcript.read_text(encoding="utf-8"))
        if primer:
            self._prime(voices_dir / f"{name}-primed.wav", primer)

    def _use(self, wav: Path, transcript: str) -> None:
        self.prompt = self.model.create_voice_clone_prompt(ref_audio=str(wav), ref_text=transcript)

    def _prime(self, wav: Path, primer: str) -> None:
        """Swap the reference for this voice saying the primer correctly."""
        import soundfile as sf
        transcript = wav.with_suffix(".txt")
        if not (wav.exists() and transcript.exists() and transcript.read_text(encoding="utf-8") == primer):
            from .check import transcriber
            hear, expected = transcriber(), primer.lower().count("bass")
            for _ in range(20):
                audio, sr = self.speak([primer])[0]
                sf.write(wav, audio, sr)
                if hear(wav).lower().count("bass") == expected:
                    break
            else:
                print("WARNING: no clean primer recording; pronunciation may suffer")
            transcript.write_text(primer, encoding="utf-8")
            del hear
            _free_gpu()
        self._use(wav, primer)

    def speak(self, texts: list[str]):
        wavs, sr = self.model.generate_voice_clone(text=texts, language=["English"] * len(texts),
                                                   voice_clone_prompt=self.prompt)
        return [(np.asarray(w, dtype=np.float32), sr) for w in wavs]


class Design:
    """A voice designed from a description, then cloned so it stays the same across clips."""
    batch_size = 8
    ANCHOR = ("Early in the morning the creek is quiet, and the water moves slowly past the grass. "
              "If you take your time and watch carefully, you will notice where the fish are holding.")

    def __init__(self, spec: dict, voices_dir: Path, vault: Path, name: str, primer: str = "", **_):
        import soundfile as sf
        wav = voices_dir / f"{name}.wav"
        if not wav.exists():
            voices_dir.mkdir(parents=True, exist_ok=True)
            designer = _load_qwen("VoiceDesign")
            wavs, sr = designer.generate_voice_design(text=self.ANCHOR, language="English",
                                                      instruct=spec["describe"])
            sf.write(wav, wavs[0], sr)
            del designer
            _free_gpu()
        wav.with_suffix(".txt").write_text(self.ANCHOR, encoding="utf-8")
        self.clone = Clone({"ref": str(wav)}, voices_dir, vault, name, primer=primer)

    def speak(self, texts: list[str]):
        return self.clone.speak(texts)


def _free_gpu() -> None:
    import gc
    import torch
    gc.collect()
    torch.cuda.empty_cache()


def _transcribe(wav: Path) -> str:
    import soundfile as sf
    import torch
    from transformers import pipeline
    audio, sr = sf.read(wav, dtype="float32")
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo",
                   device="cuda:0", dtype=torch.float16)
    text = asr({"raw": audio, "sampling_rate": sr}, return_timestamps=True)["text"].strip()
    del asr
    _free_gpu()
    return text


def respell(text: str, table: dict[str, str]) -> str:
    for written, spoken in table.items():
        text = re.sub(rf"(?<![\w\[]){re.escape(written)}(?!\w)", lambda _: spoken, text)
    return text


def load(name: str, spec: dict, speed: float, voices_dir: Path, vault: Path, primer: str = "", say: dict | None = None):
    cls = {"kokoro": Kokoro, "clone": Clone, "design": Design}[spec["engine"]]
    engine = cls(spec, speed=speed, voices_dir=voices_dir, vault=vault, name=name, primer=primer)
    speak = engine.speak
    engine.speak = lambda texts: speak([respell(t, say or {}) for t in texts])
    return engine
