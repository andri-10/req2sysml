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
      "ambiguity": ["No Windows NT version or service pack specified"],
      "confidence": 0.9,
      "inferred_notes": ["Classified as portability/platform constraint; could also be read as compliance."]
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
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["The following sentence ('The definitions of the individual heating and cooling systems reside in an initialization file.') has no 'shall' and is not extracted as a binding requirement; it describes where unit definitions are stored."]
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B5",
      "original_text": "Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.",
      "normalized_text": "The THEMAS system shall identify each thermostat by a unique identifier.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Format and assignment of the identifier are not specified"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B6",
      "original_text": "There shall be a maximum number of heating or cooling units that can be on at any given time.",
      "normalized_text": "The THEMAS system shall limit the number of heating or cooling units that can be on at any given time to a maximum number.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The maximum number is not specified", "Unclear who or what configures the maximum"],
      "confidence": 0.7,
      "inferred_notes": ["Could be read as a non-functional operating constraint; treated as functional because it governs unit activation behaviour. Likely relates to denied requests in B12."]
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B7",
      "original_text": "The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.",
      "normalized_text": "The THEMAS system shall ensure that the temperature reported by a given thermostat does not exceed a maximum deviation of 3 degrees Fahrenheit.",
      "type": "non-functional",
      "subtype": "other",
      "constraints": [
        {"parameter": "maximum deviation of reported thermostat temperature", "operator": "<=", "value": "3", "unit": "degrees Fahrenheit", "source_quote": "shall not exceed a maximum deviation value of 3 degrees Fahrenheit"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Reference value from which the deviation is measured is not stated", "Wording is unclear: a reported temperature 'exceeding a deviation' is ambiguous"],
      "confidence": 0.7,
      "inferred_notes": ["Treated as an accuracy-type constraint; no subtype fits exactly, so 'other' is used."]
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B8",
      "original_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.",
      "normalized_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units and then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Source text 'turned on back on' is garbled"],
      "confidence": 0.85,
      "inferred_notes": ["The two sentences describe one ordered initialization sequence and are kept as a single requirement."]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B9",
      "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
      "normalized_text": "The THEMAS system shall respond only to thermostat temperatures that are within the specified valid range.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The valid range is not given in the source ('specified' by whom/where)"],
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
      "ambiguity": ["Overtemperature values are not defined or quantified"],
      "confidence": 0.85,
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
      "ambiguity": ["'pre-defined amount' has no value or unit", "'appropriate' unit selection criteria are not defined"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B12",
      "original_text": "When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event.",
      "normalized_text": "When a request to turn on a heating or cooling unit is denied, the THEMAS system shall generate an event and record that event.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Source sentence is incomplete ('heating unit or cooling to be turned'); the action (turned on) is inferred", "Reasons for denial are not stated"],
      "confidence": 0.8,
      "inferred_notes": ["The next sentence, 'The information in these events will be used for creating statistical reports.', is not a 'shall' statement and is treated as rationale; it relates to the reports in B15.", "'turned on' in the normalized text is inferred."]
    },
    {
      "id": "R-011",
      "id_from_source": false,
      "block": "B13",
      "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
      "normalized_text": "The THEMAS system shall enter an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'defined limits' are not quantified", "Alarm form and recipient are not specified"],
      "confidence": 0.85,
      "inferred_notes": ["The two numbered events are trigger conditions of a single 'shall' and are kept together."]
    },
    {
      "id": "R-012",
      "id_from_source": false,
      "block": "B14",
      "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
      "normalized_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any thermostat in the system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The nature of the mechanism (UI, command, etc.) is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-013",
      "id_from_source": false,
      "block": "B15",
      "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
      "normalized_text": "The THEMAS system shall provide the supervisor the ability to select between two types of reports: the operational history of the THEMAS system for the past twelve months, and a statistical summary for any selected month.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "operational history report period", "operator": "=", "value": "twelve", "unit": "months", "source_quote": "for the past twelve months"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Subject written as 'The THEMAS' without 'system'", "Report content and format are not specified"],
      "confidence": 0.85,
      "inferred_notes": ["The two numbered report types are options of a single selection capability and are kept together."]
    }
  ],
  "notes": [
    "Per B2, only statements using 'shall' are binding; B2 (system context) and the non-'shall' sentences in B4 and B12 were not extracted as requirements.",
    "No source requirement IDs are present, so sequential R-NNN IDs were assigned.",
    "B1 is document provenance and B2 is system context; neither is a requirement.",
    "Several requirements refer to undefined values (maximum units on, valid range, overtemperature limits, pre-defined amount); none are invented here."
  ]
}
```