# Req2SysML run `haiku-5.5/hospital_scheduling/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 5 (repair calls: 1); tokens in/out: 26927/24444; cost: $0.0164

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | True |
| Syntax errors | 5 | 0 |
| Unresolved references | 1 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 2 | 1 |

Repair attempts: 1; stop reason: `valid`

| Iteration | Valid | Errors | Unchanged | Lost IDs |
|---|---|---|---|---|
| 0 | False | 6 | False | - |
| 1 | True | 0 | False | - |

## 2. Requirements

- Extracted: 10 (6 functional, 4 non-functional)
- With ambiguity indicators: 10
- With inferred (not extracted) content: 0

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- The SMS provider is an external system; the system only dispatches messages to it.
- The HIS interface protocol and message format are not specified and are assumed to be provided by the HIS.
- Clinician and examination-room master data are maintained outside the system and provided to ResourceScheduler.
- Staff blocking requests are authorised by the staff session issued by StaffAccessControl.
- The waiting list is persisted in AppointmentDataStore; ordering policy (e.g. first-come-first-served) is not specified.
- Offers of freed slots to waiting-list patients are delivered through the booking channel; delivery channel is not specified.
- Two-factor authentication method (e.g. TOTP or SMS code) is not specified.
- No numeric page-load target or availability target is given; targets are to be agreed with stakeholders.
- The system is assumed to be a single logical deployment; physical deployment, hosting and redundancy mechanisms are out of scope at this level.
- Patients provide a mobile number for SMS reminders; consent handling falls under GDPR (R-008) and is assumed to be captured at booking.
- Rescheduling is treated as cancel-and-rebook internally, so freed slots from rescheduling are also released to the waiting list.
