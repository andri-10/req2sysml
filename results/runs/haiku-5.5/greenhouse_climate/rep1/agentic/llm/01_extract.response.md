```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
      "normalized_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and for night.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "No tolerance or accuracy band is given for maintaining the setpoint",
        "The day and night periods are not defined",
        "No setpoint values are given"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The roof vents shall open when the humidity is too high.",
      "normalized_text": "The system shall open the roof vents when the humidity is too high.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'too high' has no humidity threshold, value or unit",
        "The extent of vent opening is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The energy screen shall close at night to reduce heat loss.",
      "normalized_text": "The system shall close the energy screen at night to reduce heat loss.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'at night' is not defined (no time or light-level criterion)",
        "'to reduce heat loss' is a rationale and not a measurable target"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "CO2 shall be dosed during daylight when the vents are closed.",
      "normalized_text": "The system shall dose CO2 during daylight when the vents are closed.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'daylight' is not defined (no time or light-level criterion)",
        "No CO2 dosing rate, concentration or unit is given",
        "The vent state ('closed') is not defined as a measurable signal"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The grower shall be able to change setpoints from the office PC.",
      "normalized_text": "The system shall allow the grower to change setpoints from the office PC.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'office PC' is not defined as an interface or application",
        "Which setpoints can be changed is not specified",
        "No access control or security requirement is stated for remote setpoint changes"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The system should use as little energy as possible.",
      "normalized_text": "The system should minimise its energy use.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'as little energy as possible' is not measurable (no energy limit, unit or baseline)",
        "'should' makes the statement non-mandatory"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "If the climate computer fails, the vents shall move to a safe position.",
      "normalized_text": "If the climate computer fails, the system shall move the vents to a safe position.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'fails' is not defined (no failure modes or detection criteria)",
        "'safe position' is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The screens of the software should be clear and not overloaded.",
      "normalized_text": "The system's software screens should be clear and not overloaded.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'clear' is not measurable",
        "'not overloaded' is not measurable (no information-density or element limit)",
        "Which software screens are meant is not specified",
        "'should' makes the statement non-mandatory"
      ],
      "confidence": 0.7,
      "inferred_notes": []
    }
  ],
  "notes": [
    "No requirement IDs are present in the source, so generated IDs R-001 to R-008 are used and id_from_source is false for all.",
    "B1 is context only: the grower's wish for good conditions with little energy, and the external district heating network. The 'good growing conditions' wording is not a testable requirement.",
    "B2 'The greenhouse covers 2 hectares' is a context statement, not a requirement, so no area constraint was extracted.",
    "B3 'Tomatoes are grown year-round' is context, not a requirement. It may matter for the day/night and seasonal behaviour but is not stated as a constraint.",
    "The document gives no numeric values, units, or tolerances for any requirement, so all constraints arrays are empty and no acceptance criteria were stated.",
    "No 'TBD' markers are present. Undefined terms recur across requirements: 'day', 'night', 'daylight', 'too high', 'safe position', and 'fails'.",
    "R-006 and R-008 use 'should', not 'shall'. They are kept as requirements because the extraction rules include 'should'.",
    "Actors are not defined throughout: 'the system', 'the climate computer', 'the software' and 'the office PC' are not clearly tied to one another."
  ]
}
```