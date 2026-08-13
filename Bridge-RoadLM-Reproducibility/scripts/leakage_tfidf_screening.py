#!/usr/bin/env python3
"""TF-IDF cosine-similarity screening for possible train/evaluation overlap.

This script follows the manuscript workflow:
- Represent training samples and candidate evaluation question-answer pairs using TF-IDF lexical vectors.
- Compute the maximum cosine similarity S_i for each candidate item.
- Flag items when S_i > 0.85 for manual expert review.

Input JSONL files should include fields such as instruction, input, output, question, choices, and answer.
"""

import argparse
import json
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def read_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def item_text(item):
    parts = []
    for key in ["instruction", "input", "output", "question", "answer"]:
        if key in item and item[key]:
            parts.append(str(item[key]))
    if "choices" in item and isinstance(item["choices"], dict):
        parts.extend(str(v) for v in item["choices"].values())
    return " ".join(parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--train-jsonl", required=True)
    parser.add_argument("--candidate-jsonl", required=True)
    parser.add_argument("--threshold", type=float, default=0.85)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    train_items = read_jsonl(args.train_jsonl)
    candidate_items = read_jsonl(args.candidate_jsonl)
    train_texts = [item_text(x) for x in train_items]
    cand_texts = [item_text(x) for x in candidate_items]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1)
    matrix = vectorizer.fit_transform(train_texts + cand_texts)
    train_matrix = matrix[: len(train_texts)]
    cand_matrix = matrix[len(train_texts) :]

    sim = cosine_similarity(cand_matrix, train_matrix)
    max_scores = sim.max(axis=1)
    max_indices = sim.argmax(axis=1)

    rows = []
    for i, item in enumerate(candidate_items):
        rows.append({
            "candidate_id": item.get("question_id", item.get("sample_id", f"candidate_{i}")),
            "max_similarity_score": max_scores[i],
            "matched_train_index": int(max_indices[i]),
            "flagged_for_manual_review": bool(max_scores[i] > args.threshold),
            "threshold": args.threshold,
        })
    pd.DataFrame(rows).to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
