```json
{
  "requirements": [
    {
      "id": "ACC-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.",
      "normalized_text": "The ACC shall allow the driver to activate ACC and set a target speed from 30 km/h to 180 km/h.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "target speed", "operator": ">=", "value": "30", "unit": "km/h",
         "source_quote": "set a target speed between 30 and 180 km/h"},
        {"parameter": "target speed", "operator": "<=", "value": "180", "unit": "km/h",
         "source_quote": "set a target speed between 30 and 180 km/h"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "ACC-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "ACC shall maintain the set speed when no vehicle is detected ahead.",
      "normalized_text": "The ACC shall maintain the set speed when no preceding vehicle is detected ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'ahead' has no stated detection distance in this requirement; the detection range is only given in ACC-03"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
      "normalized_text": "The ACC shall detect a preceding vehicle in the same lane at distances up to 150 m ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "detection distance ahead", "operator": "<=", "value": "150", "unit": "m",
         "source_quote": "detect a preceding vehicle in the same lane up to 150 m ahead"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'up to 150 m' does not state whether 150 m is a minimum or maximum detection range; '<=' is a reading of 'up to'"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "ACC-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
      "normalized_text": "The ACC shall adjust the vehicle speed to maintain the driver-selected time gap to the preceding vehicle.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no tolerance or accuracy is stated for maintaining the time gap"],
      "confidence": 0.9,
      "inferred_notes": ["Selectable time gap values are defined in ACC-05."]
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
        {"parameter": "selectable time gap", "operator": "in", "value": "1.0, 1.5, 2.0", "unit": "s",
         "source_quote": "select one of three time gaps: 1.0 s, 1.5 s or 2.0 s"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "ACC-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "ACC shall deactivate immediately when the driver presses the brake pedal.",
      "normalized_text": "The ACC shall deactivate when the driver presses the brake pedal.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["vague term 'immediately' has no measurable response time"],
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
      "ambiguity": ["'ACC braking limit' is not given a value in this requirement", "timing of the acoustic and visual warning is not specified"],
      "confidence": 0.85,
      "inferred_notes": ["The relationship between the 'ACC braking limit' and the deceleration limit in ACC-08 is not stated in the source."]
    },
    {
      "id": "ACC-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The deceleration commanded by ACC shall not exceed 3.5 m/s².",
      "normalized_text": "The ACC shall command a deceleration that does not exceed 3.5 m/s².",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "commanded deceleration", "operator": "<=", "value": "3.5", "unit": "m/s²",
         "source_quote": "The deceleration commanded by ACC shall not exceed 3.5 m/s²"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
      "normalized_text": "The ACC function shall be developed according to ISO 26262 at ASIL B.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the source does not specify which ISO 26262 work products or evidence are required to demonstrate ASIL B compliance"],
      "confidence": 0.9,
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
        {"parameter": "reaction time after cut-in vehicle detection", "operator": "<=", "value": "300", "unit": "ms",
         "source_quote": "react to a cut-in vehicle within 300 ms of its detection"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'react' is not defined; the observable reaction expected of ACC is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 (title, introduction, background) are context and were not extracted as requirements.",
    "Requirements ACC-01 to ACC-10 are numbered in the source; the document has no gaps in numbering.",
    "The document contains no explicit acceptance criteria section; acceptance_criteria arrays are therefore empty.",
    "ACC-07 refers to an 'ACC braking limit' that is not quantified in the document; ACC-08 gives a deceleration limit of 3.5 m/s² for commanded deceleration, but the source does not state that these are the same limit.",
    "ACC-03 ('up to 150 m') is ambiguous as to whether 150 m is a minimum or maximum detection range.",
    "Several requirements use undefined or unmeasured terms ('immediately' in ACC-06, 'react' in ACC-10, 'acoustically and visually' timing in ACC-07) that should be clarified before verification."
  ]
}
```