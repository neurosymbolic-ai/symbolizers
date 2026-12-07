# Multimodal Vision, Scene-Graph, Speech & Scientific Equation Symbolizers (`Grounding DINO`, `RelTR`, `PySR`, `WhisperX`)

[← `AI Symbolizers` Master README](../README.md) · [📊 `27`-Symbolizer CSV](../data/symbolizers-comparison.csv) · [🧭 `Ontologies & Wikidata`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic AI Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Symbol grounding extends far beyond text and PDFs: robotics, autonomous inspection, scientific discovery, and regulated voice compliance require transducing **raw camera frames, audio waveforms, and continuous sensor streams** into discrete predicates, temporal event logs, and closed-form mathematical equations.

---

## 1. Verified Multimodal & Scientific Symbolizers

| Symbolizer | Origin & Steward | Modality Transduction | Symbolic Output Fed to Downstream Engines | License |
| :--- | :--- | :--- | :--- | :--- |
| **[Grounding DINO](https://github.com/IDEA-Research/GroundingDINO)** *(ECCV 2024)* & **OWLv2** | IDEA Research ([🇨🇳 China](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/cn-china.md)) & Google Research Zurich ([🇨🇭 Switzerland](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/ch-switzerland.md)) | Raw RGB Image + Ontology Prompts → Spatial Bounding Boxes | Grounded atoms `detected(obj_id, class, conf, x1, y1, x2, y2)` feeding qualitative spatial logic (`StepGame`), [`Scallop`](https://github.com/scallop-lang/scallop), or [`PyReason`](https://github.com/lab-v2/pyreason) | `Apache-2.0` |
| **[RelTR](https://github.com/yrcong/RelTR)** *(TPAMI 2023)* | Leibniz University Hannover ([🇩🇪 Germany](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/de-germany.md) — Yuren Cong, Bodo Rosenhahn) | Raw Image → Single-Stage **Visual Scene Graph** | Directed visual triples `(worker_1, not_wearing, helmet_0)` or `(forklift_2, inside_zone, hazard_bay)` for real-time OSHA/safety rule engines (`Drools` / `Datalog`) | `MIT` |
| **[PySR](https://github.com/astroautomata/PySR)** | Univ. of Cambridge ([🇬🇧 UK](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md)) & Princeton ([🇺🇸 USA](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/us-united-states.md) — Miles Cranmer) | Numeric Sensor / Physics Arrays $(X, y)$ → **Analytic Symbolic Equation** | Closed-form **`SymPy` / LaTeX mathematical ASTs** (e.g., $F = \frac{G m_1 m_2}{r^2}$) discoverable from raw telemetry and verifiable in `Z3` or `Lean 4` | `Apache-2.0` |
| **[WhisperX](https://github.com/m-bain/whisperX)** *(Interspeech 2023)* | University of Oxford VGG ([🇬🇧 UK](https://github.com/world-ai-observatory/global-ai-nations-scorecard/blob/main/countries/uk-united-kingdom.md) — Max Bain, Andrew Zisserman) | Raw Multi-Speaker Audio → Phoneme-Aligned Word & Speaker Events | Millisecond-accurate `(speaker_id, t_start_ms, t_end_ms, word)` tuples enabling temporal compliance & SLA verification over call-center or cockpit recordings | `BSD-4-Clause` |

---

## 2. Example Neuro-Symbolic Loop: Visual Scene Graph → Datalog Safety Interlock

```prolog
% Ground facts emitted at 25 FPS by Grounding DINO / RelTR on camera frame #4012:
object("w1", "worker").
bbox_overlap("w1", "zone_cnc_active").
missing_ppe("w1", "safety_goggles").

% Deterministic Datalog / CLP safety rule (0% prompt-jailbreak surface):
halt_spindle("zone_cnc_active") :-
    object(W, "worker"),
    bbox_overlap(W, "zone_cnc_active"),
    missing_ppe(W, _).
```

## Primary References
- Shilong Liu et al., *"Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection"*, ECCV 2024: https://arxiv.org/abs/2303.05499
- Yuren Cong, Michael Ying Yang, Bodo Rosenhahn, *"RelTR: Relation Transformer for Scene Graph Generation"*, *IEEE TPAMI* 2023: https://arxiv.org/abs/2201.11460
- Miles Cranmer, *"Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl"*, 2023: https://arxiv.org/abs/2305.01582
- Max Bain, Jaesung Huh, Tengda Han, Andrew Zisserman, *"WhisperX: Time-Accurate Speech Transcription of Long-Form Audio"*, Interspeech 2023: https://arxiv.org/abs/2303.00747
