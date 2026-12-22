```json
{
  "requirements": [
    {
      "id": "DM-1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
      "normalized_text": "The drone shall autonomously fly a pre-planned route along the pipeline using GNSS waypoints.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'pre-planned' route: the source does not state who plans the route or how it is provided to the drone"],
      "confidence": 0.9,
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
      "ambiguity": ["image resolution, capture rate and coverage of the pipeline are not specified"],
      "confidence": 0.9,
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
        "'temperature anomaly' is not defined: no temperature threshold or deviation value is given",
        "'possible leaks' gives no detection accuracy, false-alarm rate or confidence level",
        "the source does not state whether detection is performed onboard the drone or at the ground control station"
      ],
      "confidence": 0.85,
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
        "missing actor: the source does not state which element performs the transmission",
        "no timing or latency requirement for the transmission",
        "no accuracy requirement for the GNSS position"
      ],
      "confidence": 0.9,
      "inferred_notes": ["The transmitting actor is assumed to be the system (the drone); the source does not name it."]
    },
    {
      "id": "DM-5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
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
      "ambiguity": ["the source does not state the drone's behaviour after returning to the launch point (e.g. landing)"],
      "confidence": 0.95,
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
          "parameter": "datalink loss duration",
          "operator": ">",
          "value": "10",
          "unit": "seconds",
          "source_quote": "if the datalink is lost for more than 10 seconds"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the source does not define how datalink loss is detected"],
      "confidence": 0.95,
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
      "ambiguity": ["the source does not state what the drone does after a mission abort (e.g. return or land)"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "DM-8",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
      "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload installed.",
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
      "ambiguity": ["the source does not state environmental or operating conditions (e.g. wind, altitude, payload load) under which the endurance applies"],
      "confidence": 0.9,
      "inferred_notes": ["Subtype 'performance' is an inferred classification; the source does not state a category."]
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
          "parameter": "datalink range",
          "operator": ">=",
          "value": "5",
          "unit": "km",
          "source_quote": "a range of at least 5 km in line of sight"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the source does not state how range is measured or under which environmental conditions it applies"],
      "confidence": 0.9,
      "inferred_notes": ["Subtype 'performance' is an inferred classification; the source does not state a category."]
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
          "source_quote": "obstacles larger than 0.5 m in its flight path"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'avoid collisions' is not defined: the source does not state the avoidance manoeuvre or behaviour",
        "the source does not specify the sensing technology, detection range or reaction time needed to detect obstacles",
        "'flight path' is not defined: the source does not state the lateral or vertical extent of the path considered"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Classified as functional because it describes a behaviour; it is safety-related but the source does not label it as such."]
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
          "parameter": "wind speed",
          "operator": "<=",
          "value": "12",
          "unit": "m/s",
          "source_quote": "operable in wind speeds up to 12 m/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'operable' is not defined: the source does not state which functions must work, or to what degree, at this wind speed",
        "the source does not distinguish sustained wind from gusts"
      ],
      "confidence": 0.85,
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
          "parameter": "flight altitude above ground level",
          "operator": "<=",
          "value": "120",
          "unit": "m",
          "source_quote": "not exceed a flight altitude of 120 m above ground level"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Subtype 'safety' is an inferred classification; the source does not state a category or a regulatory basis for the limit."]
    }
  ],
  "notes": [
    "Blocks B1 (system description) and B2 (context: typical 20 km inspection flights) are not requirements and were excluded. B1 names external systems (air traffic control, the operator's asset database) but states no requirements for them.",
    "The source gives no acceptance criteria, so every acceptance_criteria array is empty. Quantities were recorded only as constraints.",
    "No 'TBD' entries were found. Every quantitative constraint has an explicit unit.",
    "DM-4 has no stated actor; the normalized text assumes the system. DM-1 does not say who plans the pre-planned route.",
    "DM-5, DM-6 and DM-7 each involve the drone's post-event behaviour (return, abort), but the source does not define what happens after an abort or after returning to launch.",
    "DM-10 and DM-12 are safety-related but the source does not label them as safety requirements. Subtype and type assignments for these are inferences and are recorded in inferred_notes."
  ]
}
```