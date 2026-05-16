"""Shared visual primitives for tennis-analysis dashboards.

Single source of truth for the dark "control room" design system used by
every dashboard. Color tokens are defined once as Python constants and
flow into both the Plotly figure template (:func:`tennis_dark_template`)
and the dashboard CSS (:data:`CSS_TOKENS`).

Public API
----------
Color tokens
    ``PAPER``, ``SURFACE_1``/``2``/``3``, ``BORDER``, ``BORDER_STRONG``,
    ``TEXT_STRONG``/``DEFAULT``/``MUTED``, ``ACCENT``, ``ACCENT_SOFT``.
Data palettes
    ``SURFACE_COLORS``, ``SLAM_COLORS``, ``NEUTRAL_GREY``,
    ``HEATMAP_SEQUENTIAL``.
Plotly template
    :func:`tennis_dark_template`, :func:`register_template`,
    :data:`TEMPLATE_NAME`.
CSS
    :data:`CSS_TOKENS` — design tokens as ``:root`` custom properties.
Citations
    :data:`SOURCE_CITATION`, :func:`caption_html`.
Index landing page
    :class:`Dashboard`, :data:`DASHBOARDS`, :func:`build_index_html` —
    manifest-driven render of ``output/dashboard/index.html``.
"""

from __future__ import annotations

from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Color tokens
# ---------------------------------------------------------------------------

# Chrome (page surfaces, type, borders, accent).
PAPER = "#0b0e12"
SURFACE_1 = "#15191f"
SURFACE_2 = "#181d24"
SURFACE_3 = "#1a1f27"
BORDER = "#262b33"
BORDER_STRONG = "#3a4150"
TEXT_STRONG = "#e8ecf1"
TEXT_DEFAULT = "#d4d8de"
TEXT_MUTED = "#8a93a0"
ACCENT = "#d8f24a"
ACCENT_SOFT = "rgba(216, 242, 74, 0.18)"

# Data palettes. Tuned for legibility on the dark surfaces above.
SURFACE_COLORS: dict[str, str] = {
    "Hard": "#4ea3ff",
    "Clay": "#ff8a3d",
    "Grass": "#3ddc7a",
    "Carpet": "#b48cff",
}
"""Canonical surface palette (dark theme). Use these hex codes wherever surface is encoded."""

SLAM_COLORS: dict[str, str] = {
    "Australian Open": "#4ea3ff",
    "Roland Garros": "#ff8a3d",
    "Wimbledon": "#3ddc7a",
    "US Open": "#ff5577",
}
"""Slam palette. Hard/Clay/Grass slams reuse the surface colors; US Open gets a magenta accent."""

NEUTRAL_GREY = "#5f6772"
"""Neutral series colour (e.g. losses next to wins)."""

HEATMAP_SEQUENTIAL: list[list[object]] = [
    [0.00, SURFACE_2],
    [0.25, "#2c3a3e"],
    [0.50, "#4f6650"],
    [0.75, "#92a64f"],
    [1.00, ACCENT],
]
"""Luminance-monotonic ramp from card surface to accent lime. Pass directly as Plotly ``colorscale``."""

# ---------------------------------------------------------------------------
# Plotly template
# ---------------------------------------------------------------------------

TEMPLATE_NAME = "tennis_dark"


def tennis_dark_template():
    """Build the canonical dark Plotly ``Template``.

    Plotly is imported lazily so importing :mod:`src.viz` stays cheap for
    callers that only need the colour tokens or CSS string.
    """
    import plotly.graph_objects as go

    return go.layout.Template(
        layout=dict(
            paper_bgcolor=SURFACE_1,
            plot_bgcolor=SURFACE_1,
            font=dict(
                family="IBM Plex Sans, system-ui, sans-serif",
                color=TEXT_DEFAULT,
                size=12,
            ),
            title=dict(
                font=dict(family="Fraunces, Georgia, serif", color=TEXT_STRONG, size=15)
            ),
            colorway=[
                SURFACE_COLORS["Hard"],
                SURFACE_COLORS["Clay"],
                SURFACE_COLORS["Grass"],
                SURFACE_COLORS["Carpet"],
                SLAM_COLORS["US Open"],
                ACCENT,
                "#5fd9d2",
                "#f0a5ff",
            ],
            xaxis=dict(
                gridcolor=BORDER,
                zerolinecolor=BORDER,
                linecolor=BORDER,
                tickcolor=BORDER,
                color=TEXT_DEFAULT,
                title_font=dict(color=TEXT_MUTED, size=11),
            ),
            yaxis=dict(
                gridcolor=BORDER,
                zerolinecolor=BORDER,
                linecolor=BORDER,
                tickcolor=BORDER,
                color=TEXT_DEFAULT,
                title_font=dict(color=TEXT_MUTED, size=11),
            ),
            legend=dict(
                bgcolor="rgba(0,0,0,0)", font=dict(color=TEXT_DEFAULT, size=11)
            ),
            hoverlabel=dict(
                bgcolor=PAPER,
                bordercolor=ACCENT,
                font=dict(
                    family="JetBrains Mono, monospace", color=TEXT_DEFAULT, size=12
                ),
            ),
        )
    )


def register_template(set_default: bool = True) -> str:
    """Register :data:`TEMPLATE_NAME` in ``plotly.io.templates``.

    Idempotent: re-registers the template each call so token edits in
    this module are picked up after a notebook ``%reload_ext`` cycle.
    """
    import plotly.io as pio

    pio.templates[TEMPLATE_NAME] = tennis_dark_template()
    if set_default:
        pio.templates.default = TEMPLATE_NAME
    return TEMPLATE_NAME


# ---------------------------------------------------------------------------
# CSS tokens
# ---------------------------------------------------------------------------

CSS_TOKENS = f""":root {{
  --paper: {PAPER};
  --surface-1: {SURFACE_1};
  --surface-2: {SURFACE_2};
  --surface-3: {SURFACE_3};
  --border: {BORDER};
  --border-strong: {BORDER_STRONG};
  --text-strong: {TEXT_STRONG};
  --text-default: {TEXT_DEFAULT};
  --text-muted: {TEXT_MUTED};
  --accent: {ACCENT};
  --accent-soft: {ACCENT_SOFT};
  --data-hard: {SURFACE_COLORS["Hard"]};
  --data-clay: {SURFACE_COLORS["Clay"]};
  --data-grass: {SURFACE_COLORS["Grass"]};
  --data-carpet: {SURFACE_COLORS["Carpet"]};
  --neutral-grey: {NEUTRAL_GREY};
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;
  --space-12: 48px;
  --space-16: 64px;
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 8px;
  --radius-pill: 999px;
  --motion-instant: 80ms;
  --motion-state: 150ms;
  --motion-panel: 240ms;
}}
"""
"""Design tokens as ``:root`` CSS custom properties. Emit inside ``<style>``."""

# ---------------------------------------------------------------------------
# Citations / captions
# ---------------------------------------------------------------------------

SOURCE_CITATION = "Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0."


def caption_html(fig_number: int, description: str, note: str) -> str:
    """Render the standard academic-style caption shown beneath every figure.

    The dashboard convention (see project memory) is a three-line block::

        Figure N. <description>.
        Note. <scope / filters / n / dropped rows / caveats>.
        Source. <citation>.

    The output is a sanitised HTML fragment safe to inline inside a card.
    """
    return (
        '<div class="caption">'
        f"<p><strong>Figure {fig_number}.</strong> {description}</p>"
        f"<p><em>Note.</em> {note}</p>"
        f"<p><em>Source.</em> {SOURCE_CITATION}</p>"
        "</div>"
    )


CAPTION_CSS = """\
.caption {
  padding: 10px 14px 4px;
  margin: 0 4px 4px;
  border-top: 1px solid #262b33;
  font-size: 11.5px;
  color: #8a93a0;
  line-height: 1.5;
}
.caption p { margin: 0 0 4px; }
.caption strong { color: #d4d8de; font-weight: 600; }
.caption em { color: #d4d8de; font-style: normal; font-weight: 500; }
"""
"""Canonical CSS for ``<div class="caption">`` blocks produced by :func:`caption_html`.

Embed inside a ``<style>`` tag in any dashboard that uses ``caption_html()``.
Uses hardcoded control-room colours so it works independently of each
notebook's own CSS variable names.
"""


# ---------------------------------------------------------------------------
# Index landing page — manifest + renderer
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Dashboard:
    """One card on the landing page.

    ``num_label`` is the small monospace tag above the title (e.g.
    ``"01 · CONTROL ROOM"``). ``title_html`` and ``description`` may contain
    inline markup — ``<span class="accent">…</span>`` for the lime-italic
    emphasis, plus any HTML entities you want preserved. Tag tuples are
    ``(label, surface_class | None)`` where the optional class is one of
    ``"hard" | "clay" | "grass"``.
    """

    href: str
    num_label: str
    title_html: str
    description: str
    tags: tuple[tuple[str, str | None], ...]


DASHBOARDS: tuple[Dashboard, ...] = (
    Dashboard(
        href="atp_overview.html",
        num_label="01 · CONTROL ROOM",
        title_html='ATP <span class="accent">overview</span>',
        description=(
            "High-level tour statistics: Grand Slam champions, ATP titles, "
            "time series, and Open Era top 20 across tabs."
        ),
        tags=(("Open Era", None), ("4 tabs", None)),
    ),
    Dashboard(
        href="v2_surface_specialization_era.html",
        num_label="02 · ERA STUDY",
        title_html='Surface <span class="accent">specialisation</span> across eras',
        description=(
            "Specialisation index by player-year, 1968–2024. Quantifies how "
            "surface dominance has evolved — the homogenisation narrative, revisited."
        ),
        tags=(("Hard", "hard"), ("Clay", "clay"), ("Grass", "grass")),
    ),
    Dashboard(
        href="v1_surface_specialists.html",
        num_label="03 · PLAYER STUDY",
        title_html='Surface <span class="accent">specialists</span>',
        description=(
            "Per-surface win rates and specialisation scores for the top 30 "
            "active players (2020–2024)."
        ),
        tags=(("Hard", "hard"), ("Clay", "clay"), ("Grass", "grass")),
    ),
    Dashboard(
        href="05_five_set_rankings_losses.html",
        num_label="04 · FIVE-SET STUDY",
        title_html='Five-set Grand Slam <span class="accent">matches</span> &amp; games&#8209;when&#8209;losing',
        description=(
            "Five-set Grand Slam match counts and surface breakdown for the top 40 "
            "players, plus scatter analysis of winner ranking vs. games extracted by "
            "the loser — and top 20 by median games won in defeat."
        ),
        tags=(
            ("Slams only", None),
            ("4 figures", None),
            ("Hard", "hard"),
            ("Clay", "clay"),
            ("Grass", "grass"),
        ),
    ),
    Dashboard(
        href="06_grand_slam_five_set_top25.html",
        num_label="05 · FIVE-SET BOARD",
        title_html='Grand Slam <span class="accent">five-set</span> top 25',
        description=(
            "Six top-25 rankings of five-set Grand Slam matches (1968–2026): "
            "totals, wins and losses by surface, wins and losses by slam, and "
            "five-set win rate (n ≥ 15)."
        ),
        tags=(
            ("Slams only", None),
            ("6 figures", None),
            ("Hard", "hard"),
            ("Clay", "clay"),
            ("Grass", "grass"),
        ),
    ),
    Dashboard(
        href="07_match_quality_rankings.html",
        num_label="06 · MATCH QUALITY",
        title_html=(
            'Match quality — <span class="accent">dominant</span> wins '
            '&amp; <span class="accent">combative</span> losses'
        ),
        description=(
            "Top 25 by average games conceded per win (most dominant) and by "
            "average opponent games per loss (most combative). Dropdown switches "
            "level (tour-level / Grand Slam) and surface."
        ),
        tags=(
            ("Open Era", None),
            ("2 figures", None),
            ("level × surface", None),
            ("Hard", "hard"),
            ("Clay", "clay"),
            ("Grass", "grass"),
        ),
    ),
)


def _render_card(d: Dashboard, card_index: int) -> str:
    tag_spans = "".join(
        (
            f'      <span class="tag {cls}">{label}</span>\n'
            if cls
            else f'      <span class="tag">{label}</span>\n'
        )
        for label, cls in d.tags
    )
    return (
        f'  <a class="card" href="{d.href}">\n'
        f'    <span class="num">{d.num_label}</span>\n'
        f'    <h2 data-i18n-html="card-title-{card_index}">{d.title_html}</h2>\n'
        f'    <p data-i18n="card-desc-{card_index}">{d.description}</p>\n'
        f'    <div class="tags">\n'
        f"{tag_spans}"
        f"    </div>\n"
        f'    <span class="arrow">→</span>\n'
        f"  </a>"
    )


_INDEX_CSS = f"""\
  :root {{
    --paper: {PAPER};
    --card: {SURFACE_1};
    --card-2: {SURFACE_2};
    --line: {BORDER};
    --fg: {TEXT_DEFAULT};
    --muted: {TEXT_MUTED};
    --accent: {ACCENT};
    --accent-soft: {ACCENT_SOFT};
    --hard: {SURFACE_COLORS["Hard"]};
    --clay: {SURFACE_COLORS["Clay"]};
    --grass: {SURFACE_COLORS["Grass"]};
    --gap: 14px;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ background: var(--paper); }}
  body {{
    margin: 0;
    padding: 18px 22px 28px;
    font-family: 'IBM Plex Sans', system-ui, -apple-system, Segoe UI, sans-serif;
    color: var(--fg);
    font-size: 13.5px;
    line-height: 1.45;
    min-height: 100vh;
  }}
  body::before {{
    content: '';
    position: fixed; inset: 0; pointer-events: none; z-index: 0;
    background:
      linear-gradient(180deg, transparent 0, transparent calc(100% - 1px), rgba(216,242,74,0.06) 100%),
      linear-gradient(0deg, transparent 0, transparent calc(100% - 1px), rgba(216,242,74,0.06) 100%);
  }}
  main, header, footer {{ position: relative; z-index: 1; }}

  .page {{
    max-width: 1400px;
    margin: 0 auto;
  }}

  /* Keyboard focus indicator (a11y). */
  :focus {{ outline: none; }}
  :focus-visible {{
    outline: 2px solid var(--accent);
    outline-offset: 2px;
    border-radius: 2px;
  }}

  /* Honour user's reduced-motion preference. */
  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{
      transition-duration: 0.01ms !important;
      animation-duration: 0.01ms !important;
      animation-iteration-count: 1 !important;
      scroll-behavior: auto !important;
    }}
  }}

  header {{
    display: grid;
    grid-template-columns: 1fr auto;
    align-items: end;
    gap: 18px;
    padding-bottom: 16px;
    margin-bottom: 22px;
    border-bottom: 1px solid var(--line);
  }}
  header h1 {{
    margin: 0;
    font-family: 'Fraunces', Georgia, serif;
    font-weight: 500;
    font-size: 30px;
    letter-spacing: -0.01em;
    color: var(--fg);
  }}
  header h1 .accent {{ color: var(--accent); font-style: italic; }}
  header .meta {{
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 11px;
    color: var(--muted);
    text-align: right;
    line-height: 1.6;
  }}
  header .meta .label {{ color: var(--accent); margin-right: 6px; }}
  header .sub {{
    grid-column: 1 / -1;
    margin-top: 8px;
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 11px;
    color: var(--muted);
    letter-spacing: 0.02em;
  }}
  header .sub .chip {{
    display: inline-block;
    padding: 2px 7px;
    margin-right: 6px;
    border: 1px solid var(--line);
    border-radius: 2px;
    color: var(--fg);
  }}
  header .sub .chip.hard {{ color: var(--hard); border-color: rgba(78,163,255,0.4); }}
  header .sub .chip.clay {{ color: var(--clay); border-color: rgba(255,138,61,0.4); }}
  header .sub .chip.grass {{ color: var(--grass); border-color: rgba(61,220,122,0.4); }}

  main {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: var(--gap);
  }}

  a.card {{
    display: block;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 4px;
    padding: 22px 22px 20px;
    position: relative;
    text-decoration: none;
    color: var(--fg);
    transition: border-color 0.15s ease, background 0.15s ease;
  }}
  a.card::before {{
    content: '';
    position: absolute;
    top: 10px; left: 10px;
    width: 4px; height: 4px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 6px var(--accent-soft);
  }}
  a.card:hover {{
    border-color: var(--accent);
    background: var(--card-2);
  }}
  a.card .num {{
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 10.5px;
    color: var(--muted);
    letter-spacing: 0.08em;
    display: block;
    margin-left: 14px;
    margin-bottom: 8px;
  }}
  a.card h2 {{
    margin: 0 0 8px;
    font-family: 'Fraunces', Georgia, serif;
    font-weight: 500;
    font-size: 19px;
    letter-spacing: -0.005em;
    color: var(--fg);
  }}
  a.card h2 .accent {{ color: var(--accent); font-style: italic; }}
  a.card p {{
    margin: 0 0 14px;
    font-size: 12.5px;
    color: var(--muted);
    line-height: 1.5;
  }}
  a.card .tags {{
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 10.5px;
  }}
  a.card .tags .tag {{
    padding: 1px 6px;
    border: 1px solid var(--line);
    border-radius: 2px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }}
  a.card .tags .tag.hard {{ color: var(--hard); border-color: rgba(78,163,255,0.4); }}
  a.card .tags .tag.clay {{ color: var(--clay); border-color: rgba(255,138,61,0.4); }}
  a.card .tags .tag.grass {{ color: var(--grass); border-color: rgba(61,220,122,0.4); }}
  a.card .arrow {{
    position: absolute;
    bottom: 18px;
    right: 22px;
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 13px;
    color: var(--muted);
    transition: color 0.15s ease, transform 0.15s ease;
  }}
  a.card:hover .arrow {{
    color: var(--accent);
    transform: translateX(2px);
  }}

  footer {{
    margin-top: 26px;
    padding: 16px 18px;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 4px;
    font-size: 12px;
    color: var(--muted);
  }}
  footer p {{ margin: 0 0 8px; }}
  footer p:last-child {{ margin-bottom: 0; }}
  footer strong {{ color: var(--fg); font-weight: 600; }}
  footer .src-tag {{
    display: inline-block;
    font-family: 'JetBrains Mono', ui-monospace, monospace;
    font-size: 10.5px;
    color: var(--accent);
    border: 1px solid var(--line);
    padding: 1px 6px;
    border-radius: 2px;
    margin-right: 6px;
  }}
  footer a {{
    color: var(--fg);
    text-decoration: underline;
    text-decoration-color: var(--line);
  }}
  footer a:hover {{ text-decoration-color: var(--accent); }}
"""


def build_index_html(
    dashboards: tuple[Dashboard, ...] = DASHBOARDS,
    *,
    repo_url: str = "https://github.com/andre2b93/tennis-analysis",
) -> str:
    """Render the landing page from the dashboard manifest.

    The header chips, footer, and overall chrome are static; the only
    per-card data comes from ``dashboards``. Adding a 6th dashboard means
    appending one :class:`Dashboard` to :data:`DASHBOARDS` — no HTML edit.
    """
    cards = "\n\n".join(_render_card(d, i + 1) for i, d in enumerate(dashboards))
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        '<meta name="description" content="Tennis analysis control room: ATP men\'s singles dashboards covering Grand Slam champions, surface specialisation, five-set rankings, and match quality across the Open Era. Source: Jeff Sackmann / Tennis Abstract.">\n'
        f'<meta name="theme-color" content="{PAPER}">\n'
        '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2032%2032%27%3E%3Crect%20width%3D%2732%27%20height%3D%2732%27%20rx%3D%274%27%20fill%3D%27%230b0e12%27/%3E%3Ccircle%20cx%3D%2716%27%20cy%3D%2716%27%20r%3D%276%27%20fill%3D%27%23d8f24a%27/%3E%3C/svg%3E">\n'
        '<meta property="og:title" content="Tennis analysis — control room">\n'
        '<meta property="og:description" content="ATP men\'s singles dashboards: Grand Slam champions, surface specialisation, five-set rankings, match quality across the Open Era.">\n'
        '<meta property="og:type" content="website">\n'
        "<title>Tennis analysis — control room</title>\n"
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,500&family=IBM+Plex+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">\n'
        f"<style>\n{_INDEX_CSS}</style>\n"
        "</head>\n"
        "<body>\n"
        '<div class="page">\n'
        "<header>\n"
        '  <h1>Tennis <span class="accent">analysis</span></h1>\n'
        '  <div class="meta">\n'
        '    <div><span class="label">SCOPE</span>1968–2026 · tour-level singles</div>\n'
        '    <div><span class="label">SOURCE</span>Sackmann / Tennis Abstract</div>\n'
        '    <div><span class="label">LICENSE</span>CC-BY-NC-SA 4.0</div>\n'
        "  </div>\n"
        '  <div class="sub">\n'
        '    <span class="chip">Open Era</span>\n'
        '    <span class="chip">G · M · A · F</span>\n'
        '    <span class="chip hard">Hard</span>\n'
        '    <span class="chip clay">Clay</span>\n'
        '    <span class="chip grass">Grass</span>\n'
        "  </div>\n"
        "</header>\n\n"
        "<main>\n"
        f"{cards}\n"
        "</main>\n\n"
        "<footer>\n"
        '  <p data-i18n-html="footer-1"><span class="src-tag">SRC</span><strong>Jeff Sackmann / Tennis Abstract</strong> — ATP tour-level matches 1968–2026 (CC-BY-NC-SA 4.0). Davis Cup, Challengers and Futures excluded.</p>\n'
        f'  <p><span class="src-tag">REPO</span><a href="{repo_url}">{repo_url.removeprefix("https://")}</a> — static dashboards published via GitHub Pages. Non-commercial use only.</p>\n'
        "</footer>\n"
        "</div>\n"
        "</body>\n"
        "</html>\n"
    )
