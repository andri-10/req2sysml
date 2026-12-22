```json
{
  "requirements": [
    {
      "id": "IP-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
      "normalized_text": "The pump shall deliver basal insulin according to a programmable 24-hour profile.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "basal profile duration", "operator": "=", "value": "24", "unit": "hour", "source_quote": "24-hour profile"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "IP-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The patient shall be able to request a bolus dose between 0.05 and 25 units.",
      "normalized_text": "The pump shall allow the patient to request a bolus dose between 0.05 and 25 units.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "bolus dose minimum", "operator": ">=", "value": "0.05", "unit": "units", "source_quote": "between 0.05 and 25 units"},
        {"parameter": "bolus dose maximum", "operator": "<=", "value": "25", "unit": "units", "source_quote": "between 0.05 and 25 units"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Unclear whether the range bounds are inclusive", "Bolus step size/resolution is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["The subject is the patient; the system behaviour is assumed to be that the pump accepts bolus requests in this range."]
    },
    {
      "id": "IP-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
      "normalized_text": "The pump shall receive glucose readings from the CGM every 5 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "CGM reading interval", "operator": "=", "value": "5", "unit": "minutes", "source_quote": "every 5 minutes"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No tolerance on the 5-minute interval", "Behaviour on missed readings is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
      "normalized_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "CGM glucose threshold for basal suspension", "operator": "<", "value": "70", "unit": "mg/dL", "source_quote": "falls below 70 mg/dL"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Time allowed to suspend after threshold crossing is not specified", "Conditions for resuming basal delivery are not specified"],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "IP-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
      "normalized_text": "The pump shall display the remaining insulin, the battery status and the last bolus.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Format and units of the displayed values are not specified", "'last bolus' does not state whether amount, time or both are shown"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
      "normalized_text": "The pump shall detect an occlusion and raise an alarm before more than 1 unit of insulin is missed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "missed insulin before occlusion alarm", "operator": "<=", "value": "1", "unit": "unit", "source_quote": "before more than 1 unit of insulin is missed"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Alarm modality (audible, visual, vibration) is not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Operator '<=' inferred from 'before more than 1 unit'."]
    },
    {
      "id": "IP-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.",
      "normalized_text": "The pump shall ensure that a single fault does not result in delivery of more than 0.5 units of insulin above the programmed amount.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "excess insulin delivery under single fault", "operator": "<=", "value": "0.5", "unit": "units", "source_quote": "more than 0.5 units of insulin above the programmed amount"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Time frame over which the excess is measured is not specified", "Fault types in scope are not defined"],
      "confidence": 0.9,
      "inferred_notes": ["The source has no explicit system subject; the pump is assumed."]
    },
    {
      "id": "IP-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.",
      "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with an accuracy within ±5 %.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "bolus delivery accuracy", "operator": "<=", "value": "±5", "unit": "%", "source_quote": "within ±5 %"},
        {"parameter": "bolus volume to which accuracy applies", "operator": ">=", "value": "1", "unit": "unit", "source_quote": "bolus volumes of 1 unit or more"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Accuracy for bolus volumes below 1 unit is not specified", "Accuracy for basal delivery is not specified", "Test conditions are not specified"],
      "confidence": 0.9,
      "inferred_notes": ["The source has no explicit system subject; the pump is assumed."]
    },
    {
      "id": "IP-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "normalized_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [
        {"parameter": "warning lead time before depletion", "operator": ">=", "value": "4", "unit": "hours", "source_quote": "at least 4 hours"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Warning modality is not specified", "Lead time for the reservoir depends on delivery rate, which is not stated"],
      "confidence": 0.75,
      "inferred_notes": ["Classified as non-functional due to the timing constraint; could also be read as functional (alerting). Subtype 'usability' is a judgement; 'safety' is an alternative."]
    },
    {
      "id": "IP-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Only paired devices shall be able to send commands to the pump.",
      "normalized_text": "The pump shall accept commands only from paired devices.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The pairing mechanism is not defined", "Authentication and encryption requirements are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The pump software shall be developed according to IEC 62304 class C.",
      "normalized_text": "The pump software shall be developed according to IEC 62304 class C.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Edition/version of IEC 62304 is not specified"],
      "confidence": 0.95,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (introduction) and B2 (scope statement: pump only, not infusion set) are context and were not extracted as requirements.",
    "All 11 requirements carry explicit IDs (IP-01 to IP-11) in the source.",
    "No acceptance criteria are stated anywhere in the document.",
    "The functional/non-functional split follows the document sections, except IP-02 normalization adds the pump as the system actor."
  ]
}
```