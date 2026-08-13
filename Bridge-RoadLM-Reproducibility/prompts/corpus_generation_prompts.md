# Prompt Templates for Corpus Construction

These prompt templates describe the reproducibility workflow without redistributing copyrighted source text. Replace bracketed placeholders with licensed source-document excerpts when running the pipeline internally.

## 1. Instruction-response generation prompt

```text
You are assisting with bridge pavement maintenance text-data construction.
Convert the following licensed source excerpt into a single-turn instruction-following sample in Alpaca format.

Requirements:
1. Do not copy the source excerpt verbatim.
2. Preserve the engineering meaning.
3. Use one of the task categories: basic_recall, diagnostic_analysis, maintenance_decision.
4. Use one of the fields: Field_1, Field_2, Field_3, Field_4, Field_5.
5. The answer should be concise, technically cautious, and suitable for preliminary human-in-the-loop engineering support.

Licensed source excerpt:
[LICENSED_SOURCE_EXCERPT]

Output JSON:
{
  "instruction": "...",
  "input": "...",
  "output": "...",
  "knowledge_field": "...",
  "task_category": "..."
}
```

## 2. Quality-check prompt

```text
Review the generated instruction-following sample for bridge pavement maintenance.
Check the following:
1. Does the output answer the instruction?
2. Is the response technically cautious?
3. Does it avoid unsupported claims?
4. Does it avoid copying the licensed source text verbatim?
5. Does it preserve source meaning without changing engineering thresholds or terminology?

Sample:
[GENERATED_SAMPLE]

Return:
- pass/fail
- reason
- revision suggestion if needed
```

## 3. Open-ended case generation prompt

```text
Create a fictional open-ended inspection-report-style case for model evaluation.
The case should be realistic but should not reproduce any real project record or copyrighted standard clause.
Include:
- observed defect description
- possible location or component context
- monitoring or environmental context if appropriate
- maintenance-related question

The case should be suitable for blinded multi-engineer evaluation using correctness, completeness, traceability, hallucination control, and safety.
```
