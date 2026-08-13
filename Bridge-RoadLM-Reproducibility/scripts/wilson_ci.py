#!/usr/bin/env python3
"""Compute Wilson confidence intervals for binomial accuracy.

Usage:
  python scripts/wilson_ci.py --correct 81 --total 100
  python scripts/wilson_ci.py --input results.csv --correct-col correct --total-col total --output ci.csv
"""

import argparse
import math
import pandas as pd


def wilson_ci(k: int, n: int, z: float = 1.96):
    if n <= 0:
        raise ValueError("total n must be positive")
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    margin = z * math.sqrt((p * (1 - p) / n) + (z**2 / (4 * n**2))) / denom
    return center - margin, center + margin


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--correct", type=int)
    parser.add_argument("--total", type=int)
    parser.add_argument("--input")
    parser.add_argument("--output")
    parser.add_argument("--correct-col", default="correct")
    parser.add_argument("--total-col", default="total")
    args = parser.parse_args()

    if args.input:
        df = pd.read_csv(args.input)
        lows, highs = [], []
        for _, row in df.iterrows():
            low, high = wilson_ci(int(row[args.correct_col]), int(row[args.total_col]))
            lows.append(low * 100)
            highs.append(high * 100)
        df["wilson_95ci_lower_percent"] = lows
        df["wilson_95ci_upper_percent"] = highs
        if args.output:
            df.to_csv(args.output, index=False)
        else:
            print(df.to_csv(index=False))
    else:
        if args.correct is None or args.total is None:
            parser.error("Provide --correct and --total, or provide --input.")
        low, high = wilson_ci(args.correct, args.total)
        print({
            "correct": args.correct,
            "total": args.total,
            "accuracy_percent": args.correct / args.total * 100,
            "wilson_95ci_lower_percent": low * 100,
            "wilson_95ci_upper_percent": high * 100,
        })


if __name__ == "__main__":
    main()
