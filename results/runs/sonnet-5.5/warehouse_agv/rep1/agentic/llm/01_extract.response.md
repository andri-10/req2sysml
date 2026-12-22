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
      "inferred_notes": ["Priority M (must) given in the table."]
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
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M. Navigation method is not specified (e.g. lidar, SLAM)."]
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
      "inferred_notes": ["Priority M."]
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
      "ambiguity": [],
      "confidence": 0.85,
      "inferred_notes": ["Priority M. Could also be considered safety-related, but it describes a traffic-control behaviour."]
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
        {"parameter": "battery level", "operator": "<", "value": "20", "unit": "%", "source_quote": "battery level falls below 20 %"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Behaviour when no charging station is free is not specified.", "Handling of a transport order in progress when the threshold is reached is not specified."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M."]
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
      "inferred_notes": ["Priority M."]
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
        {"parameter": "person detection distance", "operator": "<=", "value": "1", "unit": "m", "source_quote": "within 1 m"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Stopping time or deceleration is not specified.", "Detection reliability/method is not specified."],
      "confidence": 0.85,
      "inferred_notes": ["Priority M. Classified as safety because it concerns protection of persons."]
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
      "inferred_notes": ["Priority M. Could be viewed as a safety limit; classified as performance."]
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
      "ambiguity": ["Fleet size and the definition of a 'pallet movement' are not specified."],
      "confidence": 0.9,
      "inferred_notes": ["Priority M."]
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
        {"parameter": "positioning accuracy", "operator": "<=", "value": "±10", "unit": "mm", "source_quote": "an accuracy of ±10 mm"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.9,
      "inferred_notes": ["Priority M."]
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
      "ambiguity": ["'safely' is not defined with measurable criteria.", "Time to detect communication loss is not specified."],
      "confidence": 0.8,
      "inferred_notes": ["Priority M. Describes fault-tolerant behaviour; could also be classified as safety or functional."]
    }
  ],
  "notes": [
    "Blocks B1 and B2 are context (B2 states the warehouse floor area of 18,000 square metres as a fact, not a requirement) and B3 is the table header; none were extracted.",
    "All requirements carry priority M (must) in the source table; priority has no dedicated field and is recorded in inferred_notes.",
    "Requirement AGV-01 and AGV-06 describe interfaces to the external WMS; no interface format or protocol is specified."
  ]
}
```