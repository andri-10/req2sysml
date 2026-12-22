```json
{
  "requirements": [
    {
      "id": "LK-1",
      "id_from_source": true,
      "block": "B2",
      "original_text": "LK-1: The lock shall open when an authorised NFC badge is presented.",
      "normalized_text": "The smart lock shall open when an authorised NFC badge is presented.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'authorised' is not defined; the source does not state how authorisation is determined or where it is checked",
        "the source does not state whether the access rights come from the external cloud access-control service (B1) or from local storage"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LK-2",
      "id_from_source": true,
      "block": "B3",
      "original_text": "LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
      "normalized_text": "The smart lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'authorised' is not defined; the source does not state how a smartphone is authorised or how this is verified",
        "the source does not state how the smartphone is identified or which app or credential sends the unlock command"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LK-3",
      "id_from_source": true,
      "block": "B4",
      "original_text": "LK-3: The lock shall relock automatically 5 seconds after opening.",
      "normalized_text": "The smart lock shall relock automatically 5 seconds after opening.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "relock delay after opening",
          "operator": "=",
          "value": "5",
          "unit": "seconds",
          "source_quote": "relock automatically 5 seconds after opening"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "the source does not state whether the 5 seconds are measured from the start or the end of the opening action"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LK-4",
      "id_from_source": true,
      "block": "B5",
      "original_text": "LK-4: The lock shall record every access attempt and upload it via the gateway.",
      "normalized_text": "The smart lock shall record every access attempt and upload the record via the gateway.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'access attempt' is not defined (successful and failed attempts are not distinguished)",
        "'gateway' is not defined in the document",
        "the content of the access record is not specified",
        "no upload timing, frequency or retry behaviour is stated",
        "the destination of the upload is not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LK-5",
      "id_from_source": true,
      "block": "B6",
      "original_text": "LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service.",
      "normalized_text": "The smart lock shall apply updated access rights within 1 minute of a change in the cloud access-control service.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "time to apply updated access rights after a change in the cloud service",
          "operator": "<=",
          "value": "1",
          "unit": "minute",
          "source_quote": "within 1 minute of a change in the cloud service"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'applied' is not defined (for example, stored, active, or enforced)",
        "the source does not state how the lock is notified of a change or whether the lock must be online to receive it",
        "the source does not state what kinds of change in the cloud service are covered"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LK-6",
      "id_from_source": true,
      "block": "B7",
      "original_text": "LK-6: The battery shall last for at least 40,000 openings.",
      "normalized_text": "The smart lock battery shall last for at least 40,000 openings.",
      "type": "non-functional",
      "subtype": "reliability",
      "constraints": [
        {
          "parameter": "battery life in openings",
          "operator": ">=",
          "value": "40,000",
          "unit": "openings",
          "source_quote": "The battery shall last for at least 40,000 openings"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "'openings' is not defined (for example, whether it counts successful unlocks only or also includes failed attempts)",
        "the source does not state the operating conditions under which the 40,000 openings must be achieved (temperature, usage pattern, firmware, or sleep current)",
        "the source does not state what end-of-life condition ends the battery life (for example, a minimum voltage or capacity)"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'reliability' is an inference; the source does not classify this requirement."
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
        "'always' is absolute and the source does not state how it applies during power loss, battery depletion, or fault conditions",
        "the source does not define the mechanism for opening the door from the inside",
        "the source does not state whether the lock itself or the door assembly is responsible for this behaviour"
      ],
      "confidence": 0.85,
      "inferred_notes": [
        "Subtype 'safety' is an inference based on the purpose of inside egress; the source does not state a reason or classify this requirement."
      ]
    },
    {
      "id": "LK-8",
      "id_from_source": true,
      "block": "B9",
      "original_text": "LK-8: Credentials shall be protected against cloning and replay attacks.",
      "normalized_text": "The smart lock shall protect credentials against cloning and replay attacks.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'protected' is not measurable; no required protection level or mechanism is stated",
        "'credentials' is not defined (NFC badge data, smartphone keys, and cloud-issued tokens are not distinguished)",
        "the source does not state which component is responsible for protection (lock, smartphone, or cloud service)"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "The document contains eight requirements (LK-1 to LK-8) with IDs as written in the source. No IDs are missing or duplicated.",
    "Block B1 is context (battery-powered locks, external cloud access-control service) and was not extracted as a requirement.",
    "LK-4 refers to a 'gateway' that is not defined in the document; LK-4 and LK-5 depend on external components whose interfaces are not specified.",
    "The term 'authorised' appears in LK-1 and LK-2 without a definition or an authority that grants authorisation.",
    "Only LK-3, LK-5 and LK-6 state quantities, and each has a unit. LK-3 uses '5 seconds', LK-5 uses '1 minute' and LK-6 uses '40,000 openings'.",
    "No acceptance criteria are stated in the source; the acceptance_criteria arrays are empty.",
    "The document contains no 'TBD' entries."
  ]
}
```