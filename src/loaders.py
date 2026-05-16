"""Loaders for Jeff Sackmann's ATP match CSVs.

Data source: https://github.com/JeffSackmann/tennis_atp (CC-BY-NC-SA 4.0).
"""

from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "tennis_atp"


def load_matches(
    year_start: int,
    year_end: int,
    tour_level: str | list[str] | None = None,
) -> pd.DataFrame:
    """Load ATP tour-level matches for a range of years.

    Reads `atp_matches_YYYY.csv` files from `data/tennis_atp/` via DuckDB,
    converts the YYYYMMDD `tourney_date` integer column to a proper DATE,
    and returns a pandas DataFrame.

    Parameters
    ----------
    year_start, year_end
        Inclusive year range. Both endpoints are loaded.
    tour_level
        Optional filter on `tourney_level`. Common values:
        'G' (Grand Slam), 'M' (Masters 1000), 'A' (ATP 250/500),
        'F' (Tour Finals), 'D' (Davis Cup), 'C' (Challenger).
        Pass a single string or a list of strings.

    Returns
    -------
    pd.DataFrame
        One row per match, with `tourney_date` as datetime64.

    Examples
    --------
    >>> df = load_matches(2020, 2024, tour_level="G")
    >>> df.groupby(df["tourney_date"].dt.year)["winner_name"].count()
    """
    if year_start > year_end:
        raise ValueError(f"year_start ({year_start}) > year_end ({year_end})")

    paths = [DATA_DIR / f"atp_matches_{y}.csv" for y in range(year_start, year_end + 1)]
    missing = [p for p in paths if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Missing CSVs: {[str(p) for p in missing]}")

    glob = [str(p).replace("\\", "/") for p in paths]

    query = """
        SELECT
            * EXCLUDE (tourney_date),
            strptime(CAST(tourney_date AS VARCHAR), '%Y%m%d')::DATE AS tourney_date
        FROM read_csv_auto(?, union_by_name=true)
    """
    params: list = [glob]

    if tour_level is not None:
        levels = [tour_level] if isinstance(tour_level, str) else list(tour_level)
        query += " WHERE tourney_level IN ?"
        params.append(levels)

    return duckdb.sql(query, params=params).df()


if __name__ == "__main__":
    df = load_matches(2020, 2024, tour_level="G")
    print(f"Loaded {len(df):,} Grand Slam matches, 2020-2024")
    print(
        f"Date range: {df['tourney_date'].min().date()} to {df['tourney_date'].max().date()}"
    )
    print(f"Tournaments: {df['tourney_name'].nunique()}")
    print("\nTop 5 winners by match count:")
    print(df["winner_name"].value_counts().head())
