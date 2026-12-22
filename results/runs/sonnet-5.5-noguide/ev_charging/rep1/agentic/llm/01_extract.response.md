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
      "inferred_notes": ["Priority M (mandatory).", "Also references a standard (ISO 15118-2), which could be treated as an interoperability/compliance aspect."]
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
      "ambiguity": ["'up to 150 kW' states only a maximum; no minimum or conditions (e.g. vehicle capability, grid limits) are given."],
      "confidence": 0.8,
      "inferred_notes": ["Priority M (mandatory).", "Could alternatively be classified as functional (power delivery capability)."]
    },
    {
      "id": "EVC-004",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The station shall measure the energy delivered in each session.",
      "normalized_text": "The station shall measure the energy delivered in each charging session.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No measurement accuracy or resolution stated."],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory)."]
    },
    {
      "id": "EVC-005",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The display shall show the state of charge, the delivered energy and the elapsed time during charging.",
      "normalized_text": "The station display shall show the state of charge, the delivered energy and the elapsed time during charging.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["No update rate or display units/format stated."],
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
      "ambiguity": ["No reporting interval or timing for meter values stated."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "Specifies protocol version OCPP 2.0.1; could also be seen as an interoperability constraint."]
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
      "ambiguity": ["No response time for stopping stated.", "Stop button is not otherwise described in the document."],
      "confidence": 0.95,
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
      "ambiguity": ["Unclear whether the 100 ms is measured from fault occurrence or from fault detection."],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory).", "Has a functional aspect (interrupt charging) but is classified as safety due to the timing constraint."]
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
      "ambiguity": ["'calibration-law compliant' does not name the specific jurisdiction or law; only MID class B is given."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "MID class B is a classification, not a numeric constraint."]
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
        {"parameter": "availability", "operator": ">=", "value": "97", "unit": "%", "source_quote": "at least 97 % per calendar year"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Availability calculation method and treatment of planned maintenance or grid outages (external) are not defined."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "Measurement period is one calendar year."]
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
        {"parameter": "minimum ambient operating temperature", "operator": ">=", "value": "-25", "unit": "°C", "source_quote": "from -25 °C"},
        {"parameter": "maximum ambient operating temperature", "operator": "<=", "value": "45", "unit": "°C", "source_quote": "to 45 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Humidity, ingress protection and whether full 150 kW power is required across the whole range are not stated."],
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
      "ambiguity": ["TLS version and certificate management/provisioning are not specified."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory).", "Subject 'the station' inferred from context; source names only 'Communication'."]
    },
    {
      "id": "EVC-013",
      "id_from_source": true,
      "block": "B16",
      "original_text": "User instructions on the display shall be available in at least English and German.",
      "normalized_text": "The station display shall provide user instructions in at least English and German.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'at least' leaves the full set of languages open.", "Language selection mechanism is not specified."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory)."]
    }
  ],
  "notes": [
    "Block B2 defines priorities as M = mandatory and S = should have; all 13 requirements are marked M, none S.",
    "Blocks B1 (context), B2 (legend) and B3 (table header) are not requirements and were excluded.",
    "The grid connection and vehicles are stated to be external to the system (B1), which affects interpretation of EVC-003 and EVC-010.",
    "Priority is not part of the output schema and is recorded in inferred_notes."
  ]
}
```