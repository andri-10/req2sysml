# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- R-001: Patients shall be able to book, reschedule and cancel appointments online.
- R-002: The system shall only offer time slots in which the required clinician and examination room are both available.
- R-003: The system shall send an SMS reminder 48 hours before each appointment.
- R-004: Clinic staff shall be able to block time slots for holidays and training.
- R-005: Confirmed appointments shall be transferred to the hospital information system.
- R-006: When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.
- R-007: The booking pages should load quickly even at peak times.
- R-008: Patient data shall be processed in accordance with the GDPR.
- R-009: Staff users shall log in with two-factor authentication.
- R-010: The system should be highly available.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

