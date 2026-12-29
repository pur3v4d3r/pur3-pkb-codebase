"""Rewrite tables and diagrams as narration with a local Ollama model."""
from __future__ import annotations

import hashlib
import json
import re
import urllib.request
from pathlib import Path

PROMPTS = Path(__file__).resolve().parent.parent / "prompts"


def _numbers(text: str) -> set[str]:
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
    return {n.rstrip("0").rstrip(".") if "." in n else n for n in re.findall(r"\d+(?:\.\d+)?", text)}


class Narrator:
    def __init__(self, cfg: dict, cache_dir: Path, enabled: bool = True):
        self.cfg, self.cache_dir, self.enabled = cfg, cache_dir, enabled
        self.warnings: list[str] = []
        cache_dir.mkdir(parents=True, exist_ok=True)

    def _post(self, path: str, body: dict) -> dict:
        req = urllib.request.Request(self.cfg["host"] + path, json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=600) as resp:
            return json.load(resp)

    def _chat(self, messages: list[dict]) -> str:
        reply = self._post("/api/chat", {
            "model": self.cfg["model"], "messages": messages, "stream": False, "think": False,
            "options": {"temperature": self.cfg["temperature"], "num_ctx": self.cfg["num_ctx"]},
        })
        return re.sub(r"<think>.*?</think>", "", reply["message"]["content"], flags=re.S).strip()

    def unload(self) -> None:
        """Free the GPU before speech synthesis starts."""
        if self.enabled:
            try:
                self._post("/api/generate", {"model": self.cfg["model"], "keep_alive": 0})
            except OSError:
                pass

    def narrate(self, kind: str, block: str, section: str) -> str | None:
        """Return narration for a 'table' or 'diagram', or None if it can't be trusted."""
        if not self.enabled:
            return None
        template = (PROMPTS / f"{kind}-to-speech.md").read_text(encoding="utf-8")
        prompt = template.replace("{section}", section).replace("{block}", block)
        cached = self.cache_dir / f"{hashlib.sha1((self.cfg['model'] + prompt).encode()).hexdigest()}.txt"
        if cached.exists():
            return cached.read_text(encoding="utf-8")

        messages = [{"role": "user", "content": prompt}]
        for attempt in range(2):
            try:
                out = self._chat(messages)
            except OSError as exc:
                self.warnings.append(f"Ollama unreachable ({exc}); used plain fallback in '{section}'")
                return None
            missing = _numbers(block) - _numbers(out)
            if out and not missing:
                cached.write_text(out, encoding="utf-8")
                return out
            messages += [{"role": "assistant", "content": out},
                         {"role": "user", "content": "These values from the source are missing: "
                          f"{', '.join(sorted(missing))}. Rewrite the whole narration with them, as digits."}]
        self.warnings.append(f"{kind} in '{section}': model dropped {sorted(missing)}; used plain fallback")
        return None
