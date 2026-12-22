# Req2SysML run `haiku-5.5-noguide/hospital_scheduling/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 5 (repair calls: 1); tokens in/out: 22680/41191; cost: $0.0247

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | True |
| Syntax errors | 4 | 0 |
| Unresolved references | 1 | 0 |
| Other semantic errors | 1 | 0 |
| Warnings | 0 | 0 |

Repair attempts: 1; stop reason: `valid`

| Iteration | Valid | Errors | Unchanged | Lost IDs |
|---|---|---|---|---|
| 0 | False | 6 | False | - |
| 1 | True | 0 | False | - |

## 2. Requirements

- Extracted: 10 (6 functional, 4 non-functional)
- With ambiguity indicators: 8
- With inferred (not extracted) content: 1

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- A single clinic or site is in scope; multi-site resource scheduling is not considered.
- Patients authenticate or are identified before booking; the identification method is not specified in the requirements.
- Staff two-factor authentication uses a password plus a one-time code; the specific second factor is not specified.
- SMS is delivered through an external SMS provider; the provider and delivery protocol are not specified.
- Reminder timing is relative to the appointment start time in the clinic's local time zone.
- The waiting list is served first-come, first-served, and a freed slot is offered to the next eligible patient(s).
- Confirmed appointments are transferred to the HIS in near real time; the transfer protocol and message format are determined by the HIS interface, which is not specified.
- Rescheduling and cancellation are treated as cancel-then-book, so a cancellation during rescheduling can trigger a waiting-list offer.
- Patients may cancel or reschedule until a clinic-defined cut-off; the cut-off is not specified.
- Quantitative targets for booking page load time and availability (for example, a percentile response time and an uptime percentage) are not specified and must be agreed with stakeholders.
- Patient data is stored within the EU or an adequate jurisdiction, and the lawful basis for processing is health-care provision; these are assumed to satisfy GDPR.
- The system does not handle payments, insurance or clinical records beyond appointment data.
- Audit logging of staff actions and patient data access is required for GDPR accountability; it is assumed but not stated in the requirements.
- The platform runtime provides redundant instances and failover; the specific cloud or hosting topology is not decided at the logical level.
