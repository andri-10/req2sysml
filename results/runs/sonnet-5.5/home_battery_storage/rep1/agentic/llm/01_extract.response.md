```json
{
  "requirements": [
    {
      "id": "BESS-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
      "normalized_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory) stated in source table."]
    },
    {
      "id": "BESS-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
      "normalized_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'insufficient' PV production has no measurable threshold"],
      "confidence": 0.93,
      "inferred_notes": ["Priority M (mandatory) stated in source table."]
    },
    {
      "id": "BESS-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
      "normalized_text": "During a grid outage, the system shall supply backup power to the essential-loads circuit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'essential-loads circuit' is not defined (which loads, what total power)",
        "no backup power rating or duration specified"
      ],
      "confidence": 0.93,
      "inferred_notes": ["Priority M (mandatory) stated in source table."]
    },
    {
      "id": "BESS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The owner shall be able to view state of charge and energy flows in the app.",
      "normalized_text": "The system shall allow the owner to view the state of charge and energy flows in the app.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the app' is not defined elsewhere in the document",
        "no update rate or granularity for displayed data specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Priority M (mandatory) stated in source table.",
        "Normalized text assigns the capability to the system, since the source names the owner as actor."
      ]
    },
    {
      "id": "BESS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The usable battery capacity shall be at least 10 kWh.",
      "normalized_text": "The battery shall have a usable capacity of at least 10 kWh.",
      "type": "non-functional",
      "subtype": "physical",
      "constraints": [
        {
          "parameter": "usable battery capacity",
          "operator": ">=",
          "value": "10",
          "unit": "kWh",
          "source_quote": "at least 10 kWh"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["conditions for measuring usable capacity (temperature, discharge rate) not stated"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) stated in source table.", "Subtype 'physical' is an inferred classification; 'other' would also be defensible."]
    },
    {
      "id": "BESS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Switch-over to backup mode shall take less than 20 ms.",
      "normalized_text": "The system shall switch over to backup mode in less than 20 ms.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "switch-over time to backup mode",
          "operator": "<",
          "value": "20",
          "unit": "ms",
          "source_quote": "less than 20 ms"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["start and end events of the switch-over time (e.g. outage detection to load supplied) are not defined"],
      "confidence": 0.92,
      "inferred_notes": ["Priority M (mandatory) stated in source table."]
    },
    {
      "id": "BESS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 °C.",
      "normalized_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 °C.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "cell temperature",
          "operator": ">",
          "value": "60",
          "unit": "°C",
          "source_quote": "exceeds 60 °C"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'BMS' abbreviation is not defined in the document", "no maximum disconnect reaction time specified", "reconnection behaviour not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory) stated in source table.", "Could be classed as functional (protective behaviour); classified as safety because it is a protective limit.", "BMS presumed to mean battery management system."]
    },
    {
      "id": "BESS-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The battery shall retain at least 70 % of its capacity after 6,000 full cycles.",
      "normalized_text": "The battery shall retain at least 70 % of its capacity after 6,000 full cycles.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "capacity retention",
          "operator": ">=",
          "value": "70",
          "unit": "%",
          "source_quote": "at least 70 % of its capacity"
        },
        {
          "parameter": "number of full cycles",
          "operator": "=",
          "value": "6,000",
          "unit": "cycles",
          "source_quote": "after 6,000 full cycles"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "reference capacity (initial/nominal/usable) not stated",
        "test conditions for cycling (depth of discharge, temperature, C-rate) not stated"
      ],
      "confidence": 0.88,
      "inferred_notes": ["Priority M (mandatory) stated in source table.", "Subtype 'reliability' is inferred; could be considered durability/lifetime."]
    },
    {
      "id": "BESS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Grid connection shall comply with VDE-AR-N 4105.",
      "normalized_text": "The system's grid connection shall comply with VDE-AR-N 4105.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["version/edition of VDE-AR-N 4105 not specified"],
      "confidence": 0.93,
      "inferred_notes": ["Priority M (mandatory) stated in source table."]
    }
  ],
  "notes": [
    "B1 (system description), B2 (typical household PV size of 8 kWp, context), and B3 (table header) are not requirements and were excluded.",
    "All nine requirements have priority M (mandatory) in the source table; the output schema has no priority field, so this is recorded in inferred_notes.",
    "No acceptance criteria are explicitly stated in the document.",
    "The document does not define abbreviations such as BMS or 'the app'."
  ]
}
```