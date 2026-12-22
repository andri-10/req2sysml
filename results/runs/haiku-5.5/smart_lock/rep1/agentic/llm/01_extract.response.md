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
      "ambiguity": [
        "'authorised' is not defined; the source does not state who authorises badges or how authorisation is determined",
        "No behaviour is specified for a badge that is not authorised"
      ],
      "confidence": 0.9,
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
      "ambiguity": [
        "'authorised' is not defined; the source does not state how a smartphone is authorised or who grants that authorisation",
        "No behaviour is specified for an unlock command from an unauthorised smartphone"
      ],
      "confidence": 0.9,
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
          "unit": "s",
          "source_quote": "relock automatically 5 seconds after opening"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "No tolerance is stated for the 5-second relock delay"
      ],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "LK-4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
      "normalized_text": "The lock shall record every access attempt and upload the record via the gateway.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'gateway' is not defined in the document",
        "No upload timing, frequency or retry behaviour is specified",
        "The source does not state what data each access-attempt record contains"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LK-5",
      "id_from_source": true,
      "block": "B6",
      "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
      "normalized_text": "The lock shall apply updated access rights within 1 minute of a change in the cloud service.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "time to apply updated access rights after a cloud service change",
          "operator": "<=",
          "value": "1",
          "unit": "minute",
          "source_quote": "within 1 minute of a change in the cloud service"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The source does not state how the lock is notified of a change, which may depend on the external cloud service",
        "No behaviour is specified if the cloud service is unavailable"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LK-6",
      "id_from_source": true,
      "block": "B7",
      "original_text": "LK-6: The battery shall last for at least 40,000 openings.",
      "normalized_text": "The battery shall support at least 40,000 openings.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "battery life in number of openings",
          "operator": ">=",
          "value": "40000",
          "unit": "openings",
          "source_quote": "at least 40,000 openings"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The unit 'openings' is a count, not a time; the source does not state a time-based battery life",
        "The conditions under which 40,000 openings must be achieved (temperature, battery state, usage pattern) are not stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LK-7",
      "id_from_source": true,
      "block": "B8",
      "original_text": "LK-7: The door shall always be openable from the inside without a credential.",
      "normalized_text": "The lock shall keep the door openable from the inside without a credential at all times.",
      "type": "non-functional",
      "subtype": "safety",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'always' is not qualified; the source does not state whether the requirement holds during battery depletion, power failure or fault conditions",
        "The mechanism for inside opening (mechanical or electronic) is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LK-8",
      "id_from_source": true,
      "block": "B9",
      "original_text": "LK-8: Credentials shall be protected against cloning and replay attacks.",
      "normalized_text": "The lock shall protect credentials against cloning and replay attacks.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'protected' is not defined; the source does not state the protection mechanism or a measurable level of protection",
        "The source does not state which credential types (NFC badge, BLE smartphone) are in scope"
      ],
      "confidence": 0.8,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 is context describing the system and the external cloud access-control service; it is not a requirement and was excluded.",
    "The section headings ('2 Functional requirements', '3 Non-functional requirements') were treated as structure, not requirements.",
    "The document has no glossary, so 'authorised', 'gateway' and 'protected' are undefined terms that affect several requirements.",
    "Each source block contains a single requirement with a single 'shall' clause, so no splitting was needed.",
    "No 'TBD' markers or acceptance criteria are stated in the source; acceptance_criteria is empty for all requirements.",
    "LK-5 depends on the external cloud service, but the document does not describe the interface or notification mechanism between that service and the lock.",
    "LK-6 uses 'openings' as its unit, which is a count rather than a time, so the battery requirement has no time-based measure."
  ]
}
```