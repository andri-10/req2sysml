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
[B1 | section 'Smart Home Automation Hub - Requirements', line 3] The Smart Home Automation Hub coordinates lighting, heating, door locks and security cameras in a single-family house. Residents interact through a mobile app. Cloud services from the device manufacturers are outside the scope of this system.
[B2 | section '1. Background', line 7] The house has two floors and eight rooms. Residents typically use iOS or Android phones.
[B3 | section '2. Functional requirements', line 11] - **SH-01**: The resident shall be able to switch any light on or off from the mobile app.
[B4 | section '2. Functional requirements', line 12] - **SH-02**: The system shall maintain each room at the temperature set point defined in the heating schedule.
[B5 | section '2. Functional requirements', line 13] - **SH-03**: The system shall lock all external doors when the resident activates away mode.
[B6 | section '2. Functional requirements', line 14] - **SH-04**: The system shall send a push notification to the resident when motion is detected while away mode is active.
[B7 | section '2. Functional requirements', line 15] - **SH-05**: The system shall record a video clip of at least 30 seconds when a security camera detects motion.
[B8 | section '2. Functional requirements', line 16] - **SH-06**: The system shall turn on the hallway lights at sunset and turn them off at 23:00.
[B9 | section '3. Non-functional requirements', line 20] - **SH-07**: Commands issued from the mobile app shall take effect within 1 second on the local network.
[B10 | section '3. Non-functional requirements', line 21] - **SH-08**: All communication between the mobile app and the hub shall be encrypted using TLS 1.3.
[B11 | section '3. Non-functional requirements', line 22] - **SH-09**: The hub shall continue executing local automations when the internet connection is unavailable.
[B12 | section '3. Non-functional requirements', line 23] - **SH-10**: The mobile app shall be intuitive for elderly residents.
[B13 | section '3. Non-functional requirements', line 24] - **SH-11**: The hub shall consume less than 5 W in normal operation.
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

