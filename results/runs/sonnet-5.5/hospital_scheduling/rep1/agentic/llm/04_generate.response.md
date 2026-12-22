```sysml
package ClinicAppointmentSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def BookingRequest;
    item def BookingResult;
    item def SlotList;
    item def SlotQuery;
    item def SlotBlock;
    item def Credentials;
    item def AuthToken;
    item def AppointmentRecord;
    item def FreedSlot;
    item def WaitlistEntry;
    item def SlotOffer;
    item def SmsMessage;

    // ---------------- Ports ----------------
    port def UserInteractionPort {
        inout item bookingRequest : BookingRequest;
        inout item slotList : SlotList;
        inout item slotBlock : SlotBlock;
        inout item credentials : Credentials;
    }
    port def BookingPort {
        inout item bookingRequest : BookingRequest;
        inout item bookingResult : BookingResult;
        inout item slotList : SlotList;
    }
    port def SlotQueryPort {
        inout item slotQuery : SlotQuery;
        inout item slotList : SlotList;
    }
    port def BlockPort {
        inout item slotBlock : SlotBlock;
    }
    port def AuthPort {
        inout item credentials : Credentials;
        inout item authToken : AuthToken;
    }
    port def AppointmentDataPort {
        inout item appointmentRecord : AppointmentRecord;
        inout item slotBlock : SlotBlock;
        inout item waitlistEntry : WaitlistEntry;
    }
    port def WaitlistPort {
        inout item freedSlot : FreedSlot;
        inout item bookingRequest : BookingRequest;
    }
    port def NotificationPort {
        out item slotOffer : SlotOffer;
    }
    port def SmsPort {
        out item smsMessage : SmsMessage;
    }
    port def HisTransferPort {
        out item appointmentRecord : AppointmentRecord;
    }
    port def HisExchangePort {
        inout item appointmentRecord : AppointmentRecord;
    }

    // ---------------- Interfaces ----------------
    interface def UserInteractionInterface {
        end sourceEnd : UserInteractionPort;
        end targetEnd : ~UserInteractionPort;
    }
    interface def BookingInterface {
        end sourceEnd : BookingPort;
        end targetEnd : ~BookingPort;
    }
    interface def SlotQueryInterface {
        end sourceEnd : SlotQueryPort;
        end targetEnd : ~SlotQueryPort;
    }
    interface def BlockInterface {
        end sourceEnd : BlockPort;
        end targetEnd : ~BlockPort;
    }
    interface def AuthInterface {
        end sourceEnd : AuthPort;
        end targetEnd : ~AuthPort;
    }
    interface def DataAccessInterface {
        end sourceEnd : AppointmentDataPort;
        end targetEnd : ~AppointmentDataPort;
    }
    interface def WaitlistInterface {
        end sourceEnd : WaitlistPort;
        end targetEnd : ~WaitlistPort;
    }
    interface def NotificationInterface {
        end sourceEnd : NotificationPort;
        end targetEnd : ~NotificationPort;
    }
    interface def SmsInterface {
        end sourceEnd : SmsPort;
        end targetEnd : ~SmsPort;
    }
    interface def HisTransferInterface {
        end sourceEnd : HisTransferPort;
        end targetEnd : ~HisTransferPort;
    }
    interface def HisExchangeInterface {
        end sourceEnd : HisExchangePort;
        end targetEnd : ~HisExchangePort;
    }

    // ---------------- Part definitions ----------------
    part def Patient {
        port uiPort : UserInteractionPort;
    }
    part def ClinicStaff {
        port uiPort : UserInteractionPort;
    }
    part def HospitalInformationSystem {
        port hisPort : ~HisExchangePort;
    }
    part def SmsGateway {
        port smsPort : ~SmsPort;
    }
    part def PatientPortal {
        port userPort : ~UserInteractionPort;
        port bookingPort : BookingPort;
    }
    part def StaffConsole {
        port userPort : ~UserInteractionPort;
        port authPort : AuthPort;
        port blockPort : BlockPort;
    }
    part def AuthenticationService {
        port authPort : ~AuthPort;
        attribute requiredFactors : Integer = 2;
    }
    part def BookingService {
        port portalPort : ~BookingPort;
        port availabilityPort : SlotQueryPort;
        port dataPort : AppointmentDataPort;
        port waitlistPort : WaitlistPort;
        port hisPort : HisTransferPort;
    }
    part def AvailabilityService {
        port queryPort : ~SlotQueryPort;
        port blockPort : ~BlockPort;
        port dataPort : AppointmentDataPort;
    }
    part def WaitlistService {
        port bookingPort : ~WaitlistPort;
        port dataPort : AppointmentDataPort;
        port notifyPort : NotificationPort;
    }
    part def NotificationService {
        port dataPort : AppointmentDataPort;
        port offerPort : ~NotificationPort;
        port smsPort : SmsPort;
        attribute reminderLeadTime : DurationValue = 48 [h];
    }
    part def HisConnector {
        port bookingPort : ~HisTransferPort;
        port hisPort : HisExchangePort;
    }
    part def PatientDataStore {
        port dataPort : ~AppointmentDataPort;
    }

    // ---------------- System ----------------
    part def ClinicAppointmentSystem {
        part patient : Patient;
        part clinicStaff : ClinicStaff;
        part his : HospitalInformationSystem;
        part smsGateway : SmsGateway;
        part patientPortal : PatientPortal;
        part staffConsole : StaffConsole;
        part authenticationService : AuthenticationService;
        part bookingService : BookingService;
        part availabilityService : AvailabilityService;
        part waitlistService : WaitlistService;
        part notificationService : NotificationService;
        part hisConnector : HisConnector;
        part patientDataStore : PatientDataStore;

        interface patientToPortal : UserInteractionInterface connect
            sourceEnd ::> patient.uiPort to targetEnd ::> patientPortal.userPort;
        interface staffToConsole : UserInteractionInterface connect
            sourceEnd ::> clinicStaff.uiPort to targetEnd ::> staffConsole.userPort;
        interface portalToBooking : BookingInterface connect
            sourceEnd ::> patientPortal.bookingPort to targetEnd ::> bookingService.portalPort;
        interface consoleToAuth : AuthInterface connect
            sourceEnd ::> staffConsole.authPort to targetEnd ::> authenticationService.authPort;
        interface consoleToAvailability : BlockInterface connect
            sourceEnd ::> staffConsole.blockPort to targetEnd ::> availabilityService.blockPort;
        interface bookingToAvailability : SlotQueryInterface connect
            sourceEnd ::> bookingService.availabilityPort to targetEnd ::> availabilityService.queryPort;
        interface bookingToStore : DataAccessInterface connect
            sourceEnd ::> bookingService.dataPort to targetEnd ::> patientDataStore.dataPort;
        interface availabilityToStore : DataAccessInterface connect
            sourceEnd ::> availabilityService.dataPort to targetEnd ::> patientDataStore.dataPort;
        interface bookingToWaitlist : WaitlistInterface connect
            sourceEnd ::> bookingService.waitlistPort to targetEnd ::> waitlistService.bookingPort;
        interface waitlistToStore : DataAccessInterface connect
            sourceEnd ::> waitlistService.dataPort to targetEnd ::> patientDataStore.dataPort;
        interface waitlistToNotification : NotificationInterface connect
            sourceEnd ::> waitlistService.notifyPort to targetEnd ::> notificationService.offerPort;
        interface notificationToStore : DataAccessInterface connect
            sourceEnd ::> notificationService.dataPort to targetEnd ::> patientDataStore.dataPort;
        interface notificationToSms : SmsInterface connect
            sourceEnd ::> notificationService.smsPort to targetEnd ::> smsGateway.smsPort;
        interface bookingToHisConnector : HisTransferInterface connect
            sourceEnd ::> bookingService.hisPort to targetEnd ::> hisConnector.bookingPort;
        interface hisConnectorToHis : HisExchangeInterface connect
            sourceEnd ::> hisConnector.hisPort to targetEnd ::> his.hisPort;
    }

    part clinicAppointmentSystem : ClinicAppointmentSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> bookRescheduleCancelOnline {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
    }

    requirement <'R-002'> offerOnlyAvailableSlots {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
    }

    requirement <'R-003'> smsReminder {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject notifier : NotificationService;
        attribute requiredLeadTime : DurationValue = 48 [h];
        require constraint { notifier.reminderLeadTime == requiredLeadTime }
    }

    requirement <'R-004'> blockSlots {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
    }

    requirement <'R-005'> transferToHis {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
    }

    requirement <'R-006'> offerFreedSlot {
        doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
    }

    requirement <'R-007'> bookingPageLoad {
        doc /* The booking pages should load quickly even at peak times. */
    }

    requirement <'R-008'> gdprCompliance {
        doc /* Patient data shall be processed in accordance with the GDPR. */
    }

    requirement <'R-009'> twoFactorLogin {
        doc /* Staff users shall log in with two-factor authentication. */
        subject authService : AuthenticationService;
        attribute minFactors : Integer = 2;
        require constraint { authService.requiredFactors >= minFactors }
    }

    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
    }

    // ---------------- Satisfaction ----------------
    satisfy bookRescheduleCancelOnline by clinicAppointmentSystem.bookingService;
    satisfy bookRescheduleCancelOnline by clinicAppointmentSystem.patientPortal;
    satisfy offerOnlyAvailableSlots by clinicAppointmentSystem.availabilityService;
    satisfy smsReminder by clinicAppointmentSystem.notificationService;
    satisfy blockSlots by clinicAppointmentSystem.staffConsole;
    satisfy blockSlots by clinicAppointmentSystem.availabilityService;
    satisfy transferToHis by clinicAppointmentSystem.hisConnector;
    satisfy offerFreedSlot by clinicAppointmentSystem.waitlistService;
    satisfy bookingPageLoad by clinicAppointmentSystem.patientPortal;
    satisfy gdprCompliance by clinicAppointmentSystem.patientDataStore;
    satisfy twoFactorLogin by clinicAppointmentSystem.authenticationService;
    satisfy highAvailability by clinicAppointmentSystem.bookingService;
    satisfy highAvailability by clinicAppointmentSystem.patientDataStore;

    // ---------------- Verification ----------------
    verification verifyOnlineBookingLifecycle {
        doc /* Test: end-to-end booking, rescheduling and cancelling through the portal. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify bookRescheduleCancelOnline;
        }
    }

    verification verifySlotAvailabilityIntersection {
        doc /* Test: combinations of clinician and room availability; only slots where both are free are offered. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify offerOnlyAvailableSlots;
        }
    }

    verification verifyReminderLeadTime {
        doc /* Test: the SMS is sent 48 hours before the appointment start time. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify smsReminder;
        }
    }

    verification verifySlotBlocking {
        doc /* Demonstration: staff block slots for a holiday and for training; blocked slots are no longer offered. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify blockSlots;
        }
    }

    verification verifyHisTransfer {
        doc /* Test: a confirmed appointment is received by the HIS test instance. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify transferToHis;
        }
    }

    verification verifyWaitlistOffer {
        doc /* Test: after a cancellation, waiting-list patients receive an offer for the freed slot. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify offerFreedSlot;
        }
    }

    verification verifyPagePerformance {
        doc /* Test: load test at simulated peak concurrency against an agreed page load threshold. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify bookingPageLoad;
        }
    }

    verification verifyGdprCompliance {
        doc /* Inspection: review of processing records, consent, retention, deletion, encryption and access logs against the GDPR. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify gdprCompliance;
        }
    }

    verification verifyTwoFactorLogin {
        doc /* Test: staff login is refused without a valid second factor. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify twoFactorLogin;
        }
    }

    verification verifyAvailability {
        doc /* Analysis: availability analysis of the redundant deployment plus a failover demonstration. */
        subject testSubject : ClinicAppointmentSystem;
        objective {
            verify highAvailability;
        }
    }
}
```