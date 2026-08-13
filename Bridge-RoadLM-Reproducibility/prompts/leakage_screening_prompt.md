# Manual Review Prompt for TF-IDF Similarity Screening

The automated TF-IDF cosine-similarity screening identifies candidate evaluation items whose maximum similarity score against training samples exceeds the threshold S_i > 0.85.

For each flagged item, perform manual expert review using the following checklist:

1. Does the candidate question directly repeat a source-derived training clause?
2. Does it closely paraphrase a training sample while preserving the same answer structure?
3. Does it reuse a near-identical answer template?
4. Does it test the same source-clause content in a way that may inflate evaluation accuracy?
5. Can the item be rewritten while retaining the intended engineering meaning?

Decision labels:
- keep
- rewrite
- exclude

Record the decision, reason, and reviewer initials.
