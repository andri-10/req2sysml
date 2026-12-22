# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| R-001 | The system shall allow patients to book, reschedule and cancel appointments online. | functional | OnlineAppointmentSystem::appointmentService; OnlineAppointmentSystem::bookingPortal | verifyOnlineBooking | linked | linked | - |
| R-002 | The system shall offer only time slots in which both the required clinician and the required examination room are available. | functional | OnlineAppointmentSystem::resourceScheduler | verifySlotAvailability | linked | linked | - |
| R-003 | The system shall send an SMS reminder 48 hours before each appointment. | functional | OnlineAppointmentSystem::reminderService | verifyReminderTiming | linked | linked | - |
| R-004 | The system shall allow clinic staff to block time slots for holidays and training. | functional | OnlineAppointmentSystem::resourceScheduler | verifyStaffBlocking | linked | linked | - |
| R-005 | The system shall transfer confirmed appointments to the hospital information system (HIS). | functional | OnlineAppointmentSystem::hisGateway | verifyHisTransfer | linked | linked | - |
| R-006 | When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. | functional | OnlineAppointmentSystem::waitingListManager | verifyWaitingListOffer | linked | linked | - |
| R-007 | The booking pages should load quickly, including at peak times. | non-functional (performance) | OnlineAppointmentSystem::bookingPortal | verifyPageLoadPerformance | linked | linked | - |
| R-008 | The system shall process patient data in accordance with the GDPR. | non-functional (privacy) | OnlineAppointmentSystem::appointmentDataStore | verifyGdprCompliance | linked | linked | - |
| R-009 | The system shall require staff users to log in using two-factor authentication. | non-functional (security) | OnlineAppointmentSystem::staffAccessControl | verifyStaffTwoFactor | linked | linked | - |
| R-010 | The system should be highly available. | non-functional (availability) | OnlineAppointmentSystem::appointmentDataStore; OnlineAppointmentSystem::appointmentService | verifyHighAvailability | linked | linked | - |
