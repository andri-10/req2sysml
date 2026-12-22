```json
{
  "requirements": [
    {
      "id": "EL-1.1",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.",
      "normalized_text": "The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'estimated arrival time' is not defined; the method or inputs used to estimate arrival time are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EL-1.2",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The elevator shall serve all registered car calls in its current direction of travel before reversing.",
      "normalized_text": "The elevator shall serve all registered car calls in its current direction of travel before reversing.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'registered' car calls is not defined; the rule for handling calls registered after reversal is not stated"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EL-1.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The doors shall reopen when an obstruction is detected while closing.",
      "normalized_text": "The elevator doors shall reopen when an obstruction is detected while the doors are closing.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the obstruction detection method and sensitivity are not specified", "the actor is 'the doors' rather than the system; normalized text assumes the elevator doors"],
      "confidence": 0.85,
      "inferred_notes": ["Normalized text names the elevator doors as the actor, based on the context of the elevator system."]
    },
    {
      "id": "EL-1.4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
      "normalized_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "car load threshold",
          "operator": ">",
          "value": "110",
          "unit": "%",
          "source_quote": "when the car load exceeds 110 % of rated load"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'rated load' has no numeric value in the document", "the method of indicating overload is not specified", "the requirement is a safety-relevant overload protection behaviour, but no safety standard or hazard reference is given"],
      "confidence": 0.85,
      "inferred_notes": ["Classified as functional because it defines system behaviour (inhibit departure and indicate overload). Its safety relevance may warrant review against a safety category."]
    },
    {
      "id": "EL-1.5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
      "normalized_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["no time limit is given for travelling to the ground floor", "the fire signal is provided by an external system; the interface and signal format are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EL-1.6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.",
      "normalized_text": "The elevator shall allow passengers to contact the 24-hour service centre via the emergency intercom in the car.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the actor is 'passengers' rather than the system; normalized text assumes the system provides the capability", "availability and call-connection requirements for the intercom are not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Normalized text restates the requirement with the system as the actor, per the output format."]
    },
    {
      "id": "EL-2.1",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
      "normalized_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "average waiting time for hall calls",
          "operator": "<=",
          "value": "30",
          "unit": "seconds",
          "source_quote": "shall not exceed 30 seconds during peak traffic"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the measurement period and method for 'average waiting time' are not defined"],
      "confidence": 0.9,
      "inferred_notes": ["'Peak traffic' is defined in the Introduction as 08:00 to 09:00; it is not restated in this requirement."]
    },
    {
      "id": "EL-2.2",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The car shall stop level with the landing within ±5 mm.",
      "normalized_text": "The car shall stop level with the landing within ±5 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "levelling accuracy at landing",
          "operator": "±",
          "value": "5",
          "unit": "mm",
          "source_quote": "stop level with the landing within ±5 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["the measurement conditions (load, direction, measurement point) are not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Classified as performance (accuracy of a system behaviour)."]
    },
    {
      "id": "EL-2.3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort.",
      "normalized_text": "Car acceleration shall not exceed 1.0 m/s².",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "car acceleration",
          "operator": "<=",
          "value": "1.0",
          "unit": "m/s²",
          "source_quote": "Car acceleration shall not exceed 1.0 m/s²"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["it is not stated whether the limit applies to acceleration only or also to deceleration", "'passenger comfort' is a rationale with no measurable comfort criterion (e.g. jerk limit)"],
      "confidence": 0.85,
      "inferred_notes": ["Subtype 'performance' is inferred; the source gives passenger comfort as the purpose, which could also be classed as usability."]
    },
    {
      "id": "EL-2.4",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The safety gear shall engage when the car speed exceeds 115 % of rated speed.",
      "normalized_text": "The safety gear shall engage when the car speed exceeds 115 % of rated speed.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "car speed threshold",
          "operator": ">",
          "value": "115",
          "unit": "%",
          "source_quote": "the car speed exceeds 115 % of rated speed"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'rated speed' has no numeric value in the document", "the safety gear is a mechanical component; the requirement does not state the control system's role in triggering it"],
      "confidence": 0.85,
      "inferred_notes": ["Subtype 'safety' is inferred from the overspeed protection function."]
    },
    {
      "id": "EL-2.5",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The installation shall comply with EN 81-20.",
      "normalized_text": "The installation shall comply with EN 81-20.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["the scope of 'installation' is not defined; it is unclear whether this refers to the control system, the elevators, or the whole building installation"],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 13 requirements (EL-1.1 to EL-1.6 and EL-2.1 to EL-2.5). The title, Introduction, and section headings were excluded as non-requirements.",
    "The Introduction states that the system controls three passenger elevators in a ten-storey building, that the fire alarm is external, and that peak traffic is 08:00 to 09:00. These are context, not requirements.",
    "No acceptance criteria are explicitly stated in the source for any requirement, so all acceptance_criteria arrays are empty.",
    "No 'TBD' markers appear in the document.",
    "Numeric values for 'rated load' (EL-1.4) and 'rated speed' (EL-2.4) are not given, so those thresholds are relative and cannot be verified without them.",
    "The source uses the unit 'seconds' (EL-2.1) and the superscript form 'm/s²' (EL-2.3); these were copied as written.",
    "Requirements EL-1.3 and EL-1.6 use 'the doors' and 'passengers' as the grammatical subject; normalized text was adjusted to name the system or its component as the actor, and this is recorded in inferred_notes.",
    "EL-1.4 and EL-2.4 relate to overload and overspeed protection and may need review against a safety standard or hazard analysis, which the document does not reference.",
    "EL-2.5 cites EN 81-20 as the compliance basis but does not define the scope of 'installation'."
  ]
}
```