```json
{
  "requirements": [
    {
      "id": "WT-1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
      "normalized_text": "The system shall dose hypochlorite proportionally to the measured water flow.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "proportionality constant (dose per unit flow) is not specified",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "normalized_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "residual free chlorine at outlet (setpoint)",
          "operator": "=",
          "value": "0.3",
          "unit": "mg/L",
          "source_quote": "keep the residual free chlorine at the outlet at 0.3 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no tolerance band around the 0.3 mg/L setpoint is given",
        "time allowed to restore the setpoint is not specified",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
      "normalized_text": "The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.",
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
          "parameter": "duration of out-of-range condition before alarm",
          "operator": ">",
          "value": "5",
          "unit": "minutes",
          "source_quote": "for more than 5 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "alarm priority, type and recipient are not specified",
        "treatment of values exactly at 0.1 mg/L or 0.6 mg/L is not stated",
        "behaviour when the condition clears or recurs is not specified",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
      "normalized_text": "The system shall warn the operator when the hypochlorite tank level falls below 15 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "hypochlorite tank level (warning threshold)",
          "operator": "<",
          "value": "15",
          "unit": "%",
          "source_quote": "falls below 15 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "warning channel (local HMI, SCADA or other) is not specified",
        "tank level reference basis (full scale or nominal volume) is not defined",
        "no hysteresis or clearance level is given",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
      "normalized_text": "The system shall transmit measured values and alarms to the utility SCADA system.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the set of 'measured values' is not defined",
        "transmission frequency or latency is not specified",
        "communication protocol and interface are not specified",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "Operators shall be able to switch between automatic and manual dosing on the local HMI.",
      "normalized_text": "The system shall allow operators to switch between automatic and manual dosing on the local HMI.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "switching response time and behaviour of the dose state during a switch are not specified",
        "operator authorisation or login requirements are not stated",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-7",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Dosing shall stop automatically when the water flow is zero.",
      "normalized_text": "The system shall stop dosing automatically when the water flow is zero.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "water flow (stop condition)",
          "operator": "=",
          "value": "0",
          "unit": "",
          "source_quote": "when the water flow is zero"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "water flow unit is not stated",
        "no measurement tolerance or low-flow threshold is defined for 'zero'",
        "maximum time allowed to stop dosing is not specified",
        "no acceptance criteria stated"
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
        "reference method, measuring conditions and test procedure for accuracy are not stated",
        "the requirement is placed on a component (analyser) rather than the system",
        "no acceptance criteria stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'performance' is inferred from the nature of a measurement accuracy requirement; the source does not name a category."
      ]
    },
    {
      "id": "WT-9",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Remote access to the controller shall be protected according to IEC 62443 security level 2.",
      "normalized_text": "The system shall protect remote access to the controller according to IEC 62443 security level 2.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [
        {
          "parameter": "IEC 62443 security level",
          "operator": "=",
          "value": "2",
          "unit": "",
          "source_quote": "according to IEC 62443 security level 2"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the specific IEC 62443 requirements (foundational requirements or system requirements) that must be met are not identified",
        "the scope of 'remote access' (interfaces, users, protocols) is not defined",
        "no acceptance criteria stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "WT-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
      "normalized_text": "The system shall retain records of chlorine values for at least 3 years to meet drinking water regulations.",
      "type": "non-functional",
      "subtype": "compliance",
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
        "the specific drinking water regulation is not named",
        "record format, content and storage location are not specified",
        "no acceptance criteria stated"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Classified as non-functional/compliance because the retention period is driven by regulation; it could alternatively be treated as functional data handling."
      ]
    }
  ],
  "notes": [
    "Blocks B1 and B2 (title, system description, SCADA externality, and town population of 15,000) are context and were not extracted as requirements.",
    "The document contains 10 requirements (WT-1 to WT-10) and none of them states acceptance criteria; all acceptance_criteria arrays are therefore empty.",
    "The flow unit is not stated anywhere in the document (relevant to WT-1 and WT-7).",
    "WT-2 has no tolerance band and WT-3 does not define boundary inclusivity.",
    "WT-5 names the utility SCADA system as an external interface; its interface specification is not in the document.",
    "WT-9 refers to IEC 62443 security level 2 without specifying which parts of the standard apply.",
    "WT-10 refers to 'drinking water regulations' without naming a specific regulation."
  ]
}
```