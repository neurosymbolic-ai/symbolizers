# TAGOP & TAT-QA: Sequence-Tagged Tabular-Textual Span & Scale Symbolizer

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)


Hybrid tabular-textual question answering exposes a structural weakness in pure sequence-to-sequence models: reconciling a financial footnote with balance-sheet cells, applying a unit scale (`in millions`, `%`), and computing a ratio inside attention layers frequently produces plausible-looking numeric hallucinations. Introduced alongside the **TAT-QA** dataset (`16,552` questions over `2,757` real financial report contexts), **[TAGOP](https://aclanthology.org/2021.acl-long.254/)** ([Zhu et al., ACL 2021](https://arxiv.org/abs/2105.07624); [`NExTplusplus/TAT-QA`](https://github.com/NExTplusplus/TAT-QA)) established a clean neuro-symbolic baseline by decoupling `RoBERTa` token tagging from **ten deterministic symbolic operators**.

---

## Architectural Mechanics

`TAGOP` (*Tagging and Operator*) eliminates floating-point generation from neural weights through a two-stage pipeline:

1. **Joint Table-Text `RoBERTa` Sequence Tagging (`IOB2`):** Table cells and accompanying prose paragraphs are linearized into a single sequence. A `RoBERTa-large` encoder (`~355M` parameters) assigns inside–outside–beginning (`B-ANS`, `I-ANS`, `O`) tags to extract candidate evidence spans and numeric operands directly from character tokens.
2. **10-Class Symbolic Operator & Scale Routing:** From the pooled `[CLS]` representation, classification heads predict:
   * **Operator class ($10$ fixed primitives):** `Span-in-text`, `Cell-in-table`, `Spans`, `Sum`, `Count`, `Average`, `Multiplication`, `Division`, `Difference`, or `Change ratio` ($\frac{v_2 - v_1}{v_1}$).
   * **Operand ordering head:** Ranks extracted numbers $(v_1, v_2)$ for non-commutative operators (`Difference`, `Division`, `Change ratio`).
   * **Scale classifier ($5$ units):** `None`, `Thousand`, `Million`, `Billion`, or `Percent`.
3. **Deterministic Host Execution:** Python executes the selected arithmetic operator over parsed floats—lifting `TAT-QA` performance by `+11.1 F1` over prior extractive/generative baselines to `50.1% Exact Match (EM)` and `58.0% F1` (compared to `84.1% EM` / `90.8% F1` human expert ceiling).

![TAGOP fixed 10-operator RoBERTa pipeline compared with multi-step live SQL and symbolic financial verification](../images/tagop-tatqa-operator-pipeline.png)

---

## Reference `TAGOP` Symbolic Operator Executor

```python
from typing import Sequence

SCALE_FACTORS = {"none": 1.0, "thousand": 1e3, "million": 1e6, "billion": 1e9, "percent": 100.0}
BINARY_OPS = {
    "diff": lambda a, b: a - b,
    "div": lambda a, b: a / b,
    "change_ratio": lambda a, b: (a - b) / b,
}

def execute_tagop(op: str, spans: Sequence[str], nums: Sequence[float], scale: str = "none") -> float | str:
    """Deterministic Stage-2 operator execution decoupled from RoBERTa token logits."""
    if op == "span":
        return spans[0] if spans else ""
    if op == "count":
        return float(len(spans) or len(nums))
    if not nums:
        raise ValueError("Numeric operator invoked with empty operand list")
    if op == "sum":
        raw = sum(nums)
    elif op == "avg":
        raw = sum(nums) / len(nums)
    elif op in BINARY_OPS:
        raw = BINARY_OPS[op](nums[0], nums[1])
    else:
        raise ValueError(f"Unsupported operator: {op}")
    return round(raw * SCALE_FACTORS[scale], 4)
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | TAGOP (`RoBERTa-large` + 10 Operators) | Program-of-Thought / FinQA DSL Models | Live SQL + Symbolic Constraint Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 3 (`Neuro \| Symbolic`)** — neural sequence tagger & classifier feeding a fixed 10-operator symbolic calculator | **Type 3 (`Neuro \| Symbolic`)** — autoregressive multi-step DSL/Python program synthesis executed externally | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — parameterized read-only SQL execution + post-generation numeric verification |
| **Time / Compute Complexity** | $O(L^2)$ single `RoBERTa` pass ($L \le 512$) + $O(K)$ arithmetic over $K$ tagged cells | $O(L_{\text{in}}^2 + T_{\text{prog}} \cdot L)$ autoregressive program generation + $O(T_{\text{prog}})$ interpreter steps | $O(\log N)$ / $O(N)$ native relational engine aggregation (`SUM`, `GROUP BY`) + $O(\|R\|)$ covenant check |
| **Retraining / Weight-Update Cost** | Supervised training on `TAT-QA` (`16.5k` examples); adding an 11th operator or nested expression tree requires head redesign & retraining | Few-shot or SFT on `FinQA` / `ConvFinQA` program traces | **Zero-retrain**; arbitrary nested SQL aggregations and multi-step financial ratios declared at runtime |
| **CPU / GPU Hardware Footprint** | `~1.4 GB` (`RoBERTa-large` FP32) or `~400 MB` quantized; easily runnable on a single GPU or CPU | `4–16 GB` VRAM for `7B–14B` code-generating SLMs | Commodity CPU (`15–250 W`) pairing compact `800M–32B` models with native SQL/OLAP databases (`KnowledgePipes` / `Couplings`) |
| **Typical Inference Latency** | `15–35 ms` on GPU; `90–220 ms` on multi-core CPU per `(table, text, question)` tuple | `300–1,500 ms` per multi-step DSL program | `20–250 ms` database query + symbolic verification (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | Clean, fast academic baseline for single-step math over short static report snippets ($\le 512$ tokens); cannot express nested multi-operator formulas | Handles nested formulas like `(EBITDA - CapEx) / Interest` over static excerpts; still bound to context-window snippets | Optimal for live multi-table ledgers (PostgreSQL, MariaDB, ClickHouse, Druid) where exact aggregation belongs in the database engine |

---

## Engineering Trade-Offs & Limitations

* **Flat Single-Operator Expressivity Ceiling:** Because `TAGOP` selects exactly *one* operator from ten fixed classes per query, multi-step compositional formulas—such as computing a weighted average across segments before taking a year-over-year ratio—are structurally unrepresentable (`58.0% F1` vs. later program-synthesis architectures exceeding `75–85% F1`).
* **512-Token Truncation:** Flattening wide multi-year 10-K tables into `RoBERTa`'s `512`-token window drops distant rows and footnotes unless paired with upstream cell retrieval or native SQL projection.

## Primary References

* Fengbin Zhu, Wenqiang Lei, Youcheng Huang, Chao Wang, Shuo Zhang, Jiancheng Lv, Fuli Feng, Tat-Seng Chua, *"TAT-QA: A Question Answering Benchmark on a Hybrid of Tabular and Textual Content in Finance"*, ACL-IJCNLP 2021: https://arxiv.org/abs/2105.07624
* ACL Anthology Archival Paper (`2021.acl-long.254`): https://aclanthology.org/2021.acl-long.254/
* Official TAT-QA Dataset & TAGOP PyTorch Implementation: https://github.com/NExTplusplus/TAT-QA
