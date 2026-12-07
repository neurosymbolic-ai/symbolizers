# Document Layout, Table, Mathematical Formula & Chemical Diagram Symbolizers

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Downstream symbolic solvers (`Datalog`, `Z3`, `SymPy`, `Lean 4`, `RDKit`, `SHACL`) fail immediately when multi-column PDFs, merged table headers, mathematical equations, or 2D chemical structure drawings are flattened by naive text splitters. **Visual Document & Scientific Diagram Symbolizers** convert pixels and PDFs into coordinate-preserving ASTs, `LaTeX` equations, and `SMILES` molecular graphs.

---

## 1. Verified Open-Source Document, Formula & Chemical Symbolizers

| Symbolizer | Origin & Steward | Backbone / Mechanism | Symbolic Output Representation | License |
| :--- | :--- | :--- | :--- | :--- |
| **[IBM Docling](https://github.com/DS4SD/docling)** | IBM Research Zurich ([🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md)) | `DocLayNet` (`RT-DETR` layout) + `TableFormer` cell-grid transformer (`ONNX` CPU ready) | Typed `DoclingDocument` JSON AST with exact `(row, col, span, bbox)` provenance | `MIT` |
| **[PaddleOCR (`PP-StructureV3`)](https://github.com/PaddlePaddle/PaddleOCR)** | PaddlePaddle ([🇨🇳 China](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/cn-china.md)) | `DBNet` text detection + `SVTR` recognition + `SLANet` table structure (`< 500 MB` ONNX/ARM/CPU) | Bounding-box tokens, `HTML`/Markdown table trees & key-value regions (`80+` languages) | `Apache-2.0` |
| **[Surya & Marker](https://github.com/datalab-to/surya)** | Datalab ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) | Vision-encoder layout segmentation + `90+`-language reading-order & inline math transducer | Structured Markdown/JSON tables, line bounding boxes & inline LaTeX blocks | `GPL-3.0 / Commercial` |
| **[Nougat](https://github.com/facebookresearch/nougat) & [LaTeX-OCR (`pix2tex`)](https://github.com/lukas-blecher/LaTeX-OCR)** | Meta AI ([🇫🇷 France](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/fr-france.md) / [🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)) | `Swin`/`ViT` visual encoder + mathematical token decoder | Parseable **`LaTeX` / `MathML` symbolic equations** ready for `SymPy`, `Mathematica`, or `SMT` translation | `MIT` |
| **[MolScribe](https://github.com/thomas0809/MolScribe) & [DECIMER](https://github.com/Kohulan/DECIMER-Image_Transformer)** | MIT CSAIL ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md)) & Univ. of Jena ([🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md)) | `Swin` image-to-graph atom/bond predictor (`MolScribe`) & ViT chemical transducer (`DECIMER`) | Canonical **`SMILES`**, **`InChI`**, and **`RDKit` `MolBlock` stereo-graphs** from patent/journal drawings (feeding [`AiZynthFinder`](https://github.com/MolecularAI/aizynthfinder) retrosynthesis!) | `MIT` |

---

## 2. Composing Layout & Scientific Symbolizers

1. **PDF Page Decomposition (`Docling` / `Surya`):** Segment pages into typed regions (`Table`, `TextParagraph`, `Formula`, `Figure`).
2. **Modality-Specific Grounding:** Route `Table` regions to `TableFormer` / [`TAGOP`](tagop-tabular-span-symbolizer.md), `Formula` crops to `LaTeX-OCR`, `Chemical` figures to `MolScribe`/`DECIMER`, and `TextParagraph` blocks to [`GLiNER` / `ypipe/gliner-neuro-symbolic-extractor`](../span-and-relation-models/gliner-neuro-symbolic-extractor.md).

## Primary References
- Christoph Auer et al. (IBM Research Zurich), *"Docling Technical Report"*, 2024: https://arxiv.org/abs/2408.09869
- Lukas Blecher et al., *"Nougat: Neural Optical Understanding for Academic Documents"*, 2023: https://arxiv.org/abs/2308.13418
- Yujie Qian et al. (MIT CSAIL), *"MolScribe: Robust Molecular Structure Recognition with Image-to-Graph Generation"*, *J. Chem. Inf. Model.* 2023: https://arxiv.org/abs/2205.14311
- Kohulan Rajan, Achim Zielesny, Christoph Steinbeck (Univ. of Jena), *"DECIMER.ai: An open platform for automated optical chemical structure identification"*, *Nature Communications* 2023.
