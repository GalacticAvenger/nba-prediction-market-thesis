# analysis/

Scripts written for the final thesis. Each one writes a small JSON or figure file that the thesis numbers are read from. The dates in the file names are the days the analyses were added.

| Script | What it does | Thesis item | Needs the raw data? |
|---|---|---|---|
| `build_thesis_figures_2026_11_16.py` | Draws Figures 1 to 3 from saved outputs and writes the plotted values next to them | Figures 1, 2, 3 | No |
| `null_simulation_fair_pricing_2026_11_10.py` | Simulates 1,000 seasons where every price is the exact win probability, in a basketball and a hockey version, and applies each estimator | Table 2, Table B1 | No |
| `null_simulation_sensitivity_sweep_2026_11_10.py` | Reruns the basketball simulation under six settings of the trading and delay parameters | Table B2 | No |
| `fresh_results_audit_2026_11_10.py` | Recomputes the main NBA results from the trade panel as an independent check, and adds the full-game baseline, first trade per game, and trade counts by outcome | Tables 5 and 6, Sections 6.3 and 6.5 | Yes |
| `additional_estimands_2026_11_10.py` | Pooled paired-window estimates, equal game weight minus pooled contrasts, fixed clock sampling, the taker-side split, and the NHL paired levels | Tables 5, 6, 7, Sections 6.7 and 6.8 | Yes |
| `pstar_filter_gap_comparison_2026_11_16.py` | Compares the gap before and after the P* filter | Section 5.2 | Yes |
| `verify_thesis_counts_2026_12_11.py` | Recomputes descriptive numbers quoted in the text that no other output stores | Sections 4, 6.4, 6.9 | Yes |
| `all_games_window_difference_2026_12_23.py` | Compares the two windows using every game with an eligible trade in either one, for the NBA and NHL, and computes the sample size needed to detect a gap with the first trade per game | Added after submission, not in the thesis | No |
| `build_paper_figure_2026_12_23.py` | Draws Figure 1 of the short paper from saved outputs | Added after submission, not in the thesis | No |
