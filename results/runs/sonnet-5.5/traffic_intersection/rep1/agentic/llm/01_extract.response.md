```json
{
  "requirements": [
    {
      "id": "TS-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
      "normalized_text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No adaptation limits, algorithm or response behaviour specified"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "TS-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
      "normalized_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'next signal cycle' is not quantified in time; cycle length is not specified"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "TS-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Approaching trams shall receive priority by extending or advancing their green phase.",
      "normalized_text": "The controller shall give approaching trams priority by extending or advancing their green phase.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Missing explicit actor (controller assumed)", "No limits on extension/advancement or interaction with pedestrian phases", "'approaching' has no defined detection distance"],
      "confidence": 0.88,
      "inferred_notes": ["Actor 'controller' inferred from context."]
    },
    {
      "id": "TS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
      "normalized_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "reporting interval", "operator": "=", "value": "1", "unit": "minute", "source_quote": "every minute"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No tolerance on the reporting interval", "Communication protocol/format not specified"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "TS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.",
      "normalized_text": "The controller shall allow the TMC to switch it remotely to a predefined fixed-time plan.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The TMC is external; the requirement is worded on the TMC rather than the controller", "Fixed-time plan content not defined", "No time limit for switchover"],
      "confidence": 0.85,
      "inferred_notes": ["Normalized as a controller capability because the TMC is stated to be external."]
    },
    {
      "id": "TS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
      "normalized_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "switch-to-flashing-amber time", "operator": "<=", "value": "300", "unit": "ms", "source_quote": "within 300 ms"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Start of the 300 ms interval (detection vs. occurrence of conflict) not defined"],
      "confidence": 0.9,
      "inferred_notes": ["Classified as safety-related timing constraint; it also describes a functional behaviour."]
    },
    {
      "id": "TS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.",
      "normalized_text": "The controller shall set pedestrian green times long enough to cross at a walking speed of 1.2 m/s.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "walking speed", "operator": "=", "value": "1.2", "unit": "m/s", "source_quote": "walking speed of 1.2 m/s"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'long enough' depends on crossing distance, which is not specified", "Missing explicit actor"],
      "confidence": 0.85,
      "inferred_notes": ["Actor 'controller' inferred.", "Subtype safety is inferred."]
    },
    {
      "id": "TS-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
      "normalized_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Failure detection method and fallback time not specified", "'the fixed-time plan' assumed to be the predefined plan of TS-05"],
      "confidence": 0.9,
      "inferred_notes": ["Fixed-time plan assumed identical to the predefined plan in TS-05."]
    },
    {
      "id": "TS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The equipment shall operate between -25 °C and 60 °C.",
      "normalized_text": "The equipment shall operate between -25 °C and 60 °C.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "minimum operating temperature", "operator": ">=", "value": "-25", "unit": "°C", "source_quote": "between -25 °C and 60 °C"},
        {"parameter": "maximum operating temperature", "operator": "<=", "value": "60", "unit": "°C", "source_quote": "between -25 °C and 60 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'equipment' is not clearly defined (controller only or also detectors/signal heads)"],
      "confidence": 0.93,
      "inferred_notes": []
    },
    {
      "id": "TS-10",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
      "normalized_text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Standard edition/version not specified"],
      "confidence": 0.95,
      "inferred_notes": []
    }
  ],
  "notes": [
    "B1 and B2 are context, not requirements; B3 is a table header.",
    "All ten requirements are priority M (must), but the priority is not part of the output schema.",
    "No acceptance criteria are stated in the document.",
    "'Fixed-time plan' is used in TS-05 and TS-08 without a definition."
  ]
}
```