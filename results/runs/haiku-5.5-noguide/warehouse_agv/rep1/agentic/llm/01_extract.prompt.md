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

Document name: requirements.docx
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | section '1 Introduction', line 3] A fleet of automated guided vehicles (AGVs) moves pallets between receiving, storage and shipping areas. The warehouse management system (WMS) issues transport orders and is external to the system.
[B2 | section '1 Introduction', line 4] The warehouse floor area is 18,000 square metres.
[B3 | section '2 Requirements', line 6] ID | Requirement | Priority
[B4 | section '2 Requirements', line 7] AGV-01 | The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. | M
[B5 | section '2 Requirements', line 8] AGV-02 | Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. | M
[B6 | section '2 Requirements', line 9] AGV-03 | Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. | M
[B7 | section '2 Requirements', line 10] AGV-04 | The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. | M
[B8 | section '2 Requirements', line 11] AGV-05 | An AGV shall drive to a free charging station when its battery level falls below 20 %. | M
[B9 | section '2 Requirements', line 12] AGV-06 | The fleet manager shall report the completion of each transport order to the WMS. | M
[B10 | section '2 Requirements', line 13] AGV-07 | An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. | M
[B11 | section '2 Requirements', line 14] AGV-08 | AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. | M
[B12 | section '2 Requirements', line 15] AGV-09 | The fleet shall handle at least 120 pallet movements per hour. | M
[B13 | section '2 Requirements', line 16] AGV-10 | AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. | M
[B14 | section '2 Requirements', line 17] AGV-11 | If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. | M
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

