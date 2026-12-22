```json
{
  "requirements": [
    {
      "id": "RC-F1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
      "normalized_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.97,
      "inferred_notes": []
    },
    {
      "id": "RC-F2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
      "normalized_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.97,
      "inferred_notes": []
    },
    {
      "id": "RC-F3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The cell shall reject boards on which a component is missing after insertion.",
      "normalized_text": "The cell shall reject boards on which a component is missing after insertion.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The detection method for a missing component is not specified", "The meaning of 'reject' (e.g. diverting to a reject bin) is not defined"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "RC-F4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The cell shall transport finished boards to the outfeed conveyor.",
      "normalized_text": "The cell shall transport finished boards to the outfeed conveyor.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.96,
      "inferred_notes": []
    },
    {
      "id": "RC-F5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The operator shall be able to select the product variant on the operator panel.",
      "normalized_text": "The cell shall allow the operator to select the product variant on the operator panel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["The subject in the source is the operator; normalized to the system as actor providing the capability."]
    },
    {
      "id": "RC-F6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
      "normalized_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Shift duration and the time limit for reporting after shift end are not specified", "Report format and interface to the MES are not specified"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "RC-N1",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
      "normalized_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "robot speed in collaborative zone", "operator": "=", "value": "250", "unit": "mm/s", "source_quote": "reduce its speed to 250 mm/s"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Unclear whether 250 mm/s is a maximum or an exact speed", "Time allowed to reach the reduced speed is not specified", "The collaborative zone is not defined in the text"],
      "confidence": 0.9,
      "inferred_notes": ["The speed is probably intended as an upper limit (<=), but the source states 'reduce ... to 250 mm/s'."]
    },
    {
      "id": "RC-N2",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pressing an emergency stop button shall stop all robot motion within 500 ms.",
      "normalized_text": "The cell shall stop all robot motion within 500 ms when an emergency stop button is pressed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "emergency stop time", "operator": "<=", "value": "500", "unit": "ms", "source_quote": "within 500 ms"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["The system element responsible is not named", "The number and location of emergency stop buttons are not specified"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "RC-N3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
      "normalized_text": "The robot shall limit its contact force on any human body region so that it does not exceed the limits of ISO/TS 15066.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Limit values are referenced to ISO/TS 15066 and not stated numerically", "The edition/version of the standard is not specified"],
      "confidence": 0.88,
      "inferred_notes": ["Could also be classed as safety; compliance chosen because the requirement is defined by reference to a standard."]
    },
    {
      "id": "RC-N4",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The cycle time per board shall not exceed 45 seconds.",
      "normalized_text": "The cell shall complete the cycle per board in no more than 45 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "cycle time per board", "operator": "<=", "value": "45", "unit": "seconds", "source_quote": "shall not exceed 45 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["The start and end points of a cycle are not defined"],
      "confidence": 0.94,
      "inferred_notes": []
    },
    {
      "id": "RC-N5",
      "id_from_source": true,
      "block": "B13",
      "original_text": "Components shall be placed with a positional accuracy of ±0.1 mm.",
      "normalized_text": "The robot shall place components with a positional accuracy of ±0.1 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "positional accuracy", "operator": "<=", "value": "±0.1", "unit": "mm", "source_quote": "positional accuracy of ±0.1 mm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["The measurement method and confidence level (e.g. statistical basis) are not specified", "The actor responsible for placement is not named"],
      "confidence": 0.9,
      "inferred_notes": ["The robot is assumed to be the actor placing components, based on RC-F1."]
    }
  ],
  "notes": [
    "Blocks B1 (introduction/context) and B2 (background statement on cycle times) were not extracted as requirements.",
    "The MES is stated to be external; the interface to it is not specified.",
    "B2 states that cycle times are agreed with production planning, which relates to RC-N4 but is not itself a requirement."
  ]
}
```