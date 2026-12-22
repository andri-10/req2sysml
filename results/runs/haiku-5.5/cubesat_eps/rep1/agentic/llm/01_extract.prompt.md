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
[B1 | section 'CubeSat Electrical Power Subsystem - Requirements', line 3] The electrical power subsystem (EPS) of a 3U CubeSat generates, stores and distributes electrical power. The on-board computer (OBC) and the payload are external to the EPS.
[B2 | section '1. Context', line 7] The satellite will operate in a 550 km sun-synchronous orbit.
[B3 | section '2. System requirements', line 11] EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.
[B4 | section '2. System requirements', line 13] EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.
[B5 | section '2. System requirements', line 15] EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.
[B6 | section '2. System requirements', line 17] EPS-040 Each payload output shall have an individually switchable, current-limited channel.
[B7 | section '2. System requirements', line 19] EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.
[B8 | section '2. System requirements', line 21] EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.
[B9 | section '2. System requirements', line 23] EPS-070 The EPS shall heat the battery when its temperature falls below 0 °C.
[B10 | section '2. System requirements', line 25] EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.
[B11 | section '2. System requirements', line 27] EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.
[B12 | section '2. System requirements', line 29] EPS-100 The EPS shall recover automatically from a single-event latch-up.
[B13 | section '2. System requirements', line 31] EPS-110 The EPS shall withstand a total ionising dose of 10 krad.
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

