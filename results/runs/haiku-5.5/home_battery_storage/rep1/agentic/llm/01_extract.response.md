```json
{
  "requirements": [
    {
      "id": "BESS-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
      "normalized_text": "The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'PV surplus' is not quantified (e.g., instantaneous or aggregated over a time period, and no minimum surplus threshold is given)"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
      "normalized_text": "The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'insufficient' PV production is not quantified (no threshold or condition is given)"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BESS-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
      "normalized_text": "During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'essential-loads circuit' is not defined; the loads it contains are not specified",
        "no backup power rating or backup duration is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BESS-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The owner shall be able to view state of charge and energy flows in the app.",
      "normalized_text": "The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the app' is not identified (no app name, platform or interface is defined)",
        "'energy flows' is not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BESS-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The usable battery capacity shall be at least 10 kWh.",
      "normalized_text": "The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh.",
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
      "ambiguity": ["'usable' capacity is not defined (e.g., depth of discharge, end-of-life state or ambient conditions are not specified)"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "Switch-over to backup mode shall take less than 20 ms.",
      "normalized_text": "The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "switch-over time to backup mode",
          "operator": "<",
          "value": "20",
          "unit": "ms",
          "source_quote": "Switch-over to backup mode shall take less than 20 ms."
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the start and end points of 'switch-over' are not defined",
        "no measurement conditions or tolerance are stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "BESS-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 °C.",
      "normalized_text": "The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 °C.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "cell temperature",
          "operator": ">",
          "value": "60",
          "unit": "°C",
          "source_quote": "if any cell temperature exceeds 60 °C"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'disconnect' is not specified (e.g., disconnection device, reconnection or reset behaviour)",
        "no response time or delay after the threshold is exceeded is stated",
        "the number and location of cell temperature sensors are not defined"
      ],
      "confidence": 0.9,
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
          "source_quote": "retain at least 70 % of its capacity after 6,000 full cycles"
        },
        {
          "parameter": "full cycles",
          "operator": "=",
          "value": "6,000",
          "unit": "cycles",
          "source_quote": "after 6,000 full cycles"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'full cycle' is not defined (depth of discharge, charge/discharge rate and temperature are not specified)",
        "the reference capacity (e.g., initial or nominal capacity) is not defined",
        "test conditions for cycling are not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "BESS-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "Grid connection shall comply with VDE-AR-N 4105.",
      "normalized_text": "The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "the scope of 'grid connection' is not defined",
        "the edition or version of VDE-AR-N 4105 is not specified",
        "the method for verifying compliance is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The source table assigns priority M (mandatory) to all nine requirements; the requested schema has no priority field, so priority is not captured.",
    "Block B1 (system description) and block B2 (typical 8 kWp household PV system) are context, not requirements, and were excluded.",
    "Block B3 is the table header and was excluded.",
    "The source does not define key terms used in the requirements: 'essential-loads circuit', 'usable' capacity, 'full cycle', 'energy flows' and 'the app'.",
    "B1 states that the PV inverter, the grid and the household loads are external to the system; no requirements are assigned to these external elements.",
    "The source gives no requirement for backup duration or backup power rating, so the BESS-03 backup capability is not quantified."
  ]
}
```