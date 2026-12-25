# Session starter: set up the fishing QuickAdd LLM features on my Surface Pro

You are Claude Code running in VS Code on my Surface Pro (a 9 or a 10, I don't remember which). Set up two QuickAdd commands in Obsidian that use local models on this machine, and build the search index here. Do the work yourself, verify each step, and only ask me for things you cannot do (clicking in Obsidian, approving an installer).

## What exists on my desktop (RTX 4090)

| QuickAdd command | Script | What it does |
| --- | --- | --- |
| Fishing: ask local model | `9999-fishing-inventory/_scripts/ask-local-llm.js` | Sends the open note to Ollama (`qwen3.8:27b`): summarize, gaps, trip, ask |
| Fishing: ask the vault | `9999-fishing-inventory/_scripts/ask-vault.js` | Starts `99-scripts/fishing-rag/server.py` on 127.0.0.1:8765 and answers from the notes with citations |

The RAG code uses `bge-m3` embeddings. `common.py` there has hardcoded `D:\` paths and desktop model names.

## Rules

- Do not change the desktop files (`ask-local-llm.js`, `ask-vault.js`, `common.py`, `ask.py`, `server.py`, `build_index.py`). Add Surface versions beside them.
- Do not commit or push anything. The repo is public.
- Do not index `_private/` (never pass `--private`).
- Back up any Obsidian settings file before editing it.

## Step 1: Detect the machine

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Model, SystemType, @{n='RAM_GB';e={[math]::Round($_.TotalPhysicalMemory/1GB)}}
Get-CimInstance Win32_Processor | Select-Object Name
Get-PSDrive C | Select-Object @{n='Free_GB';e={[math]::Round($_.Free/1GB)}}
```

Tell me the model, whether it is Intel (x64) or Snapdragon/SQ3 (ARM64), the RAM and the free disk. Assume models run on the CPU.

## Step 2: Install what is missing

Check first (`git --version`, `python --version`, `ollama --version`, is Obsidian installed). Install only what is missing, using the native ARM64 build on ARM:

```powershell
winget install Git.Git
winget install Python.Python.3.13
winget install Ollama.Ollama
winget install Obsidian.Obsidian
```

## Step 3: Get the vault

First ask me whether the vault is already on this Surface. If it is, use it and confirm that `99-scripts/fishing-rag/` and `9999-fishing-inventory/_scripts/` exist. If it is not:

```powershell
git -c core.longpaths=true clone --depth 1 --filter=blob:none --sparse https://github.com/pur3v4d3r/pur3-pkb-codebase C:\pkb
cd C:\pkb
git config core.longpaths true
git sparse-checkout set .obsidian 99-scripts/fishing-rag 9999-fishing-inventory
```

Below, `<vault>` means the vault root. The clone only holds what I had pushed, so tell me the date of the last commit (`git log -1`).

## Step 4: Download the models

| RAM | Chat model | `num_ctx` for the JS script |
| --- | --- | --- |
| 8 GB | `qwen3.5:2b` | 6144 |
| 16 GB | `qwen3.5:4b` | 8192 |
| 32 GB | `qwen3.5:9b` | 12288 |

Embedding model for every size: `bge-m3` (about 1.2 GB, same as the desktop, so search quality matches).

Check the tags at https://ollama.com/library/qwen3.5 before pulling. If a tag has changed, pick the nearest size and tell me.

```powershell
ollama pull bge-m3
ollama pull <chat model>
ollama run <chat model> --verbose "Name three Florida freshwater fish."
```

Report the eval rate. Under about 4 tokens per second, suggest the next size down.

## Step 5: Python environment

```powershell
cd <vault>
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip numpy pyyaml
```

## Step 6: The Surface RAG launcher

If `99-scripts/fishing-rag/surface.py` exists, use it. Otherwise create it with exactly this content. Then set `CHAT_MODEL` to the model from Step 4.

```python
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
```

## Step 7: Build the embeddings

Plug the Surface in and stop it sleeping while this runs.

```powershell
cd <vault>\99-scripts\fishing-rag
..\..\.venv\Scripts\python.exe surface.py build
```

The index is written to `%USERPROFILE%\fishing-rag-index`, outside the vault. There may be around 10,000 chunks, embedded 24 at a time, which can take an hour or more on a CPU. Run it in the background, time the first few batches and give me an estimate. Success is a final line starting `done: chunks`. The script saves only at the end, so an interrupted run starts over.

Rerun the same command whenever the notes change. It skips the work if nothing changed.

Then test:

```powershell
..\..\.venv\Scripts\python.exe surface.py ask "What should I throw on a tannic lake in May around docks?"
```

Report how long it took, and check that the answer has numbered citations and a Sources list.

## Step 8: The two Surface QuickAdd scripts

Copy each desktop script in `9999-fishing-inventory/_scripts/` to a new file, then edit only the copy. Read the originals first.

**`ask-local-llm-surface.js`** (from `ask-local-llm.js`):

- `MODEL`: the chat model from Step 4.
- `num_ctx`: the value from the Step 4 table.
- `MAX_CHARS`: 6000 for 8 GB, 9000 for 16 GB, 14000 for 32 GB.
- Keep `think: false`, the system prompt and the warning callout.

**`ask-vault-surface.js`** (from `ask-vault.js`):

- Script path: `99-scripts/fishing-rag/surface.py` instead of `server.py`.
- Spawn arguments: `[script, "serve"]`.
- Remove the Fast/Verified suggester and set `const mode = false;`. Verified mode needs a second, 18 GB model.
- Change the startup wait loop from 90 to 180 seconds.
- Update the "did not start" and "not reachable" notices to say `python 99-scripts/fishing-rag/surface.py serve`.

Check both with `node --check <file>` if Node is installed.

## Step 9: Add the QuickAdd commands

In `<vault>/.obsidian/plugins/quickadd/data.json`, find the existing macro choices "Fishing: ask local model" and "Fishing: ask the vault".

1. Ask me to close Obsidian completely.
2. Back up `data.json`.
3. Add two choices with the same structure: **Surface: ask local model** and **Surface: ask the vault**, each with `"command": true`, new unique UUIDs for every `id`, and `path` pointing at the matching `-surface.js` file.
4. Confirm the file still parses as JSON.

If the plugin folder is missing or the edit does not take, walk me through the menus: Settings, Community plugins, install QuickAdd, then QuickAdd settings, add a Macro choice, add the User Script, and turn on the lightning-bolt toggle so it appears as a command.

For charts and controls inside the notes, also confirm these community plugins are enabled: Dataview (with JavaScript queries on), Meta Bind, and Obsidian Charts.

## Step 10: Verify and report

Ask me to open the vault in Obsidian, then run both commands from the command palette: the first on any lure note, the second with the test question from Step 7. Fix whatever fails.

Finish with: the machine, the models, tokens per second, index build time, answer time for each command, what you changed, and anything that does not work.
