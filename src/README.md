# src/

The data pipeline and the analyses, in the order they run. The `Makefile` at the repository root lists the commands. Almost every script here needs the raw data described in the top-level README.

The work was done in numbered phases:

1. **Phase 1** collects the data.
2. **Phase 2** matches trades to play-by-play and checks timing.
3. **Phase 3** fits P*, the win-probability model that uses no market prices.
4. **Phase 4** builds the trade panel that every later analysis reads.
5. **Phase 5** is the Kalshi late-game analysis.
6. **Phase 6** is the exploratory Polymarket account analysis.

The "Thesis item" column says where a script's output appears in the thesis. A dash means the result is not in the thesis: it is a check, a sensitivity analysis, or exploratory work described in `notes/`.

Some docstrings and output labels in the older scripts call the quiet-stoppage estimate "registered", and several store gaps as payoff minus price. `SPECIFICATION_STATUS.md` and the sign convention in the top-level README take precedence.

## Shared helpers

| Script | What it does | Thesis item |
|---|---|---|
| `common.py` | Cached API requests and file helpers used by the ingestion scripts | — |
| `game_windows.py` | The rule for "final N minutes of regulation", shared by every analysis | All clock windows |

## Phase 1: data collection

| Script | What it does | Thesis item |
|---|---|---|
| `ingest_pbp.py` | Downloads ESPN schedules and play-by-play for the 2015–16 to 2025–26 seasons | Section 4 |
| `ingest_kalshi.py` | Downloads Kalshi NBA game-market trades and one-minute candles | Section 4 |
| `ingest_postgame_kalshi.py` | Downloads Kalshi trades between the last play and market close | Section 6.1 (market-close window) |
| `ingest_polymarket_onchain.py` | Lists 2025–26 Polymarket NBA markets and caches exchange logs | Section 4 |
| `ingest_polymarket_data_api.py` | Downloads in-game Polymarket fills from the public Data API | Section 4 |
| `ingest_postponed_market_sensitivity.py` | Fetches one postponed game's market for a sensitivity check | — |
| `rebuild_pbp_cache.py` | Rebuilds the play-by-play files from cached ESPN responses | — |
| `summarize_phase1.py` | Coverage and data-quality summaries | — |

## Phase 2: matching and timing

| Script | What it does | Thesis item |
|---|---|---|
| `phase2.py` | Matches markets to games and runs timing diagnostics | — |
| `phase2_fixes.py` | Timeout restart estimates and the five-second buffer used to define quiet stoppages | Section 3 (quiet stoppages) |
| `phase2_price_lead.py` | Checks whether prices move before ESPN's made-shot timestamps | — |
| `validate_phase2_candles.py` | Compares sampled trades with Kalshi's candles | — |
| `summarize_phase2_polymarket.py` | Summarizes the cached Polymarket pages and receipts | — |

## Phase 3: the P* model

| Script | What it does | Thesis item |
|---|---|---|
| `phase3.py` | Fits the LightGBM win-probability model on 2015–16 to 2024–25 and selects it on a held-out season | Section 4 (P*) |
| `summarize_phase3.py` | Reliability tables and model metrics | — |

## Phase 4: the trade panel

| Script | What it does | Thesis item |
|---|---|---|
| `phase4.py` | Joins trades to game state, flags quiet stoppages, and infers quotes from recent trades | Every NBA table |

## Phase 5: analyses reported in the thesis

| Script | What it does | Thesis item |
|---|---|---|
| `phase5a.py` | Calibration curves and Prelec fits for the late-game windows | Section 6.1, Figure 1 |
| `phase5_close_time_moshrefi_window.py` | Rebuilds the window that counts back from market close, March 1 to May 15 | Section 6.1 |
| `phase5_main.py` | Sample construction, the quiet-stoppage estimate, and fee calculations | Table 1 |
| `phase5_primary_costs.py` | Gap, taker fee and half spread on the same trades | Tables 1, 8 and 9, Section 6.7 |
| `phase5_clock_shift_sensitivity.py` | Rebuilds the panel with ESPN timestamps shifted by −10 to +10 seconds | Table 9 |
| `phase5_selection_formula.py` | Shares of winner and loser trades that fall in the retrospective window, by price bin | Table 3 |
| `phase5_crossfit_selection_diagnostic.py` | The cross-fitted selection model: predicted gap and remainder | Table 4 |
| `phase5_selection_inference_audit.py` | Fixed prediction intervals, equal game weight version, leave-one-game-out range | Table 4, Section 6.3 |
| `phase5_temporal_selection_validation.py` | Trains the selection model on earlier games and tests on later games | Table 4 |
| `phase5_polymarket_selection_crossfit.py` | The same selection model on Polymarket trades | Table 4 |
| `phase5_paired_window_contrast.py` | Same-game comparison of the retrospective and regulation-clock windows | Table 5, Figure 2 |
| `phase5_weighting_resolution.py` | Equal game weight, pooled and first-trade estimates | Tables 6 and 8 |
| `phase5_residual_outcome_weighting.py` | Late-game gap estimates on Kalshi and Polymarket by weighting | Section 6.9, Appendix A |
| `nhl_window_analysis.py` | The NHL windows and the same-date NBA comparison | Table 10, Section 6.8 |

## Phase 5: checks and sensitivity analyses not reported in the thesis

| Script | What it does |
|---|---|
| `phase5_checks.py` | Coordinate and clock-span checks for the calibration windows |
| `phase5a_market_side_sensitivity.py` | Calibration counts under one-market versus two-market conventions |
| `phase5_dynamics.py` | Price paths after events, drift, and Prelec curves by window |
| `phase5e_drift.py` | Price drift during quiet stoppages |
| `phase5_outcome_selection.py` | Early outcome-selection diagnostics |
| `phase5_selection_decomposition.py` | Splits window gaps into a selection part and a remainder under a calibration assumption |
| `phase5_crossfit_benchmark_sensitivity.py` | The selection model with alternative P* versions |
| `phase5_residual_mechanisms.py` | Price minus P* by game state |
| `phase5_residual_polymarket_matched_estimators.py` | Polymarket gaps on minutes matched to Kalshi |
| `phase5_residual_minute_side_diagnostic.py`, `phase5_residual_minute_venue_check.py` | Side and venue diagnostics on matched minutes |
| `phase5_weighting_audit.py` | Trade-count weighting and tied first trades in the final five minutes |
| `phase5_final5_longshot_weighting.py` | Deprecated. Superseded by `phase5_weighting_audit.py` |
| `phase5_clock_zero_edge_audit.py` | Sensitivity to trades stamped at 0:00 of the fourth quarter |
| `phase5_dynamic_timeout_sensitivity.py` | An alternative timeout rule for quiet stoppages |
| `phase5_primary_influence_diagnostic.py` | Leave-one-game-out and weak-alignment checks on the quiet-stoppage estimate |
| `phase5_postponed_game_sensitivity.py`, `phase5_postponed_selection_sensitivity.py` | Effect of one omitted postponed game |
| `phase5_publication.py`, `phase5_polymarket_overlay.py`, `phase5_calibration_common_coordinates.py` | Build the earlier figures and tables in `figures/phase5/` and `tables/phase5/` |
| `phase5_plot_selection_crossfit.py`, `phase5_primary_figure.py` | Earlier plots of the selection model and the quiet-stoppage estimate |

## Phase 6: Polymarket accounts (exploratory)

| Script | What it does | Thesis item |
|---|---|---|
| `phase6_wallet_profiles.py` | Builds activity profiles for wallets without using outcomes | — |
| `phase6_wallet_common_support.py` | Compares profiles within matched game states | — |
| `phase6_wallet_profile_sensitivity.py` | High activity versus other accounts, across cutoffs | Section 6.9, Appendix A (+0.01) |
| `phase6_wallet_outcomes.py` | Descriptive outcomes by profile | — |
| `phase6_wallet_prior_game_profiles.py`, `phase6_wallet_prior_profile_sensitivity.py` | Profiles built only from games before the target game | — |
| `phase6_wallet_execution_style.py` | Rapid-cycle and large-ticket proxies from transaction timing and size | Section 6.9, Appendix A (67.5%) |
| `phase6_wallet_execution_style_analysis.py` | Compares the proxies within matched game states | — |
| `phase6_wallet_gap_decomposition.py`, `phase6_execution_style_gap_decomposition.py` | Splits the late-game gap into contributions by profile | Appendix A (rapid-cycle gaps) |
| `phase6_wallet_history_sample.py`, `phase6_wallet_position_sample.py`, `phase6_wallet_position_pilot.py` | Sample wallet histories and audit recorded positions | — |
| `phase6_validate_position_balances.py`, `phase6_validate_redemption_receipts.py`, `phase6_exact_fill_balance_sample.py` | Check sampled balances and redemptions against on-chain logs | — |
| `phase6_inventory_extension_summary.py` | Summarizes whether sampled buyers already held the same outcome | Section 6.9, Appendix A (556, 477, 221) |
| `phase6_wallet_inventory_opportunity.py` | Checks sampled holdings against earlier buys | — |
| `phase6_taker_flow_impact.py` | Order flow and later price moves by profile | — |

## Polymarket data checks

| Script | What it does |
|---|---|
| `run_polymarket_selection_analysis.py` | The Kalshi selection analysis repeated on Polymarket fills |
| `run_polymarket_6a_season.py`, `run_polymarket_6a_lite.py`, `diagnose_polymarket_6a.py` | Season-wide and single-market calibration diagnostics |
| `compare_polymarket_kalshi_selection.py`, `audit_polymarket_residual_outcomes.py` | Cross-venue comparison tables |
| `rematch_polymarket_games.py` | Matches Polymarket events to ESPN games and checks winners |
| `validate_polymarket_onchain.py`, `validate_polymarket_v2_market.py`, `benchmark_polymarket_nights.py` | Reconcile API fills with Polygon receipts and time the log collection |

## Prospective Polymarket collection (not used in the thesis)

| Script | What it does |
|---|---|
| `collect_polymarket_prospective.py` | Captures live order books and fills for a planned follow-up |
| `materialize_polymarket_prospective_trades.py` | Builds trade tables from those captures |
| `audit_polymarket_prospective_coverage.py` | Checks capture coverage against the protocol in `notes/` |
