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
        "No tolerance or deviation band is given around the 0.3 mg/L setpoint"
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
          "parameter": "alarm delay duration",
          "operator": ">",
          "value": "5",
          "unit": "minutes",
          "source_quote": "for more than 5 minutes"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Unclear whether the 5-minute duration applies to both thresholds or only to the upper threshold",
        "Alarm recipient or alarm mechanism is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The duration condition most likely applies to both thresholds, but the grammar allows either reading."
      ]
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
          "parameter": "hypochlorite tank level",
          "operator": "<",
          "value": "15",
          "unit": "%",
          "source_quote": "below 15 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Warning mechanism (visual, audible, via HMI or SCADA) is not specified"
      ],
      "confidence": 0.93,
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
        "Communication protocol, transmission interval and which measured values are included are not specified"
      ],
      "confidence": 0.93,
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
        "Behaviour of manual dosing (e.g. how the dose is set, limits) is not specified"
      ],
      "confidence": 0.93,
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
        "No unit given for flow; it is unclear whether this applies in manual mode as well"
      ],
      "confidence": 0.88,
      "inferred_notes": [
        "The requirement may be safety-related (avoiding overdosing in stagnant water), but the source does not state this."
      ]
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
          "operator": "<=",
          "value": "±0.02",
          "unit": "mg/L",
          "source_quote": "measurement accuracy of ±0.02 mg/L"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Measurement range and test conditions for the accuracy are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The operator '<=' is inferred for the stated ± accuracy band."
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
          "source_quote": "IEC 62443 security level 2"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Specific IEC 62443 part (e.g. 62443-3-3 or 62443-4-2) is not stated",
        "Unclear whether security level 2 is the target (SL-T), achieved (SL-A) or capability (SL-C) level"
      ],
      "confidence": 0.88,
      "inferred_notes": []
    },
    {
      "id": "WT-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.",
      "normalized_text": "The system shall retain records of chlorine values for at least 3 years.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [
        {
          "parameter": "record retention period",
          "operator": ">=",
          "value": "3",
          "unit": "years",
          "source_quote": "at least 3 years"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The specific drinking water regulation is not named",
        "Sampling interval and storage location of the records are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The compliance rationale is taken from the source ('to meet drinking water regulations')."
      ]
    }
  ],
  "notes": [
    "B1 (system description) and B2 (context) are not requirements and were excluded.",
    "B1 states that the utility SCADA system is external, which is relevant to WT-5.",
    "All requirements carry explicit IDs (WT-1 to WT-10) in the source."
  ]
}
```