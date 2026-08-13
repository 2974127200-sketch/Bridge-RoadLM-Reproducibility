#!/usr/bin/env python3
"""Create a source-clause-level grouped train/validation/test split.

The script assigns all samples with the same source_group_id to the same split.
This reproduces the manuscript principle that samples from the same source clause,
table, paragraph, or semantically continuous document section should not appear
in more than one subset.
"""

import argparse
import random
import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="CSV with at least source_group_id column")
    parser.add_argument("--output", required=True)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--train-ratio", type=float, default=0.70)
    parser.add_argument("--validation-ratio", type=float, default=0.15)
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    if "source_group_id" not in df.columns:
        raise ValueError("input must contain source_group_id")

    groups = list(df.groupby("source_group_id").size().items())
    random.Random(args.seed).shuffle(groups)
    total = len(df)
    train_target = total * args.train_ratio
    val_target = total * args.validation_ratio

    split_map = {}
    counts = {"train": 0, "validation": 0, "test": 0}
    for group_id, size in groups:
        if counts["train"] + size <= train_target:
            split = "train"
        elif counts["validation"] + size <= val_target:
            split = "validation"
        else:
            split = "test"
        split_map[group_id] = split
        counts[split] += size

    df["split"] = df["source_group_id"].map(split_map)
    df.to_csv(args.output, index=False)
    print(counts)


if __name__ == "__main__":
    main()
