```json
{
  "requirements": [
    {
      "id": "EPS-010",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
      "normalized_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EPS-020",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "normalized_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Required battery capacity or energy storage for eclipse operation is not stated",
        "Duration of eclipse operation to be supported is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-030",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
      "normalized_text": "The EPS shall provide a regulated 3.3 V bus, a regulated 5 V bus, and an unregulated battery bus.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "regulated bus voltage (3.3 V bus)", "operator": "=", "value": "3.3", "unit": "V", "source_quote": "regulated 3.3 V and 5 V buses"},
        {"parameter": "regulated bus voltage (5 V bus)", "operator": "=", "value": "5", "unit": "V", "source_quote": "regulated 3.3 V and 5 V buses"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "No voltage tolerance or regulation accuracy is stated for the 3.3 V and 5 V buses",
        "Operator for the bus voltages is interpreted as nominal value; source does not state tolerance"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-040",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Each payload output shall have an individually switchable, current-limited channel.",
      "normalized_text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Current limit value is not stated",
        "Number of payload outputs is not stated",
        "Actor is implicit: 'Each payload output shall have' does not name the system"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-050",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
      "normalized_text": "The EPS shall report bus voltages, bus currents and battery temperature to the OBC on request.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Measurement accuracy and reporting resolution are not stated",
        "Response time for reporting on request is not stated",
        "Set of buses whose voltages and currents are reported is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-060",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
      "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage falls below 6.4 V.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery voltage threshold", "operator": "<", "value": "6.4", "unit": "V", "source_quote": "when the battery voltage drops below 6.4 V"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Non-essential loads' is not defined or listed",
        "No hysteresis or condition for restoring loads is stated",
        "Time delay or filtering before switching off is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-070",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The EPS shall heat the battery when its temperature falls below 0 °C.",
      "normalized_text": "The EPS shall heat the battery when the battery temperature falls below 0 °C.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery temperature threshold", "operator": "<", "value": "0", "unit": "°C", "source_quote": "when its temperature falls below 0 °C"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Target battery temperature for heating is not stated",
        "Heater power or heating rate is not stated",
        "Behaviour once the temperature is restored (stop condition or hysteresis) is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "EPS-080",
      "id_from_source": true,
      "block": "B10",
      "original_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "normalized_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "orbit-average power", "operator": ">=", "value": "6", "unit": "W", "source_quote": "an orbit-average power of at least 6 W at end of life"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'End of life' is not defined (no mission duration or degradation basis given)",
        "Orbit-average power calculation conditions (e.g., eclipse fraction, beta angle, sun-pointing assumptions) are not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-090",
      "id_from_source": true,
      "block": "B11",
      "original_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
      "normalized_text": "The EPS boards and battery shall have a total mass of no more than 350 g.",
      "type": "non-functional",
      "subtype": "physical",
      "constraints": [
        {"parameter": "total mass (EPS boards and battery)", "operator": "<=", "value": "350", "unit": "g", "source_quote": "a total mass not exceeding 350 g"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Measurement conditions for mass (e.g., whether harnesses, mounting hardware or connectors are included) are not stated"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "EPS-100",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The EPS shall recover automatically from a single-event latch-up.",
      "normalized_text": "The EPS shall automatically recover from a single-event latch-up.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'Recover' is not defined (e.g., restoration of nominal operation, retained data, or outputs state)",
        "No time bound for recovery is stated",
        "Behaviour for repeated or multiple latch-up events is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "EPS-110",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "normalized_text": "The EPS shall withstand a total ionising dose of 10 krad.",
      "type": "non-functional",
      "subtype": "environmental",
      "constraints": [
        {"parameter": "total ionising dose", "operator": "=", "value": "10", "unit": "krad", "source_quote": "withstand a total ionising dose of 10 krad"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Source does not state whether 10 krad is a minimum survivability level or an exact value; operator '=' is used as written",
        "Required functional state after exposure (e.g., full performance, degraded performance, or no damage only) is not stated",
        "Test method or radiation environment is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (document description) and B2 (orbit context: 550 km sun-synchronous) are context, not requirements, and were excluded. The orbit context may be relevant to interpreting EPS-080 but no requirement was inferred from it.",
    "11 requirements were extracted (EPS-010 to EPS-110), in source order. All source IDs are present and used as written.",
    "No 'TBD' markers were found in the document.",
    "No acceptance criteria are stated separately in the source. Thresholds appear only within requirement statements and are recorded as constraints, so acceptance_criteria is empty for every requirement.",
    "No verification methods, test conditions or owners are stated for any requirement.",
    "Recurring gaps: no tolerances or accuracies for quantitative values (EPS-030, EPS-050), no definition of 'non-essential loads' (EPS-060), 'end of life' undefined (EPS-080), and no recovery time bound (EPS-100).",
    "EPS-110 operator is written as '=' because the source states a single value. Whether this is a minimum survivability requirement should be confirmed with the author."
  ]
}
```