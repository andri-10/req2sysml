# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | Patients shall be able to book, reschedule and cancel appointments online. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-002 | The system shall only offer time slots in which the required clinician and examination room are both available. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-003 | The system shall send an SMS reminder 48 hours before each appointment. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-004 | Clinic staff shall be able to block time slots for holidays and training. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-005 | Confirmed appointments shall be transferred to the hospital information system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-007 | The booking pages should load quickly even at peak times. Assumption: 95th percentile load time of at most 2 s at peak load. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-008 | Patient data shall be processed in accordance with the GDPR. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-009 | Staff users shall log in with two-factor authentication. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-010 | The system should be highly available. Assumption: availability of at least 99.9 %. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 147: 'satisfy Requirements::onlineBookingManagement by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 148: 'satisfy Requirements::offerOnlyAvailableSlots by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 149: 'satisfy Requirements::smsReminder by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 150: 'satisfy Requirements::blockTimeSlots by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 151: 'satisfy Requirements::transferToHis by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 152: 'satisfy Requirements::offerFreedSlot by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 153: 'satisfy Requirements::fastBookingPages by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 154: 'satisfy Requirements::gdprCompliance by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 155: 'satisfy Requirements::staffTwoFactor by scheduler;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 156: 'satisfy Requirements::highAvailability by scheduler;' declares a new requirement instead of referencing an existing one
- **dangling_verify**: line 167: verify 'Requirements::onlineBookingManagement;' does not resolve to a requirement
- **dangling_verify**: line 172: verify 'Requirements::offerOnlyAvailableSlots;' does not resolve to a requirement
- **dangling_verify**: line 177: verify 'Requirements::smsReminder;' does not resolve to a requirement
- **dangling_verify**: line 182: verify 'Requirements::blockTimeSlots;' does not resolve to a requirement
- **dangling_verify**: line 187: verify 'Requirements::transferToHis;' does not resolve to a requirement
- **dangling_verify**: line 192: verify 'Requirements::offerFreedSlot;' does not resolve to a requirement
- **dangling_verify**: line 197: verify 'Requirements::fastBookingPages;' does not resolve to a requirement
- **dangling_verify**: line 202: verify 'Requirements::gdprCompliance;' does not resolve to a requirement
- **dangling_verify**: line 207: verify 'Requirements::staffTwoFactor;' does not resolve to a requirement
- **dangling_verify**: line 212: verify 'Requirements::highAvailability;' does not resolve to a requirement
