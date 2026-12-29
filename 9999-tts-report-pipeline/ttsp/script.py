"""Parse a report and build the spoken script: a list of segments."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

from .normalize import speakable, strip_markup


@dataclass
class Segment:
    text: str
    kind: str = "para"            # title | heading | para | item | callout
    pause_before: int = 0         # ms
    chapter: str | None = None    # set on the segment that starts a chapter
    earcon: bool = False

    to_dict = asdict


def _cell(raw: str) -> str:
    """Plain cell text, without row numbering the model would turn into words."""
    return re.sub(r"^\d{1,2}\.\s+", "", strip_markup(raw).strip())


def split_frontmatter(source: str) -> tuple[str, str]:
    """Return (title from frontmatter or '', body)."""
    source = source.lstrip("\ufeff")
    m = re.match(r"---\r?\n(.*?)\r?\n---[ \t]*\r?\n", source, flags=re.S)
    if not m:
        return "", source
    title = re.search(r"^title:\s*[\"']?(.*?)[\"']?\s*$", m[1], flags=re.M)
    return (title[1] if title else ""), source[m.end():]


class ScriptBuilder:
    def __init__(self, settings: dict, lexicon: dict, narrator):
        self.s, self.lexicon, self.narrator = settings, lexicon, narrator
        self.pauses = settings["pauses_ms"]

    def build(self, path: Path) -> list[Segment]:
        title, body = split_frontmatter(path.read_text(encoding="utf-8", errors="replace"))
        # Resolve [[target|shown]] first: its pipe would otherwise split table cells.
        body = re.sub(r"!\[\[[^\]]*\]\]", "", body)
        body = re.sub(r"\[\[(?:[^\]\n]*?\\?\|)?#?([^\]\n|]*)\]\]", r"\1", body)
        body = re.sub(r"%%.*?%%|<!--.*?-->", "", body, flags=re.S)

        cut = len(re.findall(r"(?m)^[> ]*\|.*\[\[[^\]\n]*$", body))
        if cut:
            self.narrator.warnings.append(f"{path.name}: {cut} table rows are cut off in the source file")

        self.out: list[Segment] = []
        self.pending_pause = 0
        self.section = title or path.stem
        self.skip_level: int | None = None
        self.title = ""

        tree = SyntaxTreeNode(MarkdownIt("commonmark").enable("table").parse(body))
        self.lines = body.splitlines()
        first_h1 = next((n for n in tree.children if n.type == "heading" and n.tag == "h1"), None)
        self.title = speakable(first_h1.children[0].content if first_h1 else (title or path.stem), self.lexicon)
        self._add(self.title, "title", 0, chapter="Introduction")
        for node in tree.children:
            if node is first_h1:
                continue
            if node.type == "heading":
                self._heading(node)
            elif self.skip_level is None:
                self._block(node)
        return self.out

    # ------------------------------------------------------------------ helpers
    def _add(self, text: str, kind: str = "para", pause: int | None = None, **extra) -> None:
        if not text:
            return
        pause = self.pauses["paragraph"] if pause is None else pause
        self.out.append(Segment(text, kind, max(pause, self.pending_pause) if self.out else 0, **extra))
        self.pending_pause = 0

    def _say(self, raw: str, kind: str = "para", pause: int | None = None) -> None:
        self._add(speakable(raw, self.lexicon), kind, pause)

    # ------------------------------------------------------------------ blocks
    def _heading(self, node) -> None:
        level = int(node.tag[1])
        plain = strip_markup(node.children[0].content).strip()
        if self.skip_level is not None and level > self.skip_level:
            return
        self.skip_level = None
        if any(k in plain.lower() for k in self.s["skip_sections"]) or plain.lower().startswith("tags:"):
            self.skip_level = level
            return
        plain = re.sub(r"^\d+(\.\d+)+\s+", "", plain)          # "8.1 Lexicon" -> "Lexicon"
        plain = re.sub(r"^(\d+)\.\s+", r"Section \1: ", plain)
        self.section = plain
        text = speakable(plain, self.lexicon)
        major = level <= 2 or (level == 3 and re.match(r"\d", strip_markup(node.children[0].content).strip()))
        self._add(text, "heading", self.pauses["before_heading"].get(level, 900),
                  chapter=text.rstrip(".") if major else None,
                  earcon=bool(major and self.s["earcons"]))
        self.pending_pause = self.pauses["after_heading"]

    def _block(self, node) -> None:
        kind = node.type
        if kind == "paragraph":
            self._say(node.children[0].content.replace("\n", " "))
        elif kind == "heading":                                  # heading inside a quote
            self._say(node.children[0].content)
        elif kind in ("bullet_list", "ordered_list"):
            for item in node.children:
                for i, child in enumerate(item.children):
                    if child.type == "paragraph":
                        self._say(child.children[0].content.replace("\n", " "), "item",
                                  self.pauses["list_item"] if i == 0 else None)
                    else:
                        self._block(child)
        elif kind == "blockquote":
            self._blockquote(node)
        elif kind == "table":
            self._table(node)
        elif kind in ("fence", "code_block"):
            self._code(node)

    def _blockquote(self, node) -> None:
        children = list(node.children)
        first = children[0].children[0].content if children and children[0].type == "paragraph" else ""
        m = re.match(r"\[!([\w-]+)\][+-]?[ \t]*([^\n]*)\n?(.*)", first, flags=re.S)
        if not m:
            for child in children:
                self._block(child)
            return
        ctype, title, rest = m[1].lower(), m[2], m[3]
        rule = self.s["callouts"].get(ctype, "")
        if rule == "skip":
            return
        around = self.pauses["around_callout"]
        self.pending_pause = around
        if rule == "quiz":
            self._quiz(rest, children[1:])
        else:
            heading = speakable(title, self.lexicon)
            if rule and not heading.lower().startswith(rule.lower()):
                heading = f"{rule}. {heading}".strip()
            self._add(heading, "callout")
            self._lines(rest)
            for child in children[1:]:
                if child.type == "paragraph":
                    self._lines(child.children[0].content)
                else:
                    self._block(child)
        self.pending_pause = around

    def _lines(self, raw: str) -> None:
        """Callout text: Obsidian shows each line break, so read each line on its own."""
        for line in raw.split("\n"):
            label = re.match(r"\s*\*\*([^*:]+):\*\*", line)
            if label and label[1].strip().lower() in self.s["skip_callout_fields"]:
                continue
            self._say(line)

    def _quiz(self, rest: str, others: list) -> None:
        text = "\n".join([rest] + [c.children[0].content for c in others if c.type == "paragraph"])
        q = re.search(r"\*\*Question:\*\*(.*?)(?=\n\*\*|\Z)", text, flags=re.S)
        a = re.search(r"\*\*Answer:\*\*(.*?)(?=\n\*\*|\Z)", text, flags=re.S)
        if not (q and a):
            self._lines(text)
            return
        self._say(f"Quick question. {q[1].strip()}", "callout")
        self._say(f"Answer. {a[1].strip()}", "callout", self.pauses["quiz_answer"])

    def _table(self, node) -> None:
        rows = [[cell.children[0].content if cell.children else "" for cell in row.children]
                for part in node.children for row in part.children]
        if not rows:
            return
        markdown = "\n".join("| " + " | ".join(_cell(c) for c in r) + " |" for r in rows)
        narration = self.narrator.narrate("table", markdown, self.section)
        if narration:
            self._narration(narration)
            return
        header = [strip_markup(c).strip() for c in rows[0]]      # lossless fallback
        for row in rows[1:]:
            self._say("; ".join(f"{h}: {c}" if h else c for h, c in zip(header, row) if c.strip()), "item")

    def _code(self, node) -> None:
        content = node.content.strip()
        if not content or node.info.strip().lower() in ("yaml", "dataview", "dataviewjs", "json", "python"):
            return
        narration = self.narrator.narrate("diagram", content, self.section)
        if narration:
            self._narration(narration)
        else:
            self._add("There is a diagram here in the written report.")

    def _narration(self, text: str) -> None:
        for para in re.split(r"\n\s*\n|\n", text):
            self._say(para)


def readable(segments: list[Segment]) -> str:
    lines = []
    for seg in segments:
        if seg.chapter:
            lines.append(f"\n=== {seg.chapter} ===")
        lines.append(seg.text)
    return "\n".join(lines).strip() + "\n"
