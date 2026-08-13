# Bridge-RoadLM Reproducibility Materials

This repository provides reproducibility materials for the manuscript:

**Bridge-RoadLM: Building a Domain-Adapted Large Language Model for Bridge Pavement Maintenance Based on Authoritative Specification Corpora and Efficient Parameter Fine-Tuning**

The repository is designed to support transparent reproduction of the data-processing, fine-tuning, leakage-screening, question-bank evaluation, Wilson confidence-interval calculation, and blinded multi-engineer scoring workflow used in the manuscript.

## Scope of this repository

This public package contains workflow materials that can be shared without redistributing copyrighted engineering specifications, technical standards, maintenance manuals, or full standard-derived question banks.

Publicly included materials:

- Data schema for the Bridge-Road Corpus in Alpaca-style instruction-following format
- Representative anonymized sample data
- Source-document metadata used to describe corpus provenance
- Prompt templates for corpus construction and quality checking
- Source-clause grouped split script
- TF-IDF cosine-similarity leakage screening script
- Question-bank evaluation script
- Wilson confidence-interval script
- Blinded multi-engineer scoring template and summary script
- Fine-tuning configuration matching the manuscript's reported LoRA, APOLLO, BAdam, and training settings
- Summary CSV files corresponding to the reported question-bank and blinded multi-engineer evaluation results

Materials not publicly redistributed:

- The complete 10,000-sample Bridge-Road Corpus
- The full 500-question expert-validated evaluation bank
- Complete source-derived question-answer pairs copied from or closely paraphrased from copyrighted specifications, technical standards, maintenance manuals, or professional documents
- Full model adapters trained on the complete copyrighted source-derived corpus
- Any identifiable expert, engineer, project, or inspection-report records

Restricted materials may be requested from the corresponding author for academic purposes, subject to copyright, licensing, privacy, and institutional constraints.

## Technical workflow reproduced in this repository

1. **Source-document metadata preparation**
   - Technical specifications, inspection-related documents, monitoring documents, and maintenance manuals are registered using source-document metadata.
   - Only metadata are provided here; no full copyrighted source text is redistributed.

2. **Instruction-following corpus construction**
   - Documents are segmented into semantically coherent blocks.
   - Instruction-response samples are generated in Alpaca format.
   - The public sample file shows the structure, not the complete corpus.

3. **Source-clause-level grouped split**
   - Each sample is associated with a source document and source clause/section identifier.
   - Samples from the same source clause, table, paragraph, or semantically continuous section are assigned to the same split group.
   - The 10,000 samples are split into 7,000 training samples, 1,500 validation samples, and 1,500 test samples.

4. **Fine-tuning**
   - LoRA is used as the parameter-efficient adaptation method.
   - APOLLO is used as the optimizer/update method.
   - BAdam is used together with APOLLO as a layer-wise memory-efficient update strategy.
   - The common training protocol is reported to support controlled and reproducible comparison; it is not claimed to be individually optimal for every model.

5. **Evaluation**
   - Automated linguistic metrics are used as auxiliary indicators of linguistic adaptation.
   - Professional competence is primarily assessed using a 500-question expert-validated test bank.
   - Open-ended inspection-report-style outputs are further evaluated through blinded multi-engineer scoring using correctness, completeness, traceability, hallucination control, and safety.

## Repository structure

```text
Bridge-RoadLM-Reproducibility/
├── README.md
├── DATA_AVAILABILITY.md
├── CITATION.cff
├── requirements.txt
├── data/
│   ├── data_schema.json
│   ├── evaluation_bank_schema.json
│   ├── sample_data.jsonl
│   ├── sample_evaluation_questions.jsonl
│   └── source_document_metadata.csv
├── prompts/
│   ├── corpus_generation_prompts.md
│   ├── leakage_screening_prompt.md
│   └── open_ended_case_prompt.md
├── configs/
│   ├── fine_tuning_config.yaml
│   ├── decoding_config.yaml
│   └── random_seeds.yaml
├── scripts/
│   ├── preprocess_to_alpaca.py
│   ├── source_clause_group_split.py
│   ├── leakage_tfidf_screening.py
│   ├── wilson_ci.py
│   ├── evaluate_question_bank.py
│   └── summarize_blinded_scores.py
├── evaluation_templates/
│   ├── blind_engineer_evaluation_rubric.md
│   ├── blind_engineer_scoring_template.csv
│   └── expert_validation_template.csv
├── results/
│   ├── question_bank_results_pre_post.csv
│   ├── wilson_ci_qwen3_8b.csv
│   └── table8_blinded_scores_summary.csv
└── docs/
    └── response_to_reviewer1_comment8.md
```

## Citation

If using this reproducibility package, please cite the corresponding manuscript.

## Important note

This repository does **not** contain the complete Bridge-Road Corpus or the complete 500-question test bank. The included samples are anonymized, representative examples used to show data structure and workflow only.
