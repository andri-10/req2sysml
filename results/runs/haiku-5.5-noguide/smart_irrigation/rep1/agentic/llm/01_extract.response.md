```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall measure the soil moisture in each zone.",
      "normalized_text": "The system shall measure the soil moisture in each of the six orchard zones.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "No measurement unit, accuracy, or sampling frequency is specified for soil moisture.",
        "The number of zones is given in B1 as six, but this requirement does not state it."
      ],
      "confidence": 0.9,
      "inferred_notes": ["Zone count of six is taken from B1 (context), not from this requirement."]
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall open the valve of a zone when its soil moisture falls below the configured threshold.",
      "normalized_text": "The system shall open the valve of a zone when the measured soil moisture of that zone falls below the configured threshold.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The threshold value and its unit are not specified; 'configured threshold' has no stated value.",
        "It is not stated who configures the threshold or how it is configured.",
        "The source does not state when the valve closes."
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
      "normalized_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "forecast predicted rainfall",
          "operator": ">",
          "value": "5",
          "unit": "mm",
          "source_quote": "predicts more than 5 mm of rain"
        },
        {
          "parameter": "forecast horizon",
          "operator": "=",
          "value": "24",
          "unit": "hours",
          "source_quote": "in the next 24 hours"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Scheduled irrigation' is not defined (schedule source and timing are not stated).",
        "The forecast source is not named in this requirement; B1 identifies the regional weather service as the external data source."
      ],
      "confidence": 0.9,
      "inferred_notes": ["The forecast is assumed to come from the regional weather service named in B1."]
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The pump shall only run while at least one zone valve is open.",
      "normalized_text": "The system shall run the pump only while at least one zone valve is open.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The system shall record the water volume used per zone and per day.",
      "normalized_text": "The system shall record the water volume used per zone and per day.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "No unit is specified for the water volume (e.g., litres or cubic metres).",
        "The method of measuring water volume per zone is not stated."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The farmer shall be able to view moisture levels and water consumption on a web dashboard.",
      "normalized_text": "The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The source does not state how current or how frequently updated the displayed values must be."
      ],
      "confidence": 0.9,
      "inferred_notes": ["B2 refers to the 'orchard owner' while this requirement refers to the 'farmer'. The source does not say whether these are the same actor."]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
      "normalized_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Indicates a burst pipe' is not defined; no flow threshold, pattern, or rule is given.",
        "The alarm recipient and alarm form are not specified.",
        "No response time is given for stopping the pump or raising the alarm."
      ],
      "confidence": 0.85,
      "inferred_notes": ["This is a safety-related behaviour, but it describes what the system does, so it is classified as functional."]
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Sensor nodes shall operate for at least two years on one battery set.",
      "normalized_text": "The sensor nodes shall operate for at least two years on one battery set.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "battery operating duration",
          "operator": ">=",
          "value": "2",
          "unit": "years",
          "source_quote": "operate for at least two years on one battery set"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The number of sensor nodes is not stated.",
        "The operating and environmental conditions under which the battery life applies are not stated.",
        "The battery type or capacity is not specified."
      ],
      "confidence": 0.85,
      "inferred_notes": ["Subtype 'reliability' is assigned to battery endurance; the source does not name a subtype."]
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The dashboard should be simple enough for farmers with little computer experience.",
      "normalized_text": "The dashboard should be simple enough for farmers with little computer experience to use.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Simple enough' is vague and has no measurable value.",
        "'Little computer experience' is not defined and cannot be tested as stated.",
        "The source uses 'should' rather than 'shall', so the obligation is weaker."
      ],
      "confidence": 0.8,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document has no requirement IDs, so R-001 to R-009 were assigned in source order.",
    "Block B1 contains context only (orchard size, zones, well and pump, external weather service) and was not extracted as requirements.",
    "Context statements in B2 (manual irrigation twice a week) and B3 (sandy loam soil) were not extracted as requirements.",
    "The configured moisture threshold has no value, so no numeric constraint was recorded for R-002.",
    "The water volume unit is missing from R-005.",
    "The flow criterion for burst-pipe detection (R-007) is undefined.",
    "The actor is 'orchard owner' in B2 and 'farmer' in B3 and B4, which may be the same person but is not stated.",
    "R-009 uses 'should' while the other requirements use 'shall'.",
    "No response times, accuracy values, or availability targets are stated anywhere in the document."
  ]
}
```