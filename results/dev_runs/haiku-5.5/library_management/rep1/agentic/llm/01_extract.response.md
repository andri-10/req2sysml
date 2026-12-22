```json
{
  "requirements": [
    {
      "id": "LIB-01",
      "id_from_source": true,
      "block": "B3",
      "original_text": "The kiosk shall identify the borrower by reading the university ID card.",
      "normalized_text": "The kiosk shall identify the borrower by reading the university ID card.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Card-reading technology and handling of an unreadable card are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LIB-02",
      "id_from_source": true,
      "block": "B4",
      "original_text": "The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.",
      "normalized_text": "The kiosk shall register a loan for every item placed on the RFID pad and deactivate its security tag.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Behaviour for items on the RFID pad that cannot be read or registered is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LIB-03",
      "id_from_source": true,
      "block": "B5",
      "original_text": "The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.",
      "normalized_text": "The kiosk shall refuse a loan if the borrower has overdue items or unpaid fees above 10 EUR.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "unpaid fees", "operator": ">", "value": "10", "unit": "EUR", "source_quote": "unpaid fees above 10 EUR"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Whether exactly 10 EUR of unpaid fees is permitted is not stated",
        "Information given to the borrower when a loan is refused is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": ["No threshold is given for overdue items; the source treats any overdue item as a refusal condition."]
    },
    {
      "id": "LIB-04",
      "id_from_source": true,
      "block": "B6",
      "original_text": "The kiosk shall print or email a receipt listing all borrowed items and their due dates.",
      "normalized_text": "The kiosk shall print or email a receipt listing all borrowed items and their due dates.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The rule for choosing between print and email (borrower choice or default) is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LIB-05",
      "id_from_source": true,
      "block": "B7",
      "original_text": "The return machine shall accept returned items at any time and reactivate their security tags.",
      "normalized_text": "The return machine shall accept returned items at any time and reactivate their security tags.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["'at any time' may conflict with LIB-11 (availability during library opening hours)"],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "LIB-06",
      "id_from_source": true,
      "block": "B8",
      "original_text": "The security gate shall raise an alarm when an item with an active security tag passes through it.",
      "normalized_text": "The security gate shall raise an alarm when an item with an active security tag passes through it.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["Form of the alarm and who receives it are not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LIB-07",
      "id_from_source": true,
      "block": "B9",
      "original_text": "The system shall send a reminder email three days before the due date of each loan.",
      "normalized_text": "The system shall send a reminder email three days before the due date of each loan.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {"parameter": "reminder lead time before due date", "operator": "=", "value": "three", "unit": "days", "source_quote": "three days before the due date"}
      ],
      "acceptance_criteria": [],
      "ambiguity": ["Time of day at which the reminder is sent is not specified"],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "LIB-08",
      "id_from_source": true,
      "block": "B10",
      "original_text": "A complete loan transaction of up to five items shall take less than 30 seconds.",
      "normalized_text": "The self-service system shall complete a loan transaction of up to five items in less than 30 seconds.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [
        {"parameter": "loan transaction duration", "operator": "<", "value": "30", "unit": "seconds", "source_quote": "shall take less than 30 seconds"},
        {"parameter": "items per loan transaction", "operator": "<=", "value": "five", "unit": "items", "source_quote": "up to five items"}
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "The start and end events of a 'complete loan transaction' are not defined",
        "Test conditions and measurement method are not specified"
      ],
      "confidence": 0.85,
      "inferred_notes": ["The source does not name the acting component; 'self-service system' is used as the subject to match the document scope."]
    },
    {
      "id": "LIB-09",
      "id_from_source": true,
      "block": "B11",
      "original_text": "Borrowers shall authenticate via the university SSO service before viewing their loan history.",
      "normalized_text": "The self-service system shall require borrowers to authenticate via the university SSO service before displaying their loan history.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": ["The channels and screens through which the loan history is viewed are not defined"],
      "confidence": 0.85,
      "inferred_notes": ["Classified as non-functional/security because it constrains access control. It could alternatively be read as a functional behaviour."]
    },
    {
      "id": "LIB-10",
      "id_from_source": true,
      "block": "B12",
      "original_text": "The kiosk user interface shall conform to WCAG 2.1 level AA.",
      "normalized_text": "The kiosk user interface shall conform to WCAG 2.1 level AA.",
      "type": "non-functional",
      "subtype": "usability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "WCAG 2.1 level AA is a standard reference with no measured value",
        "The screens included in 'kiosk user interface' are not defined"
      ],
      "confidence": 0.85,
      "inferred_notes": ["Subtype chosen as usability. Accessibility conformance could alternatively be classed as compliance."]
    },
    {
      "id": "LIB-11",
      "id_from_source": true,
      "block": "B13",
      "original_text": "The self-service system shall be available during all library opening hours.",
      "normalized_text": "The self-service system shall be available during all library opening hours.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "'library opening hours' are not defined (no times or calendar source given)",
        "'available' is not quantified (no uptime percentage given)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Blocks B1 (system description) and B2 (background, about 800,000 items) are context, not requirements, and were excluded.",
    "The source gives no separate acceptance criteria, so every acceptance_criteria array is empty.",
    "Possible conflict: LIB-05 (return machine accepts returns 'at any time') versus LIB-11 (system available during library opening hours).",
    "The document contains no TBD entries."
  ]
}
```