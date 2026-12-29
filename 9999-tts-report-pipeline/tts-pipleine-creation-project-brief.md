# TEXT TO SPEECH PIPELINE CREATION
## GOAL
I want to create a pipeline that uses local LLM models running on my 4090 GPU [i-also-have-a-i9-1400k-plenty-of-RAM-and-storage-available], that can take a report gnerated by another LLM and prep it for the pipleine then convert it to a TTS file that can be played on my phone/etc.

## KEY LOCATIONS
- `D:\10_pur3v4d3r's-vault\9999-tts-report-pipeline` -> The folder to work in
- `D:\01-projects\tts-report-pipeline` -> Folder outside of the vault -> This is for anything to large for Github to manage -> This workspace uses Github to back-up/restore files.
- `D:\10_pur3v4d3r's-vault\9999-tts-report-pipeline\tts-pipleine-creation-project-brief.md` -> This project brief location

## USEFULL PROMPTS
#### TASK DECOMPOSITION AND PLANNING
  - `D:\10_pur3v4d3r's-vault\.github\agents\vader-prompt-task-planning-and-decomp-v1.0.0.md`
#### PYTHON EXPERTS
  - `D:\10_pur3v4d3r's-vault\.github\agents\python-data-scientist.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\python-script-generator-expert-v1.0.0.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\pkb-script-builder-agent.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\pkb-scripting-architect.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\_python-script-generator-expert-v1.0.0.md`
#### PROMPT ENGINEERING AND LLM OPERATIONS EXPERTS
  - `D:\10_pur3v4d3r's-vault\.github\agents\_prompt-engineer-agent.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\llm-finetuning-expert.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\llmops-engineer.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\machine-learning-engineer.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\mcp-expert.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\nlp-llm-integration-expert.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-agent-cot+tot-v4.0.0.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-specialist-v1.0.0.md`
#### CODEBASE AND WORK DOCUMENTATION EXPERTS
  - `D:\10_pur3v4d3r's-vault\.github\agents\codebase-document-generation-master-v1.0.0.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\documentation-specialist.md`
#### CODE REVIEW EXPERT
  - `D:\10_pur3v4d3r's-vault\.github\agents\code-review-master.md`
#### GITHUB EXPERT
  - `D:\10_pur3v4d3r's-vault\.github\agents\git-workflow-expert.md`

## NOTES
- I want to use local LLMs to do this.
- We will need to create Python Scripts and Prompts for the Models
- We will need to find voices that work well for this and download them.
  - Top Asepects to find voices with:
    - FEMALE
    - BRITISH
    - AUSTRALIAN
      - SOME SAMPLE VOICES I HAVE WE CAN USE:
        - `D:\10_pur3v4d3r's-vault\99-scripts\reports-to-tts\samples\voice_preview_sophia - young australian female.mp3`
        - `D:\10_pur3v4d3r's-vault\99-scripts\reports-to-tts\samples\voice_preview_raspy-women-03.mp3`
        - `D:\10_pur3v4d3r's-vault\99-scripts\reports-to-tts\samples\voice_preview_raspy-women-02.mp3`
  - I have attempted to create this pipeline before but it didnt work very well and I think it could be done much better.
    - **The audio quality was terriable and the reports never wen through a preperation phase to get them ready for the TTS conversion so it sounded very rough.**
    - **My goal is to produce very HIGH QUALITY TTS reports that I can listen to and learn through.**

## CHANGING THE REPORT TO BE TTS READY FOR OPTIMAL RESULTS
- The pipeline will need to take the raw markdown heavy report and prep it for conversion to be used with the rest of the TTS pipeline. [to-achieve-optimal-results]
### EXAMPLES OF THINGS THIS STEP OF THE PIPELINE SHOULD DO
````
Preparing Markdown-heavy reports—especially Obsidian-style notes packed with YAML frontmatter, callouts, tables, and deep heading trees—for Text-to-Speech (TTS) requires bridging a fundamental gap: **eyes skim and parse spatial layout, while ears process a single linear stream**. Feeding raw LLM output directly into a TTS model results in garbled syntax, breathless run-on bullet points, and lost structural hierarchy.

The cleanest preprocessing pipelines split preparation into four stages: deterministic sanitization, structural adaptation, spoken-word normalization, and audio-level assembly.

## 1. Deterministic Sanitization (Parse the AST, Not Just Regex)

Before rewriting anything, strip visual artifacts that should never be spoken. Rather than chaining fragile regular expressions, parse the report into an Abstract Syntax Tree (using libraries like `markdown-it-py`, `mistune`, or `remark`) so you can reliably target nodes by type.

* **Metadata and Vault Syntax:** Strip YAML frontmatter blocks, inline tags (`#category/subtopic`), HTML comments, footnote markers (`[^1]`), and Obsidian wikilink brackets (convert `[[Target Note|Display Text]]` to `Display Text`).
* **Visual-Only Elements:** Remove or replace Mermaid/D3 diagrams, ASCII tables, raw URLs, and image embeds. If an image or diagram carries critical information, substitute a short spoken cue ("Refer to the architecture diagram in the written report") or pass its alt-text/caption.
* **Formatting Noise:** Strip bold/italic markers (`**`, `*`), inline code backticks, and emojis (most TTS models either choke on emojis or awkwardly narrate them as "rocket ship, light bulb"). Convert horizontal rules (`---`) into structural pause markers rather than letting a model read dashes.

## 2. Making Document Structure Audible

Because listeners cannot see indentation, boxes, or font sizes, you have to translate visual hierarchy into **verbal signposting, prosodic pauses, and audio cues (earcons)**.

| Markdown Element | Why It Fails in Raw TTS | Best-Practice Transformation |
| --- | --- | --- |
| **Headings (H1–H3)** | Runs straight into the first sentence with flat intonation; hierarchy disappears. | Render headings as separate chunks with silence buffers (800–1000 ms before, 400–500 ms after). Add subtle verbal framing for top levels ("Section 2: ...") or splice a short 200 ms chime (earcon) before H1/H2. |
| **Callouts (`[!tip]`, `[!warning]`)** | Raw syntax reads gibberish; stripped text blends into body prose so the aside loses context. | Parse the callout type and title into spoken framing ("Key warning on memory limits: ... End of warning.") or synthesize callouts with a **distinct secondary voice** / subtle audio cue. |
| **Tables** | Reading cell-by-cell destroys comprehension after two rows. | Never feed raw tables to TTS. Drop large reference tables ("See the full matrix in the notes") or run an LLM pass to linearize takeaways into comparative sentences. |
| **Bullet & Nested Lists** | Unpunctuated bullets merge into run-on sentences; nesting past level 2 is unfollowable. | Flatten nesting to max 2 levels, force terminal punctuation (`.`) on every item so pitch drops cleanly, and prepend ordinals ("First...", "Second...") on key parallel points. |
| **Code & Math (LaTeX)** | Reading raw syntax (`def init`, `\frac{x}{y}`) is unlistenable. | Replace multi-line code blocks with a 1-sentence spoken summary of what the code does. Convert inline LaTeX into spoken English ("O of n log n"). |

### Example Before & After Structural Prep

```markdown
<!-- RAW REPORT -->
# Memory Bottlenecks
> [!warning] VRAM Ceiling
> Exceeding 24GB triggers offloading (~5–10x slowdown).
- Check `nvidia-smi`
- Quantize to Q4_K_M

<!-- TTS-READY INTERMEDIATE SCRIPT -->
[AUDIO_CUE: H2_CHIME]
[PAUSE: 800ms]
Section: Memory Bottlenecks.
[PAUSE: 450ms]
[VOICE: SECONDARY]
Warning regarding the V-RAM ceiling. Exceeding 24 gigabytes triggers offloading, causing roughly a 5 to 10 times slowdown.
[PAUSE: 500ms]
[VOICE: PRIMARY]
To avoid this, keep two checks in mind. First, check nvidia S-M-I. Second, quantize the model to Q-4-K-M.

```

## 3. Spoken-Word Normalization & The "Scriptwriter Pass"

Once structure is handled, normalize the text itself so the TTS engine pronounces technical terms cleanly and splits sentences accurately.

* **Custom Pronunciation Lexicon:** Maintain a small JSON/YAML dictionary applied right before synthesis for domain terms your TTS engine mangles (e.g., `YAML` → `yammel`, `SQL` → `sequel`, `CLI` → `C L I`, `VRAM` → `V-ram`, `vs.` → `versus`, `e.g.` → `for example`).
* **Symbol & Unit Expansion:** Expand shorthand symbols before synthesis: `~50%` → `roughly 50 percent`, `10x` → `10 times`, `50ms` → `50 milliseconds`, `2026-12-27` → `December 27th, 2026`.
* **Sentence-Boundary Protection:** Protect periods inside abbreviations (`Dr.`, `i.e.`, `v2.1.0`, `Node.js`) before running a sentence splitter; naive splitters break mid-sentence and create jarring cadence resets.
* **Rule-Based vs. LLM Rewrite Pass:** Deterministic Python/AST prep is fast, exact, and zero-hallucination, making it ideal for clean prose reports. For dense, heavily formatted technical reports (full of tables, parenthetical asides, and visual references like "as shown below"), adding an **LLM "Audio Scriptwriter" pass** before synthesis produces vastly more listenable audio:
* Strip visual deictics ("in the chart above", "see the left column").
* Convert tangled parentheticals into crisp standalone sentences.
* **Chunk by H2 section** when running an LLM rewrite pass—passing an entire long report at once causes models to silently summarize or drop technical details.



## 4. Chunking, Programmatic Pacing & Mobile Packaging

How you feed text to the TTS model and stitch the resulting audio matters just as much as text cleanup—especially for phone playback.

1. **Synthesize by Semantic Unit:** Split text along structural boundaries (heading → paragraph → sentence) within your TTS engine's optimal context window (typically 200–500 characters for many neural/local models to prevent prosody drift or hallucinations at the tail end of long generations).
2. **Control Pacing in Audio Post-Processing, Not SSML:** Many modern neural TTS engines ignore SSML tags or handle them inconsistently. Instead of trying to force pauses inside the text, render each heading, callout, and paragraph as its own audio clip, then stitch them programmatically (`pydub` or `ffmpeg`) with exact silence durations (350–500 ms between paragraphs, 800–1000 ms before major headings) and optional low-volume earcons.
3. **Normalize Loudness:** Run `ffmpeg`'s `loudnorm` filter targeting **-16 LUFS** (the podcast/mobile standard). Stitched TTS clips often drift in perceived volume between short headings and long paragraphs; loudness normalization keeps playback smooth on headphones or car speakers.
4. **Package as M4B with Chapter Markers:** Rather than outputting a flat MP3, track the exact millisecond timestamp where every H1/H2 clip is stitched and write an `ffmpeg` metadata file to bundle the report into an **M4B audiobook file**. Mobile players (such as Pocket Casts, BookPlayer, Smart AudioBook Player, or Audiobookshelf) natively display your report's original headings as skippable chapters, preserve playback position, and support clean speed control.
````




## AUDITION  NOTES

- kokoro-emma -> winner
- Start the run so that the winter trout creek TTS finish first Im going to listen to them tonight while fishing.
- Run the reports in this order [so-i-can-listen-to-the-ones-that-finish-first-then-the-others-later-after-the-run-finishes]
1.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\nocturnal-winter-largemouth-bass-angling-in-trout-creek.md`
2.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\winter-largemouth-bass-angling-in-trout-creek.md`
3.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\winter-largemouth-bass-angling-in-trout-creek-02.md`
4.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\crankbait-fishing-northeastern-florida-for-largemouth-bass.md`
5.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\jerkbait-fishing-northeastern-florida-for-largemouth-bass.md`
6.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\lipless-crankbait-fishing-northeastern-florida-for-largemouth-bass.md`
7.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\jig-fishing-northeastern-florida-for-largemouth-bass.md`
8.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\fishing-in-northeastern-florida-for-largemouth-bass-in-winter-comprehensive-reference-note-generator-2026-12-24.md`
9.  `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\fishing-in-northeastern-florida-for-largemouth-bass-in-winter-foundational-report-report-generator-house-voice-2026-12-24.md`
10. `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking\fishing-in-northeastern-florida-for-largemouth-bass-in-winter-practitioners-field-guide-report-generator-2-0-0-2026-12-24.md`

First run with in above order -> kokoro-emma
Second run with -> design-australian.wav -> side note neither of the design voices accents work