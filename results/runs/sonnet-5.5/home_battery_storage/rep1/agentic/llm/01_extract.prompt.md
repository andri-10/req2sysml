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
[B1 | section 'Residential Battery Energy Storage System - Requirements', line 3] The residential battery energy storage system stores surplus photovoltaic (PV) energy and supplies the household in the evening. The PV inverter, the grid and the household loads are external.
[B2 | section 'Residential Battery Energy Storage System - Requirements', line 5] Typical households have a PV system of 8 kWp.
[B3 | section '1. Requirements', line 9] ID | Requirement | Priority
[B4 | section '1. Requirements', line 11] BESS-01 | The system shall charge the battery from PV surplus that would otherwise be exported to the grid. | M
[B5 | section '1. Requirements', line 12] BESS-02 | The system shall discharge the battery to cover household consumption when PV production is insufficient. | M
[B6 | section '1. Requirements', line 13] BESS-03 | During a grid outage the system shall supply backup power to the essential-loads circuit. | M
[B7 | section '1. Requirements', line 14] BESS-04 | The owner shall be able to view state of charge and energy flows in the app. | M
[B8 | section '1. Requirements', line 15] BESS-05 | The usable battery capacity shall be at least 10 kWh. | M
[B9 | section '1. Requirements', line 16] BESS-06 | Switch-over to backup mode shall take less than 20 ms. | M
[B10 | section '1. Requirements', line 17] BESS-07 | The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. | M
[B11 | section '1. Requirements', line 18] BESS-08 | The battery shall retain at least 70 % of its capacity after 6,000 full cycles. | M
[B12 | section '1. Requirements', line 19] BESS-09 | Grid connection shall comply with VDE-AR-N 4105. | M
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

