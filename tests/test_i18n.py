import pytest
from src.i18n import TRANSLATIONS, inject_i18n


def _atp():
    return TRANSLATIONS["atp_overview"]


def test_both_languages_present():
    assert set(_atp().keys()) == {"en", "fr"}


def test_top_level_keys_match():
    en_keys = set(_atp()["en"].keys())
    fr_keys = set(_atp()["fr"].keys())
    assert en_keys == fr_keys == {"toggle_label", "tabs", "charts", "static"}


def test_tabs_same_length():
    assert len(_atp()["en"]["tabs"]) == len(_atp()["fr"]["tabs"])


def test_tabs_length_is_four():
    assert len(_atp()["en"]["tabs"]) == 4


def test_chart_ids_match():
    en_ids = set(_atp()["en"]["charts"].keys())
    fr_ids = set(_atp()["fr"]["charts"].keys())
    assert en_ids == fr_ids


def test_expected_chart_ids_present():
    ids = set(_atp()["en"]["charts"].keys())
    expected = {
        "chart1_1", "chart1_2",
        "chart2_1", "chart2_2",
        "chart3_1", "chart3_2", "chart3_3", "chart3_4",
        "chart4_1", "chart4_2", "chart4_3a", "chart4_3b",
    }
    assert ids == expected


def test_chart_subkeys_match_per_chart():
    for chart_id in _atp()["en"]["charts"]:
        en_keys = set(_atp()["en"]["charts"][chart_id].keys())
        fr_keys = set(_atp()["fr"]["charts"][chart_id].keys())
        assert en_keys == fr_keys, f"Key mismatch for {chart_id}"


def test_no_empty_strings():
    def check(d, path=""):
        if isinstance(d, dict):
            for k, v in d.items():
                check(v, f"{path}.{k}")
        elif isinstance(d, list):
            for i, v in enumerate(d):
                check(v, f"{path}[{i}]")
        elif isinstance(d, str):
            assert d != "", f"Empty string at {path}"
    check(_atp())


def test_static_keys_match():
    assert set(_atp()["en"]["static"].keys()) == set(_atp()["fr"]["static"].keys())


_MINIMAL_HTML = """<!doctype html>
<html lang="en"><head><title>T</title></head>
<body>
<header>
  <h1>ATP <span class="accent">overview</span></h1>
  <div class="meta">
    <div><span class="label">SCOPE</span>1968&ndash;2026 &middot; tour-level singles</div>
  </div>
</header>
<div id="chart1_1" class="plotly-graph-div"></div>
<script>
    Plotly.newPlot(target, payload.data, payload.layout, payload.config);
    rendered.add(divId);
</script>
<div class="caption"><b>Figure 1.</b> Test caption.</div>
</body></html>"""


def test_inject_adds_toggle_button():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert 'id="lang-toggle"' in out


def test_inject_adds_i18n_constant():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "const I18N =" in out


def test_inject_adds_toggle_function():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "function toggleLang()" in out


def test_inject_adds_apply_lang_to_div():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "function applyLangToDiv(" in out


def test_inject_patches_lazy_load():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "applyLangToDiv(divId" in out
    assert "Plotly.newPlot(target, payload.data, payload.layout, payload.config);" in out


def test_inject_stamps_data_i18n_on_scope():
    import re
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert re.search(r'data-i18n="scope">[^<]+</span>', out), (
        "scope span must open, contain non-empty text, then close"
    )


def test_inject_preserves_original_content():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "<title>T</title>" in out
    assert 'id="chart1_1"' in out


def test_inject_unknown_dashboard_raises():
    with pytest.raises(KeyError):
        inject_i18n(_MINIMAL_HTML, "nonexistent_dashboard")


def test_caption_keys_present_in_static():
    static_en = _atp()["en"]["static"]
    static_fr = _atp()["fr"]["static"]
    expected = {f"caption-{i}" for i in range(1, 14)}
    assert expected.issubset(set(static_en.keys()))
    assert expected.issubset(set(static_fr.keys()))


def test_inject_stamps_caption_data_attribute():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert 'data-i18n-html="caption-1"' in out


def test_inject_adds_innerhtml_handler():
    out = inject_i18n(_MINIMAL_HTML, "atp_overview")
    assert "dataset.i18nHtml" in out
