```json
{
  "requirements": [
    {
      "id": "LK-1",
      "id_from_source": true,
      "block": "B2",
      "original_text": "LK-1: The lock shall open when an authorised NFC badge is presented.",
      "normalized_text": "The lock shall open when an authorised NFC badge is presented.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "LK-2",
      "id_from_source": true,
      "block": "B3",
      "original_text": "LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
      "normalized_text": "The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "LK-3",
      "id_from_source": true,
      "block": "B4",
      "original_text": "LK-3: The lock shall relock automatically 5 seconds after opening.",
      "normalized_text": "The lock shall relock automatically 5 seconds after opening.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "relock delay after opening",
          "operator": "=",
          "value": "5",
          "unit": "seconds",
          "source_quote": "5 seconds after opening"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.93,
      "inferred_notes": [
        "Delay is stated as an exact value without tolerance."
      ]
    },
    {
      "id": "LK-4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
      "normalized_text": "The lock shall record every access attempt and upload it via the gateway.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no timing or frequency given for the upload",
        "'the gateway' is not defined elsewhere in the document",
        "upload destination is not stated",
        "behaviour when the gateway is unavailable is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The destination of the upload is probably the cloud access-control service, but the source does not say so."
      ]
    },
    {
      "id": "LK-5",
      "id_from_source": true,
      "block": "B6",
      "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
      "normalized_text": "The system shall apply updated access rights to the lock within 1 minute of a change in the cloud service.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {
          "parameter": "access rights propagation time",
          "operator": "<=",
          "value": "1",
          "unit": "minute",
          "source_quote": "within 1 minute of a change in the cloud service"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "actor applying the update is not named"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Listed under functional requirements in the source, but the main content is a timing constraint, so it is classified as non-functional/performance. It could also be treated as functional."
      ]
    },
    {
      "id": "LK-6",
      "id_from_source": true,
      "block": "B7",
      "original_text": "LK-6: The battery shall last for at least 40,000 openings.",
      "normalized_text": "The lock battery shall last for at least 40,000 openings.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "battery life",
          "operator": ">=",
          "value": "40,000",
          "unit": "openings",
          "source_quote": "at least 40,000 openings"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "no operating conditions (e.g. temperature, battery type) given",
        "no calendar time equivalent stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype could alternatively be 'other' or 'environmental'; 'reliability' chosen as battery endurance."
      ]
    },
    {
      "id": "LK-7",
      "id_from_source": true,
      "block": "B8",
      "original_text": "LK-7: The door shall always be openable from the inside without a credential.",
      "normalized_text": "The door shall always be openable from the inside without a credential.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'always' is not qualified for conditions such as battery depleted or power/network failure"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Likely an egress/life-safety requirement, but the source does not state its rationale."
      ]
    },
    {
      "id": "LK-8",
      "id_from_source": true,
      "block": "B9",
      "original_text": "LK-8: Credentials shall be protected against cloning and replay attacks.",
      "normalized_text": "The system shall protect credentials against cloning and replay attacks.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no measurable security level, standard or test method given",
        "'protected' is not defined",
        "credential types covered (NFC badge, smartphone BLE) are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 is context/description and was not extracted as a requirement.",
    "All requirement IDs are taken from the source.",
    "LK-5 is placed in the functional section of the source but was classified as non-functional (performance) because of its timing constraint.",
    "The document does not define 'authorised', 'the gateway' or the cloud service interface."
  ]
}
```