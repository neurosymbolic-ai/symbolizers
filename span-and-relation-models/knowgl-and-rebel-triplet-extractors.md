# KnowGL & REBEL: Sequence-to-Sequence `ABox/TBox` Triplet Symbolizers

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)


Constructing a typed symbolic knowledge graph (KG) from unstructured prose and traversing its edges via reinforcement learning represents a classic two-stage neuro-symbolic architecture. Pairing **[KnowGL](https://arxiv.org/abs/2210.13952)** (Rossiello et al., IBM Research, AAAI 2023; [`ibm/knowgl-large`](https://huggingface.co/ibm/knowgl-large)) with **[MINERVA](https://arxiv.org/abs/1711.05851)** (Das et al., UMass Amherst, ICLR 2018; [`shehzaadzd/MINERVA`](https://github.com/shehzaadzd/MINERVA)) separates knowledge base population from explainable multi-hop link prediction.

---

## Architectural Mechanics

### Stage 1: KnowGL Sequence-to-Sequence ABox/TBox Extraction
Traditional information extraction chains separate NER, entity linking, entity typing, and relation classification models—compounding error propagation at each boundary. `KnowGL` fine-tunes a `BART-large` encoder-decoder (`~406M` parameters) on REBEL-derived Wikidata supervision to emit linearized subject–relation–object triples enriched with surface mentions, canonical labels, and Wikidata ontology types in a single autoregressive sequence:

```text
[(subject mention # subject label # subject type) | relation label | (object mention # object label # object type)]
```

Multiple extracted facts per sentence are delimited by `$` and deterministically resolved to Wikidata entity Q-IDs, class Q-IDs (`TBox`), and property P-IDs (`ABox`).


### Complementary Seq2Seq Triplet Baseline: `REBEL` (`Babelscape/rebel-large`)
Prior to `KnowGL`'s joint Wikidata `TBox` type emission, **[REBEL](https://aclanthology.org/2021.findings-emnlp.204/)** ( Huguet Cabot & Navigli, EMNLP Findings 2021; [`Babelscape/rebel-large`](https://huggingface.co/Babelscape/rebel-large)) pioneered end-to-end `BART-large` linearization of `220+` relation types using compact `<triplet> subj <subj> obj <obj> rel` markers—remaining a widely deployed open-source baseline when ontology class typing (`TBox`) is handled downstream by `OWL` or `SHACL` reasoners.

### Stage 2: Downstream Walkers (`MINERVA`) Finite-Horizon MDP Path Traversal
Unlike black-box embedding scorers (`TransE`, `DistMult`, `ComplEx`) that score candidate triples without proof paths, `MINERVA` formulates query answering $(e_{\text{src}}, r_q, ?)$ over a directed graph $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ as a finite-horizon Markov Decision Process (MDP):

* **History-Conditioned LSTM Policy:** At step $t$, an LSTM encodes the sequence of visited entities and relations $h_t = \text{LSTM}(h_{t-1}, [r_{t-1}; e_t])$, while a two-layer MLP scores outgoing edges $(r', e') \in \mathcal{N}(e_t)$ conditioned on $[h_t; e_t; r_q]$, including a self-loop `NO_OP` action to halt early.
* **REINFORCE Training & Beam Search:** Trained via policy gradients with binary terminal reward $\mathbb{I}[e_T = e_{\text{ans}}]$ (no intermediate supervision), `MINERVA` executes beam search at test time over `FB15k-237`, `WN18RR`, and `NELL-995` to output explicit, human-auditable relational proof paths.

![Static BART triple generation and RL multi-hop graph walks contrasted with live relational and ontology verification](../images/knowgl-minerva-kg-walk.png)

---

## Reference Implementation Pattern

```python
import torch
import torch.nn as nn
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Stage 1: KnowGL joint ABox + TBox triple generation
tokenizer = AutoTokenizer.from_pretrained("ibm/knowgl-large")
knowgl = AutoModelForSeq2SeqLM.from_pretrained("ibm/knowgl-large")

sentence = "AstraZeneca acquired Alexion Pharmaceuticals in July 2021."
inputs = tokenizer(sentence, return_tensors="pt")
out_ids = knowgl.generate(**inputs, max_new_tokens=128, num_beams=4)
linearized_triples = tokenizer.batch_decode(out_ids, skip_special_tokens=True)[0]

# Stage 2: MINERVA-style history-conditioned RL step policy over KG adjacency
class MinervaStepPolicy(nn.Module):
    def __init__(self, dim: int):
        super().__init__()
        self.history_lstm = nn.LSTMCell(2 * dim, 2 * dim)
        self.policy_mlp = nn.Sequential(nn.Linear(4 * dim, dim), nn.ReLU(), nn.Linear(dim, dim))

    def step(self, h_c, prev_action_emb, curr_ent_emb, query_rel_emb, candidate_action_embs):
        h, c = self.history_lstm(prev_action_emb, h_c)
        ctx = self.policy_mlp(torch.cat([h, curr_ent_emb, query_rel_emb], dim=-1))
        logits = torch.matmul(candidate_action_embs, ctx.unsqueeze(-1)).squeeze(-1)
        return torch.softmax(logits, dim=-1), (h, c)
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | KnowGL (`ibm/knowgl-large`) | MINERVA (RL Graph Walker) | Live Relational & Ontology Runtime Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 3 (`Neuro \| Symbolic`)** — seq2seq neural transducer populating a symbolic Wikidata ABox/TBox | **Type 2 / Type 4 (`Symbolic[Neuro]`)** — neural policy navigating discrete symbolic graph edges | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — live SQL/ontology grounding + runtime precondition verification |
| **Time / Compute Complexity** | $O(L_{\text{in}}^2 + L_{\text{out}} \cdot B)$ beam-search autoregressive decoding per sentence | $O(B \cdot T \cdot \bar{d})$ at inference for beam width $B$, horizon $T$ (typically $3$), mean node degree $\bar{d}$ | $O(1)$ span extraction + indexed $O(\log N)$ live B-tree SQL / ontology lookup |
| **Retraining / Weight-Update Cost** | Frozen for Wikidata ontology; requires supervised BART fine-tuning for custom domain schemas | High variance REINFORCE training; requires retraining entity/relation embeddings when graph vocabulary mutates | **Zero-retrain**; queries live relational tables (`KnowledgePipes`) and updated ontologies directly |
| **CPU / GPU Hardware Footprint** | `~1.6 GB` FP32 (`~850 MB` FP16); GPU strongly preferred for corpus-scale batch extraction | `< 500 MB` model weights plus in-memory graph adjacency tensors; fast CPU/GPU evaluation | Standard CPU (`15–250 W`) running [`22.0 ms/doc` INT8 ONNX](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) + read-only SQL connectors |
| **Typical Inference Latency** | `120–450 ms/sentence` on GPU (`1–3 s` on CPU) under beam search | `2–15 ms/query` for $T=3$, beam width $B=50$ over in-memory adjacency lists | Sub-second end-to-end relational query + symbolic verification (`YPipe Manifold Engine`) |
| **Production Fit & Trade-offs** | Strong for offline encyclopedic KG construction aligned to Wikidata Q-IDs/P-IDs; sentence-scoped and prone to snapshot staleness | Strong for explainable multi-hop link prediction over static KGs; read-only, high-degree hub nodes degrade beam diversity | Optimal when facts mutate continuously in transactional SQL databases and require exact numeric aggregation or governed tool execution |

---

## Engineering Trade-Offs & Limitations

* **Snapshot Staleness vs. Transactional State:** Flattening operational databases into static RDF/Wikidata triples introduces batch-ETL lag. Moreover, random-walk RL policies cannot compute exact `SUM`, `AVG`, or range predicates over numeric columns.
* **Sparse Terminal Rewards & Hub Bottlenecks:** `MINERVA` trains with sparse `0/1` rewards at step $T$, introducing gradient variance on long horizons ($T > 3$) and suffering fan-out dilution when traversing super-hubs with thousands of outgoing edges.

## Primary References

* Gaetano Rossiello, Md Faisal Mahbub Chowdhury, Nandana Mihindukulasooriya, Owen Cornec, Alfio Gliozzo, *"KnowGL: Knowledge Generation and Linking from Text"*, AAAI 2023: https://arxiv.org/abs/2210.13952
* IBM Research `knowgl-large` Model Card & Weights: https://huggingface.co/ibm/knowgl-large
* Rajarshi Das, Shehzaad Dhuliawala, Manzil Zaheer, Luke Vilnis, Ishan Durugkar, Akshay Krishnamurthy, Alex Smola, Andrew McCallum, *"Go for a Walk and Arrive at the Answer: Reasoning Over Paths in Knowledge Bases using Reinforcement Learning"*, ICLR 2018: https://arxiv.org/abs/1711.05851
* MINERVA Reference Implementation: https://github.com/shehzaadzd/MINERVA
