```json
{
  "requirements": [
    {
      "id": "R-001",
      "id_from_source": false,
      "block": "B2",
      "original_text": "Patients shall be able to book, reschedule and cancel appointments online.",
      "normalized_text": "The system shall allow patients to book, reschedule and cancel appointments online.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall only offer time slots in which the required clinician and examination room are both available.",
      "normalized_text": "The system shall only offer time slots in which the required clinician and the examination room are both available.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall send an SMS reminder 48 hours before each appointment.",
      "normalized_text": "The system shall send an SMS reminder to the patient 48 hours before each appointment.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "reminder lead time before appointment",
          "operator": "=",
          "value": "48",
          "unit": "hours",
          "source_quote": "48 hours before each appointment"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "recipient of the SMS is not stated explicitly",
        "no tolerance given for the 48 hour timing"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Recipient is presumed to be the patient; not stated in the source."
      ]
    },
    {
      "id": "R-004",
      "id_from_source": false,
      "block": "B3",
      "original_text": "Clinic staff shall be able to block time slots for holidays and training.",
      "normalized_text": "The system shall allow clinic staff to block time slots for holidays and training.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [],
      "confidence": 0.95,
      "inferred_notes": []
    },
    {
      "id": "R-005",
      "id_from_source": false,
      "block": "B3",
      "original_text": "Confirmed appointments shall be transferred to the hospital information system.",
      "normalized_text": "The system shall transfer confirmed appointments to the hospital information system (HIS).",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no timing, trigger or interface/format specified for the transfer"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-006",
      "id_from_source": false,
      "block": "B3",
      "original_text": "When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.",
      "normalized_text": "When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "waiting list ordering/selection and offer rules are not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The booking pages should load quickly even at peak times.",
      "normalized_text": "The system should load the booking pages quickly, including at peak times.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "vague term 'quickly' has no measurable value or unit",
        "'peak times' is not defined (no load figures or time windows)"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-008",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Patient data shall be processed in accordance with the GDPR.",
      "normalized_text": "The system shall process patient data in accordance with the GDPR.",
      "type": "non-functional",
      "subtype": "compliance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "no specific GDPR articles or measures identified"
      ],
      "confidence": 0.9,
      "inferred_notes": [
        "Also has a privacy/data protection aspect; classified as compliance."
      ]
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Staff users shall log in with two-factor authentication.",
      "normalized_text": "The system shall require staff users to log in with two-factor authentication.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "second factor type is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-010",
      "id_from_source": false,
      "block": "B5",
      "original_text": "The system should be highly available.",
      "normalized_text": "The system should be highly available.",
      "type": "non-functional",
      "subtype": "availability",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "vague term 'highly available' has no measurable value (e.g. uptime percentage) or measurement period"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "No requirement IDs are present in the source; IDs R-001 to R-010 were assigned in document order.",
    "Excluded as non-requirements: B1 (context), 'Some clinics currently book appointments by telephone only' (B2, context), and 'The hospital wants to reduce no-shows' (B3, goal/rationale).",
    "No acceptance criteria are stated anywhere in the document."
  ]
}
```