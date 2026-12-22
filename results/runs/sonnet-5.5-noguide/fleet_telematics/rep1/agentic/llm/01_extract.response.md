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
        {"parameter": "position report interval", "operator": "=", "value": "60", "unit": "s", "source_quote": "every 60 seconds"}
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
        "alert channel/form is not specified"
      ],
      "confidence": 0.93,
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
        "'live' has no measurable update latency or refresh rate"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "confidence": 0.92,
      "inferred_notes": []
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
      "confidence": 0.93,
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
        "forwarding timeliness and interface/format are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        {"parameter": "offline data storage duration", "operator": ">=", "value": "30", "unit": "days", "source_quote": "up to 30 days of data"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'data' is not specified (which data types)",
        "'up to 30 days' is phrased as a maximum, but is likely intended as a minimum capacity"
      ],
      "confidence": 0.75,
      "inferred_notes": [
        "Could also be classified as functional (store-and-forward behaviour); classified as reliability because it concerns operation under loss of connectivity.",
        "Operator '>=' is inferred from the intent of the offline buffer; the literal wording 'up to' suggests '<='."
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
        "'working hours' is not defined (fixed schedule, shift, or tachograph-based)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        "API scope, operations and versioning are not specified"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Could also be classified as functional (provision of an interface)."
      ]
    }
  ],
  "notes": [
    "Block B1 is context/description and B2's sentence 'Trucks operate across the EU.' is context; neither was extracted as a requirement.",
    "All requirements carry source IDs FT-01 to FT-10.",
    "No acceptance criteria are stated in the source document."
  ]
}
```