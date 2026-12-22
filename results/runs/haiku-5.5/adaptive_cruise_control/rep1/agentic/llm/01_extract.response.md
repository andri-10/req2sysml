```json
{
  "requirements": [
    {
      "id": "ACC-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.",
      "normalized_text": "The ACC system shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "target speed", "operator": ">=", "value": "30", "unit": "km/h", "source_quote": "between 30 and 180 km/h"},
        {"parameter": "target speed", "operator": "<=", "value": "180", "unit": "km/h", "source_quote": "between 30 and 180 km/h"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Unclear whether the bounds 30 km/h and 180 km/h are inclusive"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "ACC shall maintain the set speed when no vehicle is detected ahead.",
      "normalized_text": "The ACC system shall maintain the set speed when no vehicle is detected ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No speed tolerance is stated for 'maintain the set speed'"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
      "normalized_text": "The ACC system shall detect a preceding vehicle in the same lane up to 150 m ahead.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "detection range", "operator": "<=", "value": "150", "unit": "m", "source_quote": "up to 150 m ahead"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Unclear whether 'up to 150 m' is a maximum detection range or a minimum detection capability",
        "'same lane' is not defined",
        "No detection accuracy or minimum range is stated"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "ACC-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
      "normalized_text": "The ACC system shall adjust the vehicle speed to keep the driver-selected time gap to the preceding vehicle.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "No tolerance is stated for 'keep the time gap'",
        "The time gap options are defined in ACC-05, not in this requirement"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
      "normalized_text": "The ACC system shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "time gap", "operator": "in", "value": "1.0, 1.5, 2.0", "unit": "s", "source_quote": "one of three time gaps: 1.0 s, 1.5 s or 2.0 s"}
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
      "normalized_text": "The ACC system shall deactivate when the driver presses the brake pedal.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'immediately' is vague and has no measurable value"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
      "normalized_text": "The ACC system shall warn the driver both acoustically and visually when the required deceleration exceeds the ACC braking limit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'ACC braking limit' is not defined and has no value in this requirement",
        "No timing or latency is stated for the warning"
      ],
      "confidence": 0.85,
      "inferred_notes": ["The document does not state whether the 'ACC braking limit' is the deceleration limit in ACC-08. This is not assumed."]
    },
    {
      "id": "ACC-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The deceleration commanded by ACC shall not exceed 3.5 m/s².",
      "normalized_text": "The ACC system shall not command a deceleration exceeding 3.5 m/s².",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "deceleration", "operator": "<=", "value": "3.5", "unit": "m/s²", "source_quote": "The deceleration commanded by ACC shall not exceed 3.5 m/s²"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Unclear whether this limit applies in all operating conditions"],
      "confidence": 0.9,
      "inferred_notes": ["The relationship between this limit and the 'ACC braking limit' in ACC-07 is not stated in the source."]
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
      "ambiguity": ["The scope of ASIL B application (whole function or specific parts) is not stated"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "ACC-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "ACC shall react to a cut-in vehicle within 300 ms of its detection.",
      "normalized_text": "The ACC system shall react to a cut-in vehicle within 300 ms of its detection.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "reaction time", "operator": "<=", "value": "300", "unit": "ms", "source_quote": "within 300 ms of its detection"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'react' is not defined; the required reaction is not specified",
        "'cut-in vehicle' is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 (introduction and background, including the statement that the powertrain and brake systems are existing vehicle systems) are context and were not extracted as requirements.",
    "The document contains 10 requirements (ACC-01 to ACC-10), all with source IDs. No requirement has an explicit acceptance criterion, so all acceptance_criteria arrays are empty.",
    "No TBD entries were found.",
    "'Safe distance' in B1 is not quantified in any requirement. ACC-04 refers to a time gap instead.",
    "The term 'ACC braking limit' (ACC-07) is not defined in the document. Its relationship to the 3.5 m/s² limit in ACC-08 is not stated.",
    "ACC-01 combines activation and target speed setting in one sentence. It was kept as one requirement because the source lists it as one ID."
  ]
}
```