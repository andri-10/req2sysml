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
[B1 | section 'Station-Based E-Bike Sharing System - Requirements', line 3] The e-bike sharing system offers 500 electric bicycles at 50 docking stations. Payments are processed by an external payment service provider (PSP).
[B2 | section '1. Background', line 7] The service is operated by the municipal transport company.
[B3 | section '2. Functional requirements', line 11] - **BS-01**: Users shall be able to unlock a bike with the app or with a contactless card at the station terminal.
[B4 | section '2. Functional requirements', line 12] - **BS-02**: The system shall end a rental when the bike is locked into any docking point.
[B5 | section '2. Functional requirements', line 13] - **BS-03**: Docking stations shall charge the battery of each docked e-bike.
[B6 | section '2. Functional requirements', line 14] - **BS-04**: The app shall show the number of available bikes and free docks at each station in real time.
[B7 | section '2. Functional requirements', line 15] - **BS-05**: The system shall charge the user through the PSP at the end of each rental.
[B8 | section '3. Non-functional requirements', line 19] - **BS-06**: A bike shall be released within 3 seconds after a valid unlock request.
[B9 | section '3. Non-functional requirements', line 20] - **BS-07**: A fully charged e-bike shall provide at least 50 km of assisted range.
[B10 | section '3. Non-functional requirements', line 21] - **BS-08**: Payment card data shall never be stored by the operator's systems.
[B11 | section '3. Non-functional requirements', line 22] - **BS-09**: Stations and bikes shall be weatherproof to IP65.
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

