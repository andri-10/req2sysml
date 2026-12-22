```json
{
  "requirements": [
    {
      "id": "EPS-010",
      "id_from_source": true,
      "block": "B3",
      "original_text": "EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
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
      "original_text": "EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "normalized_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EPS-030",
      "id_from_source": true,
      "block": "B5",
      "original_text": "EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
      "normalized_text": "The EPS shall provide a regulated 3.3 V bus, a regulated 5 V bus and an unregulated battery bus.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "regulated bus voltage", "operator": "=", "value": "3.3", "unit": "V", "source_quote": "regulated 3.3 V"},
        {"parameter": "regulated bus voltage", "operator": "=", "value": "5", "unit": "V", "source_quote": "5 V buses"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["no voltage regulation tolerance specified"],
      "confidence": 0.9,
      "inferred_notes": ["Bus voltages are read as nominal values; no tolerance is stated."]
    },
    {
      "id": "EPS-040",
      "id_from_source": true,
      "block": "B6",
      "original_text": "EPS-040 Each payload output shall have an individually switchable, current-limited channel.",
      "normalized_text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["current limit value is not specified", "subject is not stated explicitly (EPS assumed)"],
      "confidence": 0.85,
      "inferred_notes": ["The subject is taken to be the EPS since the payload is external to it."]
    },
    {
      "id": "EPS-050",
      "id_from_source": true,
      "block": "B7",
      "original_text": "EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "normalized_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no response time, resolution or accuracy specified", "interface to the OBC is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-060",
      "id_from_source": true,
      "block": "B8",
      "original_text": "EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery voltage threshold for load shedding", "operator": "<", "value": "6.4", "unit": "V", "source_quote": "below 6.4 V"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'non-essential loads' is not defined", "no hysteresis or restoration condition stated"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-070",
      "id_from_source": true,
      "block": "B9",
      "original_text": "EPS-070 The EPS shall heat the battery when its temperature falls below 0 °C.",
      "normalized_text": "The EPS shall heat the battery when the battery temperature falls below 0 °C.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery temperature threshold for heating", "operator": "<", "value": "0", "unit": "°C", "source_quote": "below 0 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["no target temperature or heater switch-off condition stated"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-080",
      "id_from_source": true,
      "block": "B10",
      "original_text": "EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "normalized_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "orbit-average power", "operator": ">=", "value": "6", "unit": "W", "source_quote": "at least 6 W"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'end of life' duration is not defined"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-090",
      "id_from_source": true,
      "block": "B11",
      "original_text": "EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.",
      "normalized_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
      "type": "non-functional",
      "subtype": "physical",
      "constraints": [
        {"parameter": "total mass of EPS boards and battery", "operator": "<=", "value": "350", "unit": "g", "source_quote": "not exceeding 350 g"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["solar arrays are not stated as included or excluded from the mass"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-100",
      "id_from_source": true,
      "block": "B12",
      "original_text": "EPS-100 The EPS shall recover automatically from a single-event latch-up.",
      "normalized_text": "The EPS shall recover automatically from a single-event latch-up.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no recovery time specified"],
      "confidence": 0.85,
      "inferred_notes": ["Could alternatively be classed as functional (fault recovery behaviour)."]
    },
    {
      "id": "EPS-110",
      "id_from_source": true,
      "block": "B13",
      "original_text": "EPS-110 The EPS shall withstand a total ionising dose of 10 krad.",
      "normalized_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "total ionising dose", "operator": ">=", "value": "10", "unit": "krad", "source_quote": "total ionising dose of 10 krad"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["shielding conditions and 'withstand' (continued full operation vs. survival) are not defined"],
      "confidence": 0.85,
      "inferred_notes": ["Operator '>=' is inferred: the EPS must withstand at least 10 krad."]
    }
  ],
  "notes": [
    "B1 (EPS description) and B2 (550 km sun-synchronous orbit context) are context, not requirements, and were not extracted.",
    "No acceptance criteria are stated anywhere in the document.",
    "No TBD markers are present."
  ]
}
```