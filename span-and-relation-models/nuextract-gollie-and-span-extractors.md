# Schema-Conditioned, Packed-Marker & Deterministic Gazetteer Extractors: `NuExtract`, `GoLLIE`, `PL-Marker/PURE` & `spaCy`

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Alongside bidirectional [`GLiNER`](gliner-ecosystem.md) encoders, four widely deployed open-source families cover **long-document JSON template extraction (`NuExtract`)**, **annotation-guideline event extraction (`GoLLIE`)**, **packed-levitated-marker relation extraction (`PURE` / `PL-Marker`)**, and **microsecond deterministic Cython gazetteer/dependency matching (`spaCy`)**.

---

## 1. Architectural Comparison

| System | Origin & Steward | Core Mechanism | Best Engineering Fit | License |
| :--- | :--- | :--- | :--- | :--- |
| **[NuExtract-1.5](https://huggingface.co/numind/NuExtract-1.5)** | NuMind ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md) / [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Compact (`0.5B–3.8B`) schema-conditioned models trained strictly on verbatim document-to-JSON-template grounding (zero chatty filler) | Nested multi-field JSON record extraction over long contracts/reports when paired with [`Outlines` / `GBNF`](../semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md) | `MIT` |
| **[GoLLIE](https://github.com/HiTZ-zentroa/GoLLIE)** *(ICLR 2024)* & **[UniversalNER](https://github.com/universal-ner/universal-ner)** | HiTZ Basque Center ([🇪🇸 Spain](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/es-spain.md)) & USC ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Encodes annotation guidelines as **typed Python `@dataclass` docstrings**, forcing the model to follow unseen domain edge-case definitions | Complex $n$-ary **event argument extraction** (e.g., `ClinicalAdverseEvent(drug, dose, onset, reaction)`) | `Apache-2.0` |
| **[PL-Marker](https://github.com/thunlp/PL-Marker)** *(ACL 2022)* & **[PURE](https://github.com/princeton-nlp/PURE)** *(NAACL 2021)* | Tsinghua NLP ([🇨🇳 China](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/cn-china.md)) & Princeton NLP ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Neighborhood-oriented **packed levitated markers** attend over candidate span pairs inside a bidirectional encoder without autoregressive decoding | High-F1 scientific & clinical relation extraction (`SciERC`, `ACE05`) on single-GPU or multi-core CPU servers | `MIT` |
| **[spaCy](https://github.com/explosion/spaCy)** (`EntityRuler` + `SpanCat` + `DependencyMatcher`) | Explosion AI (Berlin, [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)) | Cython Aho–Corasick phrase/regex matcher (`EntityRuler`), Semgrex-style `DependencyMatcher`, and overlapping `SpanCategorizer` | **1–15 ms/doc deterministic pre-pass** for known SKU catalogs, ICD/ATC codes, legal citations, and syntactic negation scope | `MIT` |

---

## 2. Production Chaining Pattern: Gazetteer → Bidirectional Encoder → Ontology Linker

1. Run **`spaCy EntityRuler`** + **[`Meta Duckling`](../semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md)** first (`< 5 ms` CPU) to lock in closed-dictionary SKUs, regex IDs, and `ISO-8601` dates/quantities deterministically.
2. Run **[`GLiNER`](gliner-ecosystem.md)** / **[`ypipe/gliner-neuro-symbolic-extractor`](gliner-neuro-symbolic-extractor.md)** (`22 ms` CPU) or **`PL-Marker` / `NuExtract`** to capture open-vocabulary entities and relations.
3. Disambiguate extracted surface strings to canonical `Wikidata` / `SNOMED CT` IRIs via **[`SapBERT` / `ReFinED`](ontology-linkers-sapbert-blink-genre.md)** before invoking your [Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines).
