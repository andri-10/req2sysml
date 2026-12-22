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
        "Measurement frequency is not stated",
        "Units and sensor type for soil moisture are not stated"
      ],
      "confidence": 0.9,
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
        "The threshold value is not given and the source does not say who configures it or in which units",
        "Valve open duration and water quantity are not specified"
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
          "parameter": "forecast rainfall",
          "operator": ">",
          "value": "5",
          "unit": "mm",
          "source_quote": "predicts more than 5 mm of rain"
        },
        {
          "parameter": "forecast look-ahead",
          "operator": "=",
          "value": "24",
          "unit": "hours",
          "source_quote": "in the next 24 hours"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The schedule that defines 'scheduled irrigation' is not described",
        "The source does not state how often the forecast is retrieved or which forecast source is used"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The forecast is presumably supplied by the regional weather service named in B1, but the requirement itself does not name it."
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
        "The unit of water volume is not stated",
        "The source does not say how the volume is measured"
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
        "The source uses both 'farmer' here and 'orchard owner' in the context text; it is unclear whether these are the same actor"
      ],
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
      "ambiguity": [
        "The flow pattern or threshold that indicates a burst pipe is not defined",
        "The form and recipient of the alarm are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Sensor nodes shall operate for at least two years on one battery set.",
      "normalized_text": "Sensor nodes shall operate for at least two years on one battery set.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "operating duration on one battery set",
          "operator": ">=",
          "value": "2",
          "unit": "years",
          "source_quote": "operate for at least two years on one battery set"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The battery type and capacity are not specified",
        "The operating conditions (load, temperature, sampling rate) under which the two years apply are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The dashboard should be simple enough for farmers with little computer experience.",
      "normalized_text": "The system should provide a dashboard that is simple enough for farmers with little computer experience.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'simple enough' is vague and has no measurable criterion",
        "The modal verb is 'should', not 'shall'; the priority of this requirement is unclear",
        "'little computer experience' is not defined"
      ],
      "confidence": 0.75,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The source document has no requirement IDs, so R-001 to R-009 were assigned in source order and id_from_source is false for all entries.",
    "Context and description statements were excluded, including the orchard size, the well and pump description, the owner's current manual irrigation, the sandy loam soil, and the regional weather service as an external data source.",
    "R-009 uses 'should' rather than 'shall'. It is included because it states a desired property, but it is flagged as ambiguous.",
    "R-007 combines stopping the pump and raising an alarm in one sentence joined by 'and'. It was not split because the source does not list the two actions separately.",
    "The source uses both 'farmer' and 'orchard owner' as actors. This is flagged in R-006 and may need clarification.",
    "The document gives no measurable values for the moisture threshold, the burst-pipe detection criterion, the water volume unit, or the soil moisture measurement method. These gaps are flagged in the relevant requirements.",
    "The source gives no acceptance criteria, so all acceptance_criteria arrays are empty.",
    "No interface requirement is stated for the external regional weather service, even though it is named as a data source in B1."
  ]
}
```