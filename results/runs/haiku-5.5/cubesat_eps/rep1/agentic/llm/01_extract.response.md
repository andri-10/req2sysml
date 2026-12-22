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
      "ambiguity": ["No harvesting efficiency or minimum harvested power is stated"],
      "confidence": 0.9,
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
      "ambiguity": ["No battery capacity or required eclipse duration is stated"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-030",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
      "normalized_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "regulated bus voltage", "operator": "=", "value": "3.3", "unit": "V", "source_quote": "regulated 3.3 V and 5 V buses"},
        {"parameter": "regulated bus voltage", "operator": "=", "value": "5", "unit": "V", "source_quote": "regulated 3.3 V and 5 V buses"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "No voltage tolerance is stated for the regulated buses",
        "No voltage range is stated for the unregulated battery bus"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Operator '=' is an interpretation of the nominal bus voltages; the source gives no tolerance."]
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
      "ambiguity": ["'current-limited' has no current limit value or units stated"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-050",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "normalized_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'on request' does not define the request mechanism or interface",
        "No reporting latency or data accuracy is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-060",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage is below 6.4 V.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery voltage", "operator": "<", "value": "6.4", "unit": "V", "source_quote": "battery voltage drops below 6.4 V"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'non-essential loads' is not defined or listed",
        "No restore threshold or hysteresis is stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-070",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The EPS shall heat the battery when its temperature falls below 0 °C.",
      "normalized_text": "The EPS shall heat the battery when the battery temperature is below 0 °C.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery temperature", "operator": "<", "value": "0", "unit": "°C", "source_quote": "its temperature falls below 0 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No target temperature or heating stop condition is stated"],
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
        {"parameter": "orbit-average power", "operator": ">=", "value": "6", "unit": "W", "source_quote": "orbit-average power of at least 6 W at end of life"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'end of life' is not defined (no mission duration or degradation basis given)"],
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
        {"parameter": "total mass", "operator": "<=", "value": "350", "unit": "g", "source_quote": "total mass not exceeding 350 g"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["It is not stated whether harnesses or connectors are included in the mass"],
      "confidence": 0.9,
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
      "ambiguity": ["No recovery time or post-recovery state is stated"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-110",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "normalized_text": "The EPS shall withstand a total ionising dose of at least 10 krad.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "total ionising dose", "operator": ">=", "value": "10", "unit": "krad", "source_quote": "withstand a total ionising dose of 10 krad"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "No dose rate, test method or end-of-life reference is stated for the radiation requirement"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Operator '>=' is interpreted from 'withstand'; the source gives a single dose value."]
    }
  ],
  "notes": [
    "Block B1 is a descriptive scope statement and was not extracted as a requirement.",
    "Block B2 ('1. Context': 'The satellite will operate in a 550 km sun-synchronous orbit.') is context, not a requirement, and was not extracted.",
    "No acceptance criteria are stated anywhere in the document, so all acceptance_criteria arrays are empty.",
    "No TBD markers were found.",
    "The document defines no interfaces or protocols for the OBC and payload, so requirements that involve them (EPS-040, EPS-050) cannot be fully verified.",
    "The term 'end of life' (EPS-080) and the radiation test conditions (EPS-110) are not defined in the document.",
    "Requirement IDs follow the source as written (EPS-010 to EPS-110) in document order."
  ]
}
```