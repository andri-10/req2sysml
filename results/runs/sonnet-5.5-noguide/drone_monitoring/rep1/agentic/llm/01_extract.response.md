```json
{
  "requirements": [
    {
      "id": "DM-1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
      "normalized_text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "DM-2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The drone shall capture thermal images of the pipeline during flight.",
      "normalized_text": "The drone shall capture thermal images of the pipeline during flight.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "DM-3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall detect temperature anomalies that indicate possible leaks.",
      "normalized_text": "The system shall detect temperature anomalies that indicate possible leaks.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'temperature anomalies' has no measurable definition (no threshold or deviation value)",
        "no detection performance criteria (e.g. accuracy, false-alarm rate) stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Detected anomalies shall be transmitted to the ground control station together with their GNSS position.",
      "normalized_text": "The system shall transmit detected anomalies to the ground control station together with their GNSS position.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "actor not stated explicitly (passive voice)",
        "no timing stated for transmission (real-time vs. after flight)"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The transmitting actor is presumably the drone via the datalink, but the source does not say so."
      ]
    },
    {
      "id": "DM-5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
      "normalized_text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "battery charge (return-to-launch trigger)",
          "operator": "<",
          "value": "25",
          "unit": "%",
          "source_quote": "battery charge drops below 25 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "DM-6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
      "normalized_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "datalink loss duration (return-to-launch trigger)",
          "operator": ">",
          "value": "10",
          "unit": "seconds",
          "source_quote": "datalink is lost for more than 10 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "DM-7",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The operator shall be able to abort the mission from the ground control station at any time.",
      "normalized_text": "The system shall allow the operator to abort the mission from the ground control station at any time.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "behaviour of the drone after abort is not specified",
        "'at any time' not bounded (e.g. response time to abort command not stated)"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Subject of the source sentence is the operator; normalized to a system capability."
      ]
    },
    {
      "id": "DM-8",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
      "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "flight endurance",
          "operator": ">=",
          "value": "40",
          "unit": "minutes",
          "source_quote": "flight endurance of at least 40 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "test conditions (e.g. wind, temperature, battery reserve) not stated"
      ],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "DM-9",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The datalink shall have a range of at least 5 km in line of sight.",
      "normalized_text": "The datalink shall have a range of at least 5 km in line of sight.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "datalink range (line of sight)",
          "operator": ">=",
          "value": "5",
          "unit": "km",
          "source_quote": "range of at least 5 km in line of sight"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.93,
      "inferred_notes": [
        "Context section states flights typically cover 20 km of pipeline; the relationship between this and the 5 km range is not stated in the source."
      ]
    },
    {
      "id": "DM-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
      "normalized_text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "obstacle size",
          "operator": ">",
          "value": "0.5",
          "unit": "m",
          "source_quote": "obstacles larger than 0.5 m"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'larger than 0.5 m' does not specify which dimension (any, smallest, largest)",
        "avoidance method and behaviour (stop, re-route) not specified",
        "obstacle detection range / approach speed not stated"
      ],
      "confidence": 0.88,
      "inferred_notes": []
    },
    {
      "id": "DM-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The drone shall be operable in wind speeds up to 12 m/s.",
      "normalized_text": "The drone shall be operable in wind speeds up to 12 m/s.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "wind speed (operating)",
          "operator": "<=",
          "value": "12",
          "unit": "m/s",
          "source_quote": "wind speeds up to 12 m/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "unclear whether 12 m/s refers to sustained wind or gusts",
        "'operable' not defined (full performance vs. degraded)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "DM-12",
      "id_from_source": true,
      "block": "B14",
      "original_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
      "normalized_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "flight altitude",
          "operator": "<=",
          "value": "120",
          "unit": "m above ground level",
          "source_quote": "flight altitude of 120 m above ground level"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": [
        "Subtype 'safety' is inferred; the source does not state the rationale (could also be regulatory compliance)."
      ]
    }
  ],
  "notes": [
    "B1 (system overview) and B2 (context: typical 20 km inspection flights) are context, not requirements, and were not extracted.",
    "All requirements carry source IDs DM-1 to DM-12.",
    "The document mentions air traffic control and the asset database as external systems, but no interface requirements are stated for them.",
    "DM-5 and DM-6 both trigger return to launch; priority/precedence between them and with DM-7 (abort) is not specified."
  ]
}
```