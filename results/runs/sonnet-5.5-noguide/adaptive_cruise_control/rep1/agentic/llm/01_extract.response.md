```json
{
  "requirements": [
    {
      "id": "ACC-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.",
      "normalized_text": "The ACC shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "target speed (lower bound)", "operator": ">=", "value": "30", "unit": "km/h", "source_quote": "between 30 and 180 km/h"},
        {"parameter": "target speed (upper bound)", "operator": "<=", "value": "180", "unit": "km/h", "source_quote": "between 30 and 180 km/h"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Bounds are assumed inclusive; the source does not state whether 30 and 180 km/h are included.", "Source subject is the driver; normalized to the system providing the capability."]
    },
    {
      "id": "ACC-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "ACC shall maintain the set speed when no vehicle is detected ahead.",
      "normalized_text": "The ACC shall maintain the set speed when no vehicle is detected ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "ACC-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
      "normalized_text": "The ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "detection range", "operator": ">=", "value": "150", "unit": "m", "source_quote": "up to 150 m ahead"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No detection accuracy, reliability or conditions (weather, road curvature) are specified."],
      "confidence": 0.9,
      "inferred_notes": ["'Up to 150 m' interpreted as a minimum detection range of 150 m."]
    },
    {
      "id": "ACC-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
      "normalized_text": "The ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No tolerance for the time gap control is specified."],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
      "normalized_text": "The ACC shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "selectable time gap", "operator": "=", "value": "1.0", "unit": "s", "source_quote": "1.0 s"},
        {"parameter": "selectable time gap", "operator": "=", "value": "1.5", "unit": "s", "source_quote": "1.5 s"},
        {"parameter": "selectable time gap", "operator": "=", "value": "2.0", "unit": "s", "source_quote": "2.0 s"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Source subject is the driver; normalized to the system providing the capability."]
    },
    {
      "id": "ACC-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "ACC shall deactivate immediately when the driver presses the brake pedal.",
      "normalized_text": "The ACC shall deactivate immediately when the driver presses the brake pedal.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'immediately' has no measurable value (no maximum latency)."],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
      "normalized_text": "The ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'ACC braking limit' is not quantified in this requirement (ACC-08 gives 3.5 m/s² for commanded deceleration but does not explicitly define it as this limit).", "No warning timing is specified."],
      "confidence": 0.9,
      "inferred_notes": ["The ACC braking limit is likely the 3.5 m/s² in ACC-08, but the source does not state this link."]
    },
    {
      "id": "ACC-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The deceleration commanded by ACC shall not exceed 3.5 m/s².",
      "normalized_text": "The ACC shall not command a deceleration exceeding 3.5 m/s².",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "commanded deceleration", "operator": "<=", "value": "3.5", "unit": "m/s²", "source_quote": "shall not exceed 3.5 m/s²"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.85,
      "inferred_notes": ["Subtype 'safety' is inferred; it could also be classified as performance or comfort."]
    },
    {
      "id": "ACC-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
      "normalized_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "ACC-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "ACC shall react to a cut-in vehicle within 300 ms of its detection.",
      "normalized_text": "The ACC shall react to a cut-in vehicle within 300 ms of its detection.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "reaction time to cut-in vehicle", "operator": "<=", "value": "300", "unit": "ms", "source_quote": "within 300 ms of its detection"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'react' is not defined (e.g. which action: braking, warning, speed reduction).", "'cut-in vehicle' is not defined."],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 are context/background and were not extracted as requirements.",
    "The document states that the powertrain and brake systems are existing vehicle systems; this is context, not a requirement.",
    "No acceptance criteria are stated in the source for any requirement.",
    "ACC-01, ACC-05 are written with the driver as subject; they were normalized to system capabilities."
  ]
}
```