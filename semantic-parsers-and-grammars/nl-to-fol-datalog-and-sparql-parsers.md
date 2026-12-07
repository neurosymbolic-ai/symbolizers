# Semantic Parsers & Deterministic `PCFG` Grounders: `LINC`, `CodeT5/FOLIO`, `AMR/Boxer` & `Meta Duckling`

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

While span symbolizers (`GLiNER`) extract ground **facts (`ABox`)**, **Semantic Parsers** transduce natural-language rules, policies, and temporal/quantitative expressions (*"Every customer whose invoice is overdue by more than 30 days must be placed on credit hold"*) into executable **First-Order Logic (`FOL`), Horn clauses, `AMR` event graphs, `SPARQL`, `PDDL`, or `ISO-8601` structs**.

---

## 1. Verified Neural & Deterministic Semantic Parsers

| System | Origin & Steward | Architecture | Symbolic Output | License |
| :--- | :--- | :--- | :--- | :--- |
| **[LINC](https://github.com/benlipkin/linc)** *(EMNLP 2023)* | MIT CSAIL ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) — Theo Olausson, Benjamin Lipkin, Armando Solar-Lezama, Joshua Tenenbaum) | Neuro-symbolic NL-to-FOL semantic parser coupled directly to `Prover9` | Quantified First-Order Logic premises & goals ($\forall x\, (P(x) \to Q(x))$) | `MIT` |
| **`CodeT5` / `FOLIO` NL-to-FOL Miners** | Yale LILY ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) — Simeng Han et al., EMNLP 2024) | Compact `220M–770M` Seq2Seq models + deterministic arity & entity-boundary gates | Horn clauses, S-expressions & `FOLIO` FOL rules (`30–180 ms/rule` on CPU) | `CC-BY-SA-4.0 / Apache-2.0` |
| **[`amrlib`](https://github.com/bjascob/amrlib) & `C&C Boxer`** | Open Source ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) & Univ. of Groningen ([🇳🇱 NL](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/nl-netherlands.md) — Johan Bos) | `T5`/`BART` graph transducer (`amrlib`) & `CCG` → Discourse Representation Theory (`Boxer`) | Rooted **Abstract Meaning Representation (`AMR` `PropBank` DAGs)** & neo-Davidsonian FOL | `MIT` |
| **[Meta Duckling](https://github.com/meta/duckling)** | Meta / Wit.ai ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md) / [🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Pure deterministic **Probabilistic Context-Free Grammar (`PCFG`)** in Haskell (`50+` languages) | Exact `ISO-8601` timestamps/intervals, currencies, temperatures, distances & volumes in `< 1–5 ms` CPU (`0` neural weights!) | `BSD-3-Clause` |

---

## 2. Critical Symbolizer Hygiene Guardrails Against Neural Clause Corruption

Before admitting a neural semantic parser's rule into a [Symbolic AI Engine](https://github.com/neurosymbolic-ai/symbolic-ai-engines):
1. **Strict Predicate Arity Checking:** Binary status predicates (`has_status(Subject, StatusValue)`) must enforce exact arity `2` and reject action verbs or candidate tool names inside state-value slots.
2. **Whole-Word Boundary Entity Grounding (`\b<entity>\b`):** Candidate entities injected into parser prompts must match full words in the source sentence—never sub-tokens inside camelCase tool identifiers or multi-word conditional fragments (`"if the server"`).
3. **Closed-Vocabulary Ontology Gate:** Reject or quarantine any emitted predicate/constant absent from the registered [domain ontology](https://github.com/neurosymbolic-ai/ontologies-and-schemas).

## Primary References
- Theo X. Olausson et al., *"LINC: A Neurosymbolic Approach for Logical Reasoning by Combining Language Models with First-Order Logic Provers"*, EMNLP 2023: https://arxiv.org/abs/2310.15164
- Simeng Han et al., *"FOLIO: Natural Language Reasoning with First-Order Logic"*, EMNLP 2024: https://arxiv.org/abs/2209.00840
- Johan Bos, *"Wide-Coverage Semantic Analysis with Boxer"*, STEP 2008.
