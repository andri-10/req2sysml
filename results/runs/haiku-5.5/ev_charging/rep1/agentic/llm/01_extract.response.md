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
      "acceptance_criteria": [
        "A charging session is authorised by RFID card or by a remote start command from the CPO back-end"
      ],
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
      "acceptance_criteria": [
        "Charging parameter negotiation with the vehicle is performed per ISO 15118-2",
        "Negotiation is completed before energy transfer starts"
      ],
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
          "source_quote": "deliver DC charging power of up to 150 kW"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Minimum deliverable power is not stated; only an upper bound ('up to') is given"
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
      "ambiguity": [
        "Unit of measured energy is not stated",
        "Measurement accuracy is not stated here; only a calibration-law reference is given in EVC-009"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "acceptance_criteria": [
        "During charging, the display shows the state of charge, the delivered energy and the elapsed time"
      ],
      "ambiguity": [
        "Units and display format for state of charge, delivered energy and elapsed time are not stated",
        "Update rate of displayed values is not stated"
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
        "Content and reporting frequency of meter values are not specified"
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
      "acceptance_criteria": [
        "Energy transfer stops when the authorising RFID card is presented again",
        "Energy transfer stops when the stop button is pressed"
      ],
      "ambiguity": [
        "Location and type of the stop button are not specified",
        "Maximum time to stop energy transfer after the stop action is not stated"
      ],
      "confidence": 0.9,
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
        "Charging is interrupted within 100 ms of insulation fault detection"
      ],
      "ambiguity": [
        "Insulation fault detection criteria or threshold are not stated"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EVC-009",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
      "normalized_text": "The energy meter shall be calibration-law compliant, meeting MID class B.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [
        "The energy meter meets MID class B"
      ],
      "ambiguity": [
        "MID edition or version is not specified",
        "Applicable accuracy limits of MID class B are not stated in the document"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
          "parameter": "availability",
          "operator": ">=",
          "value": "97",
          "unit": "%",
          "source_quote": "an availability of at least 97 % per calendar year"
        }
      ],
      "acceptance_criteria": [
        "Availability is at least 97 % measured per calendar year"
      ],
      "ambiguity": [
        "Definition of availability (what counts as downtime or exclusions) is not stated",
        "Measurement method for availability is not stated"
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
          "parameter": "ambient temperature (minimum)",
          "operator": ">=",
          "value": "-25",
          "unit": "°C",
          "source_quote": "operate at ambient temperatures from -25 °C to 45 °C"
        },
        {
          "parameter": "ambient temperature (maximum)",
          "operator": "<=",
          "value": "45",
          "unit": "°C",
          "source_quote": "operate at ambient temperatures from -25 °C to 45 °C"
        }
      ],
      "acceptance_criteria": [
        "The station operates across ambient temperatures from -25 °C to 45 °C"
      ],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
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
      "acceptance_criteria": [
        "Communication with the CPO back-end uses TLS",
        "Client certificates are used in the TLS connection"
      ],
      "ambiguity": [
        "TLS version and cipher suites are not specified",
        "Certificate provisioning and management are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EVC-013",
      "id_from_source": true,
      "block": "B16",
      "original_text": "User instructions on the display shall be available in at least English and German.",
      "normalized_text": "The station display shall present user instructions in at least English and German.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [
        "User instructions on the display are available in English",
        "User instructions on the display are available in German"
      ],
      "ambiguity": [
        "Additional languages beyond English and German are not specified",
        "Content scope of the 'user instructions' is not defined"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document defines priorities M (mandatory) and S (should have), but all 13 requirements are marked M; no S-priority requirements are present.",
    "Requirement IDs follow the source format EVC-001 to EVC-013 and are kept as written.",
    "The introduction states that the grid connection and vehicles are external to the system; no requirements apply to them.",
    "The introduction mentions OCPP generically; EVC-006 specifies OCPP 2.0.1 and no other OCPP version is referenced.",
    "The document gives no measurement units for displayed values (state of charge, delivered energy, elapsed time) or for measured energy.",
    "Requirements EVC-002 and EVC-012 reference external standards (ISO 15118-2, TLS) without specifying the version or profile for TLS.",
    "No verification method, test condition or acceptance procedure is stated in the document for any requirement."
  ]
}
```