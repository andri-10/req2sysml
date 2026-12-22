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
[B1 | section 'Pipeline Inspection Drone System - Requirements', line 3] The system uses a quadcopter drone to inspect overground oil pipelines and transmits findings to a ground control station. Air traffic control and the pipeline operator's asset database are external.
[B2 | section '1. Context', line 7] Inspection flights typically cover 20 km of pipeline.
[B3 | section '2. System requirements', line 11] DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.
[B4 | section '2. System requirements', line 13] DM-2 The drone shall capture thermal images of the pipeline during flight.
[B5 | section '2. System requirements', line 15] DM-3 The system shall detect temperature anomalies that indicate possible leaks.
[B6 | section '2. System requirements', line 17] DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position.
[B7 | section '2. System requirements', line 19] DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %.
[B8 | section '2. System requirements', line 21] DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds.
[B9 | section '2. System requirements', line 23] DM-7 The operator shall be able to abort the mission from the ground control station at any time.
[B10 | section '2. System requirements', line 25] DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload.
[B11 | section '2. System requirements', line 27] DM-9 The datalink shall have a range of at least 5 km in line of sight.
[B12 | section '2. System requirements', line 29] DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.
[B13 | section '2. System requirements', line 31] DM-11 The drone shall be operable in wind speeds up to 12 m/s.
[B14 | section '2. System requirements', line 33] DM-12 The drone shall not exceed a flight altitude of 120 m above ground level.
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

