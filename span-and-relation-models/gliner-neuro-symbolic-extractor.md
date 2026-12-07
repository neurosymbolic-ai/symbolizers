# `ypipe/gliner-neuro-symbolic-extractor` — Specialized Neuro-Symbolic Symbolizer Fine-Tune (`INT8 ONNX` for `Schema.org` `JSON-LD`, Relations & Quantitative Spans)

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

While base [`GLiNER`](gliner-ecosystem.md) models focus on flat Named Entity Recognition, downstream **[Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Datalog`, `Z3`, `OWL/SHACL`, `Drools`, relational SQL verifiers) require **jointly grounded `(subject, predicate, object)` triples, exact numeric units/dosages, W3C JSON-LD vocabulary alignment, and suppression of unasserted query mentions**.

**[`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)** (Apache 2.0, interactive browser demo at **[`spaces/ypipe/gliner-neuro-symbolic-space`](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space)**) is a specialized neuro-symbolic symbolizer fine-tune extending Urchade Zaratiana et al.'s [`GLiNER`](https://github.com/urchade/GLiNER) (`DeBERTa-v3`) joint entity-and-relation paradigm, packaged in mixed-precision `INT8/FP32` ONNX for single-pass CPU, Edge NPU, and in-process JVM execution.

---

## 1. Specialized Neuro-Symbolic Training & Quantization Design

1. **Joint `Schema.org` Classes & Directional Properties (`W3C JSON-LD 1.1`):** Fine-tuned by iunera across canonical [Schema.org](https://schema.org/) classes (`Person`, `Organization`, `Product`, `SoftwareApplication`, `Place`, `Event`, `MonetaryAmount`, `Drug`, `MedicalCondition`) and directed properties (`founder`, `worksFor`, `location`, `manufacturer`, `price`, `author`, `memberOf`, `contraindication`) in a single `<<ENT>> ... <<REL>> ...` forward pass. Whereas **[`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)** (`@iunera/json-ld-markdown`) deterministically compiles *structural Markdown elements* (headings, lists, FAQ blocks) into `Schema.org` `JSON-LD` (`Article`, `FAQPage`, `SoftwareApplication`), `ypipe/gliner-neuro-symbolic-extractor` maps *unstructured prose sentences* directly onto those same `Schema.org` `JSON-LD` entity classes and relational edges.
2. **Quantitative Units, Clinical Dosages & Biomarkers:** Extracts numeric values bound to exact units (`mg`, `mcg`, `mL/min`, `mmol/L`, `EUR`, `USD`) and relations (`has_dosage`, `has_frequency`, `has_value`, `treats`, `contraindicated_with`) via direct UTF-8 character-offset slicing `text[start:end]`, guaranteeing **`0%` floating-point or digit synthesis drift**.
3. **Interrogative & Hard-Negative Calibration:** Trained on questions and hypothetical clauses (*"Which medication treats hypertension?"*) so the symbolizer distinguishes **asserted facts** from uninstantiated query terms before populating a symbolic working memory.
4. **Selective Mixed-Precision `INT8` ONNX Quantization:** Quantizes `MatMul`, `Gemm`, and `Gather` operators to `INT8` while preserving `Bi-LSTM` word-projection gates in exact `FP32` (`283 MB` `base` / `655 MB` `large`), cutting size by `67%` and achieving `98.3%` Entity F1 on CPU with zero trailing-boundary drift.

---

## 2. Empirical CPU Symbolization Profile (`AMD Ryzen 5 PRO 7540U`, Zero GPU)

| Variant / Baseline | Runtime | Footprint | Mean CPU Latency | `Schema.org` Entity F1 | `Schema.org` Relation F1 | Substring Hallucinations |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`ypipe/gliner-neuro-symbolic-extractor` (`base` INT8)** | ONNX Runtime (Python / Java 17+) | `283 MB` | **`22.0 ms/doc`** | **`98.3%`** | `74.4%` | **`0`** (`text[s:e]`) |
| **`ypipe/gliner-neuro-symbolic-extractor` (`large` INT8)** | ONNX Runtime (Python / Java 17+) | `655 MB` | **`54.7 ms/doc`** | **`98.2%`** | **`82.1%`** | **`0`** (`text[s:e]`) |
| Upstream FP32 `GLiNER-RelEx` (`base`) | PyTorch FP32 CPU | `~900 MB` | `118.9 ms/doc` | `96.7%` | `74.5%` | `0` (`text[s:e]`) |
| `Qwen3.5-2B` (`IQ4_XS` GGUF, JSON mode) | Native C++ `llama.cpp` | `~1.4 GB` | `8,745.7 ms/doc` (`398×` slower) | `84.6%` | `77.8%` | Token-synthesized |

*In-process JVM throughput:* `148,085 docs/hr` across 3 threads under `< 1 GB` resident RAM (`935 MB` RSS), eliminating HTTP/IPC serialization bottlenecks in Kafka, Flink, Spark, or enterprise Java pipelines.

## Primary Links
- **Model Weights & Benchmarks (Apache 2.0):** https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor
- **Interactive Browser Space:** https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space
- **Companion Markdown-to-`Schema.org` `JSON-LD` Compiler:** https://github.com/iunera/json-ld-markdown
- **Foundational `GLiNER` Paper & Repository (Zaratiana et al., NAACL 2024):** https://github.com/urchade/GLiNER (`arXiv:2311.08526`)
