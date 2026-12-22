```json
{
  "requirements": [
    {
      "id": "EVC-001",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.",
      "normalized_text": "The station shall authorise a charging session either by RFID card or by a remote start command from the CPO back-end.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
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
      "confidence": 0.95,
      "inferred_notes": []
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
        {
          "parameter": "DC charging power",
          "operator": "<=",
          "value": "150",
          "unit": "kW",
          "source_quote": "DC charging power of up to 150 kW"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": [
        "measurement accuracy is not stated; the source does not link this requirement to EVC-009"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": [
        "update rate or refresh interval for the displayed values is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": [
        "reporting timing or frequency for meter values is not stated"
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
      "ambiguity": [
        "the stop method for sessions started by remote start command (no RFID card presented) is not specified",
        "stop time after the trigger is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        {
          "parameter": "charging interruption time after insulation fault detection",
          "operator": "<=",
          "value": "100",
          "unit": "ms",
          "source_quote": "interrupt charging within 100 ms when an insulation fault is detected"
        }
      ],
      "acceptance_criteria": [
        "charging is interrupted within 100 ms when an insulation fault is detected"
      ],
      "ambiguity": [
        "the insulation fault detection method and threshold are not defined",
        "'interrupt charging' is not defined (e.g. whether energy transfer is stopped completely)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EVC-009",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
      "normalized_text": "The energy meter shall be calibration-law compliant with MID class B.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'MID' is not expanded in the source and the governing standard edition is not stated",
        "'MID class B' is a class designation with no measurable value"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "MID is likely the EU Measuring Instruments Directive; this expansion is an inference and is not stated in the source"
      ]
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
        {
          "parameter": "availability per calendar year",
          "operator": ">=",
          "value": "97",
          "unit": "%",
          "source_quote": "an availability of at least 97 % per calendar year"
        }
      ],
      "acceptance_criteria": [
        "availability of at least 97 % per calendar year"
      ],
      "ambiguity": [
        "'availability' is not defined (e.g. treatment of planned maintenance, faults, or partial outages)",
        "the measurement method and data source are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        {
          "parameter": "ambient temperature (lower limit)",
          "operator": ">=",
          "value": "-25",
          "unit": "°C",
          "source_quote": "ambient temperatures from -25 °C"
        },
        {
          "parameter": "ambient temperature (upper limit)",
          "operator": "<=",
          "value": "45",
          "unit": "°C",
          "source_quote": "to 45 °C"
        }
      ],
      "acceptance_criteria": [
        "the station operates at ambient temperatures from -25 °C to 45 °C"
      ],
      "ambiguity": [
        "the source does not state the performance expected at the temperature limits (e.g. reduced power)",
        "humidity and other ambient conditions are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EVC-012",
      "id_from_source": true,
      "block": "B15",
      "original_text": "Communication with the CPO back-end shall use TLS with client certificates.",
      "normalized_text": "Communication between the station and the CPO back-end shall use TLS with client certificates.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the TLS version and cipher requirements are not specified",
        "the provisioning and management of client certificates is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EVC-013",
      "id_from_source": true,
      "block": "B16",
      "original_text": "User instructions on the display shall be available in at least English and German.",
      "normalized_text": "User instructions on the display shall be available in at least English and German.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the scope of 'user instructions' is not defined",
        "'at least' leaves the set of additional languages open"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The language requirement is expressed by naming two languages, not as a numeric quantity, so no constraint is recorded"
      ]
    }
  ],
  "notes": [
    "The document contains 13 requirements (EVC-001 to EVC-013), all with priority M. The legend defines S (should have), but no S requirements appear.",
    "Block B1 is context only: the grid connection and vehicles are stated to be external to the system, and the station connects to the CPO back-end via OCPP. It is not treated as a requirement.",
    "No 'TBD' values were found in the source.",
    "EVC-007 covers stopping by RFID card or stop button, but does not say how a remotely started session (EVC-001) is stopped.",
    "EVC-004 (energy measurement) does not state an accuracy. EVC-009 (MID class B) is probably the intended accuracy basis, but the source does not link them.",
    "EVC-010 defines availability only as a percentage per calendar year. The measurement basis is not stated.",
    "EVC-011 gives a temperature operating range but no humidity or altitude conditions, and no performance expectations at the limits.",
    "EVC-012 and EVC-013 have no quantitative values. Their ambiguities are recorded in the ambiguity field."
  ]
}
```