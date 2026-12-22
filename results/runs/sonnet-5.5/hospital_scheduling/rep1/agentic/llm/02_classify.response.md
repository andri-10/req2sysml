{"classifications": [
{"id": "R-001", "type": "functional", "subtype": null, "rationale": "Describes user-facing functions: book, reschedule, cancel appointments."},
{"id": "R-002", "type": "functional", "subtype": null, "rationale": "Specifies scheduling logic for offering slots based on clinician and room availability."},
{"id": "R-003", "type": "functional", "subtype": null, "rationale": "System behaviour: sends SMS reminder at a defined time; the timing is part of the function, not a quality limit."},
{"id": "R-004", "type": "functional", "subtype": null, "rationale": "Staff capability to block time slots."},
{"id": "R-005", "type": "functional", "subtype": null, "rationale": "Data transfer function to the hospital information system; interoperability is implied but the main point is the transfer behaviour."},
{"id": "R-006", "type": "functional", "subtype": null, "rationale": "Waiting-list behaviour triggered by cancellation."},
{"id": "R-007", "type": "non-functional", "subtype": "performance", "rationale": "Page load speed under peak load is a performance quality (vague, lacks a measurable limit)."},
{"id": "R-008", "type": "non-functional", "subtype": "compliance", "rationale": "Requires processing of patient data in accordance with GDPR, a regulatory constraint."},
{"id": "R-009", "type": "non-functional", "subtype": "security", "rationale": "Two-factor authentication for staff is a security (authentication) constraint."},
{"id": "R-010", "type": "non-functional", "subtype": "availability", "rationale": "High availability is a quality attribute (vague, lacks a measurable target)."}
]}