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
      "ambiguity": [
        "Context states that some clinics currently book by telephone only; it is not stated whether telephone booking must be retained, replaced or phased out",
        "Scope of 'online' channel (web, app, or both) is not specified"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-002",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall only offer time slots in which the required clinician and examination room are both available.",
      "normalized_text": "The system shall offer only time slots in which both the required clinician and the required examination room are available.",
      "type": "functional",
      "subtype": null,
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Source of clinician and room availability data is not stated (e.g. whether data comes from the HIS)"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-003",
      "id_from_source": false,
      "block": "B2",
      "original_text": "The system shall send an SMS reminder 48 hours before each appointment.",
      "normalized_text": "The system shall send an SMS reminder 48 hours before each appointment.",
      "type": "functional",
      "subtype": null,
      "constraints": [
        {
          "parameter": "reminder lead time",
          "operator": "=",
          "value": "48",
          "unit": "hours",
          "source_quote": "48 hours before each appointment"
        }
      ],
      "acceptance_criteria": [],
      "ambiguity": [
        "Recipient of the SMS is implied (patients) but not stated explicitly",
        "No tolerance is given for the 48-hour timing"
      ],
      "confidence": 0.9,
      "inferred_notes": []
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
      "ambiguity": [
        "It is not stated whether blocked slots can be unblocked, or by whom"
      ],
      "confidence": 0.9,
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
        "Timing and frequency of the transfer are not specified",
        "Transfer mechanism or interface with the external HIS is not specified"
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
        "Order or priority in which waiting-list patients are offered the slot is not specified",
        "Time allowed for a patient to accept the offer is not specified",
        "Scope of the waiting list (per clinic or hospital-wide) is not defined"
      ],
      "confidence": 0.9,
      "inferred_notes": []
    },
    {
      "id": "R-007",
      "id_from_source": false,
      "block": "B4",
      "original_text": "The booking pages should load quickly even at peak times.",
      "normalized_text": "The booking pages should load quickly, including at peak times.",
      "type": "non-functional",
      "subtype": "performance",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "Vague term 'quickly' has no measurable value",
        "No response time or load-time unit is given",
        "'Peak times' is not defined (no time window or concurrent user count)",
        "Modal verb 'should' is weaker than 'shall' and its binding status is unclear"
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
        "Specific GDPR provisions or obligations to be met are not identified",
        "No measurable acceptance criterion is stated"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    },
    {
      "id": "R-009",
      "id_from_source": false,
      "block": "B4",
      "original_text": "Staff users shall log in with two-factor authentication.",
      "normalized_text": "The system shall require staff users to log in using two-factor authentication.",
      "type": "non-functional",
      "subtype": "security",
      "constraints": [],
      "acceptance_criteria": [],
      "ambiguity": [
        "The term 'staff users' is not defined (e.g. whether it includes all clinic staff and administrators)",
        "Authentication requirements for patients are not stated"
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
        "Vague term 'highly available' has no measurable value (e.g. no uptime percentage)",
        "No time period or measurement method is given",
        "Modal verb 'should' is weaker than 'shall' and its binding status is unclear"
      ],
      "confidence": 0.85,
      "inferred_notes": []
    }
  ],
  "notes": [
    "Block B1 contains only context (scope, 14 clinics, external HIS) and no requirements. The statement about telephone-only booking in B2 is context, not a requirement, but it conflicts with the online-booking requirement R-001 and should be clarified.",
    "The source document contains no requirement IDs, so IDs R-001 to R-010 were assigned in source order with id_from_source set to false.",
    "No acceptance criteria are stated anywhere in the source, so all acceptance_criteria arrays are empty.",
    "The source gives no quantified performance, availability or GDPR criteria. R-007 and R-010 use 'should' rather than 'shall', which may affect whether they are binding.",
    "The interface with the external hospital information system (R-005) and the availability data it may provide (R-002) are not specified in detail.",
    "The document contains no TBD markers."
  ]
}
```