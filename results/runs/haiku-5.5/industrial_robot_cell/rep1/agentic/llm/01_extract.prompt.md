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
[B1 | section 'Collaborative Robot Assembly Cell - Requirements', line 3] The assembly cell uses a six-axis collaborative robot to insert components into printed circuit boards while an operator works at the same bench. The plant manufacturing execution system (MES) is external.
[B2 | section '1. Background', line 7] Cycle times are agreed with the production planning department.
[B3 | section '2. Functional requirements', line 11] - **RC-F1**: The robot shall pick components from the feeder and insert them into the circuit board.
[B4 | section '2. Functional requirements', line 12] - **RC-F2**: The vision system shall determine the position and orientation of each circuit board before insertion.
[B5 | section '2. Functional requirements', line 13] - **RC-F3**: The cell shall reject boards on which a component is missing after insertion.
[B6 | section '2. Functional requirements', line 14] - **RC-F4**: The cell shall transport finished boards to the outfeed conveyor.
[B7 | section '2. Functional requirements', line 15] - **RC-F5**: The operator shall be able to select the product variant on the operator panel.
[B8 | section '2. Functional requirements', line 16] - **RC-F6**: The cell shall report the number of good and rejected boards to the MES after each shift.
[B9 | section '3. Non-functional requirements', line 20] - **RC-N1**: The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.
[B10 | section '3. Non-functional requirements', line 21] - **RC-N2**: Pressing an emergency stop button shall stop all robot motion within 500 ms.
[B11 | section '3. Non-functional requirements', line 22] - **RC-N3**: The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.
[B12 | section '3. Non-functional requirements', line 23] - **RC-N4**: The cycle time per board shall not exceed 45 seconds.
[B13 | section '3. Non-functional requirements', line 24] - **RC-N5**: Components shall be placed with a positional accuracy of ±0.1 mm.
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

