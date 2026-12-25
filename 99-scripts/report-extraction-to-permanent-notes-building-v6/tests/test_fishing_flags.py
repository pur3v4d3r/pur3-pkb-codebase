"""Opt-in render flags: omit empty frontmatter links, suppress Key Figures."""
import datetime as dt
import types

from v6lib import prompts, renderer


def _render(**flags):
    bundle = types.SimpleNamespace(title="Eelgrass", domain="fishing", report_stem="seed",
                                   subdomains=[], aliases=[], confidence="medium")
    outline = prompts.OutlineResponse.model_construct(
        canonical_title="Eelgrass", parent_concept="", related_concepts=[])
    elaborate = prompts.ElaborateResponse.model_construct(
        definition_body="Eelgrass is a plant.", definition_boundary="", core_explanation=[],
        key_figures=[prompts.FigureBlock(name="John Doe", contribution="An invented contribution.")])
    return renderer.render_note(bundle, outline, elaborate, today=dt.date(2026, 12, 24),
                                outline_contract="o", elaborate_contract="e", **flags)


def test_defaults_unchanged():
    out = _render()
    assert '"[[]]"' in out and "John Doe" in out


def test_flags_remove_placeholders_and_figures():
    out = _render(omit_empty_links=True, no_figures=True)
    assert "[[]]" not in out and "John Doe" not in out
    assert out.startswith("---\n") and "\nreview-frequency: quarterly" in out
