# Late Game Windows and Longshot Prices in NBA Prediction Markets

Sam Meddin. CSEC Senior Project, Yale University, December 2026. Advisor: Yang Cai.

**Thesis:** [`thesis/Meddin_CSEC_Senior_Thesis.pdf`](thesis/Meddin_CSEC_Senior_Thesis.pdf)

This repository holds the analysis code, the saved outputs behind every table and figure, and the figures for the thesis. The main data are 2025–26 Kalshi NBA trades joined to ESPN play-by-play. NHL and Polymarket analyses and a stylized fair-pricing simulation are extensions. The raw source data and the large intermediate trade panels are not in the repository; "What can be rerun" below says what works without them.

## Abstract

Prediction market prices are widely viewed as the real probability, but recent work argues that near the end of sports games, low priced contracts on Kalshi win less often than the price implies. This thesis asks if this gap is a reflection of mispricing or of measurement. Kalshi trades from the 2025-2026 NBA and NHL seasons are examined for contracts ranging from 5¢ to 20¢. The first finding is that the price to payoff gap depends on how the window is drawn. A window drawn using the ten minutes before the final play of the game shows that prices exceeded payoffs by 6.24 percentage points (95% CI 3.45 to 8.39), whereas in the final five minutes of regulation of the same games, the gap is not statistically significant, measured at 0.41 (−3.88 to 4.01). The second finding is that weighting each game equally does not produce a fair test of pricing. How heavily a game is traded relates to how it ends. This weighting raises the gap in NBA games and lowers it in NHL. A simulation with fair pricing is used to test this, showing the backward window still has a 4-to-5-point gap, whereas methods that identify in real time if a trade is included in the window and how much it is weighted produce no gap. Methods that follow this rule produce a gap of about 1 point in the real data; however, the confidence interval does include 0. Since one season of data cannot rule out a gap, I do not claim the market is efficient. The contribution is a rule for determining what windows and weighting can test fair pricing.

### Note added December 23, 2026

The abstract above is the submitted text and matches the thesis PDF. Its 0.41 estimate uses only the 557 games with eligible trades in both windows. Whether a game has a trade in the retrospective window depends on when the game ended, so that sample is chosen partly with information from after the trade. The final five minute estimate that avoids this uses all 658 games with P* and is +1.12 (−2.83 to +4.36), as reported in Table 6.

A comparison that keeps every game with an eligible trade in either window (pooled trades, no P* filter) gives:

| League | Games | Retrospective | Final five | Difference |
|---|---|---|---|---|
| NBA | 690 | +6.36 (+4.07 to +8.28) | +1.28 (−2.40 to +4.46) | −5.08 (−8.47 to −2.17) |
| NHL | 1,121 | +5.55 (+3.28 to +7.34) | +1.38 (−1.83 to +4.21) | −4.16 (−7.73 to −0.71) |

These come from `analysis/all_games_window_difference_2026_12_23.py` and are not in the submitted thesis.

![Figure 3 of the thesis](figures/thesis/figure3_nba_estimates_and_simulation.png)

*Thesis Figure 3. Each NBA estimate with its 95% confidence interval, where the gap is price minus payoff. Estimates are grouped by whether inclusion and weight are fixed at the time of the trade. Diamonds are the fair-price simulation values.*

## Repository map

| Path | Contents |
|---|---|
| `thesis/` | The submitted thesis PDF |
| `analysis/` | Scripts for the final thesis: figures, the fair-pricing simulation and its sensitivity sweep, the added estimands, and the checks of numbers quoted in the text. `analysis/README.md` describes each one |
| `src/` | The data pipeline (ingestion, play-by-play matching, the P* model, the trade panel) and the Phase 5 and 6 analyses. `src/README.md` describes every script and says which thesis item it feeds |
| `data/interim/` | Saved outputs: the JSON and CSV files that hold every number reported in the thesis, plus game-level files. `data/interim/README.md` describes every file |
| `figures/thesis/` | Figures 1 to 3 with the values plotted in each |
| `figures/phase5/`, `tables/phase5/` | Outputs of the earlier Phase 5 pipeline. They are not used in the thesis, and several report payoff minus price |
| `notes/` | Working notes kept during the analysis. See `notes/README.md` |
| `PREDICTIONS.md` | The predictions written before the Phase 5 analysis |
| `DEVIATIONS.md` | Chronology of analysis decisions, including choices made after results were seen |
| `SPECIFICATION_STATUS.md` | What was and was not fixed in advance |
| `Makefile`, `config.yaml`, `requirements.txt` | Pipeline targets, settings, and the pinned environment |

## Sign convention

Throughout the thesis, the reported gap is **A = price − payoff (p − Y)**, in percentage points unless stated otherwise. Positive values mean the trade price exceeded the realized payoff; negative values mean the realized payoff exceeded price. Tables and figures use this convention.

Some retained diagnostic outputs predate the final convention and store **payoff − price (Y − p)**. In particular, this applies to `data/interim/phase5/phase5_main.json` (the `primary_estimand_Y_minus_price` field; the same file also has a separate A field), `phase5a_revised.json`, `phase5_residual_outcome_estimators.csv`, `phase5_weighting/phase5_weighting_estimators.csv` (rows where `metric` is `Y_minus_p`), `phase5_crossfit_selection_diagnostic.json`, `phase5_crossfit_selection_diagnostic_games.csv`, `phase5_selection_inference_audit.json`, and `phase5_paired_window_contrast.json`, `phase5_paired_window_contrast.csv`, and `phase5_paired_window_game_differences.csv`. The paired-window fields explicitly contain `y_minus_p` in their names; the cross-fit files store outcomes-minus-price in `observed_gap`. To express these fields as A, multiply them by −1. Their calibration rates and win/loss selection shares do not use this gap sign convention.

## What can be rerun

**From this repository alone** (no raw data needed). These were rerun from a clean copy on a second machine on December 11, 2026 with the pinned requirements:

| Thesis item | Command | Runtime | Result of the rerun |
|---|---|---|---|
| Figures 1–3 | `python analysis/build_thesis_figures_2026_11_16.py` | a few seconds | plotted values match the saved CSVs to floating-point rounding |
| Table 2 and Table B1 (fair-price simulation) | `python analysis/null_simulation_fair_pricing_2026_11_10.py` | about 2 minutes | every simulated estimate matches the saved JSON exactly |
| Table B2 (six basketball settings) | `python analysis/null_simulation_sensitivity_sweep_2026_11_10.py` | about 1 minute | every value matches the saved JSON exactly |

The comparison added after submission also needs no raw data: `python analysis/all_games_window_difference_2026_12_23.py`.

The simulation script also reports a few observed-season comparison values (overtime share and trade-count ratio). Those need the raw panels, so without them the script reuses the saved values and says so in its output; the simulated estimates do not depend on them. For a quick check that does not overwrite the saved output, run `python analysis/null_simulation_fair_pricing_2026_11_10.py --seasons 20 --out /tmp/sim_check.json`.

**With the full data archive.** Every other table (Tables 1 and 3–10) is computed from Kalshi trades joined to ESPN play-by-play. Those inputs are about 38 GB and are not in this repository. An analysis archive of about 10 GB was submitted with the thesis and is available from the author on request. It holds `data/interim/` (all cached panels except the five rebuilt timestamp-shift panels, which `make phase5-clock-shift` regenerates) the raw NHL files in `data/raw/nhl_2025_26/`, and the 2025–26 NBA game summaries in `data/raw/espn/summaries/` that the NHL script reads for its same-date NBA comparison. The remaining raw NBA and Polymarket downloads, about 25 GB, can be fetched again with the ingestion commands below. Place the archive's `data/` folder at the repository root, then use the rerun commands in the provenance table below. The saved outputs behind every table are included here, so each number in the thesis can be checked against a file without rerunning anything.

A few descriptive numbers in the thesis text are not stored in the other outputs: the count of games with a winning eligible contract in each window (Section 6.4), the median delay of ESPN's end-of-game record (Section 4), and the size of the Polymarket inventory sample (Section 6.9). `python analysis/verify_thesis_counts_2026_12_11.py` recomputes them from the full data and writes `data/interim/phase5/thesis_count_checks_2026_12_11.json`. The saved output from the December 11, 2026 run on the full data is included for the first two (66 and 122 games; a median of 4 seconds). The inventory sample check was added afterward and has not been run into the saved file; the sample's pair, match and holding counts are in `data/interim/phase6/polymarket_wallet_inventory_extension_summary.json`.

## Thesis table and figure provenance

Each row maps the thesis item to the script and saved output containing its values. Commands assume the repository root as the working directory and the complete local data cache described below. Table 1 is a compiled sample inventory, so its values come from multiple analysis outputs rather than one table-generation script.

| Thesis item | Producing script(s) | Saved values | Rerun command(s) |
|---|---|---|---|
| Table 1 — NBA analysis sample counts | `src/phase5_main.py`; `src/phase5_primary_costs.py` | `data/interim/phase5/phase5_main.json`; `data/interim/phase5/phase5_primary_costs.json` | `python src/phase5_main.py`; `python src/phase5_primary_costs.py` |
| Table 2 — fair-price simulation gaps | `analysis/null_simulation_fair_pricing_2026_11_10.py` | `data/interim/phase5/fair_pricing_null_simulation_2026_11_10.json` | `python analysis/null_simulation_fair_pricing_2026_11_10.py` |
| Table 3 — winner/loser trade shares by price bin | `src/phase5_selection_formula.py` | `data/interim/phase5/phase5_selection_formula.json`; `data/interim/phase5/phase5_selection_formula_bins.csv` | `python src/phase5_selection_formula.py` |
| Table 4 — observed, predicted, and remainder gaps | `src/phase5_crossfit_selection_diagnostic.py`; `src/phase5_selection_inference_audit.py` | `data/interim/phase5/phase5_crossfit_selection_diagnostic.json`; `data/interim/phase5/phase5_selection_inference_audit.json` | `python src/phase5_crossfit_selection_diagnostic.py`; `python src/phase5_selection_inference_audit.py` |
| Table 5 — paired windows and overtime split | `src/phase5_paired_window_contrast.py`; `analysis/additional_estimands_2026_11_10.py` | `data/interim/phase5/phase5_paired_window_contrast.json`; `data/interim/phase5/phase5_paired_window_game_differences.csv`; `data/interim/phase5/additional_estimands_2026_11_10.json` | `python src/phase5_paired_window_contrast.py --project-root . --output-dir data/interim/phase5`; `python analysis/additional_estimands_2026_11_10.py` |
| Table 6 — estimator and weighting comparisons | `src/phase5_weighting_resolution.py`; `analysis/fresh_results_audit_2026_11_10.py` | `data/interim/phase5/phase5_weighting/phase5_weighting_summary.json`; `data/interim/phase5/phase5_weighting/phase5_weighting_estimators.csv`; `data/interim/phase5/fresh_results_audit_2026_11_10.json` | `python src/phase5_weighting_resolution.py`; `python analysis/fresh_results_audit_2026_11_10.py` |
| Table 7 — fixed-clock estimates by mark | `analysis/additional_estimands_2026_11_10.py` | `data/interim/phase5/additional_estimands_2026_11_10.json` (`3_fixed_game_clock_sampling`) | `python analysis/additional_estimands_2026_11_10.py` |
| Table 8 — quiet-stoppage weighting | `src/phase5_weighting_resolution.py`; `src/phase5_primary_costs.py` | `data/interim/phase5/phase5_weighting/phase5_weighting_estimators.csv`; `data/interim/phase5/phase5_primary_costs.json` | `python src/phase5_weighting_resolution.py`; `python src/phase5_primary_costs.py` |
| Table 9 — timestamp shifts and costs | `src/phase5_clock_shift_sensitivity.py`; `src/phase5_primary_costs.py` | `data/interim/phase4_clock_sensitivity/phase5_clock_shift_sensitivity.json`; `data/interim/phase4_clock_sensitivity/phase5_clock_shift_sensitivity.csv`; `data/interim/phase5/phase5_primary_costs.json` | `make phase5-clock-shift`; `python src/phase5_primary_costs.py` |
| Table 10 — NHL windows and weighting | `src/nhl_window_analysis.py` | `data/interim/nhl_2025_26_window_analysis/summary.json`; `game_window_estimates.csv`; `nba_same_dates_game_estimates.csv` in the same directory | `python src/nhl_window_analysis.py` |
| Table B1 — simulation parameters | `analysis/null_simulation_fair_pricing_2026_11_10.py` | `data/interim/phase5/fair_pricing_null_simulation_2026_11_10.json` | `python analysis/null_simulation_fair_pricing_2026_11_10.py` |
| Table B2 — six basketball sensitivity settings | `analysis/null_simulation_sensitivity_sweep_2026_11_10.py` | `data/interim/phase5/fair_pricing_nba_sensitivity_sweep_2026_11_10.json` | `python analysis/null_simulation_sensitivity_sweep_2026_11_10.py` |
| Figure 1 — retrospective-window calibration | `analysis/build_thesis_figures_2026_11_16.py` | `figures/thesis/figure1_retrospective_window_calibration.png` and `.pdf`; plotted values in `figure1_calibration_bins.csv` and `figure1_calibration_curves.csv` | `python analysis/build_thesis_figures_2026_11_16.py` |
| Figure 2 — paired game gaps | `analysis/build_thesis_figures_2026_11_16.py` | `figures/thesis/figure2_paired_games_window_gaps.png` and `.pdf`; plotted game values in `figure2_paired_game_points.csv` | `python analysis/build_thesis_figures_2026_11_16.py` |
| Figure 3 — NBA estimates and simulation means | `analysis/build_thesis_figures_2026_11_16.py` | `figures/thesis/figure3_nba_estimates_and_simulation.png` and `.pdf`; plotted estimates in `figure3_estimates_and_intervals.csv` | `python analysis/build_thesis_figures_2026_11_16.py --figure3-only` |
| Section 6.1 — Prelec fit for the 2,524,781-trade curve | `src/phase5a.py` | `data/interim/phase5/phase5a_bootstrap.json` (`d_full_regular_season`); `data/interim/phase5/phase5a_bootstrap_bins.csv` | `python src/phase5a.py` |
| Section 6.1 — rebuilt market-close window | `src/phase5_close_time_moshrefi_window.py` | `data/interim/phase5/close_time_window_march_midmay_2026.json` | `python src/phase5_close_time_moshrefi_window.py` |
| Section 6.3 — reference-population gap, 10¢ check, leave-one-game-out range | `analysis/fresh_results_audit_2026_11_10.py`; `src/phase5_selection_inference_audit.py` | `data/interim/phase5/fresh_results_audit_2026_11_10.json`; `data/interim/phase5/phase5_selection_inference_audit.json`; `data/interim/phase5/phase5_crossfit_selection_diagnostic_games.csv` | `python analysis/fresh_results_audit_2026_11_10.py`; `make phase5-selection-inference-audit` |
| Table 4 — later-game holdout row | `src/phase5_temporal_selection_validation.py` | `data/interim/phase5/phase5_temporal_selection_validation.json` | `make phase5-temporal-selection-validation` |
| Table 4 — Polymarket rows | `src/phase5_polymarket_selection_crossfit.py`; `src/phase5_selection_inference_audit.py` | `data/interim/phase5/phase5_selection_inference_audit.json` (`polymarket`); `data/interim/phase5/fresh_results_audit_2026_11_10.json` | `make phase5-polymarket-selection-crossfit`; `make phase5-selection-inference-audit` |
| Sections 6.5 and 6.7 — trade counts by outcome, taker-side split; Section 6.8 — NHL paired levels and first trade | `analysis/fresh_results_audit_2026_11_10.py`; `analysis/additional_estimands_2026_11_10.py` | `data/interim/phase5/fresh_results_audit_2026_11_10.json`; `data/interim/phase5/additional_estimands_2026_11_10.json` | `python analysis/fresh_results_audit_2026_11_10.py`; `python analysis/additional_estimands_2026_11_10.py` |
| Section 6.9 and Appendix A — Polymarket late-game gaps | `src/phase5_residual_outcome_weighting.py` | `data/interim/phase5/phase5_residual_outcome_estimators.csv` (stored as payoff minus price) | `python src/phase5_residual_outcome_weighting.py` |
| Section 6.9 and Appendix A — Polymarket account comparisons | `src/phase6_wallet_profile_sensitivity.py`; `src/phase6_wallet_execution_style.py`; `src/phase6_inventory_extension_summary.py` | `data/interim/phase6/polymarket_wallet_profile_sensitivity.json`; `data/interim/phase6/prior_game_behavior/execution_style/execution_style_summary.json`; `data/interim/phase6/polymarket_wallet_inventory_extension_summary.json`; `notes/WALLET_STUDY.md` (the rapid-cycle gap figures are recorded there; their output files are not in the repository) | `make phase6-wallet-profile-sensitivity`; `make phase6-wallet-execution-style`; `make phase6-wallet-inventory-extension-summary` |
| Sections 4, 6.4 and 6.9 — end-of-game record delay; games with a winning contract; Polymarket inventory sample size | `analysis/verify_thesis_counts_2026_12_11.py` | `data/interim/phase5/thesis_count_checks_2026_12_11.json` | `python analysis/verify_thesis_counts_2026_12_11.py` |

All three figures, their value CSVs, `figures/thesis/figure_values_manifest.json`, and the Figure 3 retrospective equal-game interval at `data/interim/phase5/retrospective_equal_game_ci_for_figures.json` are included. Figure 1 also depends on `phase5a_bootstrap_bins.csv`; Figure 3 additionally uses the saved cross-fit, inference-audit, weighting, and simulation outputs listed above. NHL game-level estimate and coverage CSVs are included so the NHL sample can be inspected without the trade-level panel.

The P* filter comparison quoted in Section 5.2 of the thesis is saved in `data/interim/phase5/pstar_filter_gap_comparison_2026_11_16.json`; regenerate it with `python analysis/pstar_filter_gap_comparison_2026_11_16.py`.

## Data sources and reproduction

The main season covers 2025–26 games. The ingestion code uses:

- **Kalshi:** `https://api.elections.kalshi.com/trade-api/v2/historical/markets` and `/historical/trades`, with game-specific trade windows matched to ESPN. The close-time diagnostic also retrieves eligible postgame rows through the historical trades route.
- **ESPN:** team schedules and each game’s summary endpoint, `https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event={event_id}`. The saved play-by-play records are from the summary `plays` array.
- **Polymarket:** public `GET https://data-api.polymarket.com/trades`, with Gamma event/market metadata used to map games and outcome tokens. The in-game season collection uses timestamp bounds from ESPN play-by-play.

The original workspace’s raw-cache file modification dates indicate the core Kalshi raw downloads were saved **October 21–November 4, 2026**, ESPN schedules/summaries **October 21–November 4, 2026**, and the Polymarket Data API season cache **October 21, 2026**. The close-time postgame cache was extended on **November 16, 2026**. These are local file-system timestamps; the ingestion outputs do not record a per-request download timestamp. The raw sports data themselves cover the 2025–26 season (ESPN also supplies earlier seasons for P* training). About **38 GB** of raw and intermediate data is not included. Scripts require those files under the same `data/raw/` and `data/interim/` paths used by the source code.

With network access and the full local cache available, the collection commands are:

```bash
python src/ingest_pbp.py --seasons 2016 2017 2018 2019 2020 2021 2022 2023 2024 2025 2026
python src/ingest_kalshi.py
python src/ingest_polymarket_onchain.py
python src/ingest_polymarket_data_api.py
```

Install the pinned environment and use **Python 3.13.2**:

```bash
python3 -m pip install -r requirements.txt
```

`requirements.txt` pins: `requests==2.32.5`, `urllib3==2.5.0`, `pandas==2.2.3`, `pyarrow==21.0.0`, `numpy==2.3.5`, `scipy==1.16.1`, `statsmodels==0.14.5`, `scikit-learn==1.7.2`, `lightgbm==4.6.0`, `numba==0.62.0`, `llvmlite==0.45.0`, `matplotlib==3.10.7`, and `websockets==17.3`.

The documented analysis rerun commands above use cached data. They do not all fetch raw inputs themselves. For the complete Phase 1–5 workflow, see the `Makefile`; `make phase5` runs the cached Phase 5 pipeline after its input preflight. A clone without the omitted data can rerun the figures and both simulations (see "What can be rerun" above) and inspect the compact JSON/CSV outputs, but cannot regenerate the trade-based estimates from source trades.

## Other saved files

Beyond the files in the provenance table, `data/interim/` holds outputs of sensitivity analyses that `DEVIATIONS.md` and the notes describe but the thesis does not report, such as the 10–40¢ band and the weighting audit. `figures/thesis/figure2_paired_game_points.csv` has the 557 game-level observations plotted in Figure 2, and the NHL folder has game-level summaries. No trade-level data is in the repository.

## Scope and limitations

The selection model and simulation are descriptive tools for checking how a chosen window and weighting rule affect measured price-minus-payoff gaps. The simulation is stylized and is not fitted to play-by-play transitions. NHL and Polymarket results are extensions. None of these outputs alone establishes profitable mispricing or a causal effect of changing the window. See `DEVIATIONS.md` for the chronology of analysis decisions, including choices identified after results were inspected.

## Short paper

A shorter paper based on the thesis adds two things that the thesis does not report:

- The comparison of the windows using every game with a trade in either window (`analysis/all_games_window_difference_2026_12_23.py`).
- The Kalshi results for the window that starts when the fourth quarter clock first reaches 3:00 and runs for ten minutes of real time. The paper calls it the fixed start window. The saved files and `PREDICTIONS.md` call it the knowable window. For 5¢ to 20¢ contracts the pooled gap is +3.12 (+0.01 to +5.92), the equal game weight gap is +2.42 (+0.26 to +4.39), and the first trade per game gap is −1.26 (−4.21 to +1.54). These are in `data/interim/phase5/phase5_residual_outcome_estimators.csv`, stored as payoff minus price.

Its main figure is `figures/paper/figure1_nba_estimates.png`, built by `python analysis/build_paper_figure_2026_12_23.py`.

## License

The code is released under the MIT License (see `LICENSE`). The underlying Kalshi, ESPN and Polymarket data belong to their providers and are not covered by it.
