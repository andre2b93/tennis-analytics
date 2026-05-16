"""Robust parser for ATP/WTA match ``score`` strings.

The Sackmann ``score`` column is a space-separated list of per-set games in
``winner-loser`` order, e.g. ``"6-4 7-6(5) 3-6 7-5"``. Set scores may carry
tiebreak suffixes ``(N)`` or ``(N-M)``. Some final sets are super-tiebreaks
in square brackets, e.g. ``"6-4 4-6 [10-8]"``. Matches can be terminated by
walkovers (``W/O``), retirements (``RET``), or defaults (``DEF``); these
markers appear anywhere in the string and short-circuit the parse.

Use :func:`parse_match_score` to extract per-match game totals, set count,
and a ``kind`` tag suitable for filtering and dropped-row accounting.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

ScoreKind = Literal[
    "normal",
    "super_tiebreak_final",
    "walkover",
    "retired",
    "default",
    "empty",
    "unparseable",
]

# Match a non-final regular set "A-B" with optional "(N)" or "(N-M)" tiebreak suffix.
_SET_RE = re.compile(r"^(\d{1,2})-(\d{1,2})(?:\((\d{1,2}(?:-\d{1,2})?)\))?$")
# Match a final super-tiebreak "[A-B]".
_SUPER_TB_RE = re.compile(r"^\[(\d{1,3})-(\d{1,3})\]$")

# Markers that abort the parse (matched case-insensitively after stripping
# trailing punctuation). "W/O" and "WO" are normalised to "WO" before lookup.
_WALKOVER_TOKENS = {"WO", "W/O"}
_RETIRED_TOKENS = {"RET", "RETIRED", "ABD", "ABN", "ABAN"}
_DEFAULT_TOKENS = {"DEF", "DEFAULTED", "DEFAULT"}


@dataclass(frozen=True)
class ParsedScore:
    """Result of parsing a single ``score`` string.

    Attributes
    ----------
    winner_games, loser_games
        Total games won across all completed sets. ``0`` when the parse
        failed (walkover, default, empty, unparseable).
    n_sets
        Number of sets accounted for. A final-set super-tiebreak counts
        as one set.
    kind
        ``'normal'``: every set parsed cleanly with no terminator.
        ``'super_tiebreak_final'``: final set was a ``[A-B]`` super-tiebreak,
        counted as one set with ``max(A, B)`` games for whoever won it.
        ``'walkover'`` / ``'retired'`` / ``'default'``: the corresponding
        marker was present. Partial-score sets accompanying a retirement
        are discarded (kind takes precedence).
        ``'empty'``: input was ``None`` or whitespace-only.
        ``'unparseable'``: at least one token failed to match either set
        pattern and no terminator marker was present.
    """

    winner_games: int
    loser_games: int
    n_sets: int
    kind: ScoreKind


_EMPTY = ParsedScore(0, 0, 0, "empty")


def parse_match_score(score: str | None) -> ParsedScore:
    """Parse a Sackmann ``score`` string into per-match game totals.

    Whitespace-tolerant; recognises walkover / retirement / default
    markers anywhere in the string; treats final-set super-tiebreaks
    (``[A-B]``) as one set with ``max(A, B)`` games.

    Parameters
    ----------
    score
        The raw ``score`` cell. ``None``, ``NaN``-as-float-cast strings,
        and whitespace-only strings all return ``kind='empty'``.

    Returns
    -------
    ParsedScore
        See class docstring.
    """
    if score is None:
        return _EMPTY
    s = str(score).strip()
    if not s or s.lower() in {"nan", "na"}:
        return _EMPTY

    tokens = s.split()
    upper_tokens = {t.upper().rstrip(".,;:") for t in tokens}

    if upper_tokens & _WALKOVER_TOKENS or "W/O" in s.upper():
        return ParsedScore(0, 0, 0, "walkover")
    if upper_tokens & _RETIRED_TOKENS:
        return ParsedScore(0, 0, 0, "retired")
    if upper_tokens & _DEFAULT_TOKENS:
        return ParsedScore(0, 0, 0, "default")

    winner_games = 0
    loser_games = 0
    n_sets = 0
    kind: ScoreKind = "normal"

    for i, tok in enumerate(tokens):
        super_tb = _SUPER_TB_RE.match(tok)
        if super_tb is not None:
            # Super-tiebreak only legal as the final set.
            if i != len(tokens) - 1:
                return ParsedScore(0, 0, 0, "unparseable")
            a, b = int(super_tb.group(1)), int(super_tb.group(2))
            winner_games += max(a, b)
            loser_games += min(a, b)
            n_sets += 1
            kind = "super_tiebreak_final"
            continue

        m = _SET_RE.match(tok)
        if m is None:
            return ParsedScore(0, 0, 0, "unparseable")
        winner_games += int(m.group(1))
        loser_games += int(m.group(2))
        n_sets += 1

    if n_sets == 0:
        return ParsedScore(0, 0, 0, "unparseable")

    return ParsedScore(winner_games, loser_games, n_sets, kind)
