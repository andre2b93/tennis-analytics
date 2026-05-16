"""Language translations for dashboard i18n toggle."""

from __future__ import annotations

import itertools as _itertools
import json as _json
import re as _re

TRANSLATIONS: dict[str, dict] = {
    "v1_surface_specialists": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Surface winrate by player",
                    "xaxis": "Surface",
                    "yaxis": "Player",
                },
                "chart2": {
                    "title": "Most surface-dependent players",
                    "xaxis": "Winrate gap (best - worst surface, percentage points)",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart3": {
                    "title": "Grand Slam wins by tournament",
                    "xaxis": "Match wins",
                    "traces": ["Australian Open", "Roland Garros", "Wimbledon", "US Open"],
                },
                "chart4": {
                    "title": "Specialization over time",
                    "yaxis": "Annual winrate",
                },
            },
            "static": {
                "scope": "2020–2024 · ATP tour-level singles",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Surface winrate (%) by player and surface, top 30 by total wins.</p>"
                    "<p><em>Note.</em> ATP men singles, 2020-2024. Cells are per-player, per-surface win percentages"
                    " (n=30 players x 3 surfaces). Players ranked by total wins; players with fewer than 80 total"
                    " matches in the window are excluded. Colour ramp is luminance-monotonic from card surface to"
                    " accent lime, scaled to 20-90%.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Most surface-dependent players: gap between best and worst"
                    " surface winrate.</p>"
                    "<p><em>Note.</em> Top 20 players by gap (best minus worst surface winrate, in percentage"
                    " points). Bar colour encodes the player’s best surface (Hard / Clay / Grass). Eligibility:"
                    " at least one match on every surface and ≥ 80 total matches in the period.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Grand Slam match wins by tournament, top 20 players.</p>"
                    "<p><em>Note.</em> Match wins (not titles) at the four majors, stacked by tournament. Top 20"
                    " players by total Slam match wins, 2020-2024. Tournament colour: AO blue (hard), Roland Garros"
                    " orange (clay), Wimbledon green (grass), US Open magenta.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Specialisation over time: best-surface winrate vs overall,"
                    " by year.</p>"
                    "<p><em>Note.</em> Per-year winrate on each player’s best 2020-2024 surface (solid colour)"
                    " vs overall winrate (grey dotted), faceted across 6 focus players. Years with no matches on the"
                    " best surface are skipped (not interpolated). Best surface defined over the full 2020-2024"
                    " window, not per-year.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Taux de victoire par joueur et surface",
                    "xaxis": "Surface",
                    "yaxis": "Joueur",
                },
                "chart2": {
                    "title": "Joueurs les plus dépendants de la surface",
                    "xaxis": "Écart de taux (meilleure - pire surface, points de pourcentage)",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart3": {
                    "title": "Victoires en Grand Chelem par tournoi",
                    "xaxis": "Victoires en matchs",
                    "traces": ["Open d’Australie", "Roland-Garros", "Wimbledon", "US Open"],
                },
                "chart4": {
                    "title": "Spécialisation au fil du temps",
                    "yaxis": "Taux de victoire annuel",
                },
            },
            "static": {
                "scope": "2020–2024 · simples messieurs ATP",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Taux de victoire sur surface (%) par joueur et surface,"
                    " top 30 par total de victoires.</p>"
                    "<p><em>Note.</em> Simples messieurs ATP, 2020-2024. Les cellules indiquent les pourcentages de"
                    " victoires par joueur et par surface (n=30 joueurs × 3 surfaces). Joueurs classés par"
                    " total de victoires ; joueurs avec moins de 80 matchs au total sur la période exclus."
                    " Le dégradé de couleur est à luminance monotone, calibré de 20 à"
                    " 90 %.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Joueurs les plus dépendants de la surface : écart"
                    " entre le meilleur et le pire taux de victoire par surface.</p>"
                    "<p><em>Note.</em> Top 20 joueurs par écart (meilleure moins pire surface en points de"
                    " pourcentage). La couleur de la barre encode la meilleure surface du joueur (Dur / Terre battue"
                    " / Gazon). Critère d’éligibilité : au moins un match sur chaque"
                    " surface et ≥ 80 matchs au total sur la période.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Victoires en matchs Grand Chelem par tournoi, top 20"
                    " joueurs.</p>"
                    "<p><em>Note.</em> Victoires en matchs (non les titres) dans les quatre Grands Chelems,"
                    " empilées par tournoi. Top 20 joueurs par total de victoires en matchs Grand Chelem,"
                    " 2020-2024. Couleurs : Open d’Australie bleu (dur), Roland-Garros orange (terre),"
                    " Wimbledon vert (gazon), US Open magenta.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Spécialisation au fil du temps : taux de victoire"
                    " sur la meilleure surface vs global, par année.</p>"
                    "<p><em>Note.</em> Taux de victoire annuel sur la meilleure surface 2020-2024 du joueur"
                    " (couleur pleine) vs taux global (pointillé gris), facessé pour 6 joueurs cibles."
                    " Les années sans match sur la meilleure surface sont ignorées (pas interpolées)."
                    " La meilleure surface est définie sur la fenêtre 2020-2024 complète, pas"
                    " par année.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
    },
    "v2_surface_specialization_era": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Surface specialization index by decade",
                    "xaxis": "Decade",
                    "yaxis": "Specialization index<br>(weighted SD of Hard/Clay/Grass win rates)",
                },
                "chart2": {
                    "title": "Top-10 most specialised player-years per decade, by best surface",
                    "xaxis": "Year",
                    "yaxis": "Specialization index",
                    "traces": ["Clay", "Hard", "Grass", "Decade median (all active)"],
                },
            },
            "static": {
                "scope": "1968–2024 · ATP tour-level singles",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Surface specialization index by decade.</p>"
                    "<p><em>Note.</em> ATP men singles, 1968-2024. n=5,138 player-years across 7 decades."
                    " SSI = weighted standard deviation of a player’s win rates across Hard, Clay and Grass in"
                    " a given calendar year (weights = match counts per surface). Eligibility: ≥5 matches per"
                    " surface and ≥20 total annual matches. Carpet excluded for cross-era comparability"
                    " (active on the ATP tour 1968-2017). Boxes show the 25-75 percentile range and median; points"
                    " are individual player-years (jittered for density). Decade medians: 1960s n=139"
                    " median=0.0601; 1970s n=842 median=0.0635; 1980s n=892 median=0.0621; 1990s n=990"
                    " median=0.0669; 2000s n=952 median=0.0728; 2010s n=910 median=0.0630; 2020s n=413"
                    " median=0.0690.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top-10 most specialised player-years per decade, coloured by"
                    " best surface.</p>"
                    "<p><em>Note.</em> Same eligibility filter as Figure 1. n=70 player-years (10 per decade)."
                    " Marker colour encodes the surface on which the player recorded their highest win rate that year"
                    " (Grass=31, Clay=30, Hard=9). Dotted grey line = decade median across all eligible"
                    " player-years (same series as the medians underlying Figure 1).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Indice de spécialisation de surface par décennie",
                    "xaxis": "Décennie",
                    "yaxis": "Indice de spécialisation<br>(écart-type pondéré Dur/Terre/Gazon)",
                },
                "chart2": {
                    "title": "Top 10 des saisons-joueurs les plus spécialisées par décennie",
                    "xaxis": "Année",
                    "yaxis": "Indice de spécialisation",
                    "traces": ["Terre battue", "Dur", "Gazon", "Médiane décennale"],
                },
            },
            "static": {
                "scope": "1968–2024 · simples messieurs ATP",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Indice de spécialisation de surface (ISS) par"
                    " décennie.</p>"
                    "<p><em>Note.</em> Simples messieurs ATP, 1968-2024. n=5 138 saisons-joueurs sur"
                    " 7 décennies. ISS = écart-type pondéré des taux de victoire d’un"
                    " joueur sur Dur, Terre battue et Gazon dans une année civile (poids = matchs par surface)."
                    " Critère d’éligibilité : ≥5 matchs par surface et ≥20"
                    " matchs annuels au total. Moquette exclue pour la comparabilité inter-décennies"
                    " (active sur le circuit ATP 1968-2017). Les boîtes montrent l’intervalle"
                    " 25-75ᵉ percentile et la médiane ; les points sont des saisons-joueurs"
                    " individuelles. Médianes décennales : 1960 n=139 méd=0,0601 ;"
                    " 1970 n=842 méd=0,0635 ; 1980 n=892 méd=0,0621 ; 1990 n=990"
                    " méd=0,0669 ; 2000 n=952 méd=0,0728 ; 2010 n=910 méd=0,0630 ;"
                    " 2020 n=413 méd=0,0690.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top 10 des saisons-joueurs les plus spécialisées par"
                    " décennie, colorées par meilleure surface.</p>"
                    "<p><em>Note.</em> Même filtre d’éligibilité que la Figure 1."
                    " n=70 saisons-joueurs (10 par décennie). La couleur des marqueurs encode la surface sur"
                    " laquelle le joueur a enregistré son meilleur taux de victoire cette année-là"
                    " (Gazon=31, Terre battue=30, Dur=9). Ligne pointillée grise = médiane décennale"
                    " pour toutes les saisons-joueurs éligibles.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
    },
    "five_set_rankings_losses": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Top 20 players by five-set Grand Slam matches, with surface breakdown",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart2": {
                    "title": "Top 20 players: five-set Grand Slam matches, stacked by surface",
                    "xaxis": "Five-set GS matches",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart3": {
                    "title": "Per-match: winner ranking vs. games won by the loser",
                    "yaxis": "Loser games",
                    "annotations": [
                        "All ATP - Hard", "All ATP - Clay", "All ATP - Grass",
                        "Grand Slam - Hard", "Grand Slam - Clay", "Grand Slam - Grass",
                    ],
                },
                "chart4": {
                    "title": "Top 25 players by median games won when losing at Grand Slams",
                    "xaxis": "Median games won by the loser (bars) + IQR (whiskers)",
                },
            },
            "static": {
                "scope": "1968–2026 · ATP tour-level singles",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 20 players by five-set Grand Slam matches, with surface"
                    " breakdown.</p>"
                    "<p><em>Note.</em> ATP men singles, best-of-5 Grand Slam matches, 1968-2026. n=26,954"
                    " cleanly-parsed matches; 941 rows excluded (walkovers, retirements, defaults, unparseable)."
                    " Each appearance (winner or loser) in a five-set match counts once. Share 5-set (%) = player"
                    " five-set matches / player GS matches across Hard, Clay, Grass. Carpet omitted (no GS matches"
                    " on carpet in range). Tour-wide context: Hard 19.6% (2,049/10,478); Clay 17.4%"
                    " (1,270/7,313); Grass 19.4% (1,778/9,163).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Same top-20 players, with five-set matches stacked by surface"
                    " within each bar.</p>"
                    "<p><em>Note.</em> Bar height = total five-set GS appearances for the player; stacks split that"
                    " count into Hard, Clay, and Grass. Players ordered top-to-bottom by total five-set matches."
                    " Same scope and n as Figure 1.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Winner ranking (log scale) vs games won by the loser, faceted"
                    " by surface for both panels.</p>"
                    "<p><em>Note.</em> Tour-level codes G, M, A, F in the All ATP panel; Grand Slam panel uses"
                    " best-of-5 GS matches only. Dropped 26,126 rows from All ATP and 3,484 from Grand Slam"
                    " (walkovers, retirements, defaults, unparseable scores, or missing winner_rank). Facets"
                    " exceeding 8,000 points are uniformly downsampled with a fixed seed; LOWESS overlay and"
                    " Pearson r are computed on the full facet. Pearson r (log10 rank vs loser games). All ATP:"
                    " Hard r=+0.072 (n=65,555); Clay r=+0.061 (n=50,127); Grass r=-0.012 (n=16,200). Grand Slam:"
                    " Hard r=+0.213 (n=10,297); Clay r=+0.184 (n=6,148); Grass r=+0.133 (n=7,025).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Players sorted by their median games-won-when-losing at Grand"
                    " Slams.</p>"
                    "<p><em>Note.</em> One row per GS loss for each player; bars show the player median, whiskers"
                    " span Q1-Q3 of their games-when-losing distribution. Players require at least 20 GS losses to"
                    " qualify (499 players meet the cut). Top 25 shown, descending. Bar colour = player most-frequent"
                    " loss surface.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Top 20 joueurs par matchs Grand Chelem en cinq sets, avec répartition par surface",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart2": {
                    "title": "Top 20 joueurs : matchs Grand Chelem en cinq sets, empilés par surface",
                    "xaxis": "Matchs GC en cinq sets",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart3": {
                    "title": "Par match : classement du vainqueur vs jeux gagnés par le perdant",
                    "yaxis": "Jeux du perdant",
                    "annotations": [
                        "ATP - Dur", "ATP - Terre battue", "ATP - Gazon",
                        "Grand Chelem - Dur", "Grand Chelem - Terre battue", "Grand Chelem - Gazon",
                    ],
                },
                "chart4": {
                    "title": "Top 25 joueurs par médiane de jeux gagnés en perdant au Grand Chelem",
                    "xaxis": "Médiane de jeux gagnés par le perdant (barres) + IQR (moustaches)",
                },
            },
            "static": {
                "scope": "1968–2026 · simples messieurs ATP",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 20 joueurs par matchs Grand Chelem en cinq sets, avec"
                    " répartition par surface.</p>"
                    "<p><em>Note.</em> Simples messieurs ATP, matchs Grand Chelem au meilleur de 5, 1968-2026."
                    " n=26 954 matchs correctement analysés ; 941 lignes exclues (forfaits, abandons,"
                    " disqualifications, scores non analysables). Chaque apparition dans un match en cinq sets compte"
                    " une fois. Part 5 sets (%) = matchs 5 sets du joueur / matchs GC du joueur par Dur, Terre"
                    " battue, Gazon. Moquette omise. Contexte circuit : Dur 19,6 % (2 049/10 478)"
                    " ; Terre battue 17,4 % (1 270/7 313) ; Gazon 19,4 %"
                    " (1 778/9 163).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Mêmes 20 joueurs, avec matchs en cinq sets empilés"
                    " par surface dans chaque barre.</p>"
                    "<p><em>Note.</em> Hauteur de barre = total des apparitions en cinq sets GC pour le joueur ;"
                    " les empilements divisent ce total entre Dur, Terre battue et Gazon. Joueurs ordonnés"
                    " de haut en bas par total de matchs en cinq sets. Même portée et n que la"
                    " Figure 1.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Classement du vainqueur (échelle log) vs jeux gagnés par"
                    " le perdant, facessé par surface pour les deux panneaux.</p>"
                    "<p><em>Note.</em> Codes de niveau G, M, A, F dans le panneau ATP total ; le panneau"
                    " Grand Chelem utilise uniquement les matchs au meilleur de 5. 26 126 lignes exclues du"
                    " panneau ATP et 3 484 du Grand Chelem (forfaits, abandons, scores non analysables, ou"
                    " classement vainqueur manquant). r de Pearson (classement log10 vs jeux perdant). ATP total :"
                    " Dur r=+0,072 (n=65 555) ; Terre battue r=+0,061 (n=50 127) ; Gazon"
                    " r=-0,012 (n=16 200). Grand Chelem : Dur r=+0,213 (n=10 297) ; Terre"
                    " battue r=+0,184 (n=6 148) ; Gazon r=+0,133 (n=7 025).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Joueurs classés par médiane de jeux gagnés en perdant"
                    " au Grand Chelem.</p>"
                    "<p><em>Note.</em> Une ligne par défaite GC par joueur ; les barres montrent la"
                    " médiane du joueur, les moustaches couvrent Q1-Q3 de sa distribution de"
                    " jeux-quand-perdant. Les joueurs doivent avoir au moins 20 défaites GC pour être"
                    " qualifiés (499 joueurs franchissent la barre). Top 25 affiché, décroissant."
                    " Couleur de barre = surface de défaite la plus fréquente du joueur.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
    },
    "grand_slam_five_set_top25": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Top 25 players — total five-set Grand Slam matches (wins + losses)",
                    "xaxis": "Five-set Grand Slam matches",
                    "traces": ["Wins", "Losses"],
                },
                "chart2": {
                    "title": (
                        'Top 25 players — five-set Grand Slam'
                        ' <b style="color:#3ddc7a">wins</b>, by surface'
                    ),
                    "xaxis": "Five-set Grand Slam wins",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart3": {
                    "title": (
                        'Top 25 players — five-set Grand Slam'
                        ' <b style="color:#ff5577">losses</b>, by surface'
                    ),
                    "xaxis": "Five-set Grand Slam losses",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart4": {
                    "title": (
                        'Top 25 players — five-set Grand Slam'
                        ' <b style="color:#d8f24a">win rate</b>'
                        '<span style="font-size:0.78em; color:#8a93a0"> &nbsp; (min 15 matches)</span>'
                    ),
                    "xaxis": "Five-set win rate (%)",
                },
                "chart5": {
                    "title": (
                        'Top 25 players — five-set Grand Slam'
                        ' <b style="color:#3ddc7a">wins</b>, by slam'
                    ),
                    "xaxis": "Five-set Grand Slam wins",
                    "traces": ["Australian Open", "Roland Garros", "Wimbledon", "US Open"],
                },
                "chart6": {
                    "title": (
                        'Top 25 players — five-set Grand Slam'
                        ' <b style="color:#ff5577">losses</b>, by slam'
                    ),
                    "xaxis": "Five-set Grand Slam losses",
                    "traces": ["Australian Open", "Roland Garros", "Wimbledon", "US Open"],
                },
            },
            "static": {
                "scope": "1968–2026 · Grand Slams only",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 25 players by total five-set Grand Slam matches, with"
                    " wins/losses split inside each bar.</p>"
                    "<p><em>Note.</em> ATP men singles, Grand Slam tournaments only, 1968–2026. n=5,097"
                    " five-set matches from 26,954 cleanly-parsed best-of-5 GS rows; 941 rows excluded (walkovers,"
                    " retirements, defaults, unparseable scores). Each appearance (as winner or loser) in a five-set"
                    " match counts once. Tour-wide five-set surface mix: Hard 40.2% (2,049); Clay 24.9% (1,270);"
                    " Grass 34.9% (1,778). Leader: Stan Wawrinka (49 matches, 26W–23L).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top 25 players by five-set Grand Slam wins, stacked by"
                    " surface.</p>"
                    "<p><em>Note.</em> Bar length = total five-set GS wins; stack segments split the count across"
                    " Hard, Clay, and Grass (canonical surface palette). Numeric labels at bar ends show the total."
                    " Same scope as Figure 1; n=5,097 five-set matches. Leader: Novak Djokovic (37 wins ·78.7%"
                    " five-set win rate).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Top 25 players by five-set Grand Slam losses, stacked by"
                    " surface.</p>"
                    "<p><em>Note.</em> Same encoding as Figure 2 with a diagonal hatch pattern and warm-accent title"
                    " to signal the loss-side view; surface colours preserved so bars remain directly comparable."
                    " Same scope as Figure 1; n=5,097 five-set matches. Leader: Stan Wawrinka (23 losses ·"
                    " 53.1% five-set win rate).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Top 25 players by five-set Grand Slam win rate, restricted to"
                    " players with at least 15 five-set GS matches.</p>"
                    "<p><em>Note.</em> Win rate = wins / (wins + losses) in five-set Grand Slam matches. The cut-off"
                    " (n ≥ 15) screens out small-sample noise. Of 1,534 players who appeared in any five-set GS"
                    " match, 197 clear the threshold. Same scope as Figure 1. Leader: Carlos Alcaraz (93.8% —"
                    " 15W–1L over 16 matches).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-5": (
                    "<p><strong>Figure 5.</strong> Top 25 players by five-set Grand Slam wins, stacked by slam"
                    " (AO / RG / Wimbledon / USO).</p>"
                    "<p><em>Note.</em> Same player ordering as Figure 2; the stack splits each total across the four"
                    " majors instead of across surfaces. Tour-wide five-set slam mix: Australian Open 23.2% (1,181);"
                    " Roland Garros 24.8% (1,265); Wimbledon 27.6% (1,405); US Open 24.4% (1,246).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-6": (
                    "<p><strong>Figure 6.</strong> Top 25 players by five-set Grand Slam losses, stacked by"
                    " slam.</p>"
                    "<p><em>Note.</em> Same encoding as Figure 5 with a diagonal hatch pattern and warm-accent title"
                    " for the loss side. Player ordering matches Figure 3 so the surface→slam decomposition is"
                    " directly comparable.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Top 25 joueurs — total des matchs Grand Chelem en cinq sets (victoires + défaites)",
                    "xaxis": "Matchs Grand Chelem en cinq sets",
                    "traces": ["Victoires", "Défaites"],
                },
                "chart2": {
                    "title": (
                        'Top 25 joueurs — Grand Chelem cinq sets :'
                        ' <b style="color:#3ddc7a">victoires</b> par surface'
                    ),
                    "xaxis": "Victoires GC en cinq sets",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart3": {
                    "title": (
                        'Top 25 joueurs — Grand Chelem cinq sets :'
                        ' <b style="color:#ff5577">défaites</b> par surface'
                    ),
                    "xaxis": "Défaites GC en cinq sets",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart4": {
                    "title": (
                        'Top 25 joueurs — Grand Chelem cinq sets :'
                        ' <b style="color:#d8f24a">taux de victoire</b>'
                        '<span style="font-size:0.78em; color:#8a93a0"> &nbsp; (min 15 matchs)</span>'
                    ),
                    "xaxis": "Taux de victoire en cinq sets (%)",
                },
                "chart5": {
                    "title": (
                        'Top 25 joueurs — Grand Chelem cinq sets :'
                        ' <b style="color:#3ddc7a">victoires</b> par tournoi'
                    ),
                    "xaxis": "Victoires GC en cinq sets",
                    "traces": ["Open d’Australie", "Roland-Garros", "Wimbledon", "US Open"],
                },
                "chart6": {
                    "title": (
                        'Top 25 joueurs — Grand Chelem cinq sets :'
                        ' <b style="color:#ff5577">défaites</b> par tournoi'
                    ),
                    "xaxis": "Défaites GC en cinq sets",
                    "traces": ["Open d’Australie", "Roland-Garros", "Wimbledon", "US Open"],
                },
            },
            "static": {
                "scope": "1968–2026 · Grands Chelems uniquement",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 25 joueurs par total de matchs Grand Chelem en cinq sets,"
                    " avec victoires/défaites dans chaque barre.</p>"
                    "<p><em>Note.</em> Simples messieurs ATP, tournois Grand Chelem uniquement, 1968–2026."
                    " n=5 097 matchs en cinq sets issus de 26 954 lignes GC au meilleur de 5"
                    " correctement analysées ; 941 lignes exclues. Chaque apparition dans un match en"
                    " cinq sets compte une fois. Répartition par surface : Dur 40,2 % (2 049) ;"
                    " Terre battue 24,9 % (1 270) ; Gazon 34,9 % (1 778). Leader :"
                    " Stan Wawrinka (49 matchs, 26V–23D).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top 25 joueurs par victoires Grand Chelem en cinq sets,"
                    " empilées par surface.</p>"
                    "<p><em>Note.</em> Longueur de barre = total des victoires GC en cinq sets ; les segments"
                    " d’empilement divisent le total entre Dur, Terre battue et Gazon. Même portée"
                    " que la Figure 1 ; n=5 097 matchs. Leader : Novak Djokovic (37 victoires"
                    " · 78,7 % de taux de victoire en cinq sets).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-3": (
                    "<p><strong>Figure 3.</strong> Top 25 joueurs par défaites Grand Chelem en cinq sets,"
                    " empilées par surface.</p>"
                    "<p><em>Note.</em> Même encodage que la Figure 2 avec un motif hachuré et titre"
                    " en accent chaud pour signaler la vue côté défaite ; couleurs de surface"
                    " préservées. Même portée que la Figure 1 ; n=5 097 matchs."
                    " Leader : Stan Wawrinka (23 défaites · 53,1 % de taux).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-4": (
                    "<p><strong>Figure 4.</strong> Top 25 joueurs par taux de victoire Grand Chelem en cinq sets,"
                    " limité aux joueurs avec au moins 15 matchs GC en cinq sets.</p>"
                    "<p><em>Note.</em> Taux de victoire = victoires / (victoires + défaites) en matchs Grand"
                    " Chelem en cinq sets. La coupure (n ≥ 15) élimine les bruits d’échantillons"
                    " réduits. Sur 1 534 joueurs, 197 franchissent le seuil. Leader : Carlos Alcaraz"
                    " (93,8 % — 15V–1D sur 16 matchs).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-5": (
                    "<p><strong>Figure 5.</strong> Top 25 joueurs par victoires Grand Chelem en cinq sets,"
                    " empilées par tournoi (Open d’Australie / Roland-Garros / Wimbledon / US Open).</p>"
                    "<p><em>Note.</em> Même ordre de joueurs que la Figure 2 ; l’empilement"
                    " divise chaque total entre les quatre Grands Chelems. Répartition : Open"
                    " d’Australie 23,2 % (1 181) ; Roland-Garros 24,8 % (1 265) ;"
                    " Wimbledon 27,6 % (1 405) ; US Open 24,4 % (1 246).</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-6": (
                    "<p><strong>Figure 6.</strong> Top 25 joueurs par défaites Grand Chelem en cinq sets,"
                    " empilées par tournoi.</p>"
                    "<p><em>Note.</em> Même encodage que la Figure 5 avec un motif hachuré et titre"
                    " en accent chaud pour la vue côté défaite. L’ordre des joueurs correspond"
                    " à la Figure 3.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
    },
    "match_quality_rankings": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Most dominant winners — top 25<br><sub>Tour-level · All surfaces</sub>",
                    "xaxis": "Avg games conceded per win",
                },
                "chart2": {
                    "title": "Most combative losers — top 25<br><sub>Tour-level · All surfaces</sub>",
                    "xaxis": "Avg opponent games per loss",
                },
            },
            "static": {
                "scope": "1968–2026 · tour-level singles",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 25 players ranked by lowest average games conceded per match"
                    " won. A lower value means the player’s wins were, on average, more lopsided. Use the"
                    " dropdown above the figure to switch between tour level and surface.</p>"
                    "<p><em>Note.</em> Open Era ATP tour-level matches (G+M+A+F), 1968-2026. Walkovers, retirements,"
                    " defaults, unparseable scores and Carpet matches excluded. n=158,008 matches (27,212 Grand"
                    " Slam). Minimum-wins threshold (qualification cutoff): tour-all=200, tour-surface=100,"
                    " gs-all=50, gs-surface=25.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top 25 players ranked by highest average games conceded to the"
                    " opponent per match lost. A higher value means the player’s defeats, on average, forced"
                    " the eventual winner to play a longer match — a proxy for combativeness in losses.</p>"
                    "<p><em>Note.</em> Open Era ATP tour-level matches (G+M+A+F), 1968-2026. Same exclusions as"
                    " Figure 1. Minimum-losses threshold (qualification cutoff): tour-all=100, tour-surface=50"
                    " (Grass=25), gs-all=25, gs-surface=15.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, ATP match data, CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {
                "chart1": {
                    "title": "Vainqueurs les plus dominants — top 25<br><sub>Niveau circuit · Toutes surfaces</sub>",
                    "xaxis": "Jeux concédés moyens par victoire",
                },
                "chart2": {
                    "title": "Perdants les plus combatifs — top 25<br><sub>Niveau circuit · Toutes surfaces</sub>",
                    "xaxis": "Jeux adverses moyens par défaite",
                },
            },
            "static": {
                "scope": "1968–2026 · simples messieurs",
                "caption-1": (
                    "<p><strong>Figure 1.</strong> Top 25 joueurs classés par plus faible moyenne de jeux"
                    " concédés par match gagné. Une valeur plus basse signifie que les victoires du"
                    " joueur étaient, en moyenne, plus nettes. Utilisez le menu déroulant au-dessus de la"
                    " figure pour changer de niveau et de surface.</p>"
                    "<p><em>Note.</em> Matchs ATP de niveau circuit (G+M+A+F) en ère Open, 1968-2026."
                    " Forfaits, abandons, disqualifications, scores non analysables et matchs sur Moquette exclus."
                    " n=158 008 matchs (27 212 Grand Chelem). Seuil minimum de victoires :"
                    " circuit-total=200, circuit-surface=100, gc-total=50, gc-surface=25.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
                "caption-2": (
                    "<p><strong>Figure 2.</strong> Top 25 joueurs classés par plus haute moyenne de jeux"
                    " concédés à l’adversaire par match perdu. Une valeur plus élevée"
                    " signifie que les défaites du joueur forçaient, en moyenne, le vainqueur à"
                    " disputer un match plus long — une mesure approximative de la combativité en"
                    " défaite.</p>"
                    "<p><em>Note.</em> Matchs ATP de niveau circuit (G+M+A+F) en ère Open, 1968-2026."
                    " Mêmes exclusions que la Figure 1. Seuil minimum de défaites :"
                    " circuit-total=100, circuit-surface=50 (Gazon=25), gc-total=25, gc-surface=15.</p>"
                    "<p><em>Source.</em> Jeff Sackmann / Tennis Abstract, données de matchs ATP,"
                    " CC-BY-NC-SA 4.0.</p>"
                ),
            },
        },
    },
    "index": {
        "en": {
            "toggle_label": "\U0001f1eb\U0001f1f7 Français",
            "tabs": [],
            "charts": {},
            "static": {
                "scope": "1968–2026 · tour-level singles",
                "card-title-1": 'ATP <span class="accent">overview</span>',
                "card-title-2": 'Surface <span class="accent">specialisation</span> across eras',
                "card-title-3": 'Surface <span class="accent">specialists</span>',
                "card-title-4": 'Five-set Grand Slam <span class="accent">matches</span> &amp; games&#8209;when&#8209;losing',
                "card-title-5": 'Grand Slam <span class="accent">five-set</span> top 25',
                "card-title-6": 'Match quality — <span class="accent">dominant</span> wins &amp; <span class="accent">combative</span> losses',
                "card-desc-1": "High-level tour statistics: Grand Slam champions, ATP titles, time series, and Open Era top 20 across tabs.",
                "card-desc-2": "Specialisation index by player-year, 1968–2024. Quantifies how surface dominance has evolved — the homogenisation narrative, revisited.",
                "card-desc-3": "Per-surface win rates and specialisation scores for the top 30 active players (2020–2024).",
                "card-desc-4": "Five-set Grand Slam match counts and surface breakdown for the top 40 players, plus scatter analysis of winner ranking vs. games extracted by the loser — and top 20 by median games won in defeat.",
                "card-desc-5": "Six top-25 rankings of five-set Grand Slam matches (1968–2026): totals, wins and losses by surface, wins and losses by slam, and five-set win rate (n ≥ 15).",
                "card-desc-6": "Top 25 by average games conceded per win (most dominant) and by average opponent games per loss (most combative). Dropdown switches level (tour-level / Grand Slam) and surface.",
                "footer-1": '<span class="src-tag">SRC</span><strong>Jeff Sackmann / Tennis Abstract</strong> — ATP tour-level matches 1968–2026 (CC-BY-NC-SA 4.0). Davis Cup, Challengers and Futures excluded.',
            },
        },
        "fr": {
            "toggle_label": "\U0001f1ec\U0001f1e7 English",
            "tabs": [],
            "charts": {},
            "static": {
                "scope": "1968–2026 · simples messieurs",
                "card-title-1": 'ATP <span class="accent">vue générale</span>',
                "card-title-2": 'Spécialisation de <span class="accent">surface</span> par ère',
                "card-title-3": 'Spécialistes de <span class="accent">surface</span>',
                "card-title-4": 'Matchs Grand Chelem en cinq <span class="accent">sets</span> &amp; jeux&#8209;quand&#8209;perdant',
                "card-title-5": 'Grand Chelem <span class="accent">cinq sets</span> — top 25',
                "card-title-6": 'Qualité des matchs — victoires <span class="accent">dominantes</span> &amp; défaites <span class="accent">combatives</span>',
                "card-desc-1": "Statistiques générales du circuit : champions Grand Chelem, titres ATP, séries temporelles et top 20 de l’ère Open par onglets.",
                "card-desc-2": "Indice de spécialisation par saison-joueur, 1968–2024. Quantifie l’évolution de la dominance de surface — le récit de l’homogénéisation, revisité.",
                "card-desc-3": "Taux de victoire par surface et scores de spécialisation pour les 30 meilleurs joueurs actifs (2020–2024).",
                "card-desc-4": "Comptages de matchs Grand Chelem en cinq sets et répartition par surface pour les 40 meilleurs joueurs, plus analyse de dispersion classement vainqueur vs jeux gagnés par le perdant — et top 20 par médiane de jeux gagnés en défaite.",
                "card-desc-5": "Six classements top 25 des matchs Grand Chelem en cinq sets (1968–2026) : totaux, victoires et défaites par surface, par tournoi, et taux de victoire en cinq sets (n ≥ 15).",
                "card-desc-6": "Top 25 par jeux concédés moyens par victoire (plus dominants) et par jeux adverses moyens par défaite (plus combatifs). Le menu déroulant change le niveau (circuit / Grand Chelem) et la surface.",
                "footer-1": '<span class="src-tag">SRC</span><strong>Jeff Sackmann / Tennis Abstract</strong> — matchs ATP niveau circuit 1968–2026 (CC-BY-NC-SA 4.0). Coupe Davis, Challengers et Futures exclus.',
            },
        },
    },
    "atp_overview": {
        "en": {
            "toggle_label": "🇫🇷 Français",
            "tabs": [
                "Grand Slams",
                "ATP titles",
                "Time series",
                "Open Era top 20",
            ],
            "charts": {
                "chart1_1": {
                    "title": "Top 25 Grand Slam champions, Open Era (1968–2026)",
                    "xaxis": "Slam titles",
                    "traces": [
                        "Australian Open",
                        "Roland Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart1_2": {
                    "title": (
                        "Grand Slam win rate by surface — top 25 by total Slam wins"
                        " (≥20 matches/surface)"
                    ),
                    "xaxis": "Surface",
                    "yaxis": "Player",
                    "colorbar": "Win rate",
                },
                "chart2_1": {
                    "title": "Top 30 ATP title winners by surface (G/M/A/F, 1968–2026)",
                    "xaxis": "Titles",
                    "traces": ["Hard", "Clay", "Grass", "Carpet"],
                },
                "chart2_2": {
                    "title": (
                        "ATP titles vs 1st-serve points won — top 50 by titles"
                        " (stats era, ≥200 matches)"
                    ),
                    "xaxis": "Career titles",
                    "yaxis": "1st-serve points won",
                },
                "chart3_1": {
                    "title": "Match duration over time, by surface (≥30 matches/year)",
                    "xaxis": "Year",
                    "xaxis2": "Year",
                    "yaxis": "Median minutes",
                    "annotations": ["Best-of-3", "Best-of-5"],
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart3_2": {
                    "title": (
                        "Grand Slam match duration over time (best-of-5,"
                        " ≥30 matches/year)"
                    ),
                    "xaxis": "Year",
                    "yaxis": "Median minutes",
                    "traces": [
                        "Australian Open",
                        "Roland Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart3_3": {
                    "title": "Games per match over time, by surface",
                    "xaxis": "Year",
                    "yaxis": "Mean games per match",
                    "traces": ["Hard", "Clay", "Grass"],
                },
                "chart3_4": {
                    "title": "Mean sets per Grand Slam match, by tournament (best-of-5)",
                    "xaxis": "Year",
                    "yaxis": "Mean sets per match",
                    "traces": [
                        "Australian Open",
                        "Roland Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart4_1": {
                    "title": (
                        "Top 20 by career match wins — ATP titles vs Grand Slam titles"
                    ),
                    "xaxis": "Career titles",
                },
                "chart4_2": {
                    "title": "Top 20 — match wins, ATP total vs Grand Slam",
                    "xaxis": "Match wins",
                },
                "chart4_3a": {
                    "title": (
                        "Top 20 — career ATP wins vs 1st-serve points won"
                        " (bubble = GS titles, stats from 1991)"
                    ),
                    "xaxis": "Career ATP match wins",
                    "yaxis": "1st-serve points won",
                },
                "chart4_3b": {
                    "title": (
                        "Top 20 — career ATP wins vs tie-breaks won"
                        " (bubble & colour = TB win rate)"
                    ),
                    "xaxis": "Career ATP match wins",
                    "yaxis": "Tie-breaks won (career)",
                },
            },
            "static": {
                "scope": "1968–2026 · tour-level singles",
                "caption-1": "<b>Figure 1.</b> Top 25 men's singles players ranked by career Grand Slam titles, Open Era (1968–2026). <i>Note.</i> A title is attributed to the winner of the tournament final (round = F) at the four Grand Slam events. Stacking shows the distribution of titles across the four tournaments, ordered chronologically within the calendar year. Tied totals are ranked by alphabetical surname. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-2": "<b>Figure 2.</b> Grand Slam match win rate by surface for the 25 players with the most Grand Slam match wins, Open Era (1968–2026). <i>Note.</i> Win rate computed as wins divided by matches played at Grand Slam events, separately for hard, clay, and grass courts. A cell requires at least 20 matches on the given surface; missing cells fall below this threshold. Carpet excluded (no Grand Slam has been contested on carpet during the Open Era). <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-3": "<b>Figure 3.</b> Top 30 ATP title winners by playing surface, all tour-level events, Open Era (1968–2026). <i>Note.</i> A title is attributed to the winner of round 'F' at tournaments classified as Grand Slam (G), Masters 1000 (M), other tour-level events (A), or season-ending Tour Finals (F). Davis Cup, Challenger and Futures events are excluded. Stacking decomposes the career total across hard, clay, grass and carpet courts; carpet was active on the ATP tour from 1968 until 2017. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-4": "<b>Figure 4.</b> Career ATP titles versus first-serve points won, top 50 title-winners of the statistics era. <i>Note.</i> First-serve points won are aggregated across all matches in which serve statistics were recorded, then divided by total first serves made in play. Inclusion criteria: at least five career titles and at least 200 matches with usable serve statistics. Service-level statistics are populated from 1991 onward at tour level. Marker area scales with the number of matches in the statistics sample. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-5": "<b>Figure 5.</b> Summary statistics for the 20 ATP players with the most career titles, Open Era (1968–2026). <i>Note.</i> Titles and finals counted across all tour-level events (G/M/A/F); finals = titles + final losses. Wins, matches and win percentage are computed over the same population of events. Dominant surface is defined as the surface accounting for the largest share of the player's career match wins. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-6": "<b>Figure 6.</b> Median match duration by calendar year and court surface, faceted by match format. <i>Note.</i> Duration in minutes is taken from the official scorecard; matches with missing duration or duration equal to zero (walkovers, retirements before play) are excluded. Year-by-surface cells with fewer than 30 matches are suppressed to avoid unstable estimates. Best-of-three and best-of-five matches are reported separately, since match length differs structurally between the two formats. Duration coverage on the ATP tour becomes substantially more complete from 1991 onward. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-7": "<b>Figure 7.</b> Median match duration at each of the four Grand Slam events. <i>Note.</i> Best-of-five matches only. Duration measured in minutes; matches with missing or zero duration are excluded. Year-by-tournament cells with fewer than 30 matches are suppressed. Duration coverage at the Grand Slams becomes substantially more complete from 1991 onward; early-Open-Era gaps reflect missing scorecard data, not missing tournaments. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-8": "<b>Figure 8.</b> Mean number of games played per match, by calendar year and court surface, faceted by match format. <i>Note.</i> Game totals are parsed directly from the official score string by summing the games won by each player across all completed sets. Matches ending in retirement, walkover or default are excluded. Year-by-surface cells with fewer than 30 matches are suppressed. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-9": "<b>Figure 9.</b> Mean number of sets played per Grand Slam match, by tournament. <i>Note.</i> Best-of-five matches only; theoretical bounds are three (straight-sets win) and five (deciding-set match). Set counts are parsed from the official score string; matches ending in retirement, walkover or default are excluded. Year-by-tournament cells with fewer than 30 matches are suppressed. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-10": "<b>Figure 10.</b> Career titles for the 20 ATP players with the most career match wins, Open Era (1968–2026). <i>Note.</i> Grouped horizontal bars compare total ATP titles (all tour-level events: G, M, A, F) with Grand Slam titles only. Selection of the top 20 is based on total career match wins at tour level. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-11": "<b>Figure 11.</b> Career match wins for the 20 ATP players with the most career match wins, Open Era (1968–2026). <i>Note.</i> Grouped horizontal bars compare total tour-level match wins (G, M, A, F combined) with Grand Slam match wins only. A match win is recorded regardless of round, including walkovers received. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-12": "<b>Figure 12.</b> Career ATP match wins versus first-serve points won, top 20 players by career match wins. <i>Note.</i> The x-axis aggregates wins across the full Open Era; the y-axis is restricted to matches with usable serve statistics (1991 onward at tour level), so players whose careers concluded earlier (e.g., Connors, Vilas) are represented by a small stats sample — their position on the y-axis should be interpreted with caution. Marker area and colour encode career Grand Slam titles. <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
                "caption-13": "<b>Figure 13.</b> Career ATP match wins versus career tie-breaks won, top 20 players by career match wins. <i>Note.</i> Tie-breaks are identified from the official score string: a '7-6' set is credited to the player who won that set's tie-break, a '6-7' set to the player who lost it. All tie-break sets are counted, including deciding-set tie-breaks introduced at the Grand Slams in recent seasons. Marker area and colour encode the player's career tie-break win rate (won / total). <i>Source:</i> Jeff Sackmann / Tennis Abstract, ATP match files (CC-BY-NC-SA 4.0).",
            },
        },
        "fr": {
            "toggle_label": "🇬🇧 English",
            "tabs": [
                "Grands Chelems",
                "Titres ATP",
                "Séries temporelles",
                "Top 20 ère Open",
            ],
            "charts": {
                "chart1_1": {
                    "title": "Top 25 champions en Grand Chelem, ère Open (1968–2026)",
                    "xaxis": "Titres Grand Chelem",
                    "traces": [
                        "Open d'Australie",
                        "Roland-Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart1_2": {
                    "title": (
                        "Taux de victoire en Grand Chelem par surface — top 25"
                        " (≥20 matchs/surface)"
                    ),
                    "xaxis": "Surface",
                    "yaxis": "Joueur",
                    "colorbar": "Taux de victoire",
                },
                "chart2_1": {
                    "title": "Top 30 vainqueurs de titres ATP par surface (G/M/A/F, 1968–2026)",
                    "xaxis": "Titres",
                    "traces": ["Dur", "Terre battue", "Gazon", "Moquette"],
                },
                "chart2_2": {
                    "title": (
                        "Titres ATP vs points sur 1er service — top 50"
                        " (ère stats, ≥200 matchs)"
                    ),
                    "xaxis": "Titres de carrière",
                    "yaxis": "Points sur 1er service gagnés",
                },
                "chart3_1": {
                    "title": "Durée des matchs au fil du temps, par surface (≥30 matchs/an)",
                    "xaxis": "Année",
                    "xaxis2": "Année",
                    "yaxis": "Minutes médianes",
                    "annotations": ["Au meilleur de 3", "Au meilleur de 5"],
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart3_2": {
                    "title": (
                        "Durée des matchs Grand Chelem (5 sets,"
                        " ≥30 matchs/an)"
                    ),
                    "xaxis": "Année",
                    "yaxis": "Minutes médianes",
                    "traces": [
                        "Open d'Australie",
                        "Roland-Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart3_3": {
                    "title": "Jeux par match au fil du temps, par surface",
                    "xaxis": "Année",
                    "yaxis": "Jeux moyens par match",
                    "traces": ["Dur", "Terre battue", "Gazon"],
                },
                "chart3_4": {
                    "title": "Sets moyens par match Grand Chelem, par tournoi (5 sets)",
                    "xaxis": "Année",
                    "yaxis": "Sets moyens par match",
                    "traces": [
                        "Open d'Australie",
                        "Roland-Garros",
                        "Wimbledon",
                        "US Open",
                    ],
                },
                "chart4_1": {
                    "title": (
                        "Top 20 par victoires de carrière —"
                        " titres ATP vs titres Grand Chelem"
                    ),
                    "xaxis": "Titres de carrière",
                },
                "chart4_2": {
                    "title": "Top 20 — victoires, total ATP vs Grand Chelem",
                    "xaxis": "Victoires",
                },
                "chart4_3a": {
                    "title": (
                        "Top 20 — victoires ATP vs points sur 1er service"
                        " (bulle = titres GC, stats depuis 1991)"
                    ),
                    "xaxis": "Victoires ATP de carrière",
                    "yaxis": "Points sur 1er service gagnés",
                },
                "chart4_3b": {
                    "title": (
                        "Top 20 — victoires ATP vs tie-breaks gagnés"
                        " (bulle & couleur = taux TB)"
                    ),
                    "xaxis": "Victoires ATP de carrière",
                    "yaxis": "Tie-breaks gagnés (carrière)",
                },
            },
            "static": {
                "scope": "1968–2026 · simples messieurs",
                "caption-1": "<b>Figure 1.</b> Les 25 meilleurs joueurs de simple masculin classés par titres en Grand Chelem en carrière, ère Open (1968–2026). <i>Note.</i> Un titre est attribué au vainqueur de la finale du tournoi (tour = F) dans les quatre événements du Grand Chelem. L'empilement montre la répartition des titres entre les quatre tournois, ordonnés chronologiquement dans l'année civile. Les totaux ex æquo sont classés par ordre alphabétique du nom de famille. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-2": "<b>Figure 2.</b> Taux de victoire en Grand Chelem par surface pour les 25 joueurs ayant remporté le plus de matchs en Grand Chelem, ère Open (1968–2026). <i>Note.</i> Le taux de victoire est calculé en divisant les victoires par les matchs disputés lors des événements du Grand Chelem, séparément pour les courts dur, terre battue et gazon. Une cellule nécessite au moins 20 matchs sur la surface donnée ; les cellules manquantes sont en dessous de ce seuil. La moquette est exclue (aucun Grand Chelem n'a été disputé sur moquette durant l'ère Open). <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-3": "<b>Figure 3.</b> Top 30 des vainqueurs de titres ATP par surface, tous événements de niveau circuit, ère Open (1968–2026). <i>Note.</i> Un titre est attribué au vainqueur du tour 'F' dans les tournois classés Grand Chelem (G), Masters 1000 (M), autres événements de niveau circuit (A) ou Masters de fin de saison (F). Les matchs de Coupe Davis, Challenger et Futures sont exclus. L'empilement décompose le total en carrière sur les courts dur, terre battue, gazon et moquette ; la moquette était active sur le circuit ATP de 1968 à 2017. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-4": "<b>Figure 4.</b> Titres ATP en carrière versus points gagnés sur premier service, top 50 des vainqueurs de titres de l'ère statistiques. <i>Note.</i> Les points gagnés sur premier service sont agrégés sur tous les matchs où les statistiques de service ont été enregistrées, puis divisés par le total des premiers services en jeu. Critères d'inclusion : au moins cinq titres en carrière et au moins 200 matchs avec des statistiques de service utilisables. Les statistiques de service sont disponibles à partir de 1991 au niveau du circuit. L'aire des marqueurs est proportionnelle au nombre de matchs dans l'échantillon de statistiques. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-5": "<b>Figure 5.</b> Statistiques récapitulatifs pour les 20 joueurs ATP ayant remporté le plus de titres en carrière, ère Open (1968–2026). <i>Note.</i> Titres et finales comptabilisés sur tous les événements de niveau circuit (G/M/A/F) ; finales = titres + défaites en finale. Victoires, matchs et pourcentage de victoires sont calculés sur la même population d'événements. La surface dominante est définie comme la surface représentant la plus grande part des victoires en matchs de carrière du joueur. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-6": "<b>Figure 6.</b> Durée médiane des matchs par année civile et surface, facetée par format de match. <i>Note.</i> La durée en minutes est issue du score officiel ; les matchs avec une durée manquante ou égale à zéro (forfaits, abandons avant le match) sont exclus. Les cellules année-surface avec moins de 30 matchs sont supprimées pour éviter les estimations instables. Les matchs au meilleur de trois et au meilleur de cinq sets sont présentés séparément, car la durée des matchs diffère structurellement entre les deux formats. La couverture des durées sur le circuit ATP devient nettement plus complète à partir de 1991. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-7": "<b>Figure 7.</b> Durée médiane des matchs dans chacun des quatre Grands Chelems. <i>Note.</i> Matchs au meilleur de cinq sets uniquement. Durée mesurée en minutes ; les matchs avec une durée manquante ou nulle sont exclus. Les cellules année-tournoi avec moins de 30 matchs sont supprimées. La couverture des durées aux Grands Chelems devient nettement plus complète à partir de 1991 ; les lacunes du début de l'ère Open reflètent des données de score manquantes, non des tournois manquants. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-8": "<b>Figure 8.</b> Nombre moyen de jeux disputés par match, par année civile et surface, faceté par format de match. <i>Note.</i> Les totaux de jeux sont extraits directement de la chaîne de score officielle en additionnant les jeux remportés par chaque joueur dans tous les sets complétés. Les matchs se terminant par abandon, forfait ou disqualification sont exclus. Les cellules année-surface avec moins de 30 matchs sont supprimées. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-9": "<b>Figure 9.</b> Nombre moyen de sets disputés par match Grand Chelem, par tournoi. <i>Note.</i> Matchs au meilleur de cinq sets uniquement ; les bornes théoriques sont trois (victoire en sets directs) et cinq (match avec set décisif). Les comptes de sets sont extraits de la chaîne de score officielle ; les matchs se terminant par abandon, forfait ou disqualification sont exclus. Les cellules année-tournoi avec moins de 30 matchs sont supprimées. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-10": "<b>Figure 10.</b> Titres en carrière pour les 20 joueurs ATP ayant remporté le plus de matchs en carrière, ère Open (1968–2026). <i>Note.</i> Les barres horizontales groupées comparent le total des titres ATP (tous événements de niveau circuit : G, M, A, F) avec les titres en Grand Chelem uniquement. La sélection du top 20 est basée sur le total des victoires en matchs de carrière au niveau du circuit. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-11": "<b>Figure 11.</b> Victoires en matchs de carrière pour les 20 joueurs ATP ayant remporté le plus de matchs en carrière, ère Open (1968–2026). <i>Note.</i> Les barres horizontales groupées comparent le total des victoires en matchs au niveau du circuit (G, M, A, F combinés) avec les victoires en matchs en Grand Chelem uniquement. Une victoire en match est enregistrée quel que soit le tour, y compris les forfaits reçus. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-12": "<b>Figure 12.</b> Victoires en matchs ATP de carrière versus points gagnés sur premier service, top 20 des joueurs par victoires en matchs de carrière. <i>Note.</i> L'axe des x agrège les victoires sur toute l'ère Open ; l'axe des y est limité aux matchs avec des statistiques de service utilisables (1991 et après au niveau du circuit), de sorte que les joueurs dont la carrière s'est terminée plus tôt (ex. : Connors, Vilas) sont représentés par un petit échantillon de statistiques — leur position sur l'axe des y doit être interprétée avec précaution. L'aire et la couleur des marqueurs encodent les titres en Grand Chelem de carrière. <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
                "caption-13": "<b>Figure 13.</b> Victoires en matchs ATP de carrière versus tie-breaks gagnés en carrière, top 20 des joueurs par victoires en matchs de carrière. <i>Note.</i> Les tie-breaks sont identifiés à partir de la chaîne de score officielle : un set '7-6' est crédité au joueur qui a gagné le tie-break de ce set, un set '6-7' au joueur qui l'a perdu. Tous les sets de tie-break sont comptés, y compris les tie-breaks du set décisif introduits aux Grands Chelems ces dernières saisons. L'aire et la couleur des marqueurs encodent le taux de victoire en tie-break de carrière du joueur (gagnés / total). <i>Source :</i> Jeff Sackmann / Tennis Abstract, fichiers de matchs ATP (CC-BY-NC-SA 4.0).",
            },
        },
    }
}


_TOGGLE_CSS = """
<style>
#lang-toggle {
    background: #4ea3ff;
    color: #0a0e17;
    border: none;
    padding: 6px 18px;
    font-size: 0.85rem;
    font-weight: 700;
    border-radius: 20px;
    cursor: pointer;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    transition: background 0.15s;
    float: right;
    margin-top: -2px;
}
#lang-toggle:hover { background: #76bcff; }
</style>"""

_TOGGLE_BUTTON = (
    '<button id="lang-toggle" onclick="toggleLang()" '
    'aria-label="Switch language / Changer de langue">'
    '\U0001f1eb\U0001f1f7 Français</button>'
)

_LAZY_LOAD_ORIGINAL = (
    "Plotly.newPlot(target, payload.data, payload.layout, payload.config);"
)
_LAZY_LOAD_PATCHED = (
    "Plotly.newPlot(target, payload.data, payload.layout, payload.config);\n"
    "    if (typeof applyLangToDiv === 'function') {"
    " applyLangToDiv(divId, ((I18N[_lang] || {}).charts || {})[divId] || {}); }"
)

_JS_TEMPLATE = """
<script>
const I18N = {i18n_json};
let _lang = localStorage.getItem('lang') || 'en';

function applyLang(lang) {{
    const t = I18N[lang];

    document.querySelectorAll('[role="tab"]').forEach((btn, i) => {{
        const node = [...btn.childNodes].find(n => n.nodeType === 3);
        if (node && t.tabs[i]) node.textContent = t.tabs[i];
    }});

    document.querySelectorAll('[data-i18n]').forEach(el => {{
        const key = el.dataset.i18n;
        if (t.static[key] != null) el.textContent = t.static[key];
    }});

    document.querySelectorAll('[data-i18n-html]').forEach(el => {{
        const key = el.dataset.i18nHtml;
        if (t.static[key] != null) el.innerHTML = t.static[key];
    }});

    Object.entries(t.charts).forEach(([id, ct]) => applyLangToDiv(id, ct));

    document.getElementById('lang-toggle').textContent = t.toggle_label;
    localStorage.setItem('lang', lang);
    _lang = lang;
}}

function applyLangToDiv(divId, ct) {{
    if (!ct) return;
    const div = document.getElementById(divId);
    if (!div || !div._fullLayout) return;
    const layout = {{}};
    if (ct.title)    layout['title.text']                    = ct.title;
    if (ct.xaxis)    layout['xaxis.title.text']              = ct.xaxis;
    if (ct.yaxis)    layout['yaxis.title.text']              = ct.yaxis;
    if (ct.xaxis2)   layout['xaxis2.title.text']             = ct.xaxis2;
    if (ct.yaxis2)   layout['yaxis2.title.text']             = ct.yaxis2;
    if (ct.colorbar) layout['coloraxis.colorbar.title.text'] = ct.colorbar;
    if (ct.annotations) {{
        ct.annotations.forEach((text, i) => {{ layout[`annotations[${{i}}].text`] = text; }});
    }}
    if (Object.keys(layout).length) Plotly.relayout(div, layout);
    if (ct.traces) Plotly.restyle(div, {{name: ct.traces}});
}}

function toggleLang() {{ applyLang(_lang === 'en' ? 'fr' : 'en'); }}

document.addEventListener('DOMContentLoaded', () => {{
    if (_lang !== 'en') applyLang(_lang);
}});
</script>"""


def inject_i18n(html: str, dashboard_id: str) -> str:
    """
    Post-process assembled dashboard HTML to inject the language toggle.

    Raises KeyError if dashboard_id is not in TRANSLATIONS.
    """
    if dashboard_id not in TRANSLATIONS:
        raise KeyError(f"No translations for dashboard '{dashboard_id}'")

    # 1a. Inject CSS into <head>
    if "</head>" not in html:
        raise ValueError(f"inject_i18n: '</head>' anchor not found for dashboard '{dashboard_id}'")
    html = html.replace("</head>", _TOGGLE_CSS + "\n</head>", 1)

    # 1b. Inject toggle button before </header>
    if "</header>" not in html:
        raise ValueError(f"inject_i18n: '</header>' anchor not found for dashboard '{dashboard_id}'")
    html = html.replace("</header>", _TOGGLE_BUTTON + "\n</header>", 1)

    # 2. Stamp data-i18n on the scope value span
    html = _re.sub(
        r'(<span class="label">SCOPE</span>)([^<]*)',
        r'\1<span data-i18n="scope">\2</span>',
        html,
        count=1,
    )

    # 3. Stamp data-i18n-html on each caption div (numbered sequentially)
    counter = _itertools.count(1)
    html = _re.sub(
        r'<div class="caption">',
        lambda m: f'<div class="caption" data-i18n-html="caption-{next(counter)}">',
        html,
    )

    # 4. Patch the lazy-load Plotly.newPlot call
    html = html.replace(_LAZY_LOAD_ORIGINAL, _LAZY_LOAD_PATCHED, 1)

    # 5. Inject i18n script before </body>
    if "</body>" not in html:
        raise ValueError(f"inject_i18n: '</body>' anchor not found for dashboard '{dashboard_id}'")
    i18n_json = _json.dumps(TRANSLATIONS[dashboard_id], ensure_ascii=False)
    script = _JS_TEMPLATE.format(i18n_json=i18n_json)
    html = html.replace("</body>", script + "\n</body>", 1)

    return html
