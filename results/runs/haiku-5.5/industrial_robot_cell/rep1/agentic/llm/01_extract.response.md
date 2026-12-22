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
        "'feeder' is not defined; feeder type and interface are not specified",
        "no acceptance criteria stated for pick or insertion success"
      ],
      "confidence": 0.9,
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
        "no measurement accuracy or tolerance stated for position and orientation",
        "'before insertion' gives no timing bound"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-F3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The cell shall reject boards on which a component is missing after insertion.",
      "normalized_text": "The assembly cell shall reject any circuit board on which a component is missing after insertion.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "method for detecting a missing component is not specified",
        "reject mechanism and handling of rejected boards are not specified",
        "'a component' does not identify which components are checked"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "RC-F4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The cell shall transport finished boards to the outfeed conveyor.",
      "normalized_text": "The assembly cell shall transport finished circuit boards to the outfeed conveyor.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'finished' is not defined; it is unclear whether rejected boards are excluded",
        "transport mechanism and interface to the outfeed conveyor are not specified"
      ],
      "confidence": 0.85,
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
        "the set of available product variants is not defined",
        "effect of a variant selection on the cell's behaviour is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-F6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
      "normalized_text": "The assembly cell shall report the number of good and rejected boards to the external MES after each shift.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "MES interface, protocol and data format are not specified",
        "start and end of a 'shift' are not defined",
        "reporting trigger and timing tolerance are not specified"
      ],
      "confidence": 0.85,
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
          "parameter": "robot speed when person enters collaborative zone",
          "operator": "=",
          "value": "250",
          "unit": "mm/s",
          "source_quote": "reduce its speed to 250 mm/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'collaborative zone' is not defined and its boundaries are not specified",
        "method for detecting a person entering the zone is not specified",
        "speed level to return to after the person leaves the zone is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "operator '=' assumed from 'reduce its speed to 250 mm/s'; the source does not state whether 250 mm/s is a maximum or an exact value"
      ]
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
          "parameter": "emergency stop response time",
          "operator": "<=",
          "value": "500",
          "unit": "ms",
          "source_quote": "stop all robot motion within 500 ms"
        }
      ],
      "acceptance_criteria": [
        "stop all robot motion within 500 ms"
      ],
      "ambiguity": [
        "the actor responsible for the stop is not named; the subject is implicit ('Pressing ... shall stop')",
        "it is not stated whether the stop is a protective stop or a safe-torque-off stop"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-N3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
      "normalized_text": "The contact force of the robot on any human body region shall not exceed the limits defined in ISO/TS 15066.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no numeric force or pressure limits are stated; the limits are only referenced",
        "edition or version of ISO/TS 15066 is not specified",
        "the body regions and the applicable limit values for each are not identified in this document"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "subtype 'safety' chosen because the requirement concerns human contact; it could also be classed as 'compliance' since it references a standard"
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
          "unit": "s",
          "source_quote": "The cycle time per board shall not exceed 45 seconds."
        }
      ],
      "acceptance_criteria": [
        "cycle time per board shall not exceed 45 seconds"
      ],
      "ambiguity": [
        "'cycle time' is not defined; start and end points of the measurement are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "RC-N5",
      "id_from_source": true,
      "block": "B13",
      "original_text": "Components shall be placed with a positional accuracy of ±0.1 mm.",
      "normalized_text": "Components shall be placed with a positional accuracy of ±0.1 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "component placement positional accuracy",
          "operator": "±",
          "value": "0.1",
          "unit": "mm",
          "source_quote": "positional accuracy of ±0.1 mm"
        }
      ],
      "acceptance_criteria": [
        "positional accuracy of ±0.1 mm"
      ],
      "ambiguity": [
        "the reference frame for the accuracy is not specified (e.g. per axis or radial, relative to the board or to the feature)",
        "the actor performing the placement is implicit ('Components shall be placed')"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 11 requirements: 6 functional (RC-F1 to RC-F6) and 5 non-functional (RC-N1 to RC-N5).",
    "Background section B2 states that cycle times are agreed with the production planning department, but no value is given there; the 45 s limit in RC-N4 is the only cycle time figure in the document and its agreement status is not confirmed.",
    "The MES is stated to be external (B1), but no interface requirements (protocol, data format, connection) are given for RC-F6.",
    "No verification method or explicit acceptance criteria are stated for most requirements; acceptance_criteria are populated only where the source gives a measurable condition.",
    "RC-N3 references ISO/TS 15066 without a version and without numeric limits, so it is not testable as written.",
    "The document does not define 'collaborative zone', 'finished board', 'shift' or 'cycle time', which affects RC-N1, RC-F4, RC-F6 and RC-N4.",
    "RC-N2 and RC-N1 are both safety requirements with no stated link to each other or to the emergency stop behaviour during speed reduction."
  ]
}
```