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
[B1 | section 'Smart Classroom System — Requirements Specification', line 3] > **Provenance:** SYNTHETIC example written for the Req2SysML project (2026). It is *not* the > original Smart Classroom requirements document referenced in the literature, which was not > available to the authors. License: CC BY 4.0.
[B2 | section '1. Purpose and scope', line 9] The Smart Classroom System (SCS) automates lighting, climate, attendance and presentation equipment in a university classroom with up to 60 students. The campus identity management service and the building management system are external to the SCS.
[B3 | section '2. Functional requirements', line 15] - **SC-F01**: The system shall detect whether the classroom is occupied using presence sensors.
[B4 | section '2. Functional requirements', line 16] - **SC-F02**: The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.
[B5 | section '2. Functional requirements', line 17] - **SC-F03**: The system shall adjust the light intensity according to the measured daylight level.
[B6 | section '2. Functional requirements', line 18] - **SC-F04**: The system shall regulate the room temperature to the set point configured by the facility manager.
[B7 | section '2. Functional requirements', line 19] - **SC-F05**: The system shall record student attendance by reading student ID cards at the classroom entrance.
[B8 | section '2. Functional requirements', line 20] - **SC-F06**: The system shall send attendance records to the campus identity management service at the end of each lecture.
[B9 | section '2. Functional requirements', line 21] - **SC-F07**: The lecturer shall be able to start the projector and select the video input from the lectern control panel.
[B10 | section '2. Functional requirements', line 22] - **SC-F08**: The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.
[B11 | section '2. Functional requirements', line 23] - **SC-F09**: The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.
[B12 | section '2. Functional requirements', line 24] - **SC-F10**: The system shall allow the facility manager to configure schedules and set points remotely.
[B13 | section '3. Non-functional requirements', line 28] - **SC-N01**: The lights shall respond to an occupancy change within 2 seconds.
[B14 | section '3. Non-functional requirements', line 29] - **SC-N02**: The room temperature shall be kept within ±1 °C of the set point during lectures.
[B15 | section '3. Non-functional requirements', line 30] - **SC-N03**: Attendance data shall be encrypted in transit and at rest.
[B16 | section '3. Non-functional requirements', line 31] - **SC-N04**: Only authenticated facility managers shall be able to change configuration settings.
[B17 | section '3. Non-functional requirements', line 32] - **SC-N05**: The lectern control panel shall be usable by a first-time lecturer without training.
[B18 | section '3. Non-functional requirements', line 33] - **SC-N06**: The system shall be available 99.5 % of the time during teaching hours.
[B19 | section '3. Non-functional requirements', line 34] - **SC-N07**: The system shall continue basic lighting control if the network connection to the campus services is lost.
[B20 | section '3. Non-functional requirements', line 35] - **SC-N08**: The system should be easy to maintain.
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

