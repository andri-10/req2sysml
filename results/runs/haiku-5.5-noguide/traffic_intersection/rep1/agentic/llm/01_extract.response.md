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
      "ambiguity": [
        "'adapt' has no defined adaptation method, update rate or bounds on green time changes",
        "no minimum or maximum green time values are stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "TS-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
      "normalized_text": "The controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'signal cycle' length is not defined, so the actual waiting time is not bounded",
        "'push button' is not specified as a pedestrian push button in the sentence (context implies it)"
      ],
      "confidence": 0.9,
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
      "ambiguity": [
        "'approaching' is not defined (no detection distance or zone given)",
        "no limit on the extension or advance duration is stated",
        "actor is missing: the sentence does not name the controller as the responsible system"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "TS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
      "normalized_text": "The controller shall send its signal plan status and detector counts to the TMC every 1 minute.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "reporting interval",
          "operator": "=",
          "value": "1",
          "unit": "minute",
          "source_quote": "every minute"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'signal plan status' content is not defined",
        "communication interface, protocol and message format to the TMC are not specified",
        "behaviour when a transmission fails is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The value '1' is the literal numeric reading of 'every minute' and is not stated as a number in the source."
      ]
    },
    {
      "id": "TS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.",
      "normalized_text": "The external TMC shall be able to remotely switch the controller to a predefined fixed-time plan.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the 'predefined fixed-time plan' is not defined or identified in the document",
        "no response time for the remote switch is stated",
        "the remote access method and authentication are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "TS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
      "normalized_text": "The controller shall switch all signals to flashing amber within 300 ms of detecting conflicting green signals.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "response time",
          "operator": "<=",
          "value": "300",
          "unit": "ms",
          "source_quote": "within 300 ms"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'conflicting green signals' is not defined",
        "the detection mechanism for conflicting greens is not specified",
        "actor inconsistency: this requirement says 'The system' while the others say 'The controller'"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "This is a safety-related behaviour with a timing constraint. It is classified as functional because it describes what the system does. It could alternatively be classified as non-functional/safety."
      ]
    },
    {
      "id": "TS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.",
      "normalized_text": "The controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "pedestrian walking speed",
          "operator": "=",
          "value": "1.2",
          "unit": "m/s",
          "source_quote": "walking speed of 1.2 m/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'long enough to cross' is not quantified: no crossing length or crossing width is given",
        "no minimum pedestrian green duration is stated",
        "actor is missing: the sentence names 'pedestrian green times' rather than the responsible system"
      ],
      "confidence": 0.75,
      "inferred_notes": []
    },
    {
      "id": "TS-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
      "normalized_text": "If all vehicle detectors fail, the controller shall fall back to the fixed-time plan.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'fail' is not defined and no failure detection method is specified",
        "'the fixed-time plan' is not identified (it is related to TS-05 but not defined)",
        "no rule is stated for returning from fallback to adaptive operation"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "TS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The equipment shall operate between -25 °C and 60 °C.",
      "normalized_text": "The equipment shall operate within an ambient temperature range of -25 °C to 60 °C.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "operating temperature",
          "operator": ">=",
          "value": "-25",
          "unit": "°C",
          "source_quote": "between -25 °C and 60 °C"
        },
        {
          "parameter": "operating temperature",
          "operator": "<=",
          "value": "60",
          "unit": "°C",
          "source_quote": "between -25 °C and 60 °C"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the source does not state whether the range refers to ambient or internal temperature"
      ],
      "confidence": 0.95,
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
      "ambiguity": [
        "the edition or version of EN 12675 is not specified",
        "the specific clauses of EN 12675 that apply are not identified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 10 requirements (TS-01 to TS-10) in a table in section '1. Requirements'. Blocks B1 and B2 are context and B3 is the table header, so they were not extracted.",
    "All 10 requirements carry priority M (Must). The output schema has no priority field, so the priority is recorded only here.",
    "No separate acceptance criteria are stated in the source, so acceptance_criteria is empty for every requirement.",
    "The vehicle count of about 25,000 per day (B2) is context only and is not used as a constraint.",
    "The TMC is described as external. Its interface, protocol and security are not specified in the document.",
    "Actor usage is inconsistent: TS-06 uses 'The system' while the other requirements use 'The controller'. TS-03, TS-07 and TS-09 lack a clear system actor or name a non-system subject.",
    "Several terms are undefined across the document: 'signal cycle', 'approaching', 'conflicting green signals', 'fail', 'predefined fixed-time plan' and 'signal plan status'.",
    "Only TS-04, TS-06, TS-07 and TS-09 contain quantities. TS-06 and TS-07 may warrant verification against the cited standard or a design basis."
  ]
}
```