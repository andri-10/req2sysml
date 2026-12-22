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
[B1 | section 'Public DC Fast-Charging Station - Requirements', line 3] The charging station provides DC fast charging for electric vehicles in public car parks. It is connected to a charge point operator (CPO) back-end via OCPP. The electrical grid connection and the vehicles are external to the system.
[B2 | section 'Public DC Fast-Charging Station - Requirements', line 5] Priority M = mandatory, S = should have.
[B3 | section '1. Requirements', line 9] ID | Requirement | Priority
[B4 | section '1. Requirements', line 11] EVC-001 | The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. | M
[B5 | section '1. Requirements', line 12] EVC-002 | The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. | M
[B6 | section '1. Requirements', line 13] EVC-003 | The station shall deliver DC charging power of up to 150 kW. | M
[B7 | section '1. Requirements', line 14] EVC-004 | The station shall measure the energy delivered in each session. | M
[B8 | section '1. Requirements', line 15] EVC-005 | The display shall show the state of charge, the delivered energy and the elapsed time during charging. | M
[B9 | section '1. Requirements', line 16] EVC-006 | The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. | M
[B10 | section '1. Requirements', line 17] EVC-007 | The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. | M
[B11 | section '1. Requirements', line 18] EVC-008 | The station shall interrupt charging within 100 ms when an insulation fault is detected. | M
[B12 | section '1. Requirements', line 19] EVC-009 | The energy meter shall be calibration-law compliant (MID class B). | M
[B13 | section '1. Requirements', line 20] EVC-010 | The station shall achieve an availability of at least 97 % per calendar year. | M
[B14 | section '1. Requirements', line 21] EVC-011 | The station shall operate at ambient temperatures from -25 °C to 45 °C. | M
[B15 | section '1. Requirements', line 22] EVC-012 | Communication with the CPO back-end shall use TLS with client certificates. | M
[B16 | section '1. Requirements', line 23] EVC-013 | User instructions on the display shall be available in at least English and German. | M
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

