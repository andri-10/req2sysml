```json
{
  "requirements": [
    {
      "id": "AGV-01",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.",
      "normalized_text": "The fleet manager shall receive transport orders from the WMS and assign each transport order to an available AGV.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'available' AGV is not defined (e.g., battery level, fault state, or current assignment)",
        "The interface, message format or protocol between the WMS and the fleet manager is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AGV-02",
      "id_from_source": true,
      "block": "B5",
      "original_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
      "normalized_text": "Each AGV shall navigate to pick-up and drop-off locations without requiring physical guide lines.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'navigate' has no stated accuracy, route-following or path-planning criteria",
        "The navigation/sensing technology used instead of guide lines is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        {
          "parameter": "load capacity",
          "operator": "<=",
          "value": "1,000",
          "unit": "kg",
          "source_quote": "with a load of up to 1,000 kg"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'standard EUR pallets' references a pallet standard whose dimensions are not defined in the document"
      ],
      "confidence": 0.9,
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
        "'aisle segment' is not defined (length, boundaries or how segments are identified)",
        "The mechanism for preventing opposite-direction entry (e.g., reservation or blocking) and the behaviour of a waiting AGV are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        {
          "parameter": "battery level threshold",
          "operator": "<",
          "value": "20",
          "unit": "%",
          "source_quote": "falls below 20 %"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'free' charging station is not defined (e.g., unoccupied, not reserved, or not faulty)",
        "The number, location or availability of charging stations is not specified",
        "The method of measuring battery level is not specified",
        "Behaviour when no free charging station is available is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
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
        "Timing of the completion report (e.g., immediately or within a time limit) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        "The person detection method and sensor type are not specified",
        "The detection zone width or angle around the direction of travel is not defined",
        "'stop before contact' has no stated stopping distance, deceleration limit or stop time",
        "Behaviour when the person is no longer detected is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AGV-08",
      "id_from_source": true,
      "block": "B11",
      "original_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
      "normalized_text": "Each AGV shall travel at a maximum speed of 2 m/s when unloaded and at a maximum speed of 1.2 m/s when loaded.",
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
        "The boundary between 'loaded' and 'unloaded' states (e.g., pallet detected or load weight threshold) is not defined"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
          "parameter": "pallet movement throughput",
          "operator": ">=",
          "value": "120",
          "unit": "pallet movements per hour",
          "source_quote": "at least 120 pallet movements per hour"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The measurement conditions are not defined (e.g., averaging period, peak or sustained load, number of AGVs in the fleet)",
        "The fleet size and the pallet types counted as a 'movement' are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "AGV-10",
      "id_from_source": true,
      "block": "B13",
      "original_text": "AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "normalized_text": "Each AGV shall position pallets at drop-off locations with an accuracy of ±10 mm.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "pallet positioning accuracy",
          "operator": "±",
          "value": "10",
          "unit": "mm",
          "source_quote": "with an accuracy of ±10 mm"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The reference frame for the position (e.g., drop-off location marker or map coordinate) is not defined",
        "It is not stated whether the tolerance applies to lateral, longitudinal or angular position"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "AGV-11",
      "id_from_source": true,
      "block": "B14",
      "original_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
      "normalized_text": "If communication between an AGV and the fleet manager is lost, the AGV shall stop safely and wait for reconnection.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'stop safely' is vague; no deceleration, stop position or stop time is specified",
        "The duration that defines 'lost' communication is not specified",
        "No timeout or fallback behaviour is defined if reconnection does not occur"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 11 requirements (AGV-01 to AGV-11), all with priority M (mandatory).",
    "The WMS is stated to be external to the system; requirements on the WMS itself are not in this document.",
    "The floor area of 18,000 square metres (block B2) is contextual information and is not linked to any requirement.",
    "No acceptance criteria are stated in the document, so acceptance_criteria is empty for all requirements.",
    "The fleet size, the number of charging stations and their locations are not specified, although AGV-05 and AGV-09 depend on them.",
    "AGV-08 contains two speed limits in a single sentence; it is kept as one requirement with two constraint entries because the source does not list them separately.",
    "The subtype for AGV-11 (reliability) and AGV-07 (safety) is a classification judgement based on the requirement's content.",
    "AGV-03 is classified as functional (a lifting capability) with its 1,000 kg load limit recorded as a constraint."
  ]
}
```