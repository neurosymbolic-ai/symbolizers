# AI Symbolizers — Neural-to-Symbolic Grounding Models, Layout Parsers & Grammar Transducers [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Every deterministic **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Datalog`, `Prolog`, `Z3` SMT, `Clingo` ASP, `OWL/SHACL`, `Drools`) requires clean, discrete predicates and typed constants—yet real-world inputs arrive as messy prose, multi-column PDFs, clinical notes, and tables.

**Symbolizers** solve the **Symbol Grounding bottleneck**: specialized models, parsers, and grammar transducers that convert raw unstructured inputs into **verbatim spans, directed `(subject, relation, object)` triples, `Schema.org` / W3C `JSON-LD`, or formal logic clauses**—**without** performing multi-hop reasoning themselves and **without** `70B`-parameter LLM token-synthesis hallucinations.

$$\text{Unstructured Text / PDFs / Tables} \;\xrightarrow{\textbf{1. Symbolizers (This Repo)}}\; \text{Discrete Symbols \& Triples} \;\xrightarrow{\textbf{2. Symbolic AI Engines}}\; \text{Exact Proofs, Plans \& Invariants}$$

> **🧭 Quick Navigation:**
> - **🌐 Interactive Filterable Matrix (GitHub Pages):** [neurosymbolic-ai.github.io/symbolizers](https://neurosymbolic-ai.github.io/symbolizers/)
> - **📊 Machine-Readable Dataset:** [`data/symbolizers-comparison.csv`](data/symbolizers-comparison.csv)
> - **🐍 Zero-Dependency Verification Demo:** [`examples/symbolizer_offset_and_jsonld_demo.py`](examples/symbolizer_offset_and_jsonld_demo.py) (`python3 examples/symbolizer_offset_and_jsonld_demo.py`)
> - **🧭 Target Domain Vocabularies:** **[`neurosymbolic-ai/ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** *(`Schema.org` `JSON-LD`, `SNOMED CT`, `FIBO`, `W3C DPV`, `Brick`, `PROV-O` & `SHACL` shapes)*.
> - **⚙️ Companion Sister Repository:** **[`neurosymbolic-ai/symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** *(what to run once your data is symbolized: `Datalog`, `Prolog`, `ASP`, `Z3`, `OWL/SHACL`, `Drools`, `E-Graphs`, `PDDL`, `Lean 4` & `AGM` Belief Revision)*.

---

## 1. Master Comparison Matrix of AI Symbolizers

| Symbolizer / Model | Category | Primary Symbolic Output | Scaling / Passes | CPU / Hardware Profile | Technical Dossier |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **[`GLiNER`](https://github.com/urchade/GLiNER)** (`urchade` — Zaratiana et al.) | Bidirectional Span Encoder | Zero-shot entity spans via exact `text[start:end]` slicing (`0%` substring mutation) | $O(1)$ pass | `35–95 ms/doc` CPU (`240 MB–1.8 GB`) | [`gliner-ecosystem.md`](span-and-relation-models/gliner-ecosystem.md) |
| **[`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)** *(+ [Live Space](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space) · [`json-ld-markdown`](https://github.com/iunera/json-ld-markdown))* | **Specialized Neuro-Symbolic `GLiNER-RelEx` Fine-Tune (`INT8 ONNX`)** | **Maps raw prose directly onto `Schema.org` `JSON-LD` classes & relations + quantitative dosages/units (`0%` mutation)** | **$O(1)$ INT8 pass** | **`22.0 ms/doc` CPU (`283 MB` base) / `54.7 ms` (`655 MB` large, `82.1%` Rel F1) · Python & Java 17+** | **[`gliner-neuro-symbolic-extractor.md`](span-and-relation-models/gliner-neuro-symbolic-extractor.md)** |
| **[`GLiNER2`](https://github.com/fastino-ai/GLiNER2)** (`Fastino AI`) | Schema + `RegexValidator` Encoder | Hierarchical JSON schemas, classifications & NFA regex-validated spans | $O(1)$ pass | `25–80 ms/doc` CPU | [`gliner-ecosystem.md`](span-and-relation-models/gliner-ecosystem.md) |
| **[`SapBERT`](https://github.com/cambridgeltl/SapBERT), [`BLINK`](https://github.com/facebookresearch/BLINK) & [`GENRE`](https://github.com/facebookresearch/GENRE)** | Ontology & Entity Disambiguation Linkers | Canonical **SNOMED CT**, **UMLS**, **MeSH** & **Wikidata** concept IRIs | Bi-encoder ANN / Trie | Millisecond cached ontology vector lookup | [`ontology-linkers-sapbert-blink-genre.md`](span-and-relation-models/ontology-linkers-sapbert-blink-genre.md) |
| **[`KnowGL`](https://huggingface.co/ibm/knowgl-large) & [`REBEL`](https://huggingface.co/Babelscape/rebel-large)** | Seq2Seq Triplet Transducers | Linearized `(subject, relation, object)` + Wikidata `ABox/TBox` types | $O(N_{\text{out}})$ beam | `100–450 ms/sent` GPU (`BART-large`) | [`knowgl-and-rebel-triplet-extractors.md`](span-and-relation-models/knowgl-and-rebel-triplet-extractors.md) |
| **[`Docling`](https://github.com/DS4SD/docling), [`json-ld-markdown`](https://github.com/iunera/json-ld-markdown), `PaddleOCR` & `Marker`** | Document, Markdown & Table Layout Symbolizers | Typed `DoclingDocument` AST, Markdown-to-`Schema.org` `JSON-LD` graphs & `(row, col)` grids | Deterministic AST / Layout | Fast `ONNX` CPU & Node.js/CLI | [`docling-and-layout-symbolizers.md`](document-and-tabular/docling-and-layout-symbolizers.md) |
| **[`TAGOP` (`TAT-QA`)](https://github.com/NExTplusplus/TAT-QA)** | Tabular-Textual Span & Scale Tagger | `IOB2` cell/span operands + `10` fixed math operators + unit scale | $O(1)$ `RoBERTa` | `15–35 ms` GPU / `90–220 ms` CPU | [`tagop-tabular-span-symbolizer.md`](document-and-tabular/tagop-tabular-span-symbolizer.md) |
| **NL-to-`FOL` / `Datalog` / `AMR` Parsers** | Semantic Rule & Query Parsers | First-Order Logic, Horn clauses, S-expressions & `SPARQL` skeletons | Seq2Seq + Arity Gate | `30–180 ms/rule` | [`nl-to-fol-datalog-and-sparql-parsers.md`](semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md) |
| **[`Outlines`](https://github.com/dottxt-ai/outlines), [`XGrammar`](https://github.com/mlc-ai/xgrammar) & `GBNF`** | `FSM` & `CFG` Constrained Decoders | `100%` grammar-valid JSON, Regex, `SMT-LIB2`, or `Datalog` syntax | $O(1)$ `<40 us`/tok mask | Near-zero overhead on local/server LLMs | [`fsm-and-cfg-constrained-decoders.md`](semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md) |

---

## 2. Complete Directory of Technical Dossiers & Subdirectories

### `span-and-relation-models/` — Entity, Relation & Ontology Encoders
- **[`span-and-relation-models/gliner-ecosystem.md`](span-and-relation-models/gliner-ecosystem.md)** — Architectural comparison of original `GLiNER` (Zaratiana et al., `urchade/GLiNER`), `GLiNER2` (`fastino-ai`), and `INT8 ONNX` runtime packaging ([diagram](images/gliner-ecosystem-architecture.png)).
- **[`span-and-relation-models/gliner-neuro-symbolic-extractor.md`](span-and-relation-models/gliner-neuro-symbolic-extractor.md)** — Specialized neuro-symbolic symbolizer fine-tune ([`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) & [Live Space](https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space)) mapping unstructured prose onto canonical `Schema.org` `JSON-LD` classes and relations in `22.0 ms/doc` on CPU—complementing deterministic Markdown-to-`Schema.org` `JSON-LD` compilation in [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown).
- **[`span-and-relation-models/ontology-linkers-sapbert-blink-genre.md`](span-and-relation-models/ontology-linkers-sapbert-blink-genre.md)** — Resolving extracted surface spans to canonical `SNOMED CT`, `UMLS`, `MeSH`, and `Wikidata` identifiers (`SapBERT`, `BLINK`, `GENRE`).
- **[`span-and-relation-models/knowgl-and-rebel-triplet-extractors.md`](span-and-relation-models/knowgl-and-rebel-triplet-extractors.md)** — Sequence-to-sequence `BART` triplet and Wikidata `ABox/TBox` population ([diagram](images/knowgl-minerva-kg-walk.png)).

### `document-and-tabular/` — Visual Layout, Markdown & Hybrid Table Grounding
- **[`document-and-tabular/docling-and-layout-symbolizers.md`](document-and-tabular/docling-and-layout-symbolizers.md)** — Converting PDFs, Markdown docs, complex tables, and equations into coordinate-preserving symbolic ASTs and `Schema.org` `JSON-LD` (`IBM Docling`, [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown), `PaddleOCR`, `Marker`).
- **[`document-and-tabular/tagop-tabular-span-symbolizer.md`](document-and-tabular/tagop-tabular-span-symbolizer.md)** — Grounding hybrid financial table cells and prose spans into typed symbolic operators ([diagram](images/tagop-tatqa-operator-pipeline.png)).

### `semantic-parsers-and-grammars/` — Formal Rule Translation & Constrained Decoding
- **[`semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md`](semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md)** — Translating natural-language rules into `FOL`, `AMR`, `Datalog`, and `SPARQL` with strict predicate-arity and word-boundary grounding checks.
- **[`semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md`](semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md)** — Token-level `FSM` and `CFG`/`GBNF` logit masking (`Outlines`, `XGrammar`, `Guidance`, `llama.cpp`) and why syntactic validity still requires downstream semantic solvers.

### `examples/` & `data/` — Executable Code & Raw CSV
- **[`examples/symbolizer_offset_and_jsonld_demo.py`](examples/symbolizer_offset_and_jsonld_demo.py)** — Zero-dependency Python 3.10+ script verifying verbatim UTF-8 offset slicing, numeric unit parsing, `W3C JSON-LD` generation, and `Datalog` fact emission.
- **[`data/symbolizers-comparison.csv`](data/symbolizers-comparison.csv)** — Machine-readable comparison table across all symbolizers.
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`CITATION.cff`](CITATION.cff)** · **[`LICENSE`](LICENSE)** (`CC BY 4.0` docs/data · `MIT` code).

---

## Complete `neurosymbolic-ai` 6-Repository Stack
1. **[`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Neural-to-symbolic grounding, `GLiNER` `INT8`, `json-ld-markdown`, `Docling` & grammar decoders.
2. **[`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — `Schema.org` `JSON-LD`, `SNOMED CT`, `FIBO`, `W3C DPV`, `Brick`, `PROV-O` & `SHACL` shapes.
3. **[`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — `Datalog`, `Prolog`, `ASP` (`Clingo`), `SMT` (`Z3`), `Drools`, `E-Graphs`, `PDDL`, `Lean 4` & `AGM`.
4. **[`frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)** — `Scallop`, `DeepProbLog`, `LTNtorch`, `Synalinks`, `AlphaGeometry2`, `LLM-Modulo` & `LangChain` contrast.
5. **[`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — `28` evaluation suites (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
6. **[`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP poisoning scanners, microVM/Wasm sandboxes, safe `Text-to-SQL` & symbolic pre-execution airlocks.

---

## Selected Academic & Systems Literature on Neural-to-Symbolic Grounding

- **[Zaratiana et al. (NAACL 2024) — GLiNER: Generalist Model for NER Using Bidirectional Transformer](https://arxiv.org/abs/2311.08526)** — O(1)-pass character-offset span scoring avoiding autoregressive token hallucination.
- **[Willard & Louf (arXiv:2307.09702) — Efficient Guided Generation for LLMs (Outlines FSM)](https://arxiv.org/abs/2307.09702)** — Pre-compiled finite-state automaton logit masks guaranteeing 100% grammar-valid structured output.
- **[Han et al. (EMNLP 2024) — FOLIO: Natural Language Reasoning with First-Order Logic](https://arxiv.org/abs/2209.00840)** — Benchmarking semantic translation from natural-language premises into formal FOL clauses.
- **[INT8 ONNX Span & Relation Grounding into Schema.org JSON-LD (Java & Python)](https://www.iunera.com/kraken/neuro-symbolic-ai/gliner-neuro-symbolic-extractor-int8-onnx-schema-org-json-ld-java-python/)** — Engineering walkthrough of 22 ms/doc CPU entity-relation extraction mapped directly onto typed JSON-LD graphs.
- **[Symbolic Speculative Decoding & Bidirectional Neuro-Symbolic Harnesses](https://www.iunera.com/kraken/neuro-symbolic-ai/agi-is-a-neuro-symbolic-harness-symbolic-speculative-decoding/)** — Coupling fast neural symbolizers and grammar masks with downstream solver feedback loops.
- **[End-to-End Symbolizer-to-Solver Runtime Reference (YPipe)](https://ypipe.com/)** — Integrated runtime executing INT8 ONNX symbolizers, stated-rule parsers, and formal reasoning engines locally.
