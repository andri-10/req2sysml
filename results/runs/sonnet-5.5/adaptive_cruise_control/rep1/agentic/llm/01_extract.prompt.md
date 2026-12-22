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
[B1 | section 'Adaptive Cruise Control Function - Requirements', line 3] Adaptive cruise control (ACC) keeps a driver-selected speed and automatically maintains a safe distance to the vehicle ahead. The powertrain and brake systems are existing vehicle systems.
[B2 | section '1. Background', line 7] The function is intended for highways and rural roads.
[B3 | section '2. Functional requirements', line 11] - **ACC-01**: The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.
[B4 | section '2. Functional requirements', line 12] - **ACC-02**: ACC shall maintain the set speed when no vehicle is detected ahead.
[B5 | section '2. Functional requirements', line 13] - **ACC-03**: ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.
[B6 | section '2. Functional requirements', line 14] - **ACC-04**: ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.
[B7 | section '2. Functional requirements', line 15] - **ACC-05**: The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.
[B8 | section '2. Functional requirements', line 16] - **ACC-06**: ACC shall deactivate immediately when the driver presses the brake pedal.
[B9 | section '2. Functional requirements', line 17] - **ACC-07**: ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.
[B10 | section '3. Non-functional requirements', line 21] - **ACC-08**: The deceleration commanded by ACC shall not exceed 3.5 m/s².
[B11 | section '3. Non-functional requirements', line 22] - **ACC-09**: The ACC function shall be developed according to ISO 26262 ASIL B.
[B12 | section '3. Non-functional requirements', line 23] - **ACC-10**: ACC shall react to a cut-in vehicle within 300 ms of its detection.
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

