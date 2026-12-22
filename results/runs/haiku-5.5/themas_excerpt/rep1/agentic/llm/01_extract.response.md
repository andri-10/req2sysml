```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.",
      "normalized_text": "The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.",
      "type": "non-functional",
      "subtype": "portability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No Windows NT version or service pack is specified", "Section title refers to 'Operating System Assumptions', which may indicate this is an assumption rather than a binding requirement"],
      "confidence": 0.85,
      "inferred_notes": ["Classified as portability because it constrains the target platform."]
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.",
      "normalized_text": "The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'defined as part of the THEMAS system' does not state how units are defined or who defines them"],
      "confidence": 0.9,
      "inferred_notes": ["The second sentence of B4 ('The definitions of the individual heating and cooling systems reside in an initialization file.') has no 'shall' and is descriptive, so it was not extracted as a requirement."]
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B5",
      "original_text": "Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.",
      "normalized_text": "The THEMAS system shall ensure that each thermostat has a unique identifier by which that thermostat is identified in the THEMAS system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Format or length of the identifier is not specified", "Source places 'each thermostat' as the subject; the system is named as the actor in normalization"],
      "confidence": 0.85,
      "inferred_notes": ["Actor changed to the THEMAS system for consistency with the template."]
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B6",
      "original_text": "There shall be a maximum number of heating or cooling units that can be on at any given time.",
      "normalized_text": "The THEMAS system shall enforce a maximum number of heating or cooling units that can be on at any given time.",
      "type": "non-functional",
      "subtype": "other",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The maximum number is not given (no value or unit)", "No actor is stated; 'There shall be' does not say what enforces the limit", "Unclear whether the limit is fixed or configurable"],
      "confidence": 0.7,
      "inferred_notes": ["The THEMAS system is assumed to be the actor that enforces the limit. The subtype 'other' is used because this is an operational capacity limit."]
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B7",
      "original_text": "The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.",
      "normalized_text": "The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "maximum deviation of reported temperature",
          "operator": "<=",
          "value": "3",
          "unit": "degrees Fahrenheit",
          "source_quote": "shall not exceed a maximum deviation value of 3 degrees Fahrenheit"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["The reference against which the deviation is measured is not stated (e.g., actual temperature, setpoint, or another thermostat)", "How deviation is measured over time or under which conditions is not stated"],
      "confidence": 0.8,
      "inferred_notes": ["Subtype 'performance' is chosen because the constraint concerns measurement accuracy. 'reliability' could also be argued."]
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B8",
      "original_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.",
      "normalized_text": "When the THEMAS system is initialized, it shall first turn off all heating and cooling units, and then check all thermostats and determine whether any thermostat setting requires a heating or cooling unit to be turned on.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The phrase 'turned on back on' is garbled in the source; normalization assumes 'turned on'", "'Settings require' is not defined (no rule for what triggers activation)"],
      "confidence": 0.8,
      "inferred_notes": ["Kept as one requirement because the two shall clauses form a single ordered initialization sequence."]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B9",
      "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
      "normalized_text": "The THEMAS system shall respond only to temperatures reported by thermostats that are within the specified valid range.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'the specified valid range' is not defined anywhere in the excerpt (no values or units)", "It is not stated how or by whom the valid range is specified"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B10",
      "original_text": "The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.",
      "normalized_text": "The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'overtemperature values' is undefined and has no values or units", "The source of the limits (initialization file, supervisor, or other) is not stated", "Requirement does not state what happens after the determination (this is covered by R-011/R-012 only indirectly)"],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B11",
      "original_text": "When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.",
      "normalized_text": "When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'pre-defined amount' is not quantified and it is not stated where it is defined", "'appropriate' heating or cooling unit is not defined (selection rule missing)", "Behaviour when the temperature is below the setting is not addressed"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B12",
      "original_text": "When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event.",
      "normalized_text": "When a request to turn on a heating unit or cooling unit is denied, the THEMAS system shall generate an event and record that event.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The trigger sentence is garbled ('a request for a heating unit or cooling to be turned is denied'); normalization assumes a turn-on request", "Actor denying the request is not stated", "Content of the event is not defined", "Actor for 'an event shall be generated' is not stated"],
      "confidence": 0.75,
      "inferred_notes": ["Two shall clauses ('generated' and 'record') are joined by 'and' in one sentence and were kept as one requirement.", "The second sentence of B12 ('The information in these events will be used for creating statistical reports.') uses 'will', not 'shall', and describes intended use, so it was not extracted."]
    },
    {
      "id": "R-011",
      "id_from_source": false,
      "block": "B13",
      "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
      "normalized_text": "The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'invalid temperature value' is not defined", "'alarm condition' is not defined (no behaviour, recipient or clearing rule)", "Actor is implicit ('There are two events that shall result...')"],
      "confidence": 0.8,
      "inferred_notes": ["Split from the numbered list in the source (item 1). The lead-in sentence is quoted as the original text."]
    },
    {
      "id": "R-012",
      "id_from_source": false,
      "block": "B13",
      "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
      "normalized_text": "The THEMAS system shall generate an alarm condition when the reported temperature has exceeded the defined limits.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'the defined limits' is not defined in this excerpt (see R-008 'overtemperature values')", "'alarm condition' is not defined", "Actor is implicit ('There are two events that shall result...')"],
      "confidence": 0.8,
      "inferred_notes": ["Split from the numbered list in the source (item 2). The lead-in sentence is quoted as the original text."]
    },
    {
      "id": "R-013",
      "id_from_source": false,
      "block": "B14",
      "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
      "normalized_text": "The THEMAS system shall provide the supervisor with a mechanism to change the temperature setting of any thermostat in the system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The 'mechanism' (user interface, command, or other) is not specified", "The 'supervisor' role is not defined in the excerpt", "No authorization or validation rules for the new setting are stated"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-014",
      "id_from_source": false,
      "block": "B15",
      "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
      "normalized_text": "The THEMAS system shall provide the supervisor with the ability to select between two types of reports: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "operational history period",
          "operator": "=",
          "value": "twelve",
          "unit": "months",
          "source_quote": "the operational history of the THEMAS system for the past twelve months"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'operational history' is not defined (content, granularity and retention are not stated)", "The actor is written as 'THEMAS' (missing 'system') in the source", "Operator for 'past twelve months' is interpreted as a fixed window; it is unclear whether it is a maximum, minimum or exact range"],
      "confidence": 0.8,
      "inferred_notes": ["Kept as one requirement because the two report types are listed as the content of a single 'select between' capability."]
    }
  ],
  "notes": [
    "Source is an excerpt from the THEMAS SRS (D_THEMAS_SRS_001, 1998-10-14) prepared for the Req2SysML benchmark. Words were repaired from text extraction.",
    "The source gives no requirement IDs, so generated IDs R-001 to R-014 were assigned in document order and id_from_source is false throughout.",
    "B2 states that only conditions expressed with 'shall' are binding. Descriptive, non-'shall' sentences (B2 context, B4 second sentence, B12 second sentence) were not extracted as requirements.",
    "B13 contains two numbered alternatives and was split into R-011 and R-012. B8 and B12 contain multiple shall clauses that form a single sequence or capability and were kept as one requirement each.",
    "Several terms are undefined in the excerpt: 'overtemperature values', 'valid range', 'pre-defined amount', 'alarm condition', 'supervisor' and 'operational history'. The glossary is not included, so they remain ambiguous.",
    "No acceptance criteria are stated in the source, so acceptance_criteria is empty for all requirements.",
    "Only two quantified constraints exist in the source: the 3 degrees Fahrenheit maximum deviation (R-005) and the twelve-month history window (R-014). The number of simultaneously active heating/cooling units (R-004) has no value."
  ]
}
```