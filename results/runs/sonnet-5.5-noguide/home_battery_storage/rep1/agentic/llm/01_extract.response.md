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
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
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
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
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
      "ambiguity": ["Backup duration and power rating are not specified", "'essential-loads circuit' is not defined"],
      "confidence": 0.93,
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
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
      "ambiguity": ["Update rate and granularity of displayed data are not specified", "The app is not otherwise defined"],
      "confidence": 0.92,
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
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
        {"parameter": "usable battery capacity", "operator": ">=", "value": "10", "unit": "kWh", "source_quote": "at least 10 kWh"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Reference conditions for measuring usable capacity (e.g. temperature, discharge rate) are not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) as given in the table.", "Classified as physical/capacity property; 'other' or 'performance' could also be argued."]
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
        {"parameter": "switch-over time to backup mode", "operator": "<", "value": "20", "unit": "ms", "source_quote": "less than 20 ms"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Start and end events of the switch-over time measurement are not defined"],
      "confidence": 0.92,
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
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
        {"parameter": "cell temperature (disconnect threshold)", "operator": ">", "value": "60", "unit": "°C", "source_quote": "exceeds 60 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Maximum disconnect reaction time is not specified", "'BMS' is not defined in the document"],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory) as given in the table.", "Could alternatively be classified as functional (protective behaviour); classified as safety because it is a protection limit."]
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
        {"parameter": "capacity retention", "operator": ">=", "value": "70", "unit": "%", "source_quote": "at least 70 %"},
        {"parameter": "full cycles", "operator": "=", "value": "6,000", "unit": "cycles", "source_quote": "after 6,000 full cycles"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Reference capacity (initial/nominal/usable) is not specified", "Test conditions (temperature, depth of discharge, C-rate) are not specified", "'full cycle' is not defined"],
      "confidence": 0.88,
      "inferred_notes": ["Priority M (mandatory) as given in the table.", "Unit 'cycles' is taken from the phrase 'full cycles'."]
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
      "ambiguity": ["Version/edition of VDE-AR-N 4105 is not specified"],
      "confidence": 0.93,
      "inferred_notes": ["Priority M (mandatory) as given in the table."]
    }
  ],
  "notes": [
    "B1 (system description) and B2 (typical PV system size of 8 kWp) are context, not requirements, and were not extracted.",
    "B3 is the table header and was not extracted.",
    "All requirements have priority M as given in the Priority column; the schema has no priority field, so it is recorded in inferred_notes.",
    "No requirement has explicit acceptance criteria in the source."
  ]
}
```