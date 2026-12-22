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

Document name: requirements.txt
The document is given as numbered blocks `[B<n> | location] text`.

<document>
[B1 | section 'Smart Parking Guidance System - Requirements', line 3] This document describes the parking guidance system for a municipal multi-storey car park with 400 spaces on five levels. Payment is handled by the existing city payment platform.
[B2 | section '1 Description of the required behaviour', line 7] Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. The car park is open 24 hours a day. The system shall show the number of free spaces per level on the display at the entrance of each level. The system shall read the licence plate of each vehicle entering or leaving the car park.
[B3 | section '1 Description of the required behaviour', line 9] The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. Approximately 3,000 vehicles use the car park on a typical weekday. Drivers shall be able to check the current number of free spaces in a mobile app before arriving. The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.
[B4 | section '1 Description of the required behaviour', line 11] Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.
[B5 | section '1 Description of the required behaviour', line 13] Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.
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

