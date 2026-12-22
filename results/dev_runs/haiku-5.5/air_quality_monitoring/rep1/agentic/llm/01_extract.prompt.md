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
[B1 | section 'Urban Air Quality Monitoring Network - Requirements', line 3] A network of solar-powered sensor stations measures air pollutants across a city and publishes the data on an open-data portal. The national environment agency receives official reports and is external.
[B2 | section '1. Background', line 7] The city plans 40 stations in the first phase.
[B3 | section '2. Functional requirements', line 11] - **AQ-01**: Each station shall measure NO2 and O3 concentrations.
[B4 | section '2. Functional requirements', line 12] - **AQ-02**: Each station shall measure PM2.5 and PM10 concentrations.
[B5 | section '2. Functional requirements', line 13] - **AQ-03**: Stations shall transmit 10-minute averages to the data platform.
[B6 | section '2. Functional requirements', line 14] - **AQ-04**: The data platform shall flag measurements that fail plausibility checks.
[B7 | section '2. Functional requirements', line 15] - **AQ-05**: Validated hourly values shall be published on the open-data portal.
[B8 | section '2. Functional requirements', line 16] - **AQ-06**: The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³.
[B9 | section '3. Non-functional requirements', line 20] - **AQ-07**: Stations shall operate autonomously on solar power for at least 5 days without sunshine.
[B10 | section '3. Non-functional requirements', line 21] - **AQ-08**: Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.
[B11 | section '3. Non-functional requirements', line 22] - **AQ-09**: Stations shall buffer at least 7 days of data locally when the mobile network is unavailable.
[B12 | section '3. Non-functional requirements', line 23] - **AQ-10**: Data exports shall follow the INSPIRE data specification for environmental monitoring facilities.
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

