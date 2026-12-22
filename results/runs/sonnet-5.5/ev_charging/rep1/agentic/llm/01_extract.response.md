```json
{
  "requirements": [
    {
      "id": "EVC-001",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.",
      "normalized_text": "The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-002",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.",
      "normalized_text": "The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "Also has an interoperability/compliance aspect through the ISO 15118-2 reference."]
    },
    {
      "id": "EVC-003",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The station shall deliver DC charging power of up to 150 kW.",
      "normalized_text": "The station shall deliver DC charging power of up to 150 kW.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "DC charging power", "operator": "<=", "value": "150", "unit": "kW", "source_quote": "up to 150 kW"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'up to 150 kW' is read as a maximum deliverable power; it is not stated whether this is a rated peak or a sustained value, or under which conditions."],
      "confidence": 0.8,
      "inferred_notes": ["Priority M (mandatory).", "Could also be classed as functional (delivering power)."]
    },
    {
      "id": "EVC-004",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The station shall measure the energy delivered in each session.",
      "normalized_text": "The station shall measure the energy delivered in each session.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No measurement accuracy or resolution is given in this requirement."],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-005",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The display shall show the state of charge, the delivered energy and the elapsed time during charging.",
      "normalized_text": "The display shall show the state of charge, the delivered energy and the elapsed time during charging.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No update rate, units or display format specified."],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-006",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.",
      "normalized_text": "The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No reporting interval or latency specified for meter values."],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory).", "Also has an interoperability aspect through the OCPP 2.0.1 reference."]
    },
    {
      "id": "EVC-007",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.",
      "normalized_text": "The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No time limit for stopping energy transfer is given.", "Stop for sessions started by remote start command (no RFID card) is not addressed beyond the stop button."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-008",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The station shall interrupt charging within 100 ms when an insulation fault is detected.",
      "normalized_text": "The station shall interrupt charging within 100 ms when an insulation fault is detected.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "charging interruption time after insulation fault detection", "operator": "<=", "value": "100", "unit": "ms", "source_quote": "within 100 ms"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["It is not stated whether the 100 ms starts at fault occurrence or at fault detection."],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory).", "Could also be classed as functional (interrupting charging on fault)."]
    },
    {
      "id": "EVC-009",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
      "normalized_text": "The energy meter shall be calibration-law compliant (MID class B).",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "'MID class B' is a reference to a standard/class, not a numeric quantity, so it is not recorded as a constraint."]
    },
    {
      "id": "EVC-010",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The station shall achieve an availability of at least 97 % per calendar year.",
      "normalized_text": "The station shall achieve an availability of at least 97 % per calendar year.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [
        {"parameter": "availability per calendar year", "operator": ">=", "value": "97", "unit": "%", "source_quote": "at least 97 % per calendar year"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Availability is not defined (e.g. treatment of planned maintenance, grid outages or back-end outages)."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-011",
      "id_from_source": true,
      "block": "B14",
      "original_text": "The station shall operate at ambient temperatures from -25 °C to 45 °C.",
      "normalized_text": "The station shall operate at ambient temperatures from -25 °C to 45 °C.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "minimum ambient operating temperature", "operator": ">=", "value": "-25", "unit": "°C", "source_quote": "from -25 °C to 45 °C"},
        {"parameter": "maximum ambient operating temperature", "operator": "<=", "value": "45", "unit": "°C", "source_quote": "from -25 °C to 45 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["It is not stated whether full performance (e.g. 150 kW) is required across the whole temperature range."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-012",
      "id_from_source": true,
      "block": "B15",
      "original_text": "Communication with the CPO back-end shall use TLS with client certificates.",
      "normalized_text": "The station shall use TLS with client certificates for communication with the CPO back-end.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["TLS version and certificate management are not specified."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "The source does not name the actor; 'the station' is inferred as the communicating system."]
    },
    {
      "id": "EVC-013",
      "id_from_source": true,
      "block": "B16",
      "original_text": "User instructions on the display shall be available in at least English and German.",
      "normalized_text": "The station shall provide user instructions on the display in at least English and German.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["It is not stated how the language is selected."],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory).", "The two languages are listed as a minimum and are not recorded as a numeric constraint."]
    }
  ],
  "notes": [
    "Priority legend: M = mandatory, S = should have; all 13 requirements are marked M.",
    "Blocks B1 and B2 (system context and priority legend) and B3 (table header) are not requirements and were excluded.",
    "Several requirements could be classified as either functional or non-functional (EVC-003, EVC-008); the classification chosen reflects the emphasis on a quantified limit or safety property."
  ]
}
```