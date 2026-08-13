#!/usr/bin/env python3
"""Summarize 500-question bank accuracy from prediction records.

Expected CSV columns:
  model, question_id, knowledge_field, is_correct
"""

import argparse
import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.predictions)
    df["is_correct"] = df["is_correct"].astype(int)
    summary = (
        df.groupby(["model", "knowledge_field"])["is_correct"]
        .agg(correct="sum", total="count")
        .reset_index()
    )
    summary["accuracy_percent"] = summary["correct"] / summary["total"] * 100
    summary.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
