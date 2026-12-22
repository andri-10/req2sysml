```json
{
  "requirements": [
    {
      "id": "EPS-010",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
      "normalized_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EPS-020",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "normalized_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No battery capacity is specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-030",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
      "normalized_text": "The EPS shall provide a regulated 3.3 V bus, a regulated 5 V bus and an unregulated battery bus.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "regulated bus voltage", "operator": "=", "value": "3.3", "unit": "V", "source_quote": "regulated 3.3 V"},
        {"parameter": "regulated bus voltage", "operator": "=", "value": "5", "unit": "V", "source_quote": "5 V buses"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No voltage tolerance or regulation accuracy is given", "No current capacity per bus is given"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-040",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Each payload output shall have an individually switchable, current-limited channel.",
      "normalized_text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Current limit value is not specified", "Subject is not stated explicitly (EPS assumed)"],
      "confidence": 0.85,
      "inferred_notes": ["The subject 'EPS' was inferred in the normalized text, since the source names only 'each payload output'."]
    },
    {
      "id": "EPS-050",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "normalized_text": "The EPS shall report bus voltages, bus currents and battery temperature to the OBC on request.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No response time, resolution or accuracy specified", "No interface or protocol to the OBC specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-060",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery voltage threshold for load shedding", "operator": "<", "value": "6.4", "unit": "V", "source_quote": "battery voltage drops below 6.4 V"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'Non-essential loads' is not defined", "No reconnection condition or hysteresis specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-070",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The EPS shall heat the battery when its temperature falls below 0 °C.",
      "normalized_text": "The EPS shall heat the battery when the battery temperature falls below 0 °C.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery temperature threshold for heating", "operator": "<", "value": "0", "unit": "°C", "source_quote": "temperature falls below 0 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No heater switch-off temperature or target temperature specified", "'Its' could be read as referring to the EPS or the battery (battery assumed)"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-080",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "normalized_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "orbit-average power", "operator": ">=", "value": "6", "unit": "W", "source_quote": "orbit-average power of at least 6 W"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'End of life' is not defined (mission duration or degradation assumptions not given)"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-090",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
      "normalized_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
      "type": "non-functional",
      "subtype": "physical",
      "constraints": [
        {"parameter": "total mass of EPS boards and battery", "operator": "<=", "value": "350", "unit": "g", "source_quote": "total mass not exceeding 350 g"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EPS-100",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The EPS shall recover automatically from a single-event latch-up.",
      "normalized_text": "The EPS shall recover automatically from a single-event latch-up.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No recovery time specified", "'Recover' is not defined (e.g. full restoration of function)"],
      "confidence": 0.8,
      "inferred_notes": ["Classified as reliability (fault tolerance); it could also be considered functional behaviour."]
    },
    {
      "id": "EPS-110",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "normalized_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "total ionising dose withstood", "operator": ">=", "value": "10", "unit": "krad", "source_quote": "total ionising dose of 10 krad"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Operator is implied (withstand at least 10 krad); not explicit", "Silicon or other reference material for the dose is not stated"],
      "confidence": 0.85,
      "inferred_notes": ["The operator '>=' is inferred from 'withstand'."]
    }
  ],
  "notes": [
    "B1 (system description) and B2 (context: 550 km sun-synchronous orbit) are not requirements and were excluded.",
    "All requirements carry source IDs EPS-010 to EPS-110.",
    "No acceptance criteria are stated in the source, so none were extracted.",
    "The OBC and payload are external to the EPS per B1."
  ]
}
```