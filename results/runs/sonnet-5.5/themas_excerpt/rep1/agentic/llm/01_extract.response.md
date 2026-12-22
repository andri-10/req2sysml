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
      "ambiguity": ["Windows NT version/service pack not specified"],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": ["'control' is not specified in detail"],
      "confidence": 0.9,
      "inferred_notes": ["The following sentence in B4, 'The definitions of the individual heating and cooling systems reside in an initialization file.', contains no 'shall' and was treated as descriptive context, not a binding requirement."]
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
      "ambiguity": ["identifier format and assignment mechanism not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Subject of the source sentence is 'Each thermostat'; normalized to the system as actor."]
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
      "ambiguity": ["the maximum number is not specified", "missing actor (no subject stated)", "unclear whether the limit applies per quadrant, per floor or per building"],
      "confidence": 0.75,
      "inferred_notes": ["Attributing enforcement of the limit to the THEMAS system is an inference."]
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
        {"parameter": "maximum deviation of reported thermostat temperature", "operator": "<=", "value": "3", "unit": "degrees Fahrenheit", "source_quote": "maximum deviation value of 3 degrees Fahrenheit"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["reference value for the deviation is not stated (deviation from what?)", "unclear how the system can ensure the accuracy of a thermostat's reading", "unclear whether the deviation is per reading or over time"],
      "confidence": 0.7,
      "inferred_notes": ["Classified as an accuracy-type constraint; no matching subtype exists, so 'other' was used."]
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B8",
      "original_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.",
      "normalized_text": "When the THEMAS system is initialized, it shall first turn off all the heating and cooling units, then check all the thermostats and determine whether any thermostat's settings require a heating or cooling unit to be turned back on.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["source wording 'turned on back on' is garbled; interpreted as 'turned back on'", "action to take after determining that a unit is required is not explicitly stated"],
      "confidence": 0.85,
      "inferred_notes": ["The two 'shall' clauses form one ordered sequence ('first ... Then') and are not listed separately, so they were kept as one requirement."]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B9",
      "original_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
      "normalized_text": "The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the 'specified valid range' is not defined or quantified", "'respond' is not defined"],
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
      "ambiguity": ["overtemperature values are not defined or quantified", "action taken on detection is not stated in this sentence"],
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
      "ambiguity": ["'pre-defined amount' has no value or unit", "'appropriate' unit is not defined (selection criteria missing)"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B12",
      "original_text": "When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event.",
      "normalized_text": "When a request for a heating or cooling unit to be turned on is denied, the THEMAS system shall generate an event and record that event.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["source sentence is incomplete ('heating unit or cooling to be turned' - missing 'unit' and 'on')", "reasons for denial are not specified", "event content and storage are not specified"],
      "confidence": 0.8,
      "inferred_notes": ["The next sentence, 'The information in these events will be used for creating statistical reports.', has no 'shall' and was treated as rationale/context.", "'Turned on' is inferred from context."]
    },
    {
      "id": "R-011",
      "id_from_source": false,
      "block": "B13",
      "original_text": "There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.",
      "normalized_text": "The THEMAS system shall generate an alarm condition when an invalid temperature value is reported from a thermostat or when the reported temperature has exceeded the defined limits.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'defined limits' are not quantified", "'invalid temperature value' is not defined here", "alarm form and recipient are not specified", "missing actor in the source sentence"],
      "confidence": 0.8,
      "inferred_notes": ["The two triggers are enumerated within a single shall clause and were kept as one requirement.", "Attributing alarm generation to the THEMAS system is an inference."]
    },
    {
      "id": "R-012",
      "id_from_source": false,
      "block": "B14",
      "original_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
      "normalized_text": "The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'mechanism' (user interface or other) is not specified", "no access control or authentication stated"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-013",
      "id_from_source": false,
      "block": "B15",
      "original_text": "The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.",
      "normalized_text": "The THEMAS system shall provide the supervisor the ability to select between two report types: (1) the operational history of the THEMAS system for the past twelve months and (2) a statistical summary for any selected month.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "operational history report period", "operator": "=", "value": "twelve", "unit": "months", "source_quote": "for the past twelve months"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'THEMAS' used without 'system'", "report format, content and output medium are not specified", "'operational history' and 'statistical summary' contents are not defined"],
      "confidence": 0.85,
      "inferred_notes": ["The two report types are enumerated within one shall clause and were kept as one requirement."]
    }
  ],
  "notes": [
    "B1 (source/provenance) and B2 (system overview and statement that only 'shall' conditions are binding) are context, not requirements.",
    "Following B2, only statements using 'shall' were extracted; sentences using 'will' or plain descriptive statements (e.g. in B4 and B12) were not extracted.",
    "Several requirements refer to undefined values (maximum number of units, valid range, overtemperature values, pre-defined amount, defined limits).",
    "Some source sentences contain extraction or wording defects (B8 'turned on back on', B12 'heating unit or cooling to be turned', B15 'The THEMAS')."
  ]
}
```