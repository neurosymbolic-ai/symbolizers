# The GLiNER Symbolizer Ecosystem: Bidirectional Span Encoders (`urchade/GLiNER`), `GLiNER2`, and Neuro-Symbolic `INT8` Fine-Tunes

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Using multi-billion-parameter decoder LLMs solely to extract named entities, relations, or classification tags incurs $O(N_{\text{out}})$ sequential decoding latency and risks substring hallucination. The open-source **GLiNER** architecture—invented by **Urchade Zaratiana, Nadi Tomeh, Pierre Holat, and Thierry Charnois** (LIPN, Université Sorbonne Paris Nord, NAACL 2024)—replaces generative token sampling with compact bidirectional encoders (`60M–459M` parameters) paired with deterministic character-offset boundary slicing and regular-expression validators.

![Bidirectional GLiNER perception and ontology linking nested inside a neuro-symbolic verification stack](../images/gliner-ecosystem-architecture.png)

---

## Core Open-Source Contributors & Architectural Variants

1. **Original `GLiNER` — Urchade Zaratiana et al. ([`urchade/GLiNER`](https://github.com/urchade/GLiNER), NAACL 2024 [`arXiv:2311.08526`](https://arxiv.org/abs/2311.08526)):** Introduced Generalist and Lightweight Named Entity Recognition using a bidirectional `DeBERTa-v3` encoder. Entity type prompts `[ENT] label` and text tokens are co-encoded in one parallel pass; a span-representation layer computes dot-product similarity $\phi(i, j)^T c_k$ between token span $(i, j)$ and entity label embedding $c_k$, outperforming zero-shot ChatGPT and fine-tuned NER baselines on out-of-distribution benchmarks.
2. **`GLiNER2` & `RegexValidator` — Fastino AI ([`fastino-ai/GLiNER2`](https://github.com/fastino-ai/GLiNER2)):** Unified zero-shot NER, multi-label classification, hierarchical JSON schema extraction, sparse `BoundaryExtractor` heads, and deterministic `RegexValidator` NFA pattern constraints inside a lightweight CPU-friendly Python SDK.
3. **Specialized Neuro-Symbolic Symbolizer Fine-Tune ([`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) · [Full Dossier](gliner-neuro-symbolic-extractor.md) · [Live Space](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space)):** Fine-tuned by iunera (`base` & `large`, Apache 2.0) to map unstructured prose directly onto **Schema.org / W3C JSON-LD classes & directional relations** (complementing structural Markdown-to-`JSON-LD` compilation in [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)), quantitative units/dosages, technical state attributes, and interrogative hard-negative suppression. Selective mixed-precision `INT8` ONNX quantization (`283 MB` base / `655 MB` large, keeping `Bi-LSTM` boundary gates in `FP32`) achieves **`22.0 ms/doc`** mean CPU latency (`398×` faster than `llama.cpp` 2B, `148,085 docs/hr` in-process in pure Java 17+) with `0%` character-offset mutation.

---

## Reference Implementation Pattern (`GLiNER` + `GLiNER2` `RegexValidator`)

```python
from gliner import GLiNER
from gliner2 import GLiNER2, RegexValidator

# 1. Original GLiNER (Zaratiana et al., NAACL 2024): O(1)-pass bidirectional span extraction
ner_model = GLiNER.from_pretrained("urchade/gliner_medium-v2.1")
clinical_note = "Administer Metformin 850 mg BID; patient eGFR is 24 mL/min (Batch SKU-9942)."
spans = ner_model.predict_entities(clinical_note, ["Medication", "Dosage", "Lab_Metric"], threshold=0.5)

# Exact character-offset slicing guarantees 0% token-generation mutation
for ent in spans:
    assert clinical_note[ent["start"]:ent["end"]] == ent["text"]

# 2. Fastino AI GLiNER2: Neural schema extraction gated by deterministic RegexValidator
extractor = GLiNER2.from_pretrained("fastino/gliner2-base-v1")
schema = (
    extractor.create_schema()
    .entities({
        "medication": "Drug active ingredient",
        "sku": RegexValidator(pattern=r"^SKU-\d{4}$", mode="full"),
    })
    .classification("renal_alert", ["contraindicated_check_required", "routine"])
)
result = extractor.extract(clinical_note, schema)
print(result)
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | Original `GLiNER` (`urchade/GLiNER`) | `GLiNER2` (`fastino-ai/GLiNER2`) | `INT8 ONNX` Neuro-Symbolic Fine-Tune (`ypipe/gliner-neuro-symbolic-extractor`) |
| :--- | :--- | :--- | :--- |
| **Pipeline Role** | Stage-1 Bidirectional Entity Span Symbolizer | Schema + `RegexValidator` Span Symbolizer | Joint Entity + Relation + `Schema.org` `JSON-LD` `INT8` Symbolizer |
| **Time / Compute Complexity** | $O(L^2 + L \cdot W \cdot C)$ in 1 encoder pass ($W \le 12$) | $O(L^2)$ span pass + $O(1)$ regex NFA validation | $O(L^2)$ single mixed-precision `INT8` ONNX pass + $O(1)$ UTF-8 slice |
| **Hardware Footprint** | `240 MB–1.8 GB` PyTorch weights | `300 MB–1.8 GB` Python/PyTorch RAM | `283 MB` (`base`) / `655 MB` (`large`); `< 1 GB` RSS in Python or Java 17+ |
| **Typical CPU Latency** | `35–95 ms/doc` on PyTorch CPU | `25–80 ms/doc` on CPU | **`22.0 ms/doc` mean CPU latency** (`45.5 docs/sec` 1-thread; `148k docs/hr` JVM) |

## Primary References
- Urchade Zaratiana, Nadi Tomeh, Pierre Holat, Thierry Charnois, *"GLiNER: Generalist Model for Named Entity Recognition using Bidirectional Transformer"*, NAACL 2024: https://arxiv.org/abs/2311.08526 (`urchade/GLiNER`: https://github.com/urchade/GLiNER)
- Fastino AI — **GLiNER2** Unified Schema Extraction & `RegexValidator`: https://github.com/fastino-ai/GLiNER2
- Neuro-Symbolic `Schema.org` `JSON-LD` & Relation `INT8 ONNX` Fine-Tune (`22.0 ms/doc` CPU): https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor
