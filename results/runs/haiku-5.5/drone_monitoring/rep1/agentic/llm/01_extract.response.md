```json
{
  "requirements": [
    {
      "id": "DM-1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
      "normalized_text": "The drone shall autonomously fly a pre-planned route along the pipeline using GNSS waypoints.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Accuracy with which the drone must follow the route is not stated",
        "Actor responsible for pre-planning the route is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "DM-2 The drone shall capture thermal images of the pipeline during flight.",
      "normalized_text": "The drone shall capture thermal images of the pipeline during flight.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Image resolution, frame rate and pipeline coverage requirements are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "DM-3 The system shall detect temperature anomalies that indicate possible leaks.",
      "normalized_text": "The system shall detect temperature anomalies that indicate possible leaks.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Temperature anomaly' has no defined threshold or criterion",
        "'Possible leaks' has no defined detection accuracy or false-positive/negative limits",
        "Location of detection (onboard or at ground control station) is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "DM-4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position.",
      "normalized_text": "The system shall transmit detected anomalies to the ground control station together with their GNSS position.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Transmission latency and delivery reliability are not stated",
        "Accuracy of the GNSS position is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
      "normalized_text": "The drone shall automatically return to the launch point when the battery charge drops below 25 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "battery charge",
          "operator": "<",
          "value": "25",
          "unit": "%",
          "source_quote": "when the battery charge drops below 25 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Behaviour after reaching the launch point (e.g. landing) is not stated",
        "Whether the battery threshold is measured against total or usable capacity is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
      "normalized_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "datalink loss duration",
          "operator": ">",
          "value": "10",
          "unit": "seconds",
          "source_quote": "the datalink is lost for more than 10 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The condition for the datalink being 'lost' is not defined",
        "Behaviour after returning to the launch point is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-7",
      "id_from_source": true,
      "block": "B9",
      "original_text": "DM-7 The operator shall be able to abort the mission from the ground control station at any time.",
      "normalized_text": "The system shall allow the operator to abort the mission from the ground control station at any time.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The drone's resulting behaviour after abort (e.g. land, return) is not stated",
        "Maximum latency between the abort command and its execution is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-8",
      "id_from_source": true,
      "block": "B10",
      "original_text": "DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
      "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "flight endurance",
          "operator": ">=",
          "value": "40",
          "unit": "minutes",
          "source_quote": "a flight endurance of at least 40 minutes with the thermal payload"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Environmental and operating conditions under which endurance is measured (e.g. wind, temperature, battery state) are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-9",
      "id_from_source": true,
      "block": "B11",
      "original_text": "DM-9 The datalink shall have a range of at least 5 km in line of sight.",
      "normalized_text": "The datalink shall have a range of at least 5 km in line of sight.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "datalink range",
          "operator": ">=",
          "value": "5",
          "unit": "km",
          "source_quote": "a range of at least 5 km in line of sight"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Required data rate and link reliability over the range are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
      "normalized_text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "obstacle size",
          "operator": ">",
          "value": "0.5",
          "unit": "m",
          "source_quote": "obstacles larger than 0.5 m in its flight path"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Avoid collisions' has no measurable success rate or criterion",
        "Sensor or method used to detect obstacles is not stated",
        "Requirement for obstacles of 0.5 m or smaller is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because it describes a behaviour; it is safety-related, and the source does not specify a safety subtype"
      ]
    },
    {
      "id": "DM-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "DM-11 The drone shall be operable in wind speeds up to 12 m/s.",
      "normalized_text": "The drone shall be operable in wind speeds up to 12 m/s.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "wind speed",
          "operator": "<=",
          "value": "12",
          "unit": "m/s",
          "source_quote": "operable in wind speeds up to 12 m/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Operable' is not defined; which functions must work at this wind speed is not stated",
        "Whether 12 m/s refers to sustained wind or gusts is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "DM-12",
      "id_from_source": true,
      "block": "B14",
      "original_text": "DM-12 The drone shall not exceed a flight altitude of 120 m above ground level.",
      "normalized_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "flight altitude above ground level",
          "operator": "<=",
          "value": "120",
          "unit": "m",
          "source_quote": "not exceed a flight altitude of 120 m above ground level"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Whether the limit is a hard limit enforced by the drone or an operational procedure is not stated",
        "Tolerance on the altitude limit is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'safety' is an interpretation; the source does not state a regulatory or safety basis for the altitude limit"
      ]
    }
  ],
  "notes": [
    "12 requirements (DM-1 to DM-12) were extracted from blocks B3 to B14, in source order.",
    "B1 (system description) and B2 (context: typical 20 km inspection flights) are not requirements and were not extracted.",
    "B1 states that air traffic control and the pipeline operator's asset database are external. The document places no requirements on them.",
    "The document contains no acceptance criteria, so acceptance_criteria is empty for every requirement.",
    "The document contains no TBD entries.",
    "No actor is named for pre-planning routes (DM-1) or for the location of anomaly detection (DM-3).",
    "DM-3 and DM-10 use vague terms ('temperature anomalies', 'avoid collisions') without measurable criteria.",
    "DM-10 and DM-12 are classified by interpretation (functional and safety respectively); the source does not state their categories."
  ]
}
```