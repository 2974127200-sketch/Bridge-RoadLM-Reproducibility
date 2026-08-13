#!/usr/bin/env python3
"""Convert a licensed internal segmented-source CSV into Alpaca-style JSONL.

This is a workflow scaffold. It does not include copyrighted source text.
Expected input CSV columns:
  sample_id, instruction, input, output, knowledge_field, task_category,
  source_document_id, source_section_id, source_group_id
"""

import argparse
import json
import pandas as pd

FIELDS = [
    "sample_id", "instruction", "input", "output", "knowledge_field", "task_category",
    "source_document_id", "source_section_id", "source_group_id"
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-csv", required=True)
    parser.add_argument("--output-jsonl", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.input_csv).fillna("")
    missing = [c for c in FIELDS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    with open(args.output_jsonl, "w", encoding="utf-8") as f:
        for _, row in df.iterrows():
            item = {c: row[c] for c in FIELDS}
            f.write(json.dumps(item, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
