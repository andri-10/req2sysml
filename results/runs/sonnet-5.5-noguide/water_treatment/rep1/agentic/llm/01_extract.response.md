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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "WT-2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "normalized_text": "The system shall correct the hypochlorite dose to keep the residual free chlorine at the outlet at 0.3 mg/L.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "residual free chlorine at outlet",
          "operator": "=",
          "value": "0.3",
          "unit": "mg/L",
          "source_quote": "at 0.3 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no tolerance or deviation band is given for the 0.3 mg/L setpoint"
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
          "parameter": "residual chlorine low alarm threshold",
          "operator": "<",
          "value": "0.1",
          "unit": "mg/L",
          "source_quote": "below 0.1 mg/L"
        },
        {
          "parameter": "residual chlorine high alarm threshold",
          "operator": ">",
          "value": "0.6",
          "unit": "mg/L",
          "source_quote": "above 0.6 mg/L"
        },
        {
          "parameter": "alarm delay (duration out of range)",
          "operator": ">",
          "value": "5",
          "unit": "minutes",
          "source_quote": "for more than 5 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "unclear whether the 5-minute duration applies to both thresholds or only to the high threshold",
        "alarm type, recipient and priority are not specified"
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
          "parameter": "hypochlorite tank level warning threshold",
          "operator": "<",
          "value": "15",
          "unit": "%",
          "source_quote": "falls below 15 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "warning mechanism is not specified"
      ],
      "confidence": 0.92,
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
        "protocol, update rate and the set of measured values are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "B1 states that the SCADA system is external, so this is an interface to an external system."
      ]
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
        "behaviour and dose control in manual mode are not specified"
      ],
      "confidence": 0.92,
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
          "parameter": "water flow at which dosing stops",
          "operator": "=",
          "value": "0",
          "unit": "",
          "source_quote": "when the water flow is zero"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no unit given for flow; unclear how zero flow is detected (e.g. threshold or delay)",
        "unclear whether this also applies in manual dosing mode"
      ],
      "confidence": 0.88,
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
          "parameter": "chlorine analyser measurement accuracy",
          "operator": "<=",
          "value": "±0.02",
          "unit": "mg/L",
          "source_quote": "measurement accuracy of ±0.02 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no test conditions or verification method given for accuracy"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Operator '<=' is used to express a maximum error of ±0.02 mg/L."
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
          "parameter": "IEC 62443 security level for remote access",
          "operator": "=",
          "value": "2",
          "unit": "",
          "source_quote": "IEC 62443 security level 2"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "IEC 62443 part and the relevant security level type (target/capability) are not specified"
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
          "parameter": "chlorine record retention period",
          "operator": ">=",
          "value": "3",
          "unit": "years",
          "source_quote": "at least 3 years"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the specific regulation is not named",
        "record content, resolution and storage location are not specified"
      ],
      "confidence": 0.88,
      "inferred_notes": []
    }
  ],
  "notes": [
    "B1 and B2 are context/description and were not extracted as requirements.",
    "The system is external-SCADA-interfacing; SCADA itself is outside the system scope per B1."
  ]
}
```