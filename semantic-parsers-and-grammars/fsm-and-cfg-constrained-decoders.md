# FSM & CFG Constrained Decoders: `Outlines`, `XGrammar`, `llguidance`, and `llama.cpp GBNF`

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

When a generative language model acts as a symbolizer emitting structured ASTs, `SMT-LIB2`, `Datalog`, `SPARQL`, or typed `JSON`, unconstrained sampling can emit malformed syntax. **Grammar-Constrained Decoders** pre-compile regular expressions (`FSM`) or context-free grammars (`CFG` / `EBNF`) into token-level logit masks—forcing $-\infty$ onto any token that cannot continue a valid parse prefix.

---

## 1. Comparison of Grammar-Constrained Symbolizer Engines

| Engine | Origin & Steward | Formalism | Per-Token Mask Overhead | Key Architectural Mechanism | License & Repo |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **[Outlines (`dottxt`)](https://github.com/dottxt-ai/outlines)** | `.txt` / Dottxt ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md) / [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Deterministic `FSM` + `Pydantic` JSON + `Lark` `CFG` | $O(1)$ (`< 50 us`) | Pre-indexes the entire tokenizer vocabulary against deterministic finite-automaton states once ahead of time | `Apache-2.0` (`dottxt-ai/outlines`) |
| **[XGrammar (`MLC`)](https://github.com/mlc-ai/xgrammar)** | CMU Catalyst / MLC ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Pushdown Automaton (`PDA`) + adaptive token bitmask cache | `< 10–40 us` in C++ | Partitions vocabulary into context-independent precomputed bitmasks vs. tiny stack-dependent boundary sets (`vLLM` / `SGLang` native) | `Apache-2.0` (`mlc-ai/xgrammar`) |
| **[`llguidance` (`Guidance`)](https://github.com/guidance-ai/llguidance)** | Microsoft Research ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) / [🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md)) | Rust regex-derivatives + Earley `CFG` lexer slicer | `~50 us/token` | Sub-token byte-level slicing + derivative automata powering high-throughput cloud & local structured outputs | `MIT` (`guidance-ai/llguidance`) |
| **[`llama.cpp GBNF`](https://github.com/ggml-org/llama.cpp)** | ggml.ai ([🇪🇺 Bulgaria / EU](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/eu27-european-union-eu27.md)) | `GGML` Backus-Naur Form (`GBNF`) pushdown stacks | Sub-millisecond CPU | Zero-dependency C++ grammar masks executing natively inside quantized local CPU/NPU `GGUF` inference | `MIT` (`ggml-org/llama.cpp`) |

---

## 2. Crucial Boundary: Syntactic Validity ≠ Semantic Truth

Constrained decoding is a **syntactic symbolizer**, not a semantic verifier:
- An `FSM`/`CFG` mask guarantees `100%` well-formed `JSON` or `SMT-LIB2` syntax (`{"drug": "Metformin", "dose_mg": 9000}` parses cleanly!).
- Proving whether `9000 mg` violates renal or posology invariants requires passing the symbolized structure into a downstream **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Z3`, `Datalog`, `SHACL`, or `Drools`).

## Primary References
- Brandon T. Willard, Rémi Louf, *"Efficient Guided Generation for Large Language Models"*, 2023: https://arxiv.org/abs/2307.09702 (`dottxt-ai/outlines`)
- Yixin Dong et al., *"XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models"*, 2024: https://arxiv.org/abs/2411.15100
