# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall allow patients to book, reschedule and cancel appointments online. | functional | ClinicAppointmentSystem::bookingService; ClinicAppointmentSystem::patientPortal | verifyOnlineBookingLifecycle | linked | linked | - |
| R-002 | The system shall only offer time slots in which the required clinician and the required examination room are both available. | functional | ClinicAppointmentSystem::availabilityService | verifySlotAvailabilityIntersection | linked | linked | - |
| R-003 | The system shall send an SMS reminder to the patient 48 hours before each appointment. | functional | ClinicAppointmentSystem::notificationService | verifyReminderLeadTime | linked | linked | - |
| R-004 | The system shall allow clinic staff to block time slots for holidays and training. | functional | ClinicAppointmentSystem::availabilityService; ClinicAppointmentSystem::staffConsole | verifySlotBlocking | linked | linked | - |
| R-005 | The system shall transfer confirmed appointments to the hospital information system (HIS). | functional | ClinicAppointmentSystem::hisConnector | verifyHisTransfer | linked | linked | - |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | ClinicAppointmentSystem::waitlistService | verifyWaitlistOffer | linked | linked | - |
| R-007 | The system should load the booking pages quickly, including at peak times. | non-functional (performance) | ClinicAppointmentSystem::patientPortal | verifyPagePerformance | linked | linked | - |
| R-008 | The system shall process patient data in accordance with the GDPR. | non-functional (compliance) | ClinicAppointmentSystem::patientDataStore | verifyGdprCompliance | linked | linked | - |
| R-009 | The system shall require staff users to log in using two-factor authentication. | non-functional (security) | ClinicAppointmentSystem::authenticationService | verifyTwoFactorLogin | linked | linked | - |
| R-010 | The system should be highly available. | non-functional (availability) | ClinicAppointmentSystem::bookingService; ClinicAppointmentSystem::patientDataStore | verifyAvailability | linked | linked | - |
