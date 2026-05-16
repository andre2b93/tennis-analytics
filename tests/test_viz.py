"""Tests for src.viz design-system contracts.

The whole dashboard suite imports from this module — a regression here
regresses every dashboard at once. These tests lock the public surface:
palette values, template registration, CSS token interpolation, and
caption rendering.
"""

from __future__ import annotations

import re

import pytest

from src import viz


# ---------------------------------------------------------------------------
# Palette contract
# ---------------------------------------------------------------------------


def test_surface_palette_is_dark_theme() -> None:
    assert viz.SURFACE_COLORS == {
        "Hard": "#4ea3ff",
        "Clay": "#ff8a3d",
        "Grass": "#3ddc7a",
        "Carpet": "#b48cff",
    }


def test_slam_palette_keys() -> None:
    assert set(viz.SLAM_COLORS) == {
        "Australian Open",
        "Roland Garros",
        "Wimbledon",
        "US Open",
    }


def test_hard_clay_grass_slams_match_surface_colors() -> None:
    assert viz.SLAM_COLORS["Australian Open"] == viz.SURFACE_COLORS["Hard"]
    assert viz.SLAM_COLORS["Roland Garros"] == viz.SURFACE_COLORS["Clay"]
    assert viz.SLAM_COLORS["Wimbledon"] == viz.SURFACE_COLORS["Grass"]


def test_neutral_grey_is_a_hex() -> None:
    assert re.fullmatch(r"#[0-9a-fA-F]{6}", viz.NEUTRAL_GREY)


def test_heatmap_colorscale_endpoints_and_monotonic_positions() -> None:
    scale = viz.HEATMAP_SEQUENTIAL
    assert scale[0][0] == 0.0
    assert scale[-1][0] == 1.0
    positions = [stop[0] for stop in scale]
    assert positions == sorted(positions)
    # Endpoints anchor the chrome→accent ramp.
    assert scale[0][1] == viz.SURFACE_2
    assert scale[-1][1] == viz.ACCENT


# ---------------------------------------------------------------------------
# Plotly template
# ---------------------------------------------------------------------------


def test_template_name_constant() -> None:
    assert viz.TEMPLATE_NAME == "tennis_dark"


def test_register_template_installs_under_canonical_name() -> None:
    import plotly.io as pio

    name = viz.register_template(set_default=False)
    assert name == "tennis_dark"
    assert "tennis_dark" in pio.templates


def test_register_template_sets_default_when_requested() -> None:
    import plotly.io as pio

    previous = pio.templates.default
    try:
        viz.register_template(set_default=True)
        assert pio.templates.default == "tennis_dark"
    finally:
        pio.templates.default = previous


def test_template_uses_dark_paper_background() -> None:
    tpl = viz.tennis_dark_template()
    assert tpl.layout.paper_bgcolor == viz.SURFACE_1
    assert tpl.layout.plot_bgcolor == viz.SURFACE_1


def test_template_colorway_starts_with_surface_palette() -> None:
    tpl = viz.tennis_dark_template()
    colorway = tpl.layout.colorway
    assert colorway[:4] == (
        viz.SURFACE_COLORS["Hard"],
        viz.SURFACE_COLORS["Clay"],
        viz.SURFACE_COLORS["Grass"],
        viz.SURFACE_COLORS["Carpet"],
    )


# ---------------------------------------------------------------------------
# CSS tokens
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "token, expected",
    [
        ("--paper", viz.PAPER),
        ("--surface-1", viz.SURFACE_1),
        ("--accent", viz.ACCENT),
        ("--data-hard", viz.SURFACE_COLORS["Hard"]),
        ("--data-clay", viz.SURFACE_COLORS["Clay"]),
        ("--data-grass", viz.SURFACE_COLORS["Grass"]),
        ("--data-carpet", viz.SURFACE_COLORS["Carpet"]),
        ("--neutral-grey", viz.NEUTRAL_GREY),
    ],
)
def test_css_tokens_emit_color_constants(token: str, expected: str) -> None:
    assert f"{token}: {expected};" in viz.CSS_TOKENS


def test_css_tokens_open_root_block() -> None:
    assert viz.CSS_TOKENS.lstrip().startswith(":root {")


def test_css_tokens_close_root_block() -> None:
    assert viz.CSS_TOKENS.rstrip().endswith("}")


# ---------------------------------------------------------------------------
# Captions
# ---------------------------------------------------------------------------


def test_caption_html_renders_three_blocks() -> None:
    out = viz.caption_html(3, "Win rate by surface", "n=42; carpet excluded.")
    assert "<strong>Figure 3.</strong>" in out
    assert "Win rate by surface" in out
    assert "<em>Note.</em>" in out
    assert "n=42; carpet excluded." in out
    assert "<em>Source.</em>" in out
    assert viz.SOURCE_CITATION in out
    assert out.startswith('<div class="caption">') and out.endswith("</div>")
