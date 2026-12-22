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
      "ambiguity": [
        "no tolerance given for the 5 second relock delay"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
        "'the gateway' is not defined elsewhere in the document",
        "no upload timing or behaviour when the gateway is unavailable is stated",
        "upload destination is not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "The upload destination is presumably the external cloud access-control service, but this is not stated."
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
          "parameter": "access rights update latency",
          "operator": "<=",
          "value": "1",
          "unit": "minute",
          "source_quote": "within 1 minute of a change in the cloud service"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "actor applying the update is not named",
        "no percentile or condition (e.g. gateway connectivity) is given for the 1 minute limit"
      ],
      "confidence": 0.8,
      "inferred_notes": [
        "Listed under functional requirements in the source, but classified as non-functional (performance) because the main content is a timing constraint."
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
        "no operating conditions (e.g. temperature, BLE/NFC mix, gateway traffic) stated for the battery life"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'reliability' chosen as the closest fit; 'other' or 'environmental' could also apply."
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
        "'always' is not qualified (e.g. whether it includes battery depletion or power failure)"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Presumably a life-safety/egress requirement, but the source gives no rationale."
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
        "no measurable security level, standard or mechanism specified",
        "'protected' is not defined",
        "credential types in scope (NFC badge, smartphone) are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 is context and was not extracted as a requirement.",
    "LK-5 appears under 'Functional requirements' in the source but was classified as non-functional (performance) due to its timing constraint.",
    "The cloud access-control service is described as external; interface requirements to it are not specified.",
    "No acceptance criteria are stated anywhere in the document."
  ]
}
```