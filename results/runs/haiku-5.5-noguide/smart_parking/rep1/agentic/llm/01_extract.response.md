```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it.",
      "normalized_text": "The system shall equip each parking space with a sensor that detects whether a vehicle occupies it.",
      "type": "non-functional",
      "subtype": "physical",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Sensor detection accuracy and response behaviour are not specified",
        "Actor responsible for installing the sensors is not stated"
      ],
      "confidence": 0.7,
      "inferred_notes": [
        "Classified as physical because the statement is about equipment fitted to each space. The occupancy detection it enables could alternatively be treated as functional."
      ]
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
      "normalized_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
      "normalized_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Recognition accuracy is addressed separately in B4 but the source does not link the two statements"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
      "normalized_text": "The system shall keep the entry barrier closed when the car park is full, except for vehicles with a valid season ticket.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'full' is not defined (for example, zero free spaces across all levels)",
        "'valid season ticket' is not defined and the source does not state how validity is checked",
        "Actor that operates or verifies the entry barrier is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B3",
      "original_text": "Drivers shall be able to check the current number of free spaces in a mobile app before arriving.",
      "normalized_text": "The system shall allow drivers to check the current number of free spaces in a mobile app before arriving.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'current' has no defined freshness or latency; it is unclear whether B4's 5-second update rule applies",
        "Ownership of the mobile app (part of this system or a separate application) is not stated",
        "Stated actor is 'Drivers' but the obligated party is implicitly the system"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
      "normalized_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Interface, data format and transfer timing to the city payment platform are not specified",
        "How parking duration is measured (entry time to exit time) is not defined"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state.",
      "normalized_text": "The system shall update displayed occupancy figures no later than 5 seconds after a parking space changes state.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "occupancy display update latency",
          "operator": "<=",
          "value": "5",
          "unit": "s",
          "source_quote": "no later than 5 seconds after a space changes state"
        }
      ],
      "acceptance_criteria": [
        "Displayed occupancy figures are updated no later than 5 seconds after a space changes state"
      ],
      "ambiguity": [
        "'Displayed occupancy figures' does not identify which displays are covered (entrance displays only, or the mobile app as well)"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Licence plates shall be recognised correctly in at least 98 percent of passages in daylight.",
      "normalized_text": "The system shall recognise licence plates correctly in at least 98 percent of passages in daylight.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "licence plate recognition rate",
          "operator": ">=",
          "value": "98",
          "unit": "percent",
          "source_quote": "recognised correctly in at least 98 percent of passages in daylight"
        }
      ],
      "acceptance_criteria": [
        "Licence plates are recognised correctly in at least 98 percent of passages in daylight"
      ],
      "ambiguity": [
        "'correctly' is not defined (for example, full plate match or partial match allowed)",
        "'daylight' is not defined (no lux level or time window)",
        "Measurement method and sample size for the 98 percent figure are not specified",
        "No requirement is stated for recognition rate outside daylight"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.",
      "normalized_text": "The system space sensors shall operate at ambient temperatures between -20 °C and 50 °C.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {
          "parameter": "ambient temperature",
          "operator": ">=",
          "value": "-20",
          "unit": "°C",
          "source_quote": "between -20 °C and 50 °C"
        },
        {
          "parameter": "ambient temperature",
          "operator": "<=",
          "value": "50",
          "unit": "°C",
          "source_quote": "between -20 °C and 50 °C"
        }
      ],
      "acceptance_criteria": [
        "Space sensors operate at ambient temperatures between -20 °C and 50 °C"
      ],
      "ambiguity": [
        "'operate' is not defined; the source does not state required sensor performance within this range",
        "Humidity, ingress protection and other environmental conditions are not stated"
      ],
      "confidence": 0.95,
      "inferred_notes": [
        "Normalized text reads 'The system space sensors'. Rephrase to 'The space sensors of the system' if a stricter wording is needed."
      ]
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B5",
      "original_text": "Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.",
      "normalized_text": "The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "licence plate data deletion time after vehicle departure",
          "operator": "=",
          "value": "24",
          "unit": "hours",
          "source_quote": "deleted 24 hours after the vehicle has left"
        }
      ],
      "acceptance_criteria": [
        "Licence plate data is deleted 24 hours after the vehicle has left, unless payment is outstanding"
      ],
      "ambiguity": [
        "'payment is outstanding' is not defined and the source gives no retention rule for that case",
        "No retention period is stated for data held while payment is outstanding",
        "Whether the 24 hours is a maximum retention period or an exact deletion time is not clear"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Operator '=' is an interpretation of 'deleted 24 hours after'. The source could also be read as a maximum retention of '<=' 24 hours.",
        "Data deletion is classified as functional (data handling). It also has a privacy aspect that could be recorded as non-functional/privacy."
      ]
    }
  ],
  "notes": [
    "The source has no requirement IDs, so IDs R-001 to R-010 were assigned in document order.",
    "B1 is context only (400 spaces on five levels; payment handled by the existing city payment platform) and was not extracted as a requirement.",
    "B2 states 'The car park is open 24 hours a day.' This is a descriptive statement without 'shall', so it was not extracted as a requirement. It may be a candidate operational constraint for the stakeholders to confirm.",
    "B3 states 'Approximately 3,000 vehicles use the car park on a typical weekday.' This is a descriptive load figure without 'shall' and was not extracted. It has no stated unit of time beyond 'typical weekday' and is not a verifiable constraint on its own.",
    "Several statements do not name an actor. Where 'The system' is the obligated party, it has been used in normalized_text. The source does not define the system boundary, so the mobile app (R-005) and the payment platform interface (R-006) are ambiguous.",
    "Vague or undefined terms across the document include 'full' (R-004), 'valid season ticket' (R-004), 'current' (R-005), 'correctly' and 'daylight' (R-008), 'outstanding' (R-010), and 'operate' (R-009).",
    "No TBD markers appear in the source."
  ]
}
```