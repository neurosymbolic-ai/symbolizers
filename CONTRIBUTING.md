# Contributing to `neurosymbolic-ai/symbolizers`

> 🤖 **Deep AI Research Synthesis — Pull Requests for Corrections & Additions Welcome!**
> This directory (`27` neural, grammatical, and multimodal symbolizers across `5` pillars) was compiled and cross-checked using **Deep AI Research** against primary papers and live GitHub/Hugging Face repositories. **Pull Requests for factual corrections, CPU/NPU latency benchmarks, or additional true symbolizers are warmly welcomed!**

## Scope Guardrail: What Qualifies as a Symbolizer?

1. **Unstructured / Sub-Symbolic Input → Discrete Symbolic Output:** A symbolizer transduces raw prose, PDFs, tables, scientific figures, images, audio waveforms, or numeric sensor series into discrete spans, `JSON-LD`/`RDF` triples, canonical ontology IRIs (`Wikidata`/`SNOMED`), `LaTeX`/`SMILES`/`SymPy` expressions, or formal logic clauses (`FOL`, `Datalog`, `AMR`, `ISO-8601`).
2. **Not Static Format Converters:** Purely deterministic markup-to-markup utilities (such as Markdown frontmatter-to-`JSON-LD` SEO formatters) belong in [`neurosymbolic-ai/ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas), not in this symbolizer catalog.
3. **MathJax Hygiene:** Never place `&` or `\&` inside Markdown `$...$` / `$$...$$` blocks (GitHub's Markdown parser unescapes `\&` to `&` before MathJax runs, causing `Misplaced '&'` errors—use `\text{ and }` instead).
