```json
{
  "requirements": [
    {
      "id": "FT-01",
      "id_from_source": true,
      "block": "B2",
      "original_text": "Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01).",
      "normalized_text": "The truck telematics unit shall report its position to the fleet backend every 60 seconds while the ignition is on.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "position reporting interval", "operator": "=", "value": "60", "unit": "seconds", "source_quote": "every 60 seconds while the ignition is on"}
      ],
      "acceptance_criteria": ["Position is reported every 60 seconds while the ignition is on"],
      "ambiguity": [
        "'fleet backend' is not defined",
        "accuracy and content of the position report are not specified",
        "behaviour when the ignition is off or when there is no network coverage is not stated (see FT-08)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "FT-02",
      "id_from_source": true,
      "block": "B2",
      "original_text": "The system shall log the cargo temperature every 2 minutes (FT-02).",
      "normalized_text": "The telematics system shall log the cargo temperature every 2 minutes.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "cargo temperature logging interval", "operator": "=", "value": "2", "unit": "minutes", "source_quote": "log the cargo temperature every 2 minutes"}
      ],
      "acceptance_criteria": ["Cargo temperature is logged every 2 minutes"],
      "ambiguity": [
        "'the system' is not specified (truck unit, backend, or both)",
        "temperature measurement accuracy and sensor source are not specified",
        "log storage location and retention are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "FT-03",
      "id_from_source": true,
      "block": "B2",
      "original_text": "The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).",
      "normalized_text": "The telematics system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the system' is not specified",
        "the temperature range is not defined in the document and no values or units are given",
        "'set for the shipment' - source and mechanism for setting the range are not specified",
        "alert channel and maximum alert latency are not specified",
        "'leaves the range' - tolerance or hysteresis is not defined"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    },
    {
      "id": "FT-04",
      "id_from_source": true,
      "block": "B3",
      "original_text": "Dispatchers shall see all trucks on a live map (FT-04).",
      "normalized_text": "The dispatcher interface shall display all trucks on a live map.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'live' is not defined; no refresh rate or maximum display latency is given",
        "'all trucks' - scope of the fleet (200 trucks per context) is not explicitly tied to this requirement",
        "map provider and position data source are not specified"
      ],
      "confidence": 0.85,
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
        "'the system' is not specified as the actor that delivers the orders",
        "source of transport orders (customer TMS or dispatcher) is not stated",
        "delivery latency and acknowledgement behaviour are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "FT-06",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The system shall download driving and rest times from the digital tachograph (FT-06).",
      "normalized_text": "The telematics system shall download driving and rest times from the digital tachograph.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the system' is not specified",
        "download frequency or trigger is not specified",
        "interface and protocol to the digital tachograph are not specified",
        "data format and retention are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "FT-07",
      "id_from_source": true,
      "block": "B4",
      "original_text": "Delivery confirmations shall be forwarded to the customer TMS (FT-07).",
      "normalized_text": "The telematics system shall forward delivery confirmations to the customer TMS.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'the system' (actor forwarding the confirmations) is not specified",
        "forwarding timing, format, and failure handling are not specified",
        "the interface to the external customer TMS is not specified",
        "source of delivery confirmations (driver action or other) is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "FT-08",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The telematics unit shall store up to 30 days of data while out of network coverage (FT-08).",
      "normalized_text": "The telematics unit shall store up to 30 days of data while out of network coverage.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "offline data storage duration", "operator": "<=", "value": "30", "unit": "days", "source_quote": "store up to 30 days of data while out of network coverage"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'data' is not defined (which data types are stored)",
        "behaviour after 30 days or when storage is full is not specified",
        "storage capacity and data sync on reconnection are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Classified as functional (data handling). It could alternatively be read as a reliability or availability property; the classification should be confirmed."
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
        "'working hours' is not defined (per driver, per shift, or per company schedule)",
        "'the system' is not specified as the enforcing actor",
        "'visible' is not defined (map, history, API access)",
        "the mechanism for determining working hours is not specified"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Classified as non-functional (privacy). It is also expressible as a functional access-control behaviour; the classification should be confirmed."
      ]
    },
    {
      "id": "FT-10",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The backend shall provide a REST API for integration with third-party TMS products (FT-10).",
      "normalized_text": "The fleet backend shall provide a REST API for integration with third-party TMS products.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "API endpoints, data model, and versioning are not specified",
        "authentication and authorisation for API consumers are not specified",
        "'third-party TMS products' is inconsistent with 'customer TMS' used in FT-07 and in the introduction (external TMS)",
        "performance and availability expectations for the API are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains 10 requirements (FT-01 to FT-10), found in blocks B2 to B5. FT-01, FT-02 and FT-03 are split because the source lists them as separate requirements with their own IDs.",
    "B1 and the descriptive sentences 'Trucks operate across the EU' and 'The customer's transport management system (TMS) is external' are context, not requirements. The fleet size of 200 trucks is also context and was not treated as a constraint.",
    "No 'TBD' markers were found in the document.",
    "No acceptance criteria are stated in the source beyond the timing statements in FT-01 and FT-02. Most requirements have no measurable criteria.",
    "Several requirements are missing a named actor for the 'system' (FT-02, FT-03, FT-05, FT-06, FT-07, FT-09). Only the truck, dispatcher, driver and backend are named elsewhere.",
    "The temperature range in FT-03 has no values or units anywhere in the document, so it cannot be captured as a constraint.",
    "The document uses both 'customer TMS' (FT-07) and 'third-party TMS products' (FT-10). These may refer to the same external system, which should be confirmed.",
    "Units are kept as written in the source ('seconds', 'minutes', 'days'). The source writes FT-01 as '60 seconds' and FT-02 as '2 minutes'."
  ]
}
```