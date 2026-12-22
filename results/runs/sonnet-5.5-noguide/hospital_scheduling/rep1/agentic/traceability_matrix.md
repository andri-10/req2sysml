# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall allow patients to book, reschedule and cancel appointments online. | functional | AppointmentBookingSystem::bookingService; AppointmentBookingSystem::patientPortal | bookRescheduleCancelTest | linked | linked | - |
| R-002 | The system shall only offer time slots in which the required clinician and the examination room are both available. | functional | AppointmentBookingSystem::availabilityService | slotAvailabilityTest | linked | linked | - |
| R-003 | The system shall send an SMS reminder to the patient 48 hours before each appointment. | functional | AppointmentBookingSystem::reminderService | reminderTimingTest | linked | linked | - |
| R-004 | The system shall allow clinic staff to block time slots for holidays and training. | functional | AppointmentBookingSystem::availabilityService; AppointmentBookingSystem::staffConsole | slotBlockingDemo | linked | linked | - |
| R-005 | The system shall transfer confirmed appointments to the hospital information system (HIS). | functional | AppointmentBookingSystem::hisAdapter | hisTransferTest | linked | linked | - |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | AppointmentBookingSystem::waitingListService | waitingListOfferTest | linked | linked | - |
| R-007 | The system should load the booking pages quickly, including at peak times. | non-functional (performance) | AppointmentBookingSystem::patientPortal | peakLoadTest | linked | linked | - |
| R-008 | The system shall process patient data in accordance with the GDPR. | non-functional (compliance) | AppointmentBookingSystem::dataStore | gdprReview | linked | linked | - |
| R-009 | The system shall require staff users to log in with two-factor authentication. | non-functional (security) | AppointmentBookingSystem::staffAuth | twoFactorLoginTest | linked | linked | - |
| R-010 | The system should be highly available. | non-functional (availability) | AppointmentBookingSystem::bookingService; AppointmentBookingSystem::dataStore; AppointmentBookingSystem::patientPortal | availabilityAnalysis | linked | linked | - |
