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
      "ambiguity": [
        "sensor type, detection method and detection accuracy are not specified",
        "the source sentence has the parking space as subject; the acting system is inferred"
      ],
      "confidence": 0.85,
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
      "ambiguity": [
        "display type and size are not specified",
        "update rate of the displayed count is not specified here (see R-007)"
      ],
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
        "the reading method (e.g. camera type, mounting) is not specified",
        "it is not stated what is done with the plate once read beyond the retention rule in R-010"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The recognition accuracy stated in block B4 (see R-008) is presumed to apply to this requirement."
      ]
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
        "'full' is not defined (e.g. zero free spaces across all levels is not stated)",
        "'valid season ticket' is not defined and the method of validating it is not stated"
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
        "'current' is not defined; no update latency is stated for the app",
        "it is not stated whether the mobile app is part of this system or an external app",
        "platforms supported by the mobile app are not specified"
      ],
      "confidence": 0.8,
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
        "'parking duration' is not defined (e.g. how it is measured from entry to exit)",
        "the interface or protocol to the city payment platform is not specified",
        "behaviour when transmission fails is not specified"
      ],
      "confidence": 0.9,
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
        {
          "parameter": "occupancy display update delay",
          "operator": "<=",
          "value": "5",
          "unit": "s",
          "source_quote": "updated no later than 5 seconds after a space changes state"
        }
      ],
      "acceptance_criteria": [
        "updated no later than 5 seconds after a space changes state"
      ],
      "ambiguity": [
        "it is not stated which displays are covered (level entrance displays only, or also the mobile app in R-005)"
      ],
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
        {
          "parameter": "licence plate recognition rate",
          "operator": ">=",
          "value": "98",
          "unit": "percent",
          "source_quote": "recognised correctly in at least 98 percent of passages in daylight"
        }
      ],
      "acceptance_criteria": [
        "recognised correctly in at least 98 percent of passages in daylight"
      ],
      "ambiguity": [
        "'correctly' is not defined (e.g. full plate match or partial match)",
        "'daylight' is not defined (no illuminance or time window given)",
        "'passages' is not defined and no measurement method or sample size is given",
        "the actor is not stated in the source sentence; the system is inferred"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Space sensors shall operate at ambient temperatures between -20 °C and 50 °C.",
      "normalized_text": "The system shall operate its space sensors at ambient temperatures between -20 °C and 50 °C.",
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
        "operate at ambient temperatures between -20 °C and 50 °C"
      ],
      "ambiguity": [
        "it is not stated whether the range applies to operation only or also to storage or installation",
        "other environmental conditions (humidity, precipitation) are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        "deleted 24 hours after the vehicle has left, unless payment is outstanding"
      ],
      "ambiguity": [
        "'payment is outstanding' is not defined and the source does not say how long data is kept while payment is outstanding",
        "it is not stated whether deletion must occur exactly at 24 hours or no later than 24 hours",
        "the scope of 'licence plate data' (plate images, read values, or both) is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "This is a data-handling requirement and is classed as functional; it could alternatively be classed as privacy or compliance if the project treats data retention as non-functional."
      ]
    }
  ],
  "notes": [
    "The source document has no requirement IDs, so generated IDs R-001 to R-010 are used in source order.",
    "Block B1 is context only (system scope, 400 spaces on five levels, payment handled by the existing city payment platform) and is not extracted as requirements.",
    "Block B2 states 'The car park is open 24 hours a day.' This is descriptive and not a shall/must/should statement, so it was not extracted. It may be intended as an availability requirement and should be confirmed.",
    "Block B3 states 'Approximately 3,000 vehicles use the car park on a typical weekday.' This is context only. No performance or capacity requirement is stated for this load.",
    "The source does not name the actor for the recognition requirement (R-008) or the data-deletion requirement (R-010). The system is assumed as the actor.",
    "Terms used without definition across the document include 'full', 'valid season ticket', 'current', 'correctly', 'daylight', 'passages' and 'payment is outstanding'.",
    "The mobile app in R-005 is not stated to be part of this system, and its ownership and interfaces are not specified."
  ]
}
```