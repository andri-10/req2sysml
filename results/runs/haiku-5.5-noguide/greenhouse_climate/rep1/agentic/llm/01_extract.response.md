```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
      "normalized_text": "The climate control system shall keep the greenhouse air temperature at the day and night setpoints chosen by the grower.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "No numeric setpoint or tolerance band is stated",
        "The day and night periods are not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The roof vents shall open when the humidity is too high.",
      "normalized_text": "The climate control system shall open the roof vents when humidity is too high.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'too high' has no measurable humidity threshold or unit",
        "The humidity measurement point or sensor is not specified"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The energy screen shall close at night to reduce heat loss.",
      "normalized_text": "The climate control system shall close the energy screen at night.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'at night' is not defined (no time or light-level threshold)"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The clause 'to reduce heat loss' is a rationale and is not treated as a separate requirement."
      ]
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "CO2 shall be dosed during daylight when the vents are closed.",
      "normalized_text": "The climate control system shall dose CO2 during daylight when the vents are closed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'daylight' is not defined (no time or light-level threshold)",
        "No CO2 dosing amount, rate or target concentration is specified",
        "No unit is given for CO2 concentration"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The grower shall be able to change setpoints from the office PC.",
      "normalized_text": "The climate control system shall allow the grower to change setpoints from the office PC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The interface or connection between the office PC and the system is not specified",
        "The set of setpoints the grower may change is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The system should use as little energy as possible.",
      "normalized_text": "The climate control system should minimise its energy consumption.",
      "type": "non-functional",
      "subtype": "other",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'as little energy as possible' is not measurable; no energy target or unit is given"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Classified as 'other' (energy efficiency) because none of the listed subtypes fits directly."
      ]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "If the climate computer fails, the vents shall move to a safe position.",
      "normalized_text": "The climate control system shall move the vents to a safe position if the climate computer fails.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'safe position' is not defined (fully open, fully closed or other)",
        "The failure condition of the climate computer is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The requirement has a safety character but is stated as a behaviour, so it is kept as functional."
      ]
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The screens of the software should be clear and not overloaded.",
      "normalized_text": "The climate control software user screens should be clear and not overloaded.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'clear' and 'not overloaded' are not measurable",
        "'screens' is ambiguous: it may mean software user-interface screens or the energy/shading screens",
        "The software that is meant is not identified"
      ],
      "confidence": 0.7,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The source contains no requirement IDs, so IDs R-001 to R-008 were assigned in document order.",
    "No quantitative constraints or acceptance criteria are stated, so the constraints and acceptance_criteria fields are empty for all requirements.",
    "Context statements were not extracted as requirements: the 2 hectare greenhouse size, year-round tomato growing, the external district heating network, and the grower's general wish for good conditions with low energy use.",
    "The district heating network is named as an external system, but no interface requirement for it is stated.",
    "The document mixes 'shall' and 'should'. The 'should' items (R-006, R-008) are extracted as requirements, but their obligation level should be confirmed.",
    "Key values are missing throughout: temperature setpoints, humidity thresholds, the definitions of 'day', 'night' and 'daylight', CO2 dosing amounts, and the definition of a 'safe position'.",
    "The source says 'The screens of the software', which may be a mistranslation or an unclear term. It should be checked with the author."
  ]
}
```