```json
{
  "requirements": [
    {
      "id": "WT-1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
      "normalized_text": "The chlorination control system shall dose hypochlorite proportionally to the measured water flow.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'proportionally' has no proportionality factor, dose rate or tolerance stated",
        "'measured water flow' does not identify the flow measurement method or its accuracy"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "normalized_text": "The chlorination control system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "residual free chlorine at outlet",
          "operator": "=",
          "value": "0.3",
          "unit": "mg/L",
          "source_quote": "keep the residual free chlorine at the outlet at 0.3 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'keep ... at 0.3 mg/L' gives no tolerance band around the setpoint",
        "no control response time or convergence time is stated for 'correct the dose'"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
      "normalized_text": "The chlorination control system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "residual chlorine (lower alarm limit)",
          "operator": "<",
          "value": "0.1",
          "unit": "mg/L",
          "source_quote": "residual chlorine is below 0.1 mg/L"
        },
        {
          "parameter": "residual chlorine (upper alarm limit)",
          "operator": ">",
          "value": "0.6",
          "unit": "mg/L",
          "source_quote": "above 0.6 mg/L"
        },
        {
          "parameter": "duration of out-of-limit condition before alarm",
          "operator": ">",
          "value": "5",
          "unit": "minutes",
          "source_quote": "for more than 5 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "unclear whether the 5-minute duration applies to both limits and whether the condition must be continuous",
        "'raise an alarm' does not specify alarm priority, recipient or clearing condition",
        "terminology differs from WT-2 ('residual chlorine' vs 'residual free chlorine')"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because it specifies alarm behaviour."
      ]
    },
    {
      "id": "WT-4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
      "normalized_text": "The chlorination control system shall warn the operator when the hypochlorite tank level falls below 15 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "hypochlorite tank level",
          "operator": "<",
          "value": "15",
          "unit": "%",
          "source_quote": "tank level falls below 15 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'warn' is not distinguished from 'alarm' used in WT-3",
        "no hysteresis or debounce is stated for 'falls below'",
        "the tank level measurement method is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
      "normalized_text": "The chlorination control system shall transmit measured values and alarms to the utility SCADA system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'measured values' is not enumerated",
        "transmission frequency, latency and protocol are not specified",
        "'alarms' is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "WT-6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "Operators shall be able to switch between automatic and manual dosing on the local HMI.",
      "normalized_text": "The chlorination control system shall allow operators to switch between automatic and manual dosing on the local HMI.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no switchover time or behaviour during the transition is stated",
        "operator authorisation or access control for the switch is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-7",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Dosing shall stop automatically when the water flow is zero.",
      "normalized_text": "The chlorination control system shall stop dosing automatically when the water flow is zero.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "water flow",
          "operator": "=",
          "value": "0",
          "unit": null,
          "source_quote": "when the water flow is zero"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no tolerance is given for 'zero' flow, so it is unclear how a near-zero reading is treated",
        "no maximum time to stop dosing is stated for 'automatically'"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-8",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L.",
      "normalized_text": "The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "measurement accuracy",
          "operator": "±",
          "value": "0.02",
          "unit": "mg/L",
          "source_quote": "measurement accuracy of ±0.02 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "measurement conditions (concentration range, temperature, time between calibrations) are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Classified as non-functional performance because it states a measurement accuracy."
      ]
    },
    {
      "id": "WT-9",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Remote access to the controller shall be protected according to IEC 62443 security level 2.",
      "normalized_text": "The chlorination control system shall protect remote access to the controller according to IEC 62443 security level 2.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [
        {
          "parameter": "IEC 62443 security level",
          "operator": "=",
          "value": "2",
          "unit": null,
          "source_quote": "IEC 62443 security level 2"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'remote access' is not defined (channels, users, or interfaces)",
        "'protected' does not specify the protection measures",
        "the edition of IEC 62443 is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "WT-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
      "normalized_text": "The chlorination control system shall retain records of chlorine values for at least 3 years.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "record retention period",
          "operator": ">=",
          "value": "3",
          "unit": "years",
          "source_quote": "retained for at least 3 years"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'chlorine values' is not defined (which measurements, and at what recording frequency)",
        "the drinking water regulation referred to is not identified",
        "storage format and location of records are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because it specifies data handling (retention of records). The regulatory purpose is only stated as rationale and is not used as the requirement text."
      ]
    }
  ],
  "notes": [
    "Blocks B1 (description) and B2 (context) are context, not requirements, and were excluded.",
    "Ten requirements (WT-1 to WT-10) were extracted in source order; all IDs are as written in the source.",
    "The document states the utility SCADA system is external (B1). WT-5 relies on this external interface, and its interface details are not specified.",
    "No TBD entries were found.",
    "No acceptance criteria are stated separately from the requirement statements, so acceptance_criteria is empty for all requirements.",
    "Terminology is inconsistent: WT-2 uses 'residual free chlorine', WT-3 uses 'residual chlorine', and WT-3 uses 'alarm' while WT-4 uses 'warn'.",
    "WT-7 gives no unit for water flow, and no tolerance for 'zero'.",
    "WT-9 gives a security level target (IEC 62443 SL 2) without a standard edition or defined scope.",
    "WT-10 cites 'drinking water regulations' as rationale without identifying the regulation.",
    "The document defines no performance requirements for dosing response time, alarm response time, or SCADA update rate."
  ]
}
```