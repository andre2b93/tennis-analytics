"""Tests for src.scores.parse_match_score."""

from __future__ import annotations

import pytest

from src.scores import ParsedScore, parse_match_score


def test_clean_three_set_match() -> None:
    r = parse_match_score("6-4 6-3 6-2")
    assert r == ParsedScore(winner_games=18, loser_games=9, n_sets=3, kind="normal")


def test_clean_five_set_match() -> None:
    r = parse_match_score("6-4 4-6 6-3 2-6 8-6")
    assert r == ParsedScore(winner_games=26, loser_games=25, n_sets=5, kind="normal")


def test_tiebreak_suffix_single_number() -> None:
    r = parse_match_score("7-6(5) 6-4")
    assert r == ParsedScore(winner_games=13, loser_games=10, n_sets=2, kind="normal")


def test_tiebreak_suffix_range_form() -> None:
    r = parse_match_score("7-6(10-8) 6-4")
    assert r == ParsedScore(winner_games=13, loser_games=10, n_sets=2, kind="normal")


def test_super_tiebreak_final_set() -> None:
    r = parse_match_score("6-4 4-6 [10-8]")
    assert r == ParsedScore(
        winner_games=20, loser_games=18, n_sets=3, kind="super_tiebreak_final"
    )


def test_super_tiebreak_must_be_final() -> None:
    # A super-tiebreak in any position other than last is malformed.
    r = parse_match_score("[10-8] 6-4 6-3")
    assert r.kind == "unparseable"


def test_walkover_uppercase() -> None:
    assert parse_match_score("W/O").kind == "walkover"


def test_walkover_alt_form() -> None:
    assert parse_match_score("WO").kind == "walkover"


def test_retirement_with_partial_score() -> None:
    r = parse_match_score("6-4 2-1 RET")
    assert r == ParsedScore(0, 0, 0, "retired")


def test_default_marker() -> None:
    assert parse_match_score("DEF").kind == "default"


def test_default_with_partial_score() -> None:
    # Some files surface "0-0 DEF" or similar; the marker dominates.
    assert parse_match_score("0-0 DEF").kind == "default"


def test_empty_string() -> None:
    assert parse_match_score("").kind == "empty"


def test_whitespace_only() -> None:
    assert parse_match_score("   ").kind == "empty"


def test_none_input() -> None:
    assert parse_match_score(None).kind == "empty"


def test_nan_string_input() -> None:
    # pandas often hands score cells in as the literal string "nan".
    assert parse_match_score("nan").kind == "empty"


def test_na_string_input() -> None:
    # Old Sackmann rows use "NA" for missing scores.
    assert parse_match_score("NA").kind == "empty"


def test_abandoned_marker() -> None:
    # "ABD" (abandoned, French-origin) appears on old Roland Garros rows.
    assert parse_match_score("6-4 3-1 ABD").kind == "retired"


def test_malformed_token_unparseable() -> None:
    assert parse_match_score("six-four 6-3").kind == "unparseable"


def test_malformed_punctuation_unparseable() -> None:
    assert parse_match_score("6-4, 6-3").kind == "unparseable"


@pytest.mark.parametrize(
    "score,expected_winner,expected_loser,expected_sets",
    [
        ("6-0 6-0", 12, 0, 2),
        ("7-5 6-7(4) 6-3", 19, 15, 3),
        ("3-6 7-6(2) 7-6(10-8) 4-6 7-5", 28, 29, 5),
    ],
)
def test_parametrised_normal_scores(
    score: str, expected_winner: int, expected_loser: int, expected_sets: int
) -> None:
    r = parse_match_score(score)
    assert r.kind == "normal"
    assert r.winner_games == expected_winner
    assert r.loser_games == expected_loser
    assert r.n_sets == expected_sets
