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
      "ambiguity": [
        "The feeder type and the component types are not specified.",
        "No insertion success criteria are stated (see RC-F3 for missing-component rejection)."
      ],
      "confidence": 0.95,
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
      "ambiguity": [
        "No accuracy or tolerance is stated for the position and orientation determination.",
        "The vision system is not specified as part of the cell or as an external system."
      ],
      "confidence": 0.95,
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
        "The method for detecting a missing component after insertion is not stated.",
        "The rejection mechanism (e.g., how a board is marked or diverted) is not specified."
      ],
      "confidence": 0.9,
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
      "ambiguity": [
        "The term 'finished boards' is not defined (e.g., whether it excludes rejected boards).",
        "The transport mechanism and the outfeed conveyor interface are not specified."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-F5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The operator shall be able to select the product variant on the operator panel.",
      "normalized_text": "The operator shall be able to select the product variant on the operator panel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The set of available product variants is not specified.",
        "The operator panel is not described (type, location, or interface)."
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
        "The MES interface, message format, and transmission mechanism are not specified; the MES is described as external.",
        "The reporting trigger ('after each shift') does not define how shift boundaries are determined.",
        "Whether the report includes any data beyond the good and rejected counts is not stated."
      ],
      "confidence": 0.9,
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
        {
          "parameter": "robot speed (reduced, when a person enters the collaborative zone)",
          "operator": "<=",
          "value": "250",
          "unit": "mm/s",
          "source_quote": "reduce its speed to 250 mm/s when a person enters the collaborative zone"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The source says 'reduce ... to 250 mm/s', which is read here as a maximum speed limit; the exact speed mode (exact target versus upper bound) is not explicit.",
        "The detection method for a person entering the collaborative zone is not specified.",
        "The collaborative zone is not defined (dimensions or location)."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-N2",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pressing an emergency stop button shall stop all robot motion within 500 ms.",
      "normalized_text": "The system shall stop all robot motion within 500 ms of an emergency stop button being pressed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "emergency stop response time (stop all robot motion)",
          "operator": "<=",
          "value": "500",
          "unit": "ms",
          "source_quote": "stop all robot motion within 500 ms"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The start event for the 500 ms interval (button press versus stop signal activation) is not precisely defined.",
        "The source does not state whether the robot must remain stopped or how the stop is categorised."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-N3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
      "normalized_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The contact force limits are not quantified in the document; they are only referenced via ISO/TS 15066.",
        "The specific body regions and the applicable limit values are not identified.",
        "The edition/version of ISO/TS 15066 is not specified."
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Compliance with an external standard is referenced; the applicable subtype could also be 'compliance', but 'safety' is assigned because the requirement concerns human contact force."
      ]
    },
    {
      "id": "RC-N4",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The cycle time per board shall not exceed 45 seconds.",
      "normalized_text": "The cycle time per board shall not exceed 45 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "cycle time per board",
          "operator": "<=",
          "value": "45",
          "unit": "seconds",
          "source_quote": "The cycle time per board shall not exceed 45 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The start and end points of the cycle time measurement are not defined.",
        "Section 1 states cycle times are agreed with the production planning department; the agreed value is not referenced here, so it is unclear whether 45 seconds is that agreed value."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-N5",
      "id_from_source": true,
      "block": "B13",
      "original_text": "Components shall be placed with a positional accuracy of ±0.1 mm.",
      "normalized_text": "The cell shall place components with a positional accuracy of ±0.1 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "positional accuracy of placed components",
          "operator": "±",
          "value": "0.1",
          "unit": "mm",
          "source_quote": "placed with a positional accuracy of ±0.1 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The reference frame or datum for positional accuracy is not specified.",
        "The measurement method and the measurement conditions are not stated.",
        "The requirement has no explicit actor; it is written in passive voice ('Components shall be placed')."
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 6 functional requirements (RC-F1 to RC-F6) and 5 non-functional requirements (RC-N1 to RC-N5), all with source-assigned IDs.",
    "Block B1 (system description, including the external MES) and block B2 ('Cycle times are agreed with the production planning department.') are context and background statements, not requirements, and were excluded.",
    "No acceptance criteria are stated in the source; the acceptance_criteria arrays are empty to avoid inventing criteria. Stated thresholds appear only within the requirement statements and are captured in constraints.",
    "RC-N3 references ISO/TS 15066 without stating numeric limits, so it has no constraints entry.",
    "RC-N5 uses the '±' operator, which is not a standard inequality; it is preserved as written.",
    "RC-N1 uses 'reduce ... to 250 mm/s' rather than an explicit 'not exceed' phrasing; the constraint is recorded as <= 250 mm/s and the ambiguity is flagged.",
    "The document has no explicit actor for RC-N5 and uses passive voice; the normalized text assigns the cell as the actor.",
    "Several functional requirements lack defined terms or interfaces (feeder, outfeed conveyor, operator panel, MES reporting format), which may need clarification in a later review."
  ]
}
```