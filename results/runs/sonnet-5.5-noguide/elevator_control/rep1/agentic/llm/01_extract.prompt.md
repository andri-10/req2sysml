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

Document name: requirements.pdf
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | page 1, line 1] Elevator Group Control System - Requirements
[B2 | page 1, section '1 Introduction', line 3] The control system operates a group of three passenger elevators in a ten-storey office building. The building fire alarm system is external and provides a fire signal. Peak traffic occurs between 08:00 and 09:00.
[B3 | page 1, section '2 System requirements', line 6] EL-1.1 The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.
[B4 | page 1, section '2 System requirements', line 7] EL-1.2 The elevator shall serve all registered car calls in its current direction of travel before reversing.
[B5 | page 1, section '2 System requirements', line 8] EL-1.3 The doors shall reopen when an obstruction is detected while closing.
[B6 | page 1, section '2 System requirements', line 9] EL-1.4 The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.
[B7 | page 1, section '2 System requirements', line 11] EL-1.5 On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.
[B8 | page 1, section '2 System requirements', line 12] EL-1.6 Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.
[B9 | page 1, section '2 System requirements', line 13] EL-2.1 The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.
[B10 | page 2, section '2 System requirements', line 1] EL-2.2 The car shall stop level with the landing within ±5 mm.
[B11 | page 2, section '2 System requirements', line 2] EL-2.3 Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort.
[B12 | page 2, section '2 System requirements', line 3] EL-2.4 The safety gear shall engage when the car speed exceeds 115 % of rated speed.
[B13 | page 2, section '2 System requirements', line 4] EL-2.5 The installation shall comply with EN 81-20.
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

