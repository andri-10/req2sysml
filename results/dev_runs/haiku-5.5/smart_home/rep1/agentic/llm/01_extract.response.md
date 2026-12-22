```json
{
  "requirements": [
    {
      "id": "SH-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The resident shall be able to switch any light on or off from the mobile app.",
      "normalized_text": "The system shall enable the resident to switch any light on or off from the mobile app.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "SH-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall maintain each room at the temperature set point defined in the heating schedule.",
      "normalized_text": "The system shall maintain each room at the temperature set point defined in the heating schedule.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'heating schedule' is referenced but not defined or specified in the document",
        "no temperature values or set point ranges are stated",
        "no tolerance or time-to-reach criterion is stated for maintaining the set point"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "SH-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall lock all external doors when the resident activates away mode.",
      "normalized_text": "The system shall lock all external doors when the resident activates away mode.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'away mode' is not defined in the document",
        "'external doors' is not enumerated, so the set of doors in scope is unclear",
        "no maximum time to lock is stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SH-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The system shall send a push notification to the resident when motion is detected while away mode is active.",
      "normalized_text": "The system shall send a push notification to the resident when motion is detected while away mode is active.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'away mode' is not defined in the document",
        "the source of the motion detection is not specified (which sensors or cameras)",
        "no maximum notification delay is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "SH-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The system shall record a video clip of at least 30 seconds when a security camera detects motion.",
      "normalized_text": "The system shall record a video clip of at least 30 seconds when a security camera detects motion.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "video clip duration",
          "operator": ">=",
          "value": "30",
          "unit": "s",
          "source_quote": "record a video clip of at least 30 seconds"
        }
      ],
      "acceptance_criteria": [
        "A video clip of at least 30 seconds is recorded when a security camera detects motion"
      ],
      "ambiguity": [
        "'at least' gives no upper bound on clip duration",
        "no video quality, resolution, format or retention period is stated",
        "no pre-event or post-event recording window is specified relative to the motion detection"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SH-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The system shall turn on the hallway lights at sunset and turn them off at 23:00.",
      "normalized_text": "The system shall turn on the hallway lights at sunset and turn them off at 23:00.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "hallway lights off time",
          "operator": "=",
          "value": "23:00",
          "unit": "",
          "source_quote": "turn them off at 23:00"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'sunset' is not tied to a location or data source, so the on-time is not determinable",
        "the time zone for the 23:00 off time is not stated",
        "behaviour is not specified if sunset occurs at or after 23:00"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The off time '23:00' has no unit in the source. Its unit is left empty rather than invented; it is a 24-hour clock time."
      ]
    },
    {
      "id": "SH-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Commands issued from the mobile app shall take effect within 1 second on the local network.",
      "normalized_text": "The system shall cause commands issued from the mobile app to take effect within 1 second on the local network.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "command effect latency",
          "operator": "<=",
          "value": "1",
          "unit": "s",
          "source_quote": "take effect within 1 second on the local network"
        }
      ],
      "acceptance_criteria": [
        "Commands issued from the mobile app take effect within 1 second on the local network"
      ],
      "ambiguity": [
        "'take effect' is not defined, so the measurement end point is unclear",
        "the measurement start point (issue of command or user tap) is not defined"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SH-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "All communication between the mobile app and the hub shall be encrypted using TLS 1.3.",
      "normalized_text": "The system shall encrypt all communication between the mobile app and the hub using TLS 1.3.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": [
        "TLS 1.3 is a protocol specification rather than a numeric quantity, so it is not recorded as a constraint.",
        "Subtype 'security' is inferred from the encryption requirement."
      ]
    },
    {
      "id": "SH-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The hub shall continue executing local automations when the internet connection is unavailable.",
      "normalized_text": "The hub shall continue executing local automations when the internet connection is unavailable.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'local automations' is not defined, so the set of automations in scope is unclear",
        "no duration of internet unavailability is specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'availability' is inferred. 'reliability' would also be a reasonable classification."
      ]
    },
    {
      "id": "SH-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The mobile app shall be intuitive for elderly residents.",
      "normalized_text": "The mobile app shall be intuitive for elderly residents.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'intuitive' is vague and has no measurable criterion",
        "'elderly' is not defined (no age threshold)",
        "no acceptance criteria, test method or user study is stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "SH-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The hub shall consume less than 5 W in normal operation.",
      "normalized_text": "The hub shall consume less than 5 W in normal operation.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "power consumption",
          "operator": "<",
          "value": "5",
          "unit": "W",
          "source_quote": "consume less than 5 W in normal operation"
        }
      ],
      "acceptance_criteria": [
        "The hub consumes less than 5 W in normal operation"
      ],
      "ambiguity": [
        "'normal operation' is not defined, so the operating state being measured is unclear",
        "no measurement method or averaging period is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'environmental' is inferred for the power consumption limit. 'physical' would also be a reasonable classification."
      ]
    }
  ],
  "notes": [
    "Blocks B1 and B2 (title, system description, scope statement, and background) are context and were not extracted as requirements.",
    "The document states that cloud services from device manufacturers are out of scope. Requirements are assessed against the hub and the mobile app on the local network.",
    "The terms 'away mode', 'heating schedule', 'local automations', 'normal operation' and 'sunset' are used but not defined in the document.",
    "The document uses 'system' (SH-01 to SH-06) and 'hub' (SH-09, SH-11) interchangeably. Normalized text uses 'system' or 'hub' to match each source sentence.",
    "No TBD entries were found.",
    "SH-06 gives an off time without a time zone, and SH-05 has no upper bound on clip duration.",
    "SH-10 is not verifiable as written and has no acceptance criteria.",
    "Requirements SH-01 to SH-06 are functional. SH-07 to SH-11 are non-functional. Subtypes are inferred where the source does not state one."
  ]
}
```