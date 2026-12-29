import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ttsp.audio import split_text                       # noqa: E402
from ttsp.check import compare                          # noqa: E402
from ttsp.llm import Narrator                           # noqa: E402
from ttsp.normalize import speakable                    # noqa: E402
from ttsp.script import ScriptBuilder                   # noqa: E402

SETTINGS = yaml.safe_load((Path(__file__).parent.parent / "config/settings.yaml").read_text(encoding="utf-8"))


@pytest.mark.parametrize("written, spoken", [
    ("a 7'0\" rod", "a 7 foot rod."),
    ("a 6'10\" rod", "a 6 foot 10 rod."),
    ("use 10–12 lb fluorocarbon", "use 10 to 12 pound fluorocarbon."),
    ("a fish of 8 lb.", "a fish of 8 pounds."),
    ("a 3/8 oz jig", "a three eighths ounce jig."),
    ("a 1/2 oz bait", "a half ounce bait."),
    ("a 1/10 oz rig", "a one tenth ounce rig."),
    ("a 7\"-10\" worm", "a 7 to 10 inch worm."),
    ("a 9\" worm (5\" Senko)", "a 9 inch worm (5 inch Senko)."),
    ("fact.^verified [cite: 1.2.1]", "fact."),
    ("a $Q_{10}$ value", "a Q 10 value."),
    ("water <3 feet, 5+ days", "water under 3 feet, 5 or more days."),
    ("[ ] Check [[cypress-knees", "Check cypress-knees."),
    ("water at 62–68°F", "water at 62 to 68 degrees Fahrenheit."),
    ("a 4/0 hook", "a 4 aught hook."),
    ("an 8:1 reel", "an 8 to 1 reel."),
    ("from 11:00 AM to 1:00 PM", "from 11 AM to 1 PM."),
    ("between 1:00 and 2:30", "between 1 and 2:30."),
    ("leave at 6:00", "leave at 6 o'clock."),
    ("dated 2026-12-24", "dated 2026-12-24."),
    ("a 4.5\" bait", "a 4.5 inch bait."),
    ("the \"rule of 5\" applies", "the \"rule of 5\" applies."),
    ("see [[tannic-water|tannic water]] and **grass**", "see tannic water and grass."),
    ("bait, e.g. shad vs. shiners", "bait, for example, shad versus shiners."),
    ("cold → slow", "cold, then slow."),
    ("🎯 Synthesis", "Synthesis."),
])
def test_speakable(written, spoken):
    assert speakable(written) == spoken


class NoLLM:
    warnings: list = []

    def narrate(self, *args):
        return None


REPORT = """---
title: "Frontmatter Title"
tags: [a]
---
# Real Title

## 1. Water

> [!definition] **Seam**
> Where two currents meet.

> [!cite] **Someone (1999).**
> Never read this.

> [!flashcard]
> **Question:** What moves?
> **Answer:** The water.
> **Difficulty:** Basic

| Depth | Lure |
| --- | --- |
| 3 ft | [[jig|A jig]] |

> ```
> A --> B
> ```

### References

Never read this either.

## Next

Done.
"""


def test_script(tmp_path):
    path = tmp_path / "r.md"
    path.write_text(REPORT, encoding="utf-8")
    segments = ScriptBuilder(SETTINGS, {}, NoLLM()).build(path)
    text = " ".join(s.text for s in segments)
    assert segments[0].text == "Real Title."
    assert "Definition. Seam." in text
    assert "Quick question. What moves?" in text
    assert "Depth: 3 feet; Lure: A jig." in text
    assert "diagram" in text
    assert "Never" not in text and "Difficulty" not in text and "Frontmatter" not in text
    assert [s.chapter for s in segments if s.chapter] == ["Introduction", "Section 1: Water", "Next"]
    answer = next(s for s in segments if s.text.startswith("Answer"))
    assert answer.pause_before == SETTINGS["pauses_ms"]["quiz_answer"]


def test_check_flags_watched_words_and_additions():
    watch = {"bass": ["base"]}
    assert compare("the bass hold deep", "The base hold deep.", watch) == ["'bass' sounded like 'base'"]
    assert compare("the bass hold deep", "The bass hold deep.", watch) == []
    assert "extra words" in compare("we fish", "we fish thank you for watching", watch)[0]


def test_split_text_keeps_every_word():
    text = " ".join(f"Sentence number {i} goes here, with a clause." for i in range(40))
    pieces = split_text(text, 200)
    assert all(len(p) <= 200 for p in pieces)
    assert " ".join(pieces).split() == text.split()


def test_narration_missing_numbers_is_rejected(tmp_path):
    narrator = Narrator(SETTINGS["llm"], tmp_path)
    narrator._chat = lambda messages: "Only 3 is mentioned."
    assert narrator.narrate("table", "| 3 | 12 |", "s") is None
    assert "12" in narrator.warnings[0]
