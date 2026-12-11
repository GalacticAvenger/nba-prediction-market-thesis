"""Check descriptive numbers quoted in the thesis text against the raw data.

These numbers are not stored in the other saved outputs, so this script
recomputes them and writes them to one small JSON file.

1. Section 6.4: among the paired games, how many have at least one winning
   eligible contract in the ten-minute retrospective window, and how many in
   the final five regulation minutes. The thesis quotes 66 and 122.
2. Section 4: the median gap in seconds between ESPN's end-of-game record and
   the ESPN record before it. The thesis quotes 4 seconds.
3. Section 6.9: the Polymarket on-chain inventory sample. The thesis quotes 556
   wallet-market pairs from 487 wallets, 477 matched, 221 already holding.

This needs the full local data cache (trade panel and ESPN play-by-play). It
does not run from a public clone. Run from the repository root:

    python analysis/verify_thesis_counts_2026_12_11.py

Use --part to rerun one check and keep the saved results of the others.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/interim/phase5/thesis_count_checks_2026_12_11.json"
PBP_DIR = ROOT / "data/interim/espn_pbp/season=2026/season_type=2"
P6 = ROOT / "data/interim/phase6"

PRICE_LOW, PRICE_HIGH = 0.05, 0.20
PSTAR_LOW, PSTAR_HIGH = 0.03, 0.97


def winning_contract_game_counts() -> dict:
    """Games with a winning eligible contract in each window (Section 6.4).

    The sample is built exactly as in src/phase5_paired_window_contrast.py:
    market YES price 5 to 20 cents, market price and P* both in [3, 97] cents,
    and only games that have eligible trades in both windows.
    """
    sys.path.insert(0, str(ROOT / "src"))
    from phase5_selection_formula import build_phase5_frames
    from game_windows import is_final_regulation_window

    _, base, _ = build_phase5_frames()
    base = base.copy()
    base = base.loc[
        base.price.between(PRICE_LOW, PRICE_HIGH, inclusive="both")
        & base.pstar.between(PSTAR_LOW, PSTAR_HIGH, inclusive="both")
        & base.price.between(PSTAR_LOW, PSTAR_HIGH, inclusive="both")
    ].copy()
    base["clock_final5"] = [
        is_final_regulation_window(p, c, 5)
        for p, c in zip(base.period, base.clock_s_remaining)
    ]
    base["retrospective_10m"] = base.is_d.astype(bool)

    retro = base.loc[base.retrospective_10m]
    final5 = base.loc[base.clock_final5]
    paired = sorted(set(retro.game_id) & set(final5.game_id))
    retro = retro.loc[retro.game_id.isin(paired)]
    final5 = final5.loc[final5.game_id.isin(paired)]

    def games_with_winner(frame: pd.DataFrame) -> int:
        return int(frame.groupby("game_id").y.max().eq(1).sum())

    return {
        "paired_games": len(paired),
        "retrospective_trades": int(len(retro)),
        "final_five_trades": int(len(final5)),
        "games_with_winning_contract_retrospective_10m": games_with_winner(retro),
        "games_with_winning_contract_final_five": games_with_winner(final5),
        "thesis_values": {"paired_games": 557, "retrospective": 66, "final_five": 122},
        "expected_trade_counts": {"retrospective": 531413, "final_five": 893400},
    }


def end_record_delay(pbp_dir: Path = PBP_DIR) -> dict:
    """Seconds between the last timestamped ESPN record and the play before it.

    The retrospective window is anchored on each game's last timestamped ESPN
    record. Two versions of "the play before it" are reported because the
    thesis sentence does not pin one down:
      a) the latest timestamped record whose type does not start with "End";
      b) the latest earlier record with a strictly earlier timestamp.
    """
    parts = []
    for f in sorted(pbp_dir.glob("*.parquet")):
        z = pd.read_parquet(f, columns=["game_id", "ts_wall_utc", "action_type"])
        z["game_id"] = z.game_id.astype(str)
        z["ts"] = pd.to_datetime(z.ts_wall_utc, utc=True, errors="coerce")
        parts.append(z.dropna(subset=["ts"]))
    if not parts:
        raise FileNotFoundError(f"No play-by-play parquet files under {pbp_dir}")
    pbp = pd.concat(parts, ignore_index=True)
    pbp["action_type"] = pbp.action_type.fillna("").astype(str)

    delay_a, delay_b, last_types = [], [], []
    for _, g in pbp.groupby("game_id", sort=True):
        g = g.sort_values("ts", kind="stable")
        last_ts = g.ts.iloc[-1]
        last_types.append(g.action_type.iloc[-1])
        real = g.loc[~g.action_type.str.lower().str.startswith("end")]
        if len(real):
            delay_a.append((last_ts - real.ts.iloc[-1]).total_seconds())
        earlier = g.loc[g.ts.lt(last_ts)]
        if len(earlier):
            delay_b.append((last_ts - earlier.ts.iloc[-1]).total_seconds())

    def summary(x: list[float]) -> dict:
        a = np.asarray(x, float)
        return {
            "games": int(len(a)),
            "median_seconds": float(np.median(a)),
            "p25_seconds": float(np.quantile(a, 0.25)),
            "p75_seconds": float(np.quantile(a, 0.75)),
            "share_zero": float(np.mean(a == 0)),
        }

    types = pd.Series(last_types).value_counts()
    return {
        "games": int(pbp.game_id.nunique()),
        "last_record_type_counts": {str(k): int(v) for k, v in types.head(8).items()},
        "delay_vs_last_record_not_starting_with_End": summary(delay_a),
        "delay_vs_last_strictly_earlier_record": summary(delay_b),
        "thesis_value_median_seconds": 4,
    }


def polymarket_inventory_sample(p6: Path = P6) -> dict:
    """Size of the on-chain inventory sample (Section 6.9).

    Uses the same two sample files and the same match and holding rules as
    src/phase6_inventory_extension_summary.py. Only counts are written; no
    wallet addresses leave the local data.
    """
    original = pd.read_csv(p6 / "polymarket_wallet_exact_fill_balance_sample.csv")
    extension = pd.read_csv(
        p6 / "inventory_extension/polymarket_wallet_exact_fill_balance_sample.csv")
    rows = pd.concat([original, extension], ignore_index=True)
    matched = rows.status.eq("unique_order_and_transfer")
    holding = matched & pd.to_numeric(
        rows.balance_immediately_before_matched_transfer, errors="coerce").gt(1e-6)
    return {
        "sampled_wallet_market_pairs": int(len(rows)),
        "unique_wallets": int(rows.wallet.astype(str).str.lower().nunique()),
        "matched_on_chain": int(matched.sum()),
        "already_held_same_outcome": int(holding.sum()),
        "thesis_values": {"pairs": 556, "wallets": 487, "matched": 477, "held": 221},
    }


CHECKS = {
    "section_6_4_winning_contract_games": winning_contract_game_counts,
    "section_4_end_record_delay": end_record_delay,
    "section_6_9_polymarket_inventory_sample": polymarket_inventory_sample,
}
PARTS = {"trades": "section_6_4_winning_contract_games",
         "delay": "section_4_end_record_delay",
         "polymarket": "section_6_9_polymarket_inventory_sample"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--part", choices=["all", *PARTS], default="all",
                        help="which check to run; others keep their saved results")
    args = parser.parse_args()
    keys = list(CHECKS) if args.part == "all" else [PARTS[args.part]]
    out = json.loads(OUT.read_text()) if OUT.exists() else {}
    out["purpose"] = "Checks of descriptive numbers quoted in the thesis text"
    try:
        for key in keys:
            out[key] = CHECKS[key]()
    except FileNotFoundError as exc:
        raise SystemExit(
            "This check needs the full data archive under data/ (see README, "
            f"'What can be rerun'). Missing input: {exc.filename or exc}\n"
            f"The saved result of the December 11, 2026 run is in {OUT.relative_to(ROOT)}."
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
