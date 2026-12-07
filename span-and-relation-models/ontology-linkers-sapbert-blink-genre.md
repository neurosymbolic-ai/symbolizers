# Ontology & Entity Disambiguation Symbolizers: `SapBERT`, `ReFinED`, `BLINK`, and `GENRE`

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Extracting a surface span such as `"MS"` or `"Metformin"` is only half of symbol grounding: a downstream **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`OWL 2 EL`, `Datalog`, `SPARQL`) needs the **canonical ontology IRI or `Wikidata` Q-ID** (disambiguating *Multiple Sclerosis* `SNOMED:24700007` vs. *Mitral Stenosis* `SNOMED:79619009` vs. *Morgan Stanley* `Q206214`; see [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)).

---

## Flagship Peer-Reviewed Entity & Ontology Linkers

| Model / System | Origin & Steward | Architecture | Target Ontologies | Key Mechanism & Speed | License |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[SapBERT](https://github.com/cambridgeltl/SapBERT)** *(NAACL 2021)* | Univ. of Cambridge LTL ([🇬🇧 UK](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)) | Metric-learning `PubMedBERT` bi-encoder (`UMLS` synonym self-alignment) | **SNOMED CT**, **UMLS** (`4M+` CUIs), **MeSH**, **RxNorm** | Pre-indexes ontology vectors once; resolves biomedical spans via millisecond `FAISS` cosine lookup | `MIT` |
| **[ReFinED](https://github.com/amazon-science/ReFinED)** *(NAACL 2022)* | Amazon Science Cambridge ([🇬🇧 UK](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)) | Single-pass mention detection + fine-grained entity typing + dense description dot-product | **Wikidata** (`30M+` entities) & Custom Catalogs | Disambiguates **every mention in a document in one forward pass** (`~60×` faster than per-mention cross-encoders) | `Apache-2.0` |
| **[BLINK](https://github.com/facebookresearch/BLINK)** *(EMNLP 2020)* | Meta AI Research ([🇬🇧 UK](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md) / [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Two-stage Bi-Encoder candidate retrieval + Cross-Encoder reranker | **Wikipedia** / **Wikidata** (`5.9M+` entities) | Dense bi-encoder fetches top-$k$ candidates; cross-encoder attends jointly over context + entity description | `MIT` |
| **[GENRE & mGENRE](https://github.com/facebookresearch/GENRE)** *(ICLR 2021)* | Univ. of Amsterdam ([🇳🇱 NL](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md)) & Meta AI | Prefix-Tree (`Trie`) Constrained Autoregressive `BART` (`100+` languages) | **Wikidata** / Registered Entity Catalogs | Constrains beam search with a pre-built entity-title prefix trie so `0` unregistered IDs can ever be emitted | `MIT` |

## Primary References
- Fangyu Liu et al., *"Self-Alignment Pretraining for Biomedical Entity Representations"* (`SapBERT`), NAACL 2021: https://arxiv.org/abs/2010.11784
- Tom Ayoola et al., *"ReFinED: An Efficient Zero-shot-capable Approach to End-to-End Entity Linking"*, NAACL 2022: https://arxiv.org/abs/2207.04108
- Ledell Wu et al., *"Scalable Zero-shot Entity Linking with Dense Entity Retrieval"* (`BLINK`), EMNLP 2020: https://arxiv.org/abs/1911.03814
- Nicola De Cao et al., *"Autoregressive Entity Retrieval"* (`GENRE`), ICLR 2021: https://arxiv.org/abs/2010.00904
