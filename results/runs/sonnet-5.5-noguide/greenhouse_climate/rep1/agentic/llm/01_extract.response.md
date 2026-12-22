```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
      "normalized_text": "The system shall keep the greenhouse air temperature at the grower-chosen setpoint for day and night.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no tolerance or deviation allowed around the setpoint is given", "setpoint values for day and night are not specified"],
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
      "ambiguity": ["'too high' humidity has no measurable threshold or unit", "actor is the roof vents; the controlling system is not named"],
      "confidence": 0.85,
      "inferred_notes": ["The system is assumed to be the actor that opens the vents."]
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
      "ambiguity": ["'night' is not defined (no times or light threshold)", "amount of heat loss reduction is not quantified"],
      "confidence": 0.85,
      "inferred_notes": ["The system is assumed to be the actor that closes the screen."]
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
      "ambiguity": ["no CO2 concentration target or dosing rate given", "'daylight' is not defined", "actor not named"],
      "confidence": 0.85,
      "inferred_notes": ["The system is assumed to be the actor that doses CO2."]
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
      "ambiguity": ["which setpoints can be changed is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "The system should use as little energy as possible.",
      "normalized_text": "The system should use as little energy as possible.",
      "type": "non-functional",
      "subtype": "other",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'as little energy as possible' is not measurable and has no target value, unit or baseline"],
      "confidence": 0.8,
      "inferred_notes": ["Could be classed as an energy efficiency/environmental property; no matching subtype exists, so 'other' is used."]
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "If the climate computer fails, the vents shall move to a safe position.",
      "normalized_text": "If the climate computer fails, the system shall move the vents to a safe position.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'safe position' is not defined", "no time limit for moving to the safe position", "failure detection is not specified"],
      "confidence": 0.75,
      "inferred_notes": ["Treated as a safety/fail-safe behaviour; it could also be read as functional."]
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
      "ambiguity": ["'clear' is vague and not measurable", "'not overloaded' is vague and not measurable", "'screens of the software' could be confused with the greenhouse energy screens"],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "No requirement IDs are present in the source; IDs R-001 to R-008 were assigned in document order.",
    "B1 is context and was not extracted. The facts that the greenhouse covers 2 hectares, tomatoes are grown year-round and the district heating network is external are context, not requirements.",
    "No numeric constraints are stated in the document, so all constraints arrays are empty.",
    "The word 'screens' is used both for the energy screen (physical) and the software screens (UI); this could cause confusion.",
    "The sentence 'The grower wants good growing conditions with as little energy as possible' in B1 is a stakeholder wish, not extracted; the energy requirement is extracted from B3."
  ]
}
```