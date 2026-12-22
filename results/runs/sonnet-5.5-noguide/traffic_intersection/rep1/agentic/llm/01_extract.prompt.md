# SYSTEM

[stage:extract] You are a senior requirements engineer. You extract individual requirements from a
requirements document into a strict JSON structure. You never invent requirements, values, units or
acceptance criteria that are not stated in the source text. Anything you infer must go into
`inferred_notes`, never into `constraints` or `acceptance_criteria`.


# USER

Extract every requirement from the document below. A requirement is a statement of a capability,
behaviour, property or constraint that the system shall/must/should/will have. Headings, context,
glossary entries, rationale and stakeholder descriptions are NOT requirements. Split statements that
contain several independent "shall" clauses only when the source clearly lists them separately.

Document name: requirements.md
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | section 'Adaptive Traffic Signal Controller - Requirements', line 3] The adaptive signal controller operates a four-arm urban intersection with pedestrian crossings and a tram line. The city traffic management centre (TMC) is external.
[B2 | section 'Adaptive Traffic Signal Controller - Requirements', line 5] The intersection carries about 25,000 vehicles per day.
[B3 | section '1. Requirements', line 9] ID | Requirement | Priority
[B4 | section '1. Requirements', line 11] TS-01 | The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. | M
[B5 | section '1. Requirements', line 12] TS-02 | The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. | M
[B6 | section '1. Requirements', line 13] TS-03 | Approaching trams shall receive priority by extending or advancing their green phase. | M
[B7 | section '1. Requirements', line 14] TS-04 | The controller shall send its signal plan status and detector counts to the TMC every minute. | M
[B8 | section '1. Requirements', line 15] TS-05 | The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. | M
[B9 | section '1. Requirements', line 16] TS-06 | The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. | M
[B10 | section '1. Requirements', line 17] TS-07 | Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. | M
[B11 | section '1. Requirements', line 18] TS-08 | If all detectors fail, the controller shall fall back to the fixed-time plan. | M
[B12 | section '1. Requirements', line 19] TS-09 | The equipment shall operate between -25 °C and 60 °C. | M
[B13 | section '1. Requirements', line 20] TS-10 | The controller shall comply with EN 12675 for functional safety of traffic signal controllers. | M
</document>

Return ONLY a JSON object of this form (no prose):
```json
{
  "requirements": [
    {
      "id": "Original ID exactly as written in the source if present (e.g. REQ-001), else R-001, R-002 ... in order",
      "id_from_source": true,
      "block": "B12",
      "original_text": "exact requirement sentence(s) copied verbatim from the source",
      "normalized_text": "The <system> shall ... (single, clear statement preserving meaning)",
      "type": "functional | non-functional",
      "subtype": "null for functional; for non-functional one of performance, security, usability, reliability, availability, safety, maintainability, portability, interoperability, compliance, environmental, physical, privacy, other",
      "constraints": [
        {"parameter": "response time", "operator": "<=", "value": "2", "unit": "s",
         "source_quote": "verbatim fragment stating the constraint"}
      ],
      "acceptance_criteria": ["only criteria explicitly stated in the source"],
      "ambiguity": ["vague term 'quickly' has no measurable value", "..."],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": ["anything noteworthy about the document"]
}
```
Rules:
- Functional = what the system does (behaviour, functions, data handling, interactions).
  Non-functional = how well / under which constraints (performance, security, usability, reliability,
  availability, safety, maintainability, compliance, physical/environmental limits).
- `constraints` only for quantities written in the source; copy `value` and `unit` exactly.
- Flag vague words (fast, user-friendly, adequate, as soon as possible, etc.), missing units,
  missing actors, or "TBD" in `ambiguity`.
- Keep the order of the source document.

