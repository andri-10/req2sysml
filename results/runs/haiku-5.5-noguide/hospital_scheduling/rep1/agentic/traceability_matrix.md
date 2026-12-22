# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall allow patients to book, reschedule and cancel appointments online. | functional | ClinicAppointmentBookingSystem::appointmentManager; ClinicAppointmentBookingSystem::patientBookingPortal | verifyOnlineBookingLifecycle | linked | linked | - |
| R-002 | The system shall only offer time slots in which the required clinician and examination room are both available. | functional | ClinicAppointmentBookingSystem::slotAvailabilityService | verifySlotIntersection | linked | linked | - |
| R-003 | The system shall send an SMS reminder 48 hours before each appointment. | functional | ClinicAppointmentBookingSystem::reminderService | verifyReminderLeadTime | linked | linked | - |
| R-004 | The system shall allow clinic staff to block time slots for holidays and training. | functional | ClinicAppointmentBookingSystem::slotAvailabilityService; ClinicAppointmentBookingSystem::staffConsole | verifyStaffSlotBlocking | linked | linked | - |
| R-005 | The system shall transfer confirmed appointments to the hospital information system (HIS). | functional | ClinicAppointmentBookingSystem::hisIntegrationGateway | verifyHisTransfer | linked | linked | - |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | ClinicAppointmentBookingSystem::waitingListService | verifyWaitingListOffer | linked | linked | - |
| R-007 | The system should load the booking pages quickly, including at peak times. | non-functional (performance) | ClinicAppointmentBookingSystem::patientBookingPortal | verifyBookingPageLoadTime | linked | linked | - |
| R-008 | The system shall process patient data in accordance with the GDPR. | non-functional (compliance) | ClinicAppointmentBookingSystem::patientDataStore | verifyGdprCompliance | linked | linked | - |
| R-009 | The system shall require staff users to log in with two-factor authentication. | non-functional (security) | ClinicAppointmentBookingSystem::staffAuthenticationService | verifyTwoFactorStaffLogin | linked | linked | - |
| R-010 | The system should be highly available. | non-functional (availability) | ClinicAppointmentBookingSystem::platformRuntime | verifyHighAvailability | linked | linked | - |
