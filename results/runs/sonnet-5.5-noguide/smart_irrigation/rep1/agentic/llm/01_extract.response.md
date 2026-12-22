```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall measure the soil moisture in each zone.",
      "normalized_text": "The system shall measure the soil moisture in each zone.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "measurement frequency and accuracy are not specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall open the valve of a zone when its soil moisture falls below the configured threshold.",
      "normalized_text": "The system shall open the valve of a zone when the soil moisture of that zone falls below the configured threshold.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "threshold value is not specified and its configuration mechanism and actor are not stated",
        "no condition is stated for when the valve closes"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Threshold may be per zone or global; the source does not say."
      ]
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
          "parameter": "predicted rainfall",
          "operator": ">",
          "value": "5",
          "unit": "mm",
          "source_quote": "more than 5 mm of rain"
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
        "the term 'scheduled irrigation' is not defined elsewhere in the document",
        "behaviour when forecast data is unavailable is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The forecast comes from the regional weather service mentioned in B1."
      ]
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
      "confidence": 0.9,
      "inferred_notes": [
        "Could also be read as a safety constraint protecting the pump from dry running; the source states no rationale."
      ]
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
        "unit of volume, retention period and measurement accuracy are not specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The farmer shall be able to view moisture levels and water consumption on a web dashboard.",
      "normalized_text": "The system shall allow the farmer to view moisture levels and water consumption on a web dashboard.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "update frequency of displayed data and the time range of history are not specified",
        "authentication and access control are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Moisture levels presumably per zone; the source does not say."
      ]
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
        "the flow criterion that indicates a burst pipe is not defined",
        "alarm recipient and delivery channel are not specified",
        "no flow measurement requirement is stated separately"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Safety-related behaviour, but expressed as a functional response to a detected condition."
      ]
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
          "parameter": "battery life",
          "operator": ">=",
          "value": "two",
          "unit": "years",
          "source_quote": "at least two years"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "battery set type/capacity and operating conditions (sampling rate, temperature) are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Could alternatively be classified as physical or environmental; reliability chosen as closest fit."
      ]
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
        "vague term 'simple enough' has no measurable criterion",
        "'little computer experience' is not defined",
        "stated as 'should', so priority is lower than 'shall' requirements"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "No requirement IDs are present in the source; IDs R-001 to R-009 were assigned in document order.",
    "Context sentences were not extracted as requirements: the 12 hectare orchard with six zones, the well with electric pump, the regional weather service as external data source, manual irrigation twice a week, and the sandy loam soil.",
    "The two-year battery life constraint value is written as the word 'two' in the source and copied as such.",
    "Requirement R-009 uses 'should' while the others use 'shall'."
  ]
}
```