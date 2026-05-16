"""Generate ``output/dashboard/index.html`` from the manifest in :mod:`src.viz`.

The landing page is the only static (non-Plotly) dashboard. It used to be
hand-maintained; now adding a card is a one-line edit to
:data:`src.viz.DASHBOARDS`.

Usage
-----
    python src/build_index.py [output_path]

Default output path: ``output/dashboard/index.html`` (resolved relative to
the repo root, i.e. the parent of this file's directory).
"""

from __future__ import annotations

import sys
from pathlib import Path

from i18n import inject_i18n
from viz import build_index_html


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    default_out = repo_root / "output" / "dashboard" / "index.html"
    out_path = Path(argv[1]).resolve() if len(argv) > 1 else default_out

    out_path.parent.mkdir(parents=True, exist_ok=True)
    html = build_index_html()
    html = inject_i18n(html, "index")
    out_path.write_text(html, encoding="utf-8")
    print(f"wrote {out_path} ({len(html):,} bytes, {len(html.splitlines()):,} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
