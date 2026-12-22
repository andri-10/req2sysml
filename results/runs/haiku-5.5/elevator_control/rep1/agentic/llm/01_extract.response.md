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
      "ambiguity": [
        "'estimated arrival time' is not defined; the method for estimating it is not specified"
      ],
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
      "ambiguity": [
        "'registered' car calls is not defined",
        "behaviour when no car calls remain in the current direction is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EL-1.3",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The doors shall reopen when an obstruction is detected while closing.",
      "normalized_text": "The door system shall reopen the doors when an obstruction is detected while the doors are closing.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the method of obstruction detection is not specified",
        "no timing or response limit for reopening is stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EL-1.4",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
      "normalized_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "car load as a percentage of rated load",
          "operator": ">",
          "value": "110",
          "unit": "%",
          "source_quote": "exceeds 110 % of rated load"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the means of indicating overload (e.g. display, audible signal) is not specified",
        "the tolerance and measurement method for car load are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EL-1.5",
      "id_from_source": true,
      "block": "B7",
      "original_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
      "normalized_text": "On receipt of the fire signal, the elevator group control system shall cause all elevators to travel to the ground floor and park with doors open.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the interface and signal format for the external fire signal are not specified",
        "'park' is not defined",
        "required behaviour when an elevator is already at the ground floor or is out of service is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EL-1.6",
      "id_from_source": true,
      "block": "B8",
      "original_text": "Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.",
      "normalized_text": "The elevator car shall provide an emergency intercom through which passengers can contact the 24-hour service centre.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "it is not stated whether the 24-hour availability of the service centre is a system requirement",
        "the connection and call-handling characteristics of the intercom are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
          "unit": "s",
          "source_quote": "shall not exceed 30 seconds during peak traffic"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the measurement period and method for the 'average' waiting time are not specified",
        "'peak traffic' is not defined in this requirement (the introduction gives 08:00 to 09:00)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
          "parameter": "car stopping level deviation from landing",
          "operator": "±",
          "value": "5",
          "unit": "mm",
          "source_quote": "within ±5 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the reference point for measuring level deviation is not specified",
        "load conditions under which the tolerance applies are not stated"
      ],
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
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "car acceleration",
          "operator": "<=",
          "value": "1.0",
          "unit": "m/s²",
          "source_quote": "shall not exceed 1.0 m/s²"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "it is not stated whether the limit applies to deceleration as well as acceleration",
        "it is not stated whether the limit applies under all operating conditions"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
          "parameter": "car speed as a percentage of rated speed",
          "operator": ">",
          "value": "115",
          "unit": "%",
          "source_quote": "exceeds 115 % of rated speed"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "it is not stated whether the control system or only the mechanical safety gear is responsible for the engagement",
        "the value of rated speed is not specified",
        "the speed measurement method and tolerance are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        "the edition or version of EN 81-20 is not specified",
        "the clauses of EN 81-20 that apply are not specified",
        "the scope of 'installation' is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (title) and B2 (introduction) contain context only and were not extracted as requirements.",
    "Eleven requirements were extracted (EL-1.1 to EL-1.6 and EL-2.1 to EL-2.5), all using the source IDs and in source order.",
    "No acceptance criteria are stated separately in the source. Measurable thresholds are recorded as constraints, and acceptance_criteria arrays are empty.",
    "The introduction defines peak traffic as 08:00 to 09:00. This is relevant to EL-2.1, which refers to peak traffic without restating the period.",
    "The introduction states the fire alarm system is external and provides a fire signal. No interface definition for this signal is given, which affects EL-1.5.",
    "The source does not explain the meaning of the EL-1 and EL-2 group prefixes.",
    "No requirement contains TBD markers. Several requirements contain vague or undefined terms, flagged in the ambiguity fields."
  ]
}
```