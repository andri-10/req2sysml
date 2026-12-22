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
      "ambiguity": [
        "No units or limits are given for the basal insulin rate or the number of profile segments",
        "'programmable' does not state who programs the profile or how"
      ],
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
      "ambiguity": [
        "No behaviour is specified for requests outside the 0.05 to 25 unit range"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The 'between X and Y' range was split into a lower and an upper constraint; the source does not say whether the bounds are inclusive."
      ]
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
      "ambiguity": [
        "It is unclear whether 'every 5 minutes' is an exact period or a maximum interval",
        "No tolerance on the reception interval is stated",
        "No behaviour is specified when a reading is missing"
      ],
      "confidence": 0.85,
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
        {"parameter": "CGM glucose value", "operator": "<", "value": "70", "unit": "mg/dL", "source_quote": "falls below 70 mg/dL"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Conditions for resuming basal delivery after suspension are not stated",
        "Maximum suspension duration is not stated"
      ],
      "confidence": 0.9,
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
      "ambiguity": [
        "No units or format are given for the remaining insulin",
        "The format of the battery status (e.g. percentage or level) is not defined",
        "'last bolus' does not state which bolus attributes (amount, time) are displayed"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
      "normalized_text": "The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "missed insulin volume at time of alarm", "operator": "<=", "value": "1", "unit": "unit", "source_quote": "before more than 1 unit of insulin is missed"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'occlusion' is not defined",
        "The detection method and the detection time are not specified",
        "The phrase 'before more than 1 unit is missed' is hard to read and needs confirmation of the intended threshold"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "The operator '<=' is derived from the wording 'before more than 1 unit'; the source does not state an operator explicitly."
      ]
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
        {"parameter": "insulin over-delivery above programmed amount due to a single fault", "operator": "<=", "value": "0.5", "unit": "units", "source_quote": "more than 0.5 units of insulin above the programmed amount"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'single fault' is not defined and no fault classes are listed",
        "The source does not say how the over-delivery is measured or verified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "IP-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.",
      "normalized_text": "The pump shall deliver bolus volumes of 1 unit or more with a delivery accuracy within ±5 %.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "delivery accuracy tolerance", "operator": "±", "value": "5", "unit": "%", "source_quote": "within ±5 %"},
        {"parameter": "bolus volume", "operator": ">=", "value": "1", "unit": "unit", "source_quote": "bolus volumes of 1 unit or more"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Delivery accuracy' is not defined (reference value, measurement method)",
        "No accuracy requirement is stated for bolus volumes below 1 unit"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The '±' tolerance is recorded with operator '±' because the source gives a symmetric tolerance, not a one-sided bound."
      ]
    },
    {
      "id": "IP-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "normalized_text": "The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [
        {"parameter": "warning lead time before battery or reservoir depletion", "operator": ">=", "value": "4", "unit": "hours", "source_quote": "at least 4 hours before"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The warning modality (alarm, display, vibration) is not specified",
        "The depletion threshold for the battery and the reservoir is not defined"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Classified as non-functional because the requirement is located in the non-functional section and is governed by a timing constraint; the subtype 'availability' is a judgement based on preventing insulin interruption."
      ]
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
      "ambiguity": [
        "'paired' is not defined and the pairing procedure is not described",
        "'commands' is not enumerated"
      ],
      "confidence": 0.85,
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
      "ambiguity": [
        "The edition or year of IEC 62304 is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 11 requirements (IP-01 to IP-11). Blocks B1 and B2 are context and scope statements and were not extracted.",
    "No acceptance criteria are stated anywhere in the document, so all acceptance_criteria arrays are empty.",
    "No TBD markers were found.",
    "The CGM and the smartphone are named as external devices, but no interface requirements are stated for the smartphone, and the CGM interface is covered only by IP-03 and IP-04.",
    "The term 'paired' (IP-10) and the term 'single fault' (IP-07) are used without definitions in the document.",
    "Several non-functional requirements (IP-06, IP-09) describe alarm and warning behaviour. They were classified by section placement and content, and the classification is a judgement that the reviewer may want to confirm.",
    "The infusion set is explicitly out of scope (B2)."
  ]
}
```