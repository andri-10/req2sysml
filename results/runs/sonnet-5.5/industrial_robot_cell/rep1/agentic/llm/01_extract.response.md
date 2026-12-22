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
      "ambiguity": [
        "'reject' is not defined (e.g. diverted, marked, or stopped) and the detection method is not specified"
      ],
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
      "inferred_notes": [
        "The source names the operator as the actor; the system (cell/operator panel) obligation is inferred in the normalized text."
      ]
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
      "ambiguity": [
        "No interface, data format or deadline after shift end is specified"
      ],
      "confidence": 0.95,
      "inferred_notes": [
        "The MES is described as external in the introduction (B1), so this is an interface to an external system."
      ]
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
        {
          "parameter": "robot speed in collaborative zone when person present",
          "operator": "=",
          "value": "250",
          "unit": "mm/s",
          "source_quote": "reduce its speed to 250 mm/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Unclear whether 250 mm/s is a maximum or an exact speed",
        "'collaborative zone' is not defined and no time limit for the speed reduction is given"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Operator '=' is taken from 'reduce its speed to'; it may be intended as an upper limit (<=)."
      ]
    },
    {
      "id": "RC-N2",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pressing an emergency stop button shall stop all robot motion within 500 ms.",
      "normalized_text": "The robot shall stop all motion within 500 ms of an emergency stop button being pressed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "emergency stop response time",
          "operator": "<=",
          "value": "500",
          "unit": "ms",
          "source_quote": "within 500 ms"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Number and location of emergency stop buttons are not specified"
      ],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "RC-N3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
      "normalized_text": "The contact force of the robot on a human body region shall not exceed the limits defined in ISO/TS 15066.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Limit values are only referenced via ISO/TS 15066, with no numeric value or unit stated in the source",
        "Edition/version of the standard is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Also a compliance requirement with respect to ISO/TS 15066; classified as safety."
      ]
    },
    {
      "id": "RC-N4",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The cycle time per board shall not exceed 45 seconds.",
      "normalized_text": "The cell shall complete the cycle time per board in no more than 45 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "cycle time per board",
          "operator": "<=",
          "value": "45",
          "unit": "seconds",
          "source_quote": "shall not exceed 45 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Start and end of the cycle are not defined"
      ],
      "confidence": 0.93,
      "inferred_notes": [
        "B2 states cycle times are agreed with production planning, which relates to this value but is not itself a requirement."
      ]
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
        {
          "parameter": "component placement positional accuracy",
          "operator": "<=",
          "value": "±0.1",
          "unit": "mm",
          "source_quote": "positional accuracy of ±0.1 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Actor is not stated explicitly",
        "Measurement method and conditions for verifying accuracy are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The robot is assumed to be the placing actor based on RC-F1."
      ]
    }
  ],
  "notes": [
    "B1 (introduction) and B2 (background) contain context and are not requirements.",
    "The MES is stated as external (B1).",
    "No acceptance criteria are explicitly stated in the document."
  ]
}
```