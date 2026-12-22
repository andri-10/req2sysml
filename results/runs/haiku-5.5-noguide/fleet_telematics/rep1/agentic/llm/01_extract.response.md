```json
{
  "requirements": [
    {
      "id": "FT-01",
      "id_from_source": true,
      "block": "B2",
      "original_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).",
      "normalized_text": "The truck shall report its position to the fleet backend every 60 seconds while the ignition is on.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "position reporting interval", "operator": "=", "value": "60", "unit": "seconds", "source_quote": "every 60 seconds"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "position data content and format are not defined",
        "'ignition is on' condition is not defined in terms of a measurable signal"
      ],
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
      "ambiguity": [
        "actor 'The system' is not identified (which component logs the temperature)",
        "temperature unit and sensor accuracy are not specified",
        "storage location and retention of logged temperature values are not specified"
      ],
      "confidence": 0.9,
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
        "the temperature range values are not stated and the source of the range ('set for the shipment') is not defined",
        "alert channel and alert content are not specified",
        "no maximum alert latency is stated",
        "actor 'The system' is not identified"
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
        "'live' is not quantified (no position update or refresh latency is stated)",
        "information shown per truck on the map is not specified",
        "the actor responsible for providing the map view is not identified"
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
        "'new' is not defined (trigger or source of transport orders is not stated)",
        "no delivery latency is stated",
        "the actor responsible for delivering orders is not identified"
      ],
      "confidence": 0.9,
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
        "download frequency or trigger is not stated",
        "interface or standard used to communicate with the digital tachograph is not specified",
        "actor 'The system' is not identified"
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
        "'Delivery confirmations' is not defined (content and source are not stated)",
        "forwarding trigger and timing are not specified",
        "interface or format used to forward to the customer TMS is not specified",
        "the actor responsible for forwarding is not identified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "FT-08",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The telematics unit shall store up to 30 days of data while out of network coverage (FT-08).",
      "normalized_text": "The telematics unit shall store data for up to 30 days while out of network coverage.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "data storage duration", "operator": "<=", "value": "30", "unit": "days", "source_quote": "up to 30 days"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the 'data' to be stored is not defined",
        "storage capacity or volume limit is not specified",
        "behaviour when coverage is restored (upload, deletion, ordering) is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional because it defines data handling (storage) behaviour; the duration is a stated quantity, so it is recorded as an upper-bound constraint."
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
        "'working hours' is not defined (whose working hours, and how they are determined)",
        "it is not stated how visibility is restricted or enforced",
        "it is not stated whether the restriction applies to all dispatchers or specific roles"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Classified as non-functional/privacy because it constrains visibility of personal location data rather than describing a system action."
      ]
    },
    {
      "id": "FT-10",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The backend shall provide a REST API for integration with third-party TMS products (FT-10).",
      "normalized_text": "The backend shall provide a REST API for integration with third-party TMS products.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'third-party TMS products' is not specified (which products or categories are in scope)",
        "API scope, endpoints, data exchanged, versioning and authentication are not defined",
        "the integration direction and the responsible party for the integration are not stated"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 (title and context: 200 refrigerated trucks, dispatchers and drivers, external customer TMS) is context and was not extracted as a requirement.",
    "The statement 'Trucks operate across the EU' in block B2 is context, not a requirement, and was not extracted. It may imply jurisdiction-related obligations, but none are stated.",
    "The document contains no acceptance criteria. All acceptance_criteria arrays are empty.",
    "The system boundary is not defined. 'The system', 'the telematics unit' and 'the backend' are used inconsistently across FT-02, FT-03, FT-06, FT-08 and FT-10.",
    "No units are given for cargo temperature, and no temperature range values are stated.",
    "The document contains no explicit 'TBD' markers.",
    "Requirement IDs FT-01 to FT-10 are taken from the source. Source order is preserved."
  ]
}
```