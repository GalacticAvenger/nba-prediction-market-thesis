"""Window difference using every game with an eligible trade in EITHER window.

The 557-game (NBA) and 461-game (NHL) paired comparisons keep only games with
trades in both windows, which depends on when each game ended. This keeps all
games. Gap = price - payoff, percentage points, pooled trades, 5 to 20 cents,
cheaper side, no P* filter. Bootstrap resamples games.

Also reports the first-trade SD and the games needed for 80% power.
Run from the repository root: python analysis/all_games_window_difference_2026_12_23.py
Writes data/interim/phase5/all_games_window_difference_2026_12_23.json
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("data/interim")
NHL = ROOT / "nhl_2025_26_window_analysis"
OUT = ROOT / "phase5/all_games_window_difference_2026_12_23.json"
DRAWS, SEED = 20_000, 7


def window_difference(path):
    d = pd.read_csv(path).fillna(0)
    d = d[(d.retrospective_n > 0) | (d.clock_final5_reg_n > 0)]
    # Saved sums are payoff - price, so flip the sign.
    v = np.c_[d.retrospective_n, -100 * d.retrospective_sum,
              d.clock_final5_reg_n, -100 * d.clock_final5_reg_sum]
    n = len(v)
    rng = np.random.default_rng(SEED)

    def gaps(s):
        retro, clock = s[1] / s[0], s[3] / s[2]
        return retro, clock, clock - retro

    draws = [gaps(rng.multinomial(n, np.ones(n) / n) @ v) for _ in range(DRAWS)]
    ci = np.percentile(draws, [2.5, 97.5], axis=0).T
    names = ["retrospective", "final_five", "difference"]
    out = {k: {"estimate": round(e, 2), "ci95": c.round(2).tolist()}
           for k, e, c in zip(names, gaps(v.sum(0)), ci)}
    return {"games": n, **out}


def power():
    d = pd.read_csv(ROOT / "phase5/phase5_final5_game_diagnostics.csv")
    # Trades tied at the earliest timestamp are averaged within a game.
    first = 100 * d[d.band == "5_20c"].earliest_timestamp_mean
    sd, z = first.std(), 1.959964 + 0.841621
    return {"games": len(first), "sd": round(sd, 1),
            "games_needed": {f"{g}pp": round((z * sd / g) ** 2) for g in (1, 3)}}


result = {
    "convention": "price minus payoff, percentage points, pooled trades",
    "difference": "final five regulation minutes minus retrospective ten minutes",
    "bootstrap": {"draws": DRAWS, "seed": SEED, "unit": "game"},
    "NBA": window_difference(NHL / "nba_same_dates_game_estimates.csv"),
    "NHL": window_difference(NHL / "game_window_estimates.csv"),
    "first_trade_power_80pct": power(),
}
OUT.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
