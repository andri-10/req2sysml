```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
      "normalized_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no tolerance or allowed deviation around the setpoint is given", "setpoint range/values not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Separate day and night setpoints are implied by 'for day and night'."]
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
      "ambiguity": ["'too high' humidity has no measurable threshold or unit", "degree of vent opening not specified"],
      "confidence": 0.85,
      "inferred_notes": ["The actor opening the vents is assumed to be the climate control system."]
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
      "ambiguity": ["'night' is not defined (fixed time, light level or sunset/sunrise)", "no target for heat loss reduction"],
      "confidence": 0.85,
      "inferred_notes": ["The actor closing the screen is assumed to be the climate control system."]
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
      "ambiguity": ["no CO2 concentration target or dosing rate given", "'daylight' is not defined", "missing explicit actor"],
      "confidence": 0.85,
      "inferred_notes": ["The actor dosing CO2 is assumed to be the climate control system."]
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
      "ambiguity": ["which setpoints can be changed is not specified", "office PC platform and access method not specified"],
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
      "subtype": "environmental",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'as little energy as possible' is not measurable; no energy target, baseline or unit", "'should' indicates a weaker priority than 'shall'"],
      "confidence": 0.8,
      "inferred_notes": ["Subtype 'environmental' chosen as closest fit; 'other' (energy efficiency) is also plausible."]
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
      "ambiguity": ["'safe position' is not defined", "failure detection and time to reach the safe position not specified"],
      "confidence": 0.8,
      "inferred_notes": ["Classified as safety/fail-safe behaviour; could also be seen as functional."]
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The screens of the software should be clear and not overloaded.",
      "normalized_text": "The software screens should be clear and not overloaded.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'clear' and 'not overloaded' are subjective with no measurable criteria", "'screens of the software' may be confused with the greenhouse energy screens"],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 is context/stakeholder description and was not extracted as a requirement.",
    "Non-requirement statements ('The greenhouse covers 2 hectares', 'Tomatoes are grown year-round', 'The district heating network is external') were excluded; the 2 hectares figure is context and not a constraint on a requirement.",
    "The goal in B1 ('good growing conditions with as little energy as possible') is covered by R-006; 'good growing conditions' is not measurable and was not extracted separately.",
    "No requirement IDs exist in the source, so R-001 onwards were assigned in document order.",
    "The document has no units or numeric values attached to any requirement, so no constraints were extracted."
  ]
}
```