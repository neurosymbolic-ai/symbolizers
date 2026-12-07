# FSM & CFG Constrained Decoders: `Outlines`, `Guidance`, `XGrammar`, and `GBNF`

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

When a generative language model is used as a symbolizer to emit structured ASTs, `SMT-LIB2`, `Datalog`, or typed `JSON`, unconstrained token sampling occasionally emits invalid syntax. **Grammar-Constrained Decoders** pre-compile regular expressions (`FSM`) or context-free grammars (`CFG` / `EBNF`) into token-level logit masks—forcing `0` probability (`-inf` logit) onto any token that cannot lead to a valid parse tree.

---

## Comparison of Grammar-Constrained Symbolizer Engines

| Engine | Formalism | Per-Token Mask Overhead | Key Architectural Mechanism | Repository |
| :--- | :--- | :---: | :--- | :--- |
| **[Outlines (`dottxt`)](https://github.com/dottxt-ai/outlines)** | Regex Deterministic `FSM` + `Pydantic` JSON + `Lark` `CFG` | `$O(1)$` (`< 50 us` via pre-indexed vocabulary FSM table) | Compiles regex/JSON schemas into deterministic finite automata mapped over the tokenizer vocabulary once ahead of time | `dottxt-ai/outlines` |
| **[XGrammar (`MLC`)](https://github.com/mlc-ai/xgrammar)** | Pushdown Automaton (`PDA`) + context-independent token bitmask cache | `< 10–40 us` in C++ (`vLLM` / `SGLang` native) | Splits vocabulary into context-independent adaptive bitmasks vs. tiny stack-dependent boundary sets | `mlc-ai/xgrammar` |
| **[Guidance / `llguidance`](https://github.com/guidance-ai/llguidance)** | Rust derivatives-based regex + `CFG` earley/lexer slicer | `~50 us/token` | Sub-token byte-level slicing + fast Rust derivative automaton | `guidance-ai/llguidance` |
| **[`llama.cpp` `GBNF`](https://github.com/ggml-org/llama.cpp)** | `GGML` Backus-Naur Form (`GBNF`) pushdown stacks | Sub-millisecond on CPU | Zero-dependency C++ grammar masks directly inside local quantized `GGUF` inference | `ggml-org/llama.cpp` |

---

## Crucial Boundary: Syntactic Validity $
eq$ Semantic Truth

Constrained decoding is a **syntactic symbolizer**, not a semantic verifier:
- An `FSM`/`CFG` mask guarantees `100%` well-formed JSON or `SMT-LIB2` syntax (`{"drug": "Metformin", "dose_mg": 9000}` parses cleanly!).
- Proving whether `9000 mg` violates renal or posology invariants requires passing the symbolized structure into a downstream **[Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Z3`, `Datalog`, `SHACL`, or `Drools`).

## Primary References
- Brandon T. Willard, Rémi Louf, *"Efficient Guided Generation for Large Language Models"*, 2023: https://arxiv.org/abs/2307.09702 (`dottxt-ai/outlines`)
- Yixin Dong et al., *"XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models"*, 2024: https://arxiv.org/abs/2411.15100
