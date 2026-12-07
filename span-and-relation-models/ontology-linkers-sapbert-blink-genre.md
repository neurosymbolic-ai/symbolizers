# Ontology & Entity Disambiguation Symbolizers: `SapBERT`, `BLINK`, and `GENRE`

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Extracting a surface span such as `"MS"` or `"Metformin"` is only half of symbol grounding: a downstream **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`OWL 2 EL`, `Datalog`, `SPARQL`) needs the **canonical ontology IRI or concept ID** (disambiguating *Multiple Sclerosis* `SNOMED:24700007` vs. *Mitral Stenosis* `SNOMED:79619009` vs. *Morgan Stanley* `Q206214`).

Peer-reviewed academic **Entity & Ontology Linking Symbolizers** resolve extracted mentions to canonical **UMLS**, **SNOMED CT**, **MeSH**, and **Wikidata** identifiers.

---

## Flagship Peer-Reviewed Ontology Linkers

| Model / System | Architecture | Target Ontologies | Key Mechanism | License / Repo |
| :--- | :--- | :--- | :--- | :--- |
| **[SapBERT](https://github.com/cambridgeltl/SapBERT)** *(Cambridge LTL, NAACL 2021)* | Metric-learning `PubMedBERT` bi-encoder (`UMLS` synonym self-alignment) | **SNOMED CT**, **UMLS** (`4M+` concepts), **MeSH**, **RxNorm** | Pre-indexes all ontology concept vectors once; resolves extracted biomedical spans via fast nearest-neighbor (`FAISS`) cosine lookup on CPU/GPU | MIT (`cambridgeltl/SapBERT`) |
| **[BLINK](https://github.com/facebookresearch/BLINK)** *(Meta AI, EMNLP 2020)* | Two-stage Bi-Encoder candidate retrieval + Cross-Encoder re-ranker | **Wikipedia** / **Wikidata** (`5.9M+` entities) | Dense bi-encoder retrieves top-$k$ entity descriptions in milliseconds; cross-encoder jointly attends over local sentence context + candidate definition | MIT (`facebookresearch/BLINK`) |
| **[GENRE](https://github.com/facebookresearch/GENRE)** *(De Cao et al., ICLR 2021)* | Prefix-Tree (`Trie`) Constrained Autoregressive `BART` | **Wikidata** / Custom Entity Catalogs | Constrains beam search with a pre-built entity-title prefix trie so the decoder can **only** emit valid registered ontology identifiers (`0` invented IDs) | MIT (`facebookresearch/GENRE`) |

## Primary References
- Fangyu Liu, Ehsan Shareghi, Zaiqiao Meng, Marco Basaldella, Nigel Collier, *"Self-Alignment Pretraining for Biomedical Entity Representations"* (`SapBERT`), NAACL 2021: https://arxiv.org/abs/2010.11784
- Ledell Wu, Fabio Petroni, Martin Josifoski, Sebastian Riedel, Luke Zettlemoyer, *"Scalable Zero-shot Entity Linking with Dense Entity Retrieval"* (`BLINK`), EMNLP 2020: https://arxiv.org/abs/1911.03814
- Nicola De Cao, Gautier Izacard, Sebastian Riedel, Fabio Petroni, *"Autoregressive Entity Retrieval"* (`GENRE`), ICLR 2021: https://arxiv.org/abs/2010.00904
