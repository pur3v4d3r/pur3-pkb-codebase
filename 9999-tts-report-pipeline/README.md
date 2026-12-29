---
tags:
  - text-to-speech
  - local-llm
  - pipeline-design
  - how-to
aliases:
  - TTS Report Pipeline Usage
status: seedling
created: 2026-12-27
modified: 2026-12-27
---

# TTS Report Pipeline

Turns markdown reports into chaptered `.m4b` audiobooks on this PC. Design notes: [[tts-pipeline-plan]].

## Commands

Run from this folder in PowerShell.

```powershell
$py = 'D:\01-projects\tts-report-pipeline\venvs\qwen\Scripts\python.exe'

& $py run.py audition                        # one passage in every voice
& $py run.py script                          # spoken scripts only, to proofread
& $py run.py render jerkbait-fishing-northeastern-florida-for-largemouth-bass.md
& $py run.py check jerkbait-fishing-northeastern-florida-for-largemouth-bass.md   # after render
& $py run.py render --voice design-australian   # every report in the folder
```

Ollama must be running for `script` and `render`. Add `--no-llm` to read tables row by row and skip diagrams.

## Where things go

Under `D:\01-projects\tts-report-pipeline\`:

| Folder | Contents |
| --- | --- |
| `output\audition\` | voice samples |
| `output\<voice>\` | finished audiobooks |
| `work\scripts\` | the spoken script for each report (`.txt` to read) |
| `work\clips\` | cached audio, one file per paragraph (safe to delete) |

## Changing how it sounds

| You hear | Edit |
| --- | --- |
| A mispronounced word | `config/lexicon.yaml` |
| A word that is only sometimes wrong | `watch_words` and `primer` in `config/settings.yaml` |
| Pauses too long or short, a block you'd rather skip | `config/settings.yaml` |
| A different voice | `voice:` in `config/settings.yaml`, voices in `config/voices.yaml` |
| A table or diagram explained badly | `prompts/` |

After an edit, run `render` again. Only clips whose text changed are re-made.

`check` flags clips with added or missing words. Latin names and fractions often show up as false alarms.

## Tests

```powershell
& $py -m pytest -q tests
```
