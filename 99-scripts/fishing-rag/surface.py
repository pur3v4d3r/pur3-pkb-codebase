#!/usr/bin/env python3
"""surface.py - run the fishing-vault RAG on a small CPU-only PC without changing the desktop code.
Overrides paths and the chat model in common.py, then reuses build_index / server / ask.
Usage: python surface.py build [--force] | serve | ask [--no-llm] "question" """
import os
import sys
import threading
from http.server import HTTPServer
from pathlib import Path

import common as C

CHAT_MODEL = "qwen3.5:4b"  # pick by RAM, see the setup prompt
C.VAULT = Path(__file__).resolve().parents[2] / "9999-fishing-inventory"
C.INDEX_DIR = Path(os.environ.get("FISHING_RAG_INDEX", Path.home() / "fishing-rag-index"))
C.ANSWER_MODEL = os.environ.get("FISHING_CHAT_MODEL", CHAT_MODEL)
PORT = int(os.environ.get("FISHING_RAG_PORT", "8765"))


def small_context():
    """Fewer retrieved chunks, so a CPU can read the prompt in reasonable time."""
    import ask as A  # imported after the overrides: its default model is bound at import
    A.BUDGET = {"fishing-lure-model": 2, "fishing-technique": 2, "fishing-guide": 1, "guide": 1}
    full = A.build_context
    A.build_context = lambda ix, q, cond, ms, ts: full(ix, q, cond, ms, ts, k=4)
    return A


def main():
    cmd, rest = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "build":
        sys.argv = ["build_index.py"] + rest
        import build_index  # noqa: F401  (runs on import)
    elif cmd == "serve":
        small_context()
        import server as S
        threading.Thread(target=S._watchdog, daemon=True).start()
        print("fishing vault RAG (surface) on http://127.0.0.1:%d, model %s" % (PORT, C.ANSWER_MODEL))
        HTTPServer(("127.0.0.1", PORT), S.H).serve_forever()
    elif cmd == "ask":
        A = small_context()
        sys.argv = ["ask.py"] + rest
        A.main()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
