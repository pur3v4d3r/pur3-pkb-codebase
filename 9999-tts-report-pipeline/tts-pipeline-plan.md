---
tags:
  - text-to-speech
  - local-llm
  - pipeline-design
  - project-plan
aliases:
  - TTS Report Pipeline Plan
status: budding
certainty: provisional
created: 2026-12-27
modified: 2026-12-27
---

# TTS Report Pipeline: Plan

Companion to [[tts-pipleine-creation-project-brief]].

## Target material

`9999-fishing-inventory/reports-and-reference-notes-by-gemeini-neon-high-thinking/`: 10 reports, about 217,000 words including frontmatter and reference matter. Expect roughly 15 to 24 hours of audio.

## Design decisions

1. **Code does the preparation, the LLM handles only what code cannot.** Prose is cleaned and normalised deterministically, so no sentence can be silently dropped or reworded. A local model (Ollama) rewrites only tables and ASCII diagrams.
2. **Listening profile.** Citations, quality self-assessments, link lists and navigation blocks are not spoken. Callouts are announced by type. Flashcards become question, pause, answer. All of this is set in `config/settings.yaml`.
3. **The script is a file you can read.** Each report becomes a spoken-word script (`.json` plus a readable `.txt`) before any audio is made.
4. **One clip per paragraph, cached.** Pauses are added when stitching. An interrupted run resumes, and a one-word fix re-renders one clip.
5. **Voice chosen by ear.** No benchmark found covers British or Australian accents, so engines are auditioned on a real passage.
6. **M4B with chapters** for the phone, loudness-normalised to -16 LUFS.

7. **Pronunciation is checked, not assumed.** The voices often said "bass" as "base". Each Qwen voice now learns from a short recording that says it correctly, and `render` listens back with Whisper and re-records any clip that still gets it wrong.

## Layout

| Location | Contents |
| --- | --- |
| `9999-tts-report-pipeline/` (in Git) | code, prompts, config, docs |
| `D:\01-projects\tts-report-pipeline\` (not in Git) | environments, models, voices, work files, audio |

## Steps

- [x] 1. Install the TTS engines in isolated environments
- [x] 2. Parser and spoken-word normaliser, with tests
- [x] 3. LLM pass for tables and diagrams, with prompts and a number check
- [x] 4. Synthesis (cached, resumable) and M4B assembly
- [x] 5. Voice audition: `kokoro-emma` picked
- [x] 6. Render one full report and check it
- [ ] 7. You review; tune lexicon, pauses and callout handling
- [x] 8. Batch-render all reports

## Voice candidates

| Candidate | License | Why |
| --- | --- | --- |
| Qwen3-TTS, cloned from your samples | Apache 2.0 | Keeps a specific voice |
| Qwen3-TTS VoiceDesign | Apache 2.0 | Makes a British or Australian voice from a text description, copying no real person |
| Kokoro British presets | Apache 2.0 | Fast baseline |

Chatterbox (MIT) and VoxCPM2 (Apache 2.0) are the fallbacks if none of these is good enough.
