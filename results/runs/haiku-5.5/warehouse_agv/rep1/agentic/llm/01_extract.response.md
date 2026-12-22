```json
{
  "requirements": [
    {
      "id": "AGV-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.",
      "normalized_text": "The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'available' AGV is not defined",
        "assignment rule (e.g., nearest AGV, load balancing) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AGV-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
      "normalized_text": "The AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'pick-up and drop-off locations' are not defined",
        "navigation method and positioning accuracy en route are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "AGV-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
      "normalized_text": "The AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "load",
          "operator": "<=",
          "value": "1,000",
          "unit": "kg",
          "source_quote": "with a load of up to 1,000 kg"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'standard EUR pallets' dimensions are not specified",
        "lift and lower speed and load-centre limits are not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "AGV-04",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.",
      "normalized_text": "The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'aisle segment' is not defined",
        "'opposite directions' is not defined",
        "required behaviour when a conflict would occur (e.g., wait or reroute) is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "AGV-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
      "normalized_text": "The AGV shall drive to a free charging station when its battery level falls below 20 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "battery level",
          "operator": "<",
          "value": "20",
          "unit": "%",
          "source_quote": "when its battery level falls below 20 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'free charging station' is not defined",
        "method of measuring battery level is not specified",
        "behaviour after arriving at the charging station is not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Operator '<' derived from 'falls below'."
      ]
    },
    {
      "id": "AGV-06",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The fleet manager shall report the completion of each transport order to the WMS.",
      "normalized_text": "The fleet manager shall report the completion of each transport order to the WMS.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'completion' of a transport order is not defined",
        "reporting timing and message content are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AGV-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
      "normalized_text": "The AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {
          "parameter": "person detection distance",
          "operator": "<=",
          "value": "1",
          "unit": "m",
          "source_quote": "a person is detected within 1 m in its direction of travel"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "person detection technology and detection field geometry are not specified beyond 'direction of travel'",
        "'stop before contact' has no stated stopping distance or deceleration limit",
        "'contact' is not defined (persons only, or objects as well)"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Operator '<=' derived from 'within 1 m'."
      ]
    },
    {
      "id": "AGV-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
      "normalized_text": "The AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "maximum speed (unloaded)",
          "operator": "<=",
          "value": "2",
          "unit": "m/s",
          "source_quote": "a maximum speed of 2 m/s when unloaded"
        },
        {
          "parameter": "maximum speed (loaded)",
          "operator": "<=",
          "value": "1.2",
          "unit": "m/s",
          "source_quote": "1.2 m/s when loaded"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'loaded' and 'unloaded' states are not defined",
        "acceleration and deceleration limits are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Operator '<=' derived from 'maximum speed'."
      ]
    },
    {
      "id": "AGV-09",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The fleet shall handle at least 120 pallet movements per hour.",
      "normalized_text": "The fleet shall handle at least 120 pallet movements per hour.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "pallet movements",
          "operator": ">=",
          "value": "120",
          "unit": "pallet movements per hour",
          "source_quote": "at least 120 pallet movements per hour"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'pallet movement' is not defined",
        "measurement period and conditions (sustained vs. peak throughput, fleet size, load state) are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Operator '>=' derived from 'at least'."
      ]
    },
    {
      "id": "AGV-10",
      "id_from_source": true,
      "block": "B13",
      "original_text": "AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "normalized_text": "The AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "position accuracy",
          "operator": "±",
          "value": "10",
          "unit": "mm",
          "source_quote": "with an accuracy of ±10 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "reference frame for the accuracy is not specified (relative to what position)",
        "it is not stated which axes or orientation are covered",
        "it is not stated whether the tolerance is static or applies during motion"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Operator '±' used as written; tolerance type is not stated."
      ]
    },
    {
      "id": "AGV-11",
      "id_from_source": true,
      "block": "B14",
      "original_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
      "normalized_text": "If communication with the fleet manager is lost, the AGV shall stop safely and wait for reconnection.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'communication lost' is not defined (no timeout or detection criterion given)",
        "'stop safely' is not defined",
        "no maximum waiting time or escalation behaviour is specified for the wait for reconnection"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The requirements table contains 11 requirements (AGV-01 to AGV-11), all with priority M. All IDs are present in the source and were kept as written.",
    "Block B1 (system context: AGVs, fleet manager, external WMS) and block B2 (warehouse floor area of 18,000 square metres) are context, not requirements, and were not extracted. The floor area is not referenced by any requirement.",
    "The source provides no acceptance criteria. All acceptance_criteria arrays are empty, and the quantities in constraints are the only measurable values stated.",
    "The source contains no TBD entries.",
    "Actors are inconsistent: most requirements name the fleet manager or AGV, but AGV-09 names 'The fleet' as the actor. Its owner is unclear.",
    "AGV-08 states two separately quantified speed limits (unloaded and loaded) in one sentence. They were kept as one requirement with two constraints, and the source does not list them as separate requirements.",
    "Several requirements rely on undefined terms (available AGV, aisle segment, free charging station, loaded/unloaded, pallet movement, communication lost). Terms should be defined before the requirements are verified."
  ]
}
```