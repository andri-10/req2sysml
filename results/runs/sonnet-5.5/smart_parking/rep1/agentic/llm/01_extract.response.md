```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it.",
      "normalized_text": "The system shall equip each parking space with a sensor that detects whether a vehicle occupies it.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": []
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
      "confidence": 0.95,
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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
      "normalized_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Whether 'full' means all 400 spaces occupied or a per-level condition is not defined in the source."]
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
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Whether the app shows totals or per-level figures is not stated."]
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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state.",
      "normalized_text": "The system shall update displayed occupancy figures no later than 5 seconds after a space changes state.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "occupancy display update delay", "operator": "<=", "value": "5", "unit": "seconds", "source_quote": "no later than 5 seconds after a space changes state"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["It is not stated whether 'displayed' covers the level displays only or also the mobile app."],
      "confidence": 0.9,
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
        {"parameter": "licence plate recognition rate in daylight", "operator": ">=", "value": "98", "unit": "percent of passages", "source_quote": "at least 98 percent of passages in daylight"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["No recognition rate is specified for non-daylight conditions, although the car park is open 24 hours a day.", "'Daylight' is not defined measurably."],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.",
      "normalized_text": "The space sensors shall operate at ambient temperatures between -20 °C and 50 °C.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "minimum ambient operating temperature", "operator": ">=", "value": "-20", "unit": "°C", "source_quote": "between -20 °C and 50 °C"},
        {"parameter": "maximum ambient operating temperature", "operator": "<=", "value": "50", "unit": "°C", "source_quote": "between -20 °C and 50 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B5",
      "original_text": "Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.",
      "normalized_text": "The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding.",
      "type": "non-functional",
      "subtype": "privacy",
      "constraints": [
        {"parameter": "licence plate data retention after departure", "operator": "=", "value": "24", "unit": "hours", "source_quote": "deleted 24 hours after the vehicle has left"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Retention period for data of vehicles with outstanding payment is not specified.", "It is unclear whether 24 hours is an exact time or a maximum."],
      "confidence": 0.85,
      "inferred_notes": ["Classified as privacy because it limits retention of personal data; it could alternatively be considered functional data handling."]
    }
  ],
  "notes": [
    "No requirement IDs are present in the source; sequential IDs R-001 to R-010 were assigned in document order.",
    "Non-requirement statements excluded: B1 (context), the car park being open 24 hours a day (B2), and approximately 3,000 vehicles on a typical weekday (B3).",
    "The 24-hour opening and ~3,000 daily vehicles are context that may inform performance and availability requirements, but no availability requirement is stated."
  ]
}
```