# Semantic Parsers: Translating Natural Language into `FOL`, `Datalog`, `SPARQL`, and `PDDL`

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

While span symbolizers (`GLiNER`) extract ground **facts (`ABox`)**, **Semantic Parsers** transduce natural-language rules, policies, and questions (*"If a server is overloaded, run hardware diagnostics"*) into executable **logical rules (`TBox` / Horn clauses / First-Order Logic / `SPARQL` / `PDDL`)**.

---

## Principal Neural-to-Logic Translation Patterns

1. **Encoder-Decoder Rule Miners (`CodeT5` / `BART` NL-to-FOL & S-Expressions):**
   - Compact sequence-to-sequence models (`220M–770M` parameters) fine-tuned on datasets such as **FOLIO** ([Han et al., EMNLP 2024](https://arxiv.org/abs/2209.00840)) or **LogicNLI** map canonicalized sentences + pre-grounded entity lists into typed S-expressions or Horn clauses:
     `implies(has_status(Server, overloaded), invoke_tool(run_diagnostics, Server))`
2. **Abstract Meaning Representation (`AMR` -> First-Order Logic):**
   - Parsers such as `AMRBART` and `Bos et al. Boxer` map English sentences into rooted, directed acyclic neo-Davidsonian event graphs (`PropBank` frames) that compile deterministically into First-Order Logic formulas.
3. **Ontology-Grounded `Text-to-SPARQL` & `Text-to-Datalog`:**
   - Resolves surface mentions via a bi-encoder ([`SapBERT` / `BLINK`](../span-and-relation-models/ontology-linkers-sapbert-blink-genre.md) / `S-BERT`) to valid ontology IRIs *before* decoding the query skeleton, guaranteeing that every emitted predicate exists in the target schema.

---

## Critical Symbolizer Guardrails Against Neural Clause Corruption

When training or prompting compact NL-to-logic parsers, three deterministic post-filters are essential before admitting a rule into a [Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines):
- **Strict Predicate Arity Checking:** Binary status predicates (`has_status(Subject, StatusValue)`) must enforce exact arity `2` and reject action verbs or tool identifiers inside state-value slots.
- **Word-Boundary Entity Grounding (`\b<entity>\b`):** Candidate entities injected into parser prompts must match whole word boundaries in the source text (never matching substrings inside camelCase tool names or extracting multi-word conditional clause fragments like `"if the server"` as entity symbols).
- **Closed-Vocabulary Grounding Gate:** Reject or flag any generated predicate/constant absent from the registered domain ontology + candidate symbol table.

## Primary References
- Simeng Han et al., *"FOLIO: Natural Language Reasoning with First-Order Logic"*, EMNLP 2024: https://arxiv.org/abs/2209.00840
- Laura Banarescu et al., *"Abstract Meaning Representation for Sembanking"*, LAW-VII / ACL 2013: https://aclanthology.org/W13-2322/
