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
      "ambiguity": ["no adaptation frequency, bounds or algorithm criteria stated"],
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
      "ambiguity": ["'next signal cycle' is not defined in time units; cycle length not stated"],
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
      "ambiguity": ["actor not stated explicitly (assumed controller)", "no limits on extension/advancement and no tram detection distance or conflict rules with pedestrian service (TS-02)"],
      "confidence": 0.9,
      "inferred_notes": ["The actor 'controller' is inferred from context; the source states only 'Approaching trams shall receive priority'."]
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
      "ambiguity": ["no tolerance on the reporting interval", "message format and protocol not stated"],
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
      "ambiguity": ["'predefined fixed-time plan' content not specified", "no response time or authentication stated"],
      "confidence": 0.9,
      "inferred_notes": ["The TMC is described as external; the requirement is therefore interpreted as a capability of the controller rather than of the TMC."]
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
        {"parameter": "switch-over time to flashing amber", "operator": "<=", "value": "300", "unit": "ms", "source_quote": "within 300 ms"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["start of the 300 ms interval (detection vs. occurrence of the conflict) is not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Could also be classified as functional (safe-state behaviour); classified as safety because of the timing constraint and hazard-mitigation purpose."]
    },
    {
      "id": "TS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.",
      "normalized_text": "Pedestrian green times shall be long enough to allow crossing at a walking speed of 1.2 m/s.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "pedestrian walking speed", "operator": "=", "value": "1.2", "unit": "m/s", "source_quote": "walking speed of 1.2 m/s"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'long enough' is not quantified; crossing distance is not stated", "actor not stated explicitly"],
      "confidence": 0.85,
      "inferred_notes": ["Classified as safety since it protects pedestrians; could alternatively be seen as a functional timing rule."]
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
      "ambiguity": ["no detector failure detection criteria or time limit stated", "'the fixed-time plan' presumed to be the predefined plan of TS-05 but not stated"],
      "confidence": 0.9,
      "inferred_notes": ["Assumed that 'the fixed-time plan' refers to the predefined fixed-time plan in TS-05."]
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
      "ambiguity": ["'equipment' is not defined (controller only, or also detectors and signal heads)", "humidity and other environmental conditions not stated"],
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
      "ambiguity": ["edition/version of EN 12675 not stated", "applicable clauses and conformance level not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 are context (system description, traffic volume) and were not extracted as requirements.",
    "B3 is the table header and was not extracted.",
    "All requirements have priority 'M' in the source; the output schema has no priority field, so it is not captured.",
    "TS-05 and TS-08 both refer to a fixed-time plan; the document does not define it, and TS-08 uses 'the fixed-time plan' without a reference to TS-05.",
    "TS-02 (serve pedestrian in next cycle) and TS-03 (tram priority) may conflict; the document gives no precedence rule."
  ]
}
```