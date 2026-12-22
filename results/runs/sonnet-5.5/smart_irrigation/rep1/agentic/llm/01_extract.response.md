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
      "ambiguity": ["measurement frequency, accuracy and unit are not specified"],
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
      "ambiguity": ["threshold value, unit and who configures it are not specified"],
      "confidence": 0.95,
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
        {"parameter": "forecast rain", "operator": ">", "value": "5", "unit": "mm", "source_quote": "more than 5 mm of rain"},
        {"parameter": "forecast horizon", "operator": "=", "value": "24", "unit": "hours", "source_quote": "in the next 24 hours"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the schedule is not defined in the document"],
      "confidence": 0.9,
      "inferred_notes": ["The forecast comes from the regional weather service mentioned in B1 (external data source)."]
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
      "confidence": 0.85,
      "inferred_notes": ["Could alternatively be classified as a safety constraint on pump operation."]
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
      "ambiguity": ["unit of volume and retention period are not specified"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The farmer shall be able to view moisture levels and water consumption on a web dashboard.",
      "normalized_text": "The system shall provide a web dashboard on which the farmer can view moisture levels and water consumption.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["time resolution and scope (per zone or overall) of displayed data are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": ["burst-pipe detection criterion (flow threshold) is not defined", "alarm recipient and mechanism are not specified", "flow measurement is not otherwise specified as a requirement"],
      "confidence": 0.9,
      "inferred_notes": []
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
        {"parameter": "battery operating life", "operator": ">=", "value": "two", "unit": "years", "source_quote": "at least two years on one battery set"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["battery set type and operating conditions are not specified"],
      "confidence": 0.8,
      "inferred_notes": ["Could alternatively be classified as environmental/physical or maintainability."]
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
      "ambiguity": ["'simple enough' is vague and has no measurable value", "'little computer experience' is not defined"],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "B1 is context (orchard size, zones, well, external weather service) and contains no requirements.",
    "Non-requirement statements ignored: 'The orchard owner currently irrigates manually twice a week' (B2) and 'Soil in the orchard is mostly sandy loam' (B3).",
    "No requirement IDs are present in the source; sequential IDs R-001 to R-009 were assigned.",
    "The document does not define the interface to the regional weather service."
  ]
}
```