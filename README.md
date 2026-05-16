# Tennis analysis

Personal data analysis of ATP tennis, 1968–2026. Standalone HTML dashboards
generated from Jeff Sackmann's datasets, published as a static site.

**Live → https://andre2b93.github.io/tennis-analytics/**

## Dashboards

| # | Dashboard | What it shows |
|---|-----------|---------------|
| 01 | [ATP overview](https://andre2b93.github.io/tennis-analytics/atp_overview.html) | Grand Slam champions, ATP titles, time series, Open Era top 20 (4 tabs). |
| 02 | [Surface specialisation across eras](https://andre2b93.github.io/tennis-analytics/v2_surface_specialization_era.html) | Specialisation index by player-year, 1968–2024 — the homogenisation narrative, revisited. |
| 03 | [Surface specialists](https://andre2b93.github.io/tennis-analytics/v1_surface_specialists.html) | Per-surface win rates for the top 30 active players (2020–2024). |

## Stack

Python 3.14 · DuckDB (CSV-in-place queries) · pandas · Plotly · Jupyter.
No backend, no server — each notebook writes a self-contained `.html` to
`output/dashboard/`, deployed to GitHub Pages on push to `main`.

## Quickstart

```bash
# 1. Fetch data (gitignored — clone Sackmann's repos into data/)
git clone https://github.com/JeffSackmann/tennis_atp data/tennis_atp
git clone https://github.com/JeffSackmann/tennis_MatchChartingProject data/tennis_MatchChartingProject

# 2. Set up the environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1     # PowerShell (Windows)
# source .venv/bin/activate      # bash/zsh (macOS/Linux)
pip install -r requirements.txt

# 3. Smoke-test the loader
python src/loaders.py

# 4. Regenerate a dashboard (open in VS Code → "Run All", or headless:)
python -m jupyter nbconvert --to notebook --execute notebooks/04_overview_dashboard.ipynb --inplace
```

## Repo layout

```
src/         DuckDB-backed loaders, shared viz helpers
notebooks/   One notebook per dashboard (NN_slug.ipynb, ordered by build sequence)
tests/       pytest suite for src/ (synthetic fixtures, no real data)
data/        Read-only inputs — gitignored, never modified
output/      Generated HTML — only output/dashboard/*.html is committed
.github/     GitHub Pages deploy workflow
```

## Development

```bash
ruff check src/ tests/      # lint
ruff format src/ tests/     # format
pytest                      # full suite
pyright src/                # type check (install separately)
```

Type checking is configured for VS Code (Pylance, `typeCheckingMode: standard`).

## Data & licence

Data: [Jeff Sackmann / Tennis Abstract](https://github.com/JeffSackmann/tennis_atp) — ATP tour-level matches.
Both source datasets are **CC-BY-NC-SA 4.0**. Any reuse must cite the source and remain non-commercial.
