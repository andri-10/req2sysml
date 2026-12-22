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
        {"parameter": "basal profile duration", "operator": "=", "value": "24", "unit": "hour", "source_quote": "programmable 24-hour profile"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["missing actor: who programs the 24-hour profile (patient, clinician, smartphone) is not stated"],
      "confidence": 0.9,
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
      "ambiguity": ["the means by which the patient requests a bolus (button, smartphone, etc.) is not specified", "whether the range limits are inclusive is not stated"],
      "confidence": 0.9,
      "inferred_notes": ["'between' is read as inclusive for the lower and upper bounds only in the sense of the stated range; inclusivity is not stated in the source"]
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
      "ambiguity": ["no tolerance is given for the 5-minute reception interval", "behaviour on missing or late readings is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.",
      "normalized_text": "The pump shall suspend basal delivery when the CGM glucose value is below 70 mg/dL.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "CGM glucose value (suspension trigger)", "operator": "<", "value": "70", "unit": "mg/dL", "source_quote": "falls below 70 mg/dL"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["no resume condition for basal delivery is stated", "no maximum response time from threshold crossing to suspension is stated", "behaviour when no CGM value is available is not specified"],
      "confidence": 0.85,
      "inferred_notes": ["'falls below' is interpreted as the strict comparison '<'; the source does not state whether a value exactly equal to 70 mg/dL triggers suspension", "classified as functional because it specifies a behaviour (suspend delivery) triggered by a condition"]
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
      "ambiguity": ["the content of 'last bolus' (amount, time, type) is not defined", "display format, location and update frequency are not specified", "units for remaining insulin are not stated"],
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
        {"parameter": "missed insulin volume (at time of alarm)", "operator": "<=", "value": "1", "unit": "unit", "source_quote": "before more than 1 unit of insulin is missed"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'occlusion' is not defined and no detection method is specified", "'missed' insulin is not defined", "the alarm mechanism and recipient are not specified"],
      "confidence": 0.85,
      "inferred_notes": ["the operator '<=' is an interpretation: the alarm must occur before the missed volume exceeds 1 unit, so the missed volume must not exceed 1 unit at alarm time", "classified as non-functional safety because it states a safety performance limit on insulin under-delivery"]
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
        {"parameter": "over-delivery above programmed amount due to a single fault", "operator": "<=", "value": "0.5", "unit": "units", "source_quote": "more than 0.5 units of insulin above the programmed amount"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'single fault' is not defined", "no time window for the over-delivery is stated", "the subject of the requirement is implicit rather than stated as 'the pump'"],
      "confidence": 0.8,
      "inferred_notes": ["the subject 'the pump' is implied from context and was added in the normalized text", "the operator '<=' is an interpretation of 'shall not result in more than 0.5 units'"]
    },
    {
      "id": "IP-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.",
      "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with delivery accuracy within ±5 %.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "delivery accuracy", "operator": "±", "value": "5", "unit": "%", "source_quote": "within ±5 %"},
        {"parameter": "bolus volume", "operator": ">=", "value": "1", "unit": "unit", "source_quote": "bolus volumes of 1 unit or more"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the reference for the ±5 % tolerance (programmed volume, delivered volume, etc.) is not stated", "no measurement method for delivery accuracy is specified", "the subject of the requirement is implicit rather than stated as 'the pump'"],
      "confidence": 0.9,
      "inferred_notes": ["classified as performance; the source does not assign a subtype"]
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
        {"parameter": "warning lead time before depletion", "operator": ">=", "value": "4", "unit": "hours", "source_quote": "at least 4 hours before"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the depletion threshold for battery and reservoir is not defined", "the warning mechanism (alarm, display, smartphone notification) is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["classified as functional because it specifies a warning behaviour; the timing limit is captured as a constraint"]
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
      "ambiguity": ["'paired' is not defined and the pairing procedure is not specified", "the set of 'commands' is not defined"],
      "confidence": 0.85,
      "inferred_notes": ["classified as non-functional security because it restricts access to pump commands"]
    },
    {
      "id": "IP-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The pump software shall be developed according to IEC 62304 class C.",
      "normalized_text": "The pump software shall be developed in accordance with IEC 62304 class C.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the evidence or work products required to demonstrate compliance are not stated"],
      "confidence": 0.85,
      "inferred_notes": ["'class C' is a standard classification, not a numeric constraint, so it is not recorded in constraints", "classified as compliance; maintainability or safety could also apply"]
    }
  ],
  "notes": [
    "Blocks B1 (document description) and B2 (scope statement) are context, not requirements, and were excluded.",
    "The source defines external devices (CGM, smartphone) but does not specify their interface or communication protocols.",
    "No requirement in the source has an explicit acceptance criterion, so all acceptance_criteria arrays are empty.",
    "No 'TBD' markers are present in the document.",
    "Several requirements have no stated actor or trigger mechanism (IP-01, IP-05, IP-06, IP-09), and several use undefined terms (occlusion, single fault, paired, last bolus).",
    "IP-07, IP-08 do not name the pump as subject; the normalized text adds it for consistency.",
    "IP-06, IP-07 use operators that are interpretations of 'more than' wording; these are recorded in inferred_notes.",
    "Subtypes for non-functional requirements (IP-06 to IP-08, IP-10, IP-11) are assigned by this extraction, not stated in the source."
  ]
}
```