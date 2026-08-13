# Response to Reviewer #1, Comment 8

**Comment:**  
Reproducibility remains limited because the corpus, evaluation questions, training code, model adapters, prompts, decoding settings, and random seeds are available only upon request. Since the Bridge Road Corpus is presented as a major research contribution, the authors should provide a permanent repository or explain precisely which materials cannot be released and why.

**Response:**  
Thank you very much for this important and constructive comment. We fully agree that reproducibility should be strengthened, especially because the Bridge-Road Corpus is one of the major contributions of this study. In the previous version of the manuscript, the Data Availability Statement was too general because it stated only that the data, models, or code were available from the corresponding author upon reasonable request. This did not clearly distinguish between materials that can be publicly released and materials that cannot be publicly redistributed because of copyright and licensing restrictions.

Following your suggestion, we created a permanent public reproducibility repository for the materials that can be shared without redistributing copyrighted engineering specifications, technical standards, maintenance manuals, or full source-derived question-answer pairs. The repository includes the data schema, representative anonymized examples, source-document metadata, prompt templates, preprocessing workflow, source-clause grouped-split script, TF-IDF cosine-similarity leakage-screening script, training and evaluation configurations, decoding settings, random seeds, Wilson confidence-interval calculation script, question-bank evaluation script, blinded multi-engineer scoring templates, and summary result files.

At the same time, we clarified the materials that cannot be publicly released. The complete 10,000-sample Bridge-Road Corpus and the full 500-question expert-validated test bank are not publicly redistributed in their entirety because they were constructed from copyrighted engineering specifications, technical standards, maintenance manuals, and professional documents. Public release of complete source-derived text, full standard-based question-answer pairs, or the complete expert-validated test bank may violate copyright and licensing restrictions. For the same reason, full model adapters trained on the complete copyrighted source-derived corpus are not publicly redistributed at this stage.

Restricted materials may be made available from the corresponding author upon reasonable academic request and subject to applicable copyright, licensing, privacy, and institutional constraints. We revised the Data Availability Statement accordingly to clarify this reproducibility boundary.

**Revised text:**  
The reproducibility materials associated with this study are available in a permanent public repository, including the data schema, representative anonymized examples, source-document metadata, prompt templates, preprocessing workflow, source-clause grouped-split script, TF-IDF cosine-similarity leakage-screening script, training and evaluation configurations, decoding settings, random seeds, Wilson confidence-interval calculation script, question-bank evaluation script, blinded multi-engineer scoring templates, and summary result files. These materials are provided to support reproducibility of the data-processing, fine-tuning, leakage-screening, and evaluation procedures.

The complete Bridge-Road Corpus and the full 500-question expert-validated test bank are not publicly released in their entirety because they were constructed from copyrighted engineering specifications, technical standards, maintenance manuals, and professional documents. Public redistribution of complete source-derived text, full standard-based question-answer pairs, or the complete expert-validated question bank may violate copyright and licensing restrictions. For the same reason, full model adapters trained on the complete source-derived corpus are not publicly redistributed at this stage. Restricted materials may be made available from the corresponding author upon reasonable academic request and subject to applicable copyright, licensing, privacy, and institutional constraints.

**Location in Manuscript:**  
Data Availability Statement.

---

## 中文参考

**审稿人1，意见8：**  
可复现性仍然有限，因为语料库、评价题目、训练代码、模型 adapters、prompts、decoding settings 和 random seeds 仍然只是 upon request。由于 Bridge-Road Corpus 被作为本文的重要贡献，作者应提供永久仓库，或者准确解释哪些材料不能公开以及原因。

**回复：**  
非常感谢您提出这一重要且具有建设性的意见。我们完全同意，本文需要进一步增强可复现性，尤其是 Bridge-Road Corpus 是本文的主要贡献之一。上一版稿件中的 Data Availability Statement 过于笼统，仅说明相关数据、模型或代码可向通讯作者合理请求获得，但没有清楚区分哪些材料可以公开，哪些材料由于版权和许可限制不能公开再分发。

根据您的建议，我们建立了一个永久公共可复现性仓库，用于公开不涉及版权规范原文、技术标准全文、维修手册原文或完整标准衍生问答对的材料。仓库内容包括数据结构 schema、匿名化代表性样例、来源文档元数据、prompt templates、预处理流程、源条款级分组划分脚本、TF-IDF 余弦相似度泄露筛查脚本、训练和评价配置、decoding settings、random seeds、Wilson 置信区间计算脚本、题库评价脚本、盲评工程师评分模板以及汇总结果文件。

同时，我们也明确说明了不能公开的材料。完整的10,000条 Bridge-Road Corpus 和完整的500道专家验证题库不能全文公开，因为它们来源于受版权保护的工程规范、技术标准、维修手册和专业文件。公开再分发完整源文本、完整标准衍生问答对或完整专家验证题库可能违反版权和许可限制。基于同样原因，使用完整版权来源语料训练得到的完整 model adapters 目前也不公开再分发。

受限制材料可由通讯作者在合理学术请求、版权许可、隐私和机构管理要求允许的前提下提供。我们已据此修改 Data Availability Statement，以清楚说明本文的可复现性边界。
