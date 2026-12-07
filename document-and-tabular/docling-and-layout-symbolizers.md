# Document, Layout & Table Symbolizers: `Docling`, `PaddleOCR`, and `Marker`

[← `AI Symbolizers` Master README](../README.md) · [📊 Comparison CSV](../data/symbolizers-comparison.csv) · [⚙️ Companion: `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Symbolic solvers (`Datalog`, `Z3`, `SQL`, `SHACL`) fail immediately when multi-column PDFs, merged financial table headers, or scanned engineering drawings are flattened by naive text splitters that scramble row–column coordinates. **Document & Layout Symbolizers** convert unstructured visual pages into deterministic hierarchical ASTs (`DoclingDocument` JSON, typed HTML/Markdown tables, bounding-box provenance, and LaTeX/MathML equations).

---

## Core Open-Source Layout Symbolizers

| Symbolizer | Backbone / Architecture | License | Hardware Profile | Symbolic Output Representation |
| :--- | :--- | :---: | :--- | :--- |
| **[IBM Docling](https://github.com/DS4SD/docling)** | `DocLayNet` (`RT-DETR` layout) + `TableFormer` cell-grid structure | MIT | Fast x86/ARM CPU (`ONNX`) or GPU | Typed `DoclingDocument` JSON AST with exact `(row, col, span, bbox)` coordinates |
| **[`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)** | Deterministic Markdown AST $\rightarrow$ `Schema.org` `JSON-LD` compiler (`@iunera/json-ld-markdown`) | Fair-Code / Open | Sub-millisecond Node.js / CLI (zero GPU) | Maps Markdown headers, lists & Q&A triggers onto `Schema.org` `JSON-LD` (`Article`, `FAQPage`, `SoftwareApplication`) |
| **[PaddleOCR (`PP-StructureV3`)](https://github.com/PaddlePaddle/PaddleOCR)** | Ultra-lightweight `DBNet` detection + `SVTR` recognition + SLANet table grid | Apache 2.0 | Edge CPU / ONNX / ARM / GPU (`< 500 MB`) | Bounding-box text tokens, `HTML` table trees, and key-value regions (`80+` languages) |
| **[Marker & Surya](https://github.com/VikParuchuri/marker)** | Vision-encoder layout segmentation + reading-order & equation transducer | GPL / Open Weights | Consumer GPU or multi-core CPU | Clean Markdown, structured tables, and inline symbolic LaTeX math |

---

## Composing Layout Symbolizers with Entity/Relation Symbolizers

A high-precision multi-stage ingestion pipeline pairs:
1. **`Docling` / `TableFormer`** (for PDFs/tables) and **[`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)** (for structural Markdown headings, lists, and FAQs $\rightarrow$ `Schema.org` `JSON-LD` containers) without generative LLM drift.
2. **[`GLiNER`](../span-and-relation-models/gliner-ecosystem.md) or [`ypipe/gliner-neuro-symbolic-extractor`](../span-and-relation-models/gliner-neuro-symbolic-extractor.md)** over unstructured prose paragraphs, cells, and footnotes—mapping inline free-text entities and relationships onto those exact same `Schema.org` `JSON-LD` classes and domain ontology predicates.

## Primary References
- Christoph Auer et al. (IBM Research Zurich), *"Docling Technical Report"*, 2024: https://arxiv.org/abs/2408.09869 (`DS4SD/docling`: https://github.com/DS4SD/docling)
- `DocLayNet` Dataset & `TableFormer` Structure Recognition: https://arxiv.org/abs/2206.01062
