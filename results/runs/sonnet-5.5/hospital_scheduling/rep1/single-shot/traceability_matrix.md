# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | Patients shall be able to book, reschedule and cancel appointments online. | functional | OutpatientSchedulingSystem::appointmentManager; OutpatientSchedulingSystem::portal | onlineAppointmentHandlingTest | linked | linked | - |
| R-002 | The system shall only offer time slots in which the required clinician and examination room are both available. | functional | OutpatientSchedulingSystem::engine | availableSlotsTest | linked | linked | - |
| R-003 | The system shall send an SMS reminder 48 hours before each appointment. | functional | OutpatientSchedulingSystem::engine; OutpatientSchedulingSystem::reminderService | smsReminderTest | linked | linked | - |
| R-004 | Clinic staff shall be able to block time slots for holidays and training. | functional | OutpatientSchedulingSystem::engine; OutpatientSchedulingSystem::staffConsole | blockTimeSlotsTest | linked | linked | - |
| R-005 | Confirmed appointments shall be transferred to the hospital information system. | functional | OutpatientSchedulingSystem::hisConnector | hisTransferTest | linked | linked | - |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | OutpatientSchedulingSystem::waitingList | waitingListOfferTest | linked | linked | - |
| R-007 | The booking pages should load quickly even at peak times. | functional | OutpatientSchedulingSystem::platform; OutpatientSchedulingSystem::portal | pageLoadPerformanceTest | linked | linked | - |
| R-008 | Patient data shall be processed in accordance with the GDPR. | functional | OutpatientSchedulingSystem::dataProtection | gdprAuditTest | linked | linked | - |
| R-009 | Staff users shall log in with two-factor authentication. | functional | OutpatientSchedulingSystem::authentication | twoFactorLoginTest | linked | linked | - |
| R-010 | The system should be highly available. | functional | OutpatientSchedulingSystem::platform | availabilityTest | linked | linked | - |
