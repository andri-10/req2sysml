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
      "ambiguity": [],
      "confidence": 0.95,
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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EL-1.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The doors shall reopen when an obstruction is detected while closing.",
      "normalized_text": "The elevator doors shall reopen when an obstruction is detected while closing.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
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
        {"parameter": "car load (overload threshold)", "operator": ">", "value": "110", "unit": "%", "source_quote": "exceeds 110 % of rated load"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the manner of overload indication (visual, audible) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": [
        "The fire signal is provided by the external building fire alarm system (see B2)."
      ]
    },
    {
      "id": "EL-1.6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.",
      "normalized_text": "The elevator shall provide an emergency intercom in the car that allows passengers to contact the 24-hour service centre.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": [
        "'24-hour' describes the service centre availability; it is not treated as a system constraint."
      ]
    },
    {
      "id": "EL-2.1",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
      "normalized_text": "The system shall keep the average waiting time for hall calls at or below 30 seconds during peak traffic.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "average hall call waiting time", "operator": "<=", "value": "30", "unit": "seconds", "source_quote": "shall not exceed 30 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": [
        "Peak traffic is described in the introduction as occurring between 08:00 and 09:00."
      ]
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
        {"parameter": "landing levelling accuracy", "operator": "<=", "value": "±5", "unit": "mm", "source_quote": "within ±5 mm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EL-2.3",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort.",
      "normalized_text": "Car acceleration shall not exceed 1.0 m/s².",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [
        {"parameter": "car acceleration", "operator": "<=", "value": "1.0", "unit": "m/s²", "source_quote": "shall not exceed 1.0 m/s²"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'passenger comfort' is a rationale and is not measurable on its own"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'usability' chosen for the passenger comfort intent; 'performance' would also be defensible."
      ]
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
        {"parameter": "car speed (safety gear engagement threshold)", "operator": ">", "value": "115", "unit": "%", "source_quote": "exceeds 115 % of rated speed"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the rated speed value is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Could also be classified as functional, since it describes a triggered behaviour; classified as safety because it is a safety-protection mechanism."
      ]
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
      "ambiguity": [
        "no edition or year of EN 81-20 is specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (title) and B2 (introduction/context) contain no requirements and were not extracted.",
    "All requirements carry explicit IDs in the source (EL-1.1 to EL-2.5).",
    "The document contains no explicit acceptance criteria."
  ]
}
```