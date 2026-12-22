```json
{
  "requirements": [
    {
      "id": "TS-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
      "normalized_text": "The adaptive signal controller shall adapt green times to the traffic volumes measured by the vehicle detectors.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "vague term 'adapt' has no defined method, algorithm or measurable outcome",
        "no update frequency or adaptation timing stated",
        "type and number of vehicle detectors not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "TS-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed.",
      "normalized_text": "The adaptive signal controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "pedestrian request served in the next signal cycle after the push button is pressed"
      ],
      "ambiguity": [
        "term 'serve' is not defined (what constitutes a served request)",
        "duration of a signal cycle not stated, so 'next signal cycle' is not measurable in time",
        "behaviour when the request arrives during an active pedestrian phase is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "TS-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Approaching trams shall receive priority by extending or advancing their green phase.",
      "normalized_text": "The adaptive signal controller shall give priority to approaching trams by extending or advancing their green phase.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "vague term 'priority' has no measurable definition",
        "'extending or advancing' leaves the choice between two behaviours unspecified and no selection criteria are given",
        "detection range or distance defining 'approaching' is not stated",
        "no limits on green extension or advancement are stated"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "TS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The controller shall send its signal plan status and detector counts to the TMC every minute.",
      "normalized_text": "The adaptive signal controller shall send its signal plan status and detector counts to the traffic management centre (TMC) every minute.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "reporting interval",
          "operator": "=",
          "value": "1",
          "unit": "min",
          "source_quote": "every minute"
        }
      ],
      "acceptance_criteria": [
        "signal plan status and detector counts are sent to the TMC every minute"
      ],
      "ambiguity": [
        "content and format of 'signal plan status' are not defined",
        "content and format of 'detector counts' are not defined",
        "communication interface or protocol to the TMC is not specified",
        "tolerance on the one-minute interval is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "TS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The TMC shall be able to switch the controller to a predefined fixed-time plan remotely.",
      "normalized_text": "The adaptive signal controller shall allow the external TMC to switch the controller to a predefined fixed-time plan remotely.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the predefined fixed-time plan is not identified or described in the document",
        "the remote communication means and interface are not specified",
        "switching response time is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The subject is written as 'The TMC' rather than the system; normalized to the controller as the object being switched."
      ]
    },
    {
      "id": "TS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected.",
      "normalized_text": "The system shall switch all signals to flashing amber within 300 ms when conflicting green signals are detected.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "switch time to flashing amber",
          "operator": "<=",
          "value": "300",
          "unit": "ms",
          "source_quote": "within 300 ms"
        }
      ],
      "acceptance_criteria": [
        "all signals switched to flashing amber within 300 ms after conflicting green signals are detected"
      ],
      "ambiguity": [
        "'conflicting green signals' is not defined",
        "the detection method for conflicting green signals is not specified",
        "the start and end points of the 300 ms timing are not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as non-functional/safety because the behaviour is a timed safety response to conflicting greens; it could also be read as a functional behaviour with a performance constraint."
      ]
    },
    {
      "id": "TS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s.",
      "normalized_text": "The adaptive signal controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "pedestrian walking speed (design basis)",
          "operator": "=",
          "value": "1.2",
          "unit": "m/s",
          "source_quote": "at a walking speed of 1.2 m/s"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "vague term 'long enough' has no measurable value without crossing distance",
        "crossing distance or crossing width is not stated",
        "no formula or rule for computing the pedestrian green time is given"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "TS-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "If all detectors fail, the controller shall fall back to the fixed-time plan.",
      "normalized_text": "If all vehicle detectors fail, the adaptive signal controller shall fall back to the fixed-time plan.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [
        "controller falls back to the fixed-time plan if all detectors fail"
      ],
      "ambiguity": [
        "the method for detecting detector failure is not specified",
        "the fixed-time plan is not identified (presumably the plan defined in TS-05, not stated)",
        "time allowed for the fallback to take effect is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because it specifies behaviour on a failure condition; it could alternatively be classified as reliability."
      ]
    },
    {
      "id": "TS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The equipment shall operate between -25 °C and 60 °C.",
      "normalized_text": "The equipment shall operate at ambient temperatures between -25 °C and 60 °C.",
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
      "acceptance_criteria": [
        "equipment operates between -25 °C and 60 °C"
      ],
      "ambiguity": [
        "'the equipment' is not defined (controller only, or also detectors and other field equipment)",
        "it is not stated whether the range applies to operation, storage or both",
        "humidity and other environmental conditions are not addressed"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "'ambient temperatures' in normalized_text is an inference from the physical context; the source does not specify ambient."
      ]
    },
    {
      "id": "TS-10",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
      "normalized_text": "The adaptive signal controller shall comply with EN 12675 for functional safety of traffic signal controllers.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [
        "controller complies with EN 12675"
      ],
      "ambiguity": [
        "the edition or year of EN 12675 is not specified",
        "the required safety integrity level or performance level is not stated",
        "the scope of compliance (which requirements of the standard apply) is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 are context (system description and traffic volume) and were not extracted as requirements.",
    "Block B3 is the table header row and was not extracted.",
    "All ten requirements (TS-01 to TS-10) carry priority M in the source table; priority is not part of the schema and was not recorded.",
    "The TMC is an external actor, but its interface (protocol, security, and timing for remote switching) is not specified anywhere in the document.",
    "The fixed-time plan referenced in TS-05 and TS-08 is not defined in the document.",
    "The walking speed in TS-07 is a design basis rather than a system property; it is recorded as a constraint because the source states it as a value.",
    "TS-09 is recorded with two constraint entries (lower and upper bound) derived from one source range.",
    "The document gives no measurement tolerances, units for detector counts, or acceptance test methods beyond those explicitly stated."
  ]
}
```