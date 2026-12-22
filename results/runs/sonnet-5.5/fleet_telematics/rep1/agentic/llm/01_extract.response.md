```json
{
  "requirements": [
    {
      "id": "FT-01",
      "id_from_source": true,
      "block": "B2",
      "original_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).",
      "normalized_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "position report interval", "operator": "=", "value": "60", "unit": "seconds", "source_quote": "every 60 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "FT-02",
      "id_from_source": true,
      "block": "B2",
      "original_text": "The system shall log the cargo temperature every 2 minutes (FT-02).",
      "normalized_text": "The system shall log the cargo temperature every 2 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "cargo temperature logging interval", "operator": "=", "value": "2", "unit": "minutes", "source_quote": "every 2 minutes"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "FT-03",
      "id_from_source": true,
      "block": "B2",
      "original_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).",
      "normalized_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "alert delivery time/latency is not specified",
        "alert channel/form is not specified",
        "temperature range values are not given (set per shipment)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "FT-04",
      "id_from_source": true,
      "block": "B3",
      "original_text": "Dispatchers shall see all trucks on a live map (FT-04).",
      "normalized_text": "The system shall display all trucks to dispatchers on a live map.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'live' has no measurable refresh/latency value"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Actor of the requirement is the dispatcher; the system is inferred as the provider of the map."
      ]
    },
    {
      "id": "FT-05",
      "id_from_source": true,
      "block": "B3",
      "original_text": "Drivers shall receive new transport orders on the in-cab tablet (FT-05).",
      "normalized_text": "The system shall deliver new transport orders to drivers on the in-cab tablet.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "delivery time of new orders is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "The system is inferred as the sender of transport orders."
      ]
    },
    {
      "id": "FT-06",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The system shall download driving and rest times from the digital tachograph (FT-06).",
      "normalized_text": "The system shall download driving and rest times from the digital tachograph.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "download frequency/trigger is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "FT-07",
      "id_from_source": true,
      "block": "B4",
      "original_text": "Delivery confirmations shall be forwarded to the customer TMS (FT-07).",
      "normalized_text": "The system shall forward delivery confirmations to the customer TMS.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "missing actor (passive voice); forwarding timing and interface/format are not specified"
      ],
      "confidence": 0.88,
      "inferred_notes": [
        "The system is inferred as the actor that forwards confirmations."
      ]
    },
    {
      "id": "FT-08",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The telematics unit shall store up to 30 days of data while out of network coverage (FT-08).",
      "normalized_text": "The telematics unit shall store up to 30 days of data while out of network coverage.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {"parameter": "offline data storage duration", "operator": "<=", "value": "30", "unit": "days", "source_quote": "up to 30 days of data"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'data' is not specified (which data types are stored)",
        "behaviour when the 30-day capacity is exceeded is not specified"
      ],
      "confidence": 0.7,
      "inferred_notes": [
        "Could also be classified as functional (data buffering); classified as non-functional/reliability because it describes a capacity limit for operation without coverage.",
        "'up to 30 days' interpreted as a minimum required buffer capacity of 30 days; operator '<=' copies the wording 'up to'."
      ]
    },
    {
      "id": "FT-09",
      "id_from_source": true,
      "block": "B4",
      "original_text": "Driver location data outside working hours shall not be visible to dispatchers (FT-09).",
      "normalized_text": "The system shall not make driver location data outside working hours visible to dispatchers.",
      "type": "non-functional",
      "subtype": "privacy",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'working hours' is not defined (source of working hours, per driver or fixed)"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Potentially interacts with FT-04 (live map of all trucks) and FT-01 (position reporting while ignition is on)."
      ]
    },
    {
      "id": "FT-10",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The backend shall provide a REST API for integration with third-party TMS products (FT-10).",
      "normalized_text": "The backend shall provide a REST API for integration with third-party TMS products.",
      "type": "non-functional",
      "subtype": "interoperability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "API scope, operations and data covered are not specified",
        "'third-party TMS products' are not enumerated"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Could also be classified as functional (interface provision)."
      ]
    }
  ],
  "notes": [
    "Blocks B1 is context/description and was not extracted as a requirement.",
    "The sentence 'Trucks operate across the EU.' in B2 is context and was not extracted; it may imply regional constraints (e.g. cross-border network coverage, EU tachograph/privacy regulations) but none are stated.",
    "The document states 200 refrigerated trucks in B1 (context); no scalability requirement is stated.",
    "FT-04 and FT-09 may conflict: all trucks on a live map vs. location data outside working hours not visible to dispatchers."
  ]
}
```