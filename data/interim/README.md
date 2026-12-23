# data/interim/

Saved outputs of the analysis scripts. These are small summary files (JSON and CSV), not the trade data. Every number in the thesis can be found in one of them. The top-level README maps each thesis table and figure to its file.

Unless a file says otherwise, gaps are in probability units (0.0624 is 6.24 percentage points). Several older files store payoff minus price; the top-level README lists them.

## phase5/ (Kalshi NBA analysis)

**Read by the thesis**

| File | Contents | Thesis item |
|---|---|---|
| `phase5_main.json` | Sample counts, the quiet-stoppage estimate, fee and quote diagnostics | Table 1 |
| `phase5_primary_costs.json`, `.csv` | Gap, taker fee, half spread and net gap on the quiet-stoppage sample | Tables 1, 8, 9, Section 6.7 |
| `phase5a_bootstrap.json` | Prelec fits with bootstrap intervals for each calibration window | Section 6.1 |
| `phase5a_bootstrap_bins.csv` | One-cent price bins behind those fits | Figure 1 |
| `close_time_window_march_midmay_2026.json` | The window that counts back from market close | Section 6.1 |
| `phase5_selection_formula.json`, `phase5_selection_formula_bins.csv` | Winner and loser trade shares inside the retrospective window, by price bin | Table 3 |
| `phase5_crossfit_selection_diagnostic.json` | Selection model: observed gap, predicted gap, remainder, refit intervals | Table 4 |
| `phase5_crossfit_selection_diagnostic_games.csv` | The same quantities for each game | Table 4, Figure 3 |
| `phase5_selection_inference_audit.json` | Fixed prediction intervals, equal game weight version, leave-one-game-out range, for Kalshi and Polymarket | Table 4, Section 6.3 |
| `phase5_temporal_selection_validation.json` | Selection model trained on earlier games and tested on later games | Table 4 |
| `phase5_paired_window_contrast.json`, `.csv` | Same-game comparison of the two windows, with and without overtime games | Table 5 |
| `phase5_paired_window_game_differences.csv` | The two window gaps for each paired game | Figure 2 |
| `fresh_results_audit_2026_11_10.json` | Independent recomputation of the main results, full-game baseline, first trade per game, trade counts by outcome, overtime split | Tables 5 and 6, Sections 6.3 and 6.5 |
| `additional_estimands_2026_11_10.json` | Pooled paired estimates, weighting contrasts, fixed clock sampling, taker split, NHL paired levels | Tables 5, 6, 7, Sections 6.7 and 6.8 |
| `phase5_weighting/phase5_weighting_estimators.csv`, `phase5_weighting_summary.json` | Equal game weight, pooled and first-trade estimates by window | Tables 6 and 8 |
| `pstar_filter_gap_comparison_2026_11_16.json` | Gaps before and after the P* filter | Section 5.2 |
| `fair_pricing_null_simulation_2026_11_10.json` | Fair-pricing simulation results and parameters | Tables 2 and B1 |
| `fair_pricing_nba_sensitivity_sweep_2026_11_10.json` | The six basketball simulation settings | Table B2 |
| `retrospective_equal_game_ci_for_figures.json` | Interval for the retrospective equal game weight estimate | Figure 3, Table 4 |
| `phase5_residual_outcome_estimators.csv`, `.json` | Late-game gaps by weighting for Kalshi and Polymarket | Section 6.9, Appendix A |
| `thesis_count_checks_2026_12_11.json` | Checks of descriptive numbers quoted in the text | Sections 4, 6.4, 6.9 |

**Sensitivity analyses not reported in the thesis**

| File | Contents |
|---|---|
| `all_games_window_difference_2026_12_23.json` | Window difference using every game with a trade in either window, and first-trade sample sizes. In percentage points, price minus payoff. Added after submission |
| `phase5_final5_estimand_contrasts.csv`, `phase5_final5_estimand_diagnostics.json`, `phase5_final5_game_diagnostics.csv`, `phase5_final5_trade_row_deciles.csv` | The weighting audit of the final five minutes |
| `phase5_final5_longshot_weighting.csv` | An earlier version of that audit |
| `phase5_clock_zero_edge_sensitivity.csv` | Sensitivity to trades stamped at 0:00 of the fourth quarter |
| `phase5_crossfit_benchmark_sensitivity.json` | The selection model with alternative P* versions |
| `phase5_residual_polymarket_matched_estimators.csv` | Polymarket gaps on minutes matched to Kalshi |
| `phase5_publication_summary.json` | Summary behind the earlier figures and tables in `figures/phase5/` and `tables/phase5/` |
| `phase5a_revised.json` | An earlier version of the calibration fits |

## phase4_clock_sensitivity/

| File | Contents | Thesis item |
|---|---|---|
| `phase5_clock_shift_sensitivity.json`, `.csv` | The quiet-stoppage gap, gross and net of costs, with ESPN timestamps shifted by −10 to +10 seconds | Table 9 |

## nhl_2025_26_window_analysis/

| File | Contents | Thesis item |
|---|---|---|
| `summary.json` | NHL estimates by window and weighting, the paired difference and its overtime split, the same-date NBA comparison | Table 10, Section 6.8 |
| `game_window_estimates.csv` | The two window gaps and trade counts for each NHL game | Section 6.8 |
| `nba_same_dates_game_estimates.csv` | The same for NBA games on the NHL dates | Section 6.8 |
| `game_coverage.csv` | Which NHL games matched and had eligible trades | — |

## phase6/ (Polymarket accounts, exploratory)

| File | Contents | Thesis item |
|---|---|---|
| `polymarket_wallet_profile_sensitivity.json`, `.csv` | High activity accounts versus others, across cutoffs | Section 6.9, Appendix A |
| `prior_game_behavior/execution_style/execution_style_summary.json` | Rapid-cycle and large-ticket proxies: definitions and counts | Section 6.9, Appendix A |
| `prior_game_behavior/execution_style/execution_style_threshold_sensitivity.csv` | Counts under other proxy thresholds | Appendix A |
| `polymarket_wallet_inventory_extension_summary.json`, `.csv` | Whether sampled buyers already held the same outcome | Section 6.9, Appendix A |
| `polymarket_wallet_common_support.json`, `.csv` | Profile comparisons within matched game states | — |
| `polymarket_wallet_inventory_opportunity/wallet_inventory_opportunity_summary.json` | Sampled holdings against earlier buys | — |
| `prior_game_behavior/gap_decomposition/summary.json` | Late-game gap split by prior-game profile | — |
| `taker_flow_impact/summary.json` | Order flow and later price moves by profile | — |
