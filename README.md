# AI Symbolizers — `27` Neural-to-Symbolic Grounding Models, Layout/Formula Transducers, Multimodal Grounders & Grammar Decoders [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Every deterministic **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Datalog`, `Prolog`, `Z3` SMT, `Clingo` ASP, `OWL/SHACL`, `Drools`, `Lean 4`) requires clean, discrete predicates and typed constants—yet real-world inputs arrive as messy prose, multi-column PDFs, financial tables, chemical diagrams, camera frames, audio streams, and sensor arrays.

**Symbolizers** solve the **Symbol Grounding bottleneck**: specialized encoders, visual transducers, deterministic `PCFG` parsers, and grammar-constrained decoders that convert raw unstructured inputs into **verbatim spans, canonical [`Wikidata` / `SNOMED`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) IRIs, `Schema.org` `JSON-LD`, `LaTeX` / `SMILES` / `SymPy` ASTs, visual scene graphs, or First-Order Logic clauses**—without asking a `70B` LLM to hallucinate multi-hop reasoning in token space.

$$\text{Unstructured Prose / PDFs / Images / Audio / Data} \;\xrightarrow{\textbf{1. Symbolizers (This Repo)}}\; \text{Discrete Symbols and Typed Graphs} \;\xrightarrow{\textbf{2. Symbolic AI Engines}}\; \text{Verified Proofs, Plans and Actions}$$

> 🤖 **Deep AI Research Synthesis — Pull Requests for Corrections & Additions Welcome:**
> This catalog (`27` symbolizers across `5` modality pillars) was synthesized and cross-checked with **Deep AI Research** against primary papers and live open-source repositories. **[Pull Requests](https://github.com/neurosymbolic-ai/symbolizers/pulls)** and **[Issues](https://github.com/neurosymbolic-ai/symbolizers/issues)** for factual corrections, new CPU/NPU benchmarks, or additional symbolizer models are warmly invited (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).

> **🧭 Quick Navigation:**
> - **🌐 Interactive Filterable Matrix (GitHub Pages):** [neurosymbolic-ai.github.io/symbolizers](https://neurosymbolic-ai.github.io/symbolizers/)
> - **📊 Master CSV (`27` Symbolizers):** [`data/symbolizers-comparison.csv`](data/symbolizers-comparison.csv)
> - **🐍 Zero-Dependency Verification Demo:** [`examples/symbolizer_offset_and_jsonld_demo.py`](examples/symbolizer_offset_and_jsonld_demo.py) (`python3 examples/symbolizer_offset_and_jsonld_demo.py`)
> - **🔗 Connected Ecosystem:** [`neurosymbolic-ai/ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) *(`Wikidata`, `Schema.org`, `SNOMED CT`, `FIBO`, `W3C DPV`, `SHACL`)* · [`neurosymbolic-ai/symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) *(`57` engines)* · [`neurosymbolic-ai/frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures) · [`neurosymbolic-ai/reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks) · [`neurosymbolic-ai/mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security) · [`world-ai-observatory/cpu-and-npu-edge-ai`](https://github.com/world-ai-observatory/cpu-and-npu-edge-ai)

---

## Pillar 1. Bidirectional Span, Schema, Event & Relation Encoders (`7` Systems — [GLiNER Dossier](span-and-relation-models/gliner-ecosystem.md) · [`INT8` JSON-LD Dossier](span-and-relation-models/gliner-neuro-symbolic-extractor.md) · [`NuExtract`/`GoLLIE`/`spaCy` Dossier](span-and-relation-models/nuextract-gollie-and-span-extractors.md))

| Symbolizer / System | Symbolic Output | Passes / Scaling | CPU / Hardware Profile | Origin & License |
| :--- | :--- | :--- | :--- | :--- |
| **[GLiNER (urchade/GLiNER — Zaratiana et al.)](https://github.com/urchade/GLiNER)** | Zero-shot entity spans via exact UTF-8 character-offset slicing (0% substring mutation) | `O(1) single bidirectional encoder pass` | 35–95 ms/doc CPU (240 MB–1.8 GB) | LIPN Sorbonne Paris Nord (France) · `Apache-2.0` |
| **[ypipe/gliner-neuro-symbolic-extractor](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)** | Maps raw prose onto Schema.org JSON-LD classes, directional relations & quantitative dosages/units | `O(1) mixed-precision INT8 ONNX pass` | 22.0 ms/doc base (283 MB) / 54.7 ms large (655 MB) · Python & Java 17+ | iunera (Germany) · `Apache-2.0` |
| **[GLiNER2 (Fastino AI)](https://github.com/fastino-ai/GLiNER2)** | Entities, multi-label classifications & RegexValidator NFA-checked hierarchical JSON | `O(1) encoder + O(1) NFA regex check` | 25–80 ms/doc CPU | Fastino AI (United States) · `Apache-2.0` |
| **[NuExtract (NuExtract-1.5)](https://huggingface.co/numind/NuExtract-1.5)** | Zero-shot template-conditioned hierarchical JSON grounded verbatim in long documents | `O(N_out) compact SLM (0.5B–3.8B)` | 120–600 ms CPU/GPU (0.5B–3.8B quantized) | NuMind (France / United States) · `MIT` |
| **[GoLLIE & UniversalNER](https://github.com/HiTZ-zentroa/GoLLIE)** | Python-dataclass & annotation-guideline-conditioned zero-shot entities, events & n-ary arguments | `O(N_out) code-schema decoder` | GPU recommended (7B+ guideline models) | HiTZ Basque Center (Spain) & USC (USA) · `Apache-2.0` |
| **[PURE & PL-Marker](https://github.com/thunlp/PL-Marker)** | Packed-levitated-marker bidirectional entity boundaries & typed (head, relation, tail) pairs | `O(1) encoder + packed span-pair pass` | 20–90 ms GPU / 110–300 ms CPU | Princeton NLP (USA) & Tsinghua NLP (China) · `MIT` |
| **[spaCy (EntityRuler + SpanCat + DependencyMatcher)](https://github.com/explosion/spaCy)** | Deterministic Aho-Corasick/regex gazetteer spans, Universal Dependencies syntax trees & SpanCat spans | `O(L) Cython pipeline` | 1–15 ms/doc CPU (<200 MB RAM) | Explosion AI (Berlin, Germany) · `MIT` |

---

## Pillar 2. Ontology Disambiguation, Entity Linkers & Triplet Transducers (`5` Systems — [Entity Linkers Dossier](span-and-relation-models/ontology-linkers-sapbert-blink-genre.md) · [KnowGL/REBEL Dossier](span-and-relation-models/knowgl-and-rebel-triplet-extractors.md))

| Symbolizer / System | Symbolic Output | Passes / Scaling | CPU / Hardware Profile | Origin & License |
| :--- | :--- | :--- | :--- | :--- |
| **[SapBERT (Cambridge LTL)](https://github.com/cambridgeltl/SapBERT)** | Canonical SNOMED CT, UMLS (4M+ CUIs), MeSH & RxNorm biomedical concept IRIs | `O(1) bi-encoder + FAISS ANN lookup` | 5–25 ms/span CPU/GPU with cached index | University of Cambridge (United Kingdom) · `MIT` |
| **[BLINK (Meta AI)](https://github.com/facebookresearch/BLINK)** | Disambiguated Wikipedia & Wikidata Q-IDs across 5.9M+ encyclopedic entities | `Dense bi-encoder top-k + cross-encoder rerank` | 15–80 ms/query GPU (cached entity vectors) | Meta AI Research (UK / United States) · `MIT` |
| **[GENRE & mGENRE](https://github.com/facebookresearch/GENRE)** | Prefix-trie-constrained canonical Wikidata/Wikipedia entity IDs across 100+ languages (0 invented IDs) | `O(N_title) trie-masked BART beam search` | 30–140 ms/span GPU/CPU | Univ. of Amsterdam (Netherlands) & Meta AI (UK) · `MIT` |
| **[ReFinED (Amazon Science)](https://github.com/amazon-science/ReFinED)** | Single-pass joint mention detection, fine-grained Wikidata typing & entity linking over 30M+ Wikidata items | `O(1) single forward pass for all mentions in doc` | 10–40 ms/doc GPU / fast CPU (~60x faster than cross-encoders) | Amazon Science (Cambridge, United Kingdom) · `Apache-2.0` |
| **[KnowGL (IBM Research) & REBEL (Babelscape)](https://huggingface.co/ibm/knowgl-large)** | Linearized (subject, relation, object) triples + Wikidata ABox/TBox ontology types | `O(N_out) BART-large beam search` | 120–450 ms/sent GPU | IBM Research (USA) & Sapienza Univ. / Babelscape (Italy) · `Apache-2.0 / CC-BY-SA-4.0` |

---

## Pillar 3. Document Layout, Table, Formula & Chemical Diagram Symbolizers (`6` Systems — [Layout/Formula/Chem Dossier](document-and-tabular/docling-and-layout-symbolizers.md) · [TAGOP Dossier](document-and-tabular/tagop-tabular-span-symbolizer.md))

| Symbolizer / System | Symbolic Output | Passes / Scaling | CPU / Hardware Profile | Origin & License |
| :--- | :--- | :--- | :--- | :--- |
| **[IBM Docling (DocLayNet + TableFormer)](https://github.com/DS4SD/docling)** | Typed DoclingDocument JSON AST with exact (row, col, span, bbox) table coordinates | `RT-DETR layout + TableFormer grid pass` | Fast ONNX CPU / Laptop Ready | IBM Research Zurich (Switzerland) · `MIT` |
| **[PaddleOCR (PP-StructureV3)](https://github.com/PaddlePaddle/PaddleOCR)** | Bounding-box OCR tokens, HTML/Markdown table cell trees & key-value regions (80+ languages) | `DBNet + SVTR + SLANet table structure` | Edge CPU / ONNX / ARM (<500 MB) | PaddlePaddle Team (China) · `Apache-2.0` |
| **[Surya & Marker (Datalab)](https://github.com/datalab-to/surya)** | 90+-language line bboxes, reading-order DAGs, structured tables & inline LaTeX equations | `Vision encoder segmentation + reading-order head` | Consumer GPU or multi-core CPU | Datalab (United States) · `GPL-3.0 / Commercial` |
| **[Nougat & LaTeX-OCR (pix2tex)](https://github.com/facebookresearch/nougat)** | Transduces scientific PDFs & formula crops into parseable LaTeX / MathML symbolic equations | `Swin/ViT visual encoder + mathematical token decoder` | 40–250 ms/formula CPU/GPU (~100–350M params) | Meta AI (France / Germany) · `MIT` |
| **[MolScribe & DECIMER (Chemical Diagram OCR)](https://github.com/thomas0809/MolScribe)** | Converts 2D chemical structure drawings into canonical SMILES, InChI & RDKit atom-bond graphs | `Swin Transformer + atom/bond graph predictor` | 50–180 ms/molecule GPU/CPU | MIT CSAIL (USA) & Univ. of Jena (Germany) · `MIT` |
| **[TAGOP (TAT-QA) & TAPEX](https://github.com/NExTplusplus/TAT-QA)** | IOB2 table-cell/prose operand spans + unit scale + deterministic symbolic math operator routing | `O(1) RoBERTa pass + O(K) host math` | 15–35 ms GPU / 90–220 ms CPU | National Univ. of Singapore (Singapore) & MSR · `MIT` |

---

## Pillar 4. Multimodal Vision, Scene-Graph, Speech & Scientific Equation Symbolizers (`4` Systems — [Multimodal & PySR Dossier](multimodal-and-scientific/vision-speech-and-scientific-symbolizers.md))

| Symbolizer / System | Symbolic Output | Passes / Scaling | CPU / Hardware Profile | Origin & License |
| :--- | :--- | :--- | :--- | :--- |
| **[Grounding DINO & OWLv2](https://github.com/IDEA-Research/GroundingDINO)** | Open-vocabulary visual object detections grounded as typed (label, score, [x1,y1,x2,y2]) spatial facts | `Dual image-text transformer cross-modality fusion` | 45–120 ms/image GPU (ONNX/TensorRT exportable) | IDEA Research (China) & Google Research Zurich (Switzerland) · `Apache-2.0` |
| **[RelTR (Single-Stage Visual Scene-Graph Generator)](https://github.com/yrcong/RelTR)** | Visual (subject_bbox, spatial_or_action_predicate, object_bbox) directed scene-graph triples | `O(1) coupled subject-object query decoder` | 35–90 ms/image GPU / 300 ms CPU | Leibniz University Hannover (Germany) · `MIT` |
| **[PySR (Symbolic Regression Engine)](https://github.com/astroautomata/PySR)** | Distills raw numeric sensor/physics arrays (X, y) into closed-form analytic SymPy equations | `Multi-population evolutionary search + BFGS constant optimization` | Multi-core Julia/Python CPU native (zero GPU required) | University of Cambridge (UK) & Princeton (USA) · `Apache-2.0` |
| **[WhisperX (Phoneme-Aligned Diarized Speech Symbolizer)](https://github.com/m-bain/whisperX)** | Millisecond-accurate (speaker_id, t_start, t_end, word) event tuples from raw audio waveforms | `Batched Whisper + Wav2Vec2 forced phoneme alignment + pyannote diarization` | 70x real-time GPU / CTranslate2 INT8 CPU support | University of Oxford VGG (United Kingdom) · `BSD-4-Clause` |

---

## Pillar 5. Semantic Parsers (`NL-to-Logic`), Deterministic `PCFGs` & Grammar Decoders (`5` Systems — [Semantic Parsers & Duckling Dossier](semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md) · [FSM/CFG Decoders Dossier](semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md))

| Symbolizer / System | Symbolic Output | Passes / Scaling | CPU / Hardware Profile | Origin & License |
| :--- | :--- | :--- | :--- | :--- |
| **[LINC & CodeT5 / FOLIO NL-to-FOL Parsers](https://github.com/benlipkin/linc)** | First-Order Logic formulas, Horn clauses & S-expressions verified by Prover9 / Z3 / Datalog | `NL-to-FOL semantic parser + strict arity/grounding gate` | 30–180 ms/rule (CodeT5) / LLM-backed (LINC) | MIT CSAIL & Yale LILY (United States) · `MIT / CC-BY-SA-4.0` |
| **[AMR & CCG/DRT Semantic Parsers (amrlib & Boxer)](https://github.com/bjascob/amrlib)** | Rooted Abstract Meaning Representation (AMR) & neo-Davidsonian event DAGs compiling to FOL | `T5/BART graph linearization or CCG supertagging` | 40–160 ms/sentence GPU/CPU | Univ. of Groningen (Netherlands) & Open Source (USA) · `MIT` |
| **[Meta Duckling (Deterministic Temporal & Unit PCFG)](https://github.com/meta/duckling)** | Parses messy NL dates ('next Tue at 3pm'), durations, currencies & temperatures into ISO-8601 & SI units | `O(L^3) probabilistic Context-Free Grammar (Haskell)` | <1–5 ms/utterance CPU (zero neural weights / zero GPU) | Meta / Wit.ai (France / United States) · `BSD-3-Clause` |
| **[Outlines & XGrammar](https://github.com/dottxt-ai/outlines)** | 100% grammar-valid JSON, Regex, Pydantic, SQL, Datalog, or SMT-LIB2 parse trees | `O(1) <10–40 us/token pre-compiled FSM / PDA bitmask` | Near-zero overhead over local or server LLMs | .txt / Dottxt (France/USA) & CMU MLC (USA) · `Apache-2.0` |
| **[llguidance & llama.cpp GBNF](https://github.com/guidance-ai/llguidance)** | Sub-token regex-derivative & Earley/GBNF CFG constrained AST generation on CPU or cloud | `~50 us/token Rust derivative slicer / C++ pushdown stack` | Zero-dependency C++/Rust on commodity CPUs | Microsoft Research (USA/Switzerland) & ggml.ai (Bulgaria) · `MIT` |

---

## Complete Directory of `10` Technical Dossiers & Visual Diagrams

- **`span-and-relation-models/`:**
  - [`gliner-ecosystem.md`](span-and-relation-models/gliner-ecosystem.md) — `urchade/GLiNER`, `GLiNER2` & `INT8 ONNX` architecture ([diagram](images/gliner-ecosystem-architecture.png))
  - [`gliner-neuro-symbolic-extractor.md`](span-and-relation-models/gliner-neuro-symbolic-extractor.md) — `22.0 ms/doc` CPU `Schema.org` `JSON-LD` & quantitative unit grounding
  - [`nuextract-gollie-and-span-extractors.md`](span-and-relation-models/nuextract-gollie-and-span-extractors.md) — `NuExtract-1.5`, `GoLLIE`, `PL-Marker`/`PURE` & `spaCy` `EntityRuler`
  - [`ontology-linkers-sapbert-blink-genre.md`](span-and-relation-models/ontology-linkers-sapbert-blink-genre.md) — `SapBERT`, `Amazon ReFinED` (`30M+` `Wikidata`), `BLINK` & `GENRE`
  - [`knowgl-and-rebel-triplet-extractors.md`](span-and-relation-models/knowgl-and-rebel-triplet-extractors.md) — `IBM KnowGL` & `Babelscape REBEL` ([diagram](images/knowgl-minerva-kg-walk.png))
- **`document-and-tabular/`:**
  - [`docling-and-layout-symbolizers.md`](document-and-tabular/docling-and-layout-symbolizers.md) — `IBM Docling`, `PaddleOCR`, `Surya`/`Marker`, `Nougat`/`LaTeX-OCR` & `MolScribe`/`DECIMER`
  - [`tagop-tabular-span-symbolizer.md`](document-and-tabular/tagop-tabular-span-symbolizer.md) — `TAGOP` (`TAT-QA`) & `TAPEX` ([diagram](images/tagop-tatqa-operator-pipeline.png))
- **`multimodal-and-scientific/`:**
  - [`vision-speech-and-scientific-symbolizers.md`](multimodal-and-scientific/vision-speech-and-scientific-symbolizers.md) — `Grounding DINO`, `RelTR` scene graphs, `PySR` symbolic regression & `WhisperX`
- **`semantic-parsers-and-grammars/`:**
  - [`nl-to-fol-datalog-and-sparql-parsers.md`](semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md) — `MIT LINC`, `CodeT5`/`FOLIO`, `amrlib`/`Boxer` & `Meta Duckling`
  - [`fsm-and-cfg-constrained-decoders.md`](semantic-parsers-and-grammars/fsm-and-cfg-constrained-decoders.md) — `Outlines`, `XGrammar`, `llguidance` & `llama.cpp GBNF`
- **Code & Dataset:** [`examples/symbolizer_offset_and_jsonld_demo.py`](examples/symbolizer_offset_and_jsonld_demo.py) · [`data/symbolizers-comparison.csv`](data/symbolizers-comparison.csv) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CITATION.cff`](CITATION.cff) · [`LICENSE`](LICENSE)

---

## Selected Academic & Systems Literature on Neural-to-Symbolic Grounding

- **[Zaratiana, U. et al. (NAACL 2024, arXiv:2311.08526) — GLiNER: Generalist Model for NER Using Bidirectional Transformer](https://arxiv.org/abs/2311.08526)** — O(1)-pass character-offset span scoring avoiding autoregressive token hallucination.
- **[Auer, C. et al. (IBM Research Zurich, arXiv:2408.09869) — Docling Technical Report](https://arxiv.org/abs/2408.09869)** — Coordinate-preserving document layout (RT-DETR) and TableFormer cell-grid symbolization on CPU.
- **[Olausson, T. et al. (MIT CSAIL, EMNLP 2023, arXiv:2310.15164) — LINC: A Neurosymbolic Approach for Logical Reasoning](https://arxiv.org/abs/2310.15164)** — Combining neural NL-to-FOL semantic parsing with external automated theorem provers.
- **[Willard, B. & Louf, R. (arXiv:2307.09702) — Efficient Guided Generation for LLMs (Outlines FSM)](https://arxiv.org/abs/2307.09702)** — Pre-compiled finite-state automaton logit masks guaranteeing 100% grammar-valid structured output.
- **[INT8 ONNX Span & Relation Grounding into Schema.org JSON-LD (Java & Python)](https://www.iunera.com/kraken/neuro-symbolic-ai/gliner-neuro-symbolic-extractor-int8-onnx-schema-org-json-ld-java-python/)** — Engineering walkthrough of 22 ms/doc CPU entity-relation extraction mapped directly onto typed JSON-LD graphs.
- **[Symbolic Speculative Decoding & Bidirectional Neuro-Symbolic Harnesses](https://www.iunera.com/kraken/neuro-symbolic-ai/agi-is-a-neuro-symbolic-harness-symbolic-speculative-decoding/)** — Coupling fast neural symbolizers and grammar masks with downstream solver feedback loops.
- **[End-to-End Local Symbolizer-to-Verification Runtime Reference (YPipe)](https://ypipe.com/)** — Local-first JVM + native neuro-symbolic runtime pairing in-process INT8 ONNX symbolizers with formal workflow verification.
