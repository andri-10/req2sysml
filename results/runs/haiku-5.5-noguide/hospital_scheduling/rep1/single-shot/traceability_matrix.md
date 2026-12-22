# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | Patients shall be able to book, reschedule and cancel appointments online. Context (not a requirement): some clinics currently book by telephone only. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-002 | The system shall only offer time slots in which the required clinician and examination room are both available. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-003 | The system shall send an SMS reminder 48 hours before each appointment. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-004 | Clinic staff shall be able to block time slots for holidays and training. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-005 | Confirmed appointments shall be transferred to the hospital information system. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-007 | The booking pages should load quickly even at peak times. Limit not stated in source: TBD. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-008 | Patient data shall be processed in accordance with the GDPR. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-009 | Staff users shall log in with two-factor authentication. | functional | - | - | missing | missing | unsatisfied; unverified |
| R-010 | The system should be highly available. Numeric availability target not stated in source: TBD. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 256: 'satisfy requirement r001_onlineBooking by outpatientContext.schedulingSystem.bookingService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 257: 'satisfy requirement r002_slotAvailability by outpatientContext.schedulingSystem.bookingService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 258: 'satisfy requirement r003_smsReminder by outpatientContext.schedulingSystem.reminderService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 259: 'satisfy requirement r004_blockSlots by outpatientContext.schedulingSystem.bookingService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 260: 'satisfy requirement r005_transferToHis by outpatientContext.schedulingSystem.hisInterface;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 261: 'satisfy requirement r006_waitingListOffer by outpatientContext.schedulingSystem.waitingListService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 262: 'satisfy requirement r007_pageLoadPerformance by outpatientContext.schedulingSystem.bookingService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 263: 'satisfy requirement r008_gdprCompliance by outpatientContext.schedulingSystem.dataProtection;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 264: 'satisfy requirement r009_staffTwoFactorAuth by outpatientContext.schedulingSystem.authService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 265: 'satisfy requirement r010_highAvailability by outpatientContext.schedulingSystem.hosting;' declares a new requirement instead of referencing an existing one
