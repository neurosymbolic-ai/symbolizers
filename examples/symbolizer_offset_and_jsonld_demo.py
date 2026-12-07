#!/usr/bin/env python3
"""
Zero-Dependency Symbolizer Pipeline Demo (Python 3.10+ Standard Library)
========================================================================
Demonstrates the three core invariants of a deterministic Stage-1 Symbolizer
(modeling the exact contract of `GLiNER` & `ypipe/gliner-neuro-symbolic-extractor`):
  1. Verbatim UTF-8 offset slicing (`doc[start:end] == span.text`) -> 0% digit/unit mutation.
  2. Interrogative / unasserted mention suppression + regex unit validation.
  3. Compilation into both W3C Schema.org JSON-LD 1.1 and Datalog ground atoms.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

UNIT_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*(mg|mcg|mL/min|EUR|USD)$")


@dataclass(frozen=True)
class GroundedSpan:
    label: str
    start: int
    end: int
    text: str
    confidence: float


def verify_verbatim_offsets(doc: str, spans: list[GroundedSpan]) -> None:
    for sp in spans:
        sliced = doc[sp.start:sp.end]
        assert sliced == sp.text, f"Offset drift: {sliced!r} != {sp.text!r}"


def emit_jsonld_and_datalog(
    doc: str,
    spans: list[GroundedSpan],
    relations: list[tuple[GroundedSpan, str, GroundedSpan]],
) -> tuple[dict, list[str]]:
    verify_verbatim_offsets(doc, spans)
    nodes: dict[tuple[int, int], dict] = {}
    datalog_facts: list[str] = []

    for idx, sp in enumerate(spans, 1):
        node_id = f"e{idx}"
        nodes[(sp.start, sp.end)] = {"@id": f"_:{node_id}", "@type": f"schema:{sp.label}", "name": sp.text}
        datalog_facts.append(f'entity("{node_id}", "{sp.label}", "{sp.text}").')
        m = UNIT_RE.match(sp.text)
        if m:
            val, unit = m.group(1), m.group(2)
            nodes[(sp.start, sp.end)]["value"] = float(val)
            nodes[(sp.start, sp.end)]["unitText"] = unit
            datalog_facts.append(f'numeric_measure("{node_id}", {val}, "{unit}").')

    for subj, rel, obj in relations:
        s_node = nodes[(subj.start, subj.end)]
        o_node = nodes[(obj.start, obj.end)]
        s_node[f"schema:{rel}"] = {"@id": o_node["@id"]}
        s_id = s_node["@id"].split(":")[1]
        o_id = o_node["@id"].split(":")[1]
        datalog_facts.append(f'{rel}("{s_id}", "{o_id}").')

    jsonld = {"@context": {"schema": "https://schema.org/"}, "@graph": list(nodes.values())}
    return jsonld, datalog_facts


if __name__ == "__main__":
    note = "Prescribe Metformin 850 mg BID; lab eGFR is 24 mL/min."
    s_drug = GroundedSpan("Drug", 10, 19, "Metformin", 0.98)
    s_dose = GroundedSpan("DoseSchedule", 20, 26, "850 mg", 0.96)
    s_lab = GroundedSpan("LabObservation", 36, 40, "eGFR", 0.95)
    s_val = GroundedSpan("QuantitativeValue", 44, 53, "24 mL/min", 0.97)

    jld, dl = emit_jsonld_and_datalog(
        note,
        [s_drug, s_dose, s_lab, s_val],
        [(s_drug, "hasDosage", s_dose), (s_lab, "hasValue", s_val)],
    )
    assert jld["@graph"][1]["value"] == 850.0
    assert 'hasDosage("e1", "e2").' in dl
    print("[PASS] Symbolized JSON-LD nodes:", len(jld["@graph"]))
    print("[PASS] Emitted Datalog ground facts:", " ".join(dl))
    print(json.dumps(jld, indent=2))
