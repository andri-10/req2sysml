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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
      "normalized_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["navigation method is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-03",
      "id_from_source": true,
      "block": "B6",
      "original_text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
      "normalized_text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "pallet load", "operator": "<=", "value": "1,000", "unit": "kg", "source_quote": "a load of up to 1,000 kg"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table.", "Capability with a load limit; classified as functional because it describes lifting behaviour."]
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
      "ambiguity": ["aisle segment is not defined"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-05",
      "id_from_source": true,
      "block": "B8",
      "original_text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
      "normalized_text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "battery level (charging trigger)", "operator": "<", "value": "20", "unit": "%", "source_quote": "battery level falls below 20 %"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["behaviour when no charging station is free is not specified", "behaviour for an AGV currently carrying a load or executing an order is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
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
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-07",
      "id_from_source": true,
      "block": "B10",
      "original_text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
      "normalized_text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [
        {"parameter": "person detection distance", "operator": "<=", "value": "1", "unit": "m", "source_quote": "within 1 m in its direction of travel"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["detection method is not specified", "stopping distance or stopping time is not specified"],
      "confidence": 0.85,
      "inferred_notes": ["Priority M (mandatory) given in source table.", "Classified as safety; it could also be viewed as a functional stopping behaviour."]
    },
    {
      "id": "AGV-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
      "normalized_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "maximum speed (unloaded)", "operator": "<=", "value": "2", "unit": "m/s", "source_quote": "maximum speed of 2 m/s when unloaded"},
        {"parameter": "maximum speed (loaded)", "operator": "<=", "value": "1.2", "unit": "m/s", "source_quote": "1.2 m/s when loaded"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table.", "Speed limit could also be regarded as safety-related; the source does not state the purpose."]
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
        {"parameter": "throughput", "operator": ">=", "value": "120", "unit": "pallet movements per hour", "source_quote": "at least 120 pallet movements per hour"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["'pallet movement' is not defined", "fleet size and load conditions for the throughput are not stated"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-10",
      "id_from_source": true,
      "block": "B13",
      "original_text": "AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "normalized_text": "AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "pallet positioning accuracy", "operator": "<=", "value": "±10", "unit": "mm", "source_quote": "an accuracy of ±10 mm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["reference frame for the accuracy is not specified"],
      "confidence": 0.9,
      "inferred_notes": ["Priority M (mandatory) given in source table."]
    },
    {
      "id": "AGV-11",
      "id_from_source": true,
      "block": "B14",
      "original_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
      "normalized_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'safely' is not defined with a measurable criterion", "communication loss detection criteria (e.g. timeout) are not specified"],
      "confidence": 0.8,
      "inferred_notes": ["Priority M (mandatory) given in source table.", "Could alternatively be classified as safety or as functional fail-safe behaviour."]
    }
  ],
  "notes": [
    "B1 (introduction) and B2 (warehouse floor area of 18,000 square metres) are context, not requirements, and were not extracted.",
    "B3 is the table header row.",
    "All requirements have priority M as given in the source table; the output schema has no priority field, so it is noted per requirement in inferred_notes.",
    "The WMS is stated to be external to the system."
  ]
}
```