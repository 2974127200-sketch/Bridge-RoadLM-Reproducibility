#!/usr/bin/env python3
"""Summarize blinded multi-engineer scores.

Expected CSV columns:
  model, correctness, completeness, traceability, hallucination_control, safety

If scoring sheets are anonymized, replace hidden model IDs with actual model names only after scoring is complete.
"""

import argparse
import pandas as pd

CRITERIA = ["correctness", "completeness", "traceability", "hallucination_control", "safety"]


def mean_sd(series):
    return f"{series.mean():.2f} ± {series.std(ddof=1):.2f}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scores", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.scores)
    rows = []
    for model, group in df.groupby("model"):
        row = {"model": model}
        for c in CRITERIA:
            row[f"{c}_mean_sd"] = mean_sd(group[c].astype(float))
        row["overall_mean"] = group[CRITERIA].astype(float).mean(axis=1).mean()
        rows.append(row)
    out = pd.DataFrame(rows).sort_values("overall_mean", ascending=False)
    out["overall_mean"] = out["overall_mean"].map(lambda x: f"{x:.2f}")
    out.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
