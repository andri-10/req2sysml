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
      "ambiguity": [
        "no charge power limit or charge control strategy stated"
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
      "ambiguity": [
        "vague term 'insufficient' has no measurable threshold for PV production"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
      "normalized_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'essential-loads circuit' is not defined and its loads are not listed",
        "no backup power rating or backup duration stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The owner shall be able to view state of charge and energy flows in the app.",
      "normalized_text": "The system shall allow the owner to view state of charge and energy flows in the app.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the app' is not identified",
        "'energy flows' is not defined",
        "no data refresh or latency requirement stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The usable battery capacity shall be at least 10 kWh.",
      "normalized_text": "The system shall provide a usable battery capacity of at least 10 kWh.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "usable battery capacity",
          "operator": ">=",
          "value": "10",
          "unit": "kWh",
          "source_quote": "The usable battery capacity shall be at least 10 kWh."
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'usable' capacity is not defined (e.g. depth of discharge, end-of-life state)",
        "no measurement conditions stated"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "BESS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Switch-over to backup mode shall take less than 20 ms.",
      "normalized_text": "The system shall complete switch-over to backup mode in less than 20 ms.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "switch-over to backup mode time",
          "operator": "<",
          "value": "20",
          "unit": "ms",
          "source_quote": "Switch-over to backup mode shall take less than 20 ms."
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "start and end events of the switch-over interval are not defined",
        "trigger for switch-over (grid outage detection) is not specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
          "parameter": "cell temperature disconnect threshold",
          "operator": ">",
          "value": "60",
          "unit": "°C",
          "source_quote": "disconnect the battery if any cell temperature exceeds 60 °C"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "reconnection conditions after disconnect are not stated",
        "temperature measurement location and accuracy are not specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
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
          "source_quote": "retain at least 70 % of its capacity"
        },
        {
          "parameter": "cycle count",
          "operator": "=",
          "value": "6,000",
          "unit": "full cycles",
          "source_quote": "after 6,000 full cycles"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'full cycle' is not defined",
        "test conditions (temperature, charge/discharge rate, depth of discharge) are not stated",
        "reference capacity for the 70 % retention is not specified"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "BESS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Grid connection shall comply with VDE-AR-N 4105.",
      "normalized_text": "The system shall comply with VDE-AR-N 4105 for grid connection.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "edition or version of VDE-AR-N 4105 is not specified",
        "the actor ('grid connection') is not a system element; the responsible component is not identified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 and B2 (system description and the typical 8 kWp household PV size) are context and sizing information, not requirements, and were excluded.",
    "The source table has a Priority column; all nine requirements are marked M (must). The output schema has no priority field, so it was not carried over.",
    "The PV inverter, grid and household loads are stated to be external to the system; requirements are written against the battery energy storage system.",
    "The document contains no TBD entries, but several requirements lack test conditions, definitions or measurement methods, as flagged in the ambiguity fields.",
    "BESS-09 cites a standard without an edition or version."
  ]
}
```