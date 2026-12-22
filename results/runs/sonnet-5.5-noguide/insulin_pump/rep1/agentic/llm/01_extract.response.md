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
        {"parameter": "bolus dose", "operator": ">=", "value": "0.05", "unit": "units", "source_quote": "between 0.05 and 25 units"},
        {"parameter": "bolus dose", "operator": "<=", "value": "25", "unit": "units", "source_quote": "between 0.05 and 25 units"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Whether the range bounds are inclusive is not stated", "Bolus step size/resolution is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["The source names the patient as actor; the system is assumed to be the pump."]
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
        {"parameter": "glucose reading interval", "operator": "=", "value": "5", "unit": "minutes", "source_quote": "every 5 minutes"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No tolerance on the 5-minute interval is given"],
      "confidence": 0.93,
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
        {"parameter": "CGM glucose value (suspend threshold)", "operator": "<", "value": "70", "unit": "mg/dL", "source_quote": "falls below 70 mg/dL"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Resumption condition for basal delivery is not stated", "Maximum time allowed between threshold crossing and suspension is not stated"],
      "confidence": 0.93,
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
      "ambiguity": ["'Battery status' is not defined (e.g. percentage, remaining time)", "'Last bolus' is not defined (amount, time)"],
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
        {"parameter": "undelivered insulin before occlusion alarm", "operator": "<=", "value": "1", "unit": "unit", "source_quote": "before more than 1 unit of insulin is missed"}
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
      "normalized_text": "The pump shall not deliver more than 0.5 units of insulin above the programmed amount as a result of a single fault.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "over-delivery under single fault", "operator": "<=", "value": "0.5", "unit": "units", "source_quote": "more than 0.5 units of insulin above the programmed amount"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Time window over which the 0.5 units is measured is not stated"],
      "confidence": 0.88,
      "inferred_notes": ["The source has no explicit system actor; the pump is assumed."]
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
        {"parameter": "bolus volume (applicability)", "operator": ">=", "value": "1", "unit": "unit", "source_quote": "bolus volumes of 1 unit or more"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Accuracy requirement for bolus volumes below 1 unit is not stated", "Test conditions for accuracy are not stated"],
      "confidence": 0.88,
      "inferred_notes": ["The source has no explicit system actor; the pump is assumed."]
    },
    {
      "id": "IP-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "normalized_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "warning lead time before depletion", "operator": ">=", "value": "4", "unit": "hours", "source_quote": "at least 4 hours"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Reservoir depletion is time-based only if delivery rate is known; how 4 hours is computed for variable delivery is not stated", "Warning modality is not specified"],
      "confidence": 0.85,
      "inferred_notes": []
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
      "ambiguity": ["The pairing mechanism and authentication method are not defined"],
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
    "Blocks B1 and B2 are context/scope statements, not requirements, and were not extracted.",
    "The CGM and smartphone are external devices; the specification covers the pump only (not the infusion set).",
    "No acceptance criteria are stated in the source for any requirement.",
    "IP-09 is placed in the non-functional section in the source but describes a warning behaviour; it was classified as functional."
  ]
}