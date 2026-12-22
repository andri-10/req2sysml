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
[B1 | section 'Software Requirements Specification - Excerpt', line 4] Source: THEMAS Software Requirements Specification (D_THEMAS_SRS_001, 1998-10-14) as included in the PURE dataset (Ferrari, Spagnolo and Gnesi, 2017; Zenodo record 1414117, CC BY 4.0). Excerpt prepared for the Req2SysML benchmark: selected paragraphs only, sentences verbatim except for the repair of broken words caused by text extraction (e.g. "t he" -> "the").
[B2 | section 'Software Requirements Specification - Excerpt', line 9] The THEMAS system controls the heating and cooling units of a building with four quadrants on each floor. Only those conditions expressed with the imperative "shall" are to be interpreted as binding requirements.
[B3 | section '2.5.1 Operating System Assumptions', line 15] The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.
[B4 | section '3.1.1 Initialization', line 19] The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. The definitions of the individual heating and cooling systems reside in an initialization file.
[B5 | section '3.1.1 Initialization', line 21] Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.
[B6 | section '3.1.1 Initialization', line 23] There shall be a maximum number of heating or cooling units that can be on at any given time.
[B7 | section '3.1.1 Initialization', line 25] The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.
[B8 | section '3.1.2 Initialize System', line 29] When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.
[B9 | section '3.1.3 Validate Temperature', line 33] The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.
[B10 | section '3.1.4 Monitor Temperature', line 37] The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.
[B11 | section '3.1.4 Monitor Temperature', line 39] When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.
[B12 | section '3.1.5 Determine Utilization', line 43] When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports.
[B13 | section '3.1.7 Generate Alarm', line 47] There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.
[B14 | section '3.1.9 Change Thermostat Setting', line 51] The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.
[B15 | section '3.1.10 Generate Reports', line 55] The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.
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

