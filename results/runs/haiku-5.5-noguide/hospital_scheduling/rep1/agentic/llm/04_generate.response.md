```sysml
package ClinicAppointmentBookingModel {

    import ScalarValues::*;

    // ---------------------------------------------------------------
    // Item definitions
    // ---------------------------------------------------------------
    item def BookingRequest;
    item def TimeSlot;
    item def Appointment;
    item def WaitlistEntry;
    item def SlotBlock;
    item def Credentials;
    item def PatientRecord;
    item def Message;

    // ---------------------------------------------------------------
    // Port definitions
    // ---------------------------------------------------------------
    port def PatientInteractionPort {
        inout item bookingRequest : BookingRequest;
        inout item timeSlot : TimeSlot;
        inout item appointment : Appointment;
    }

    port def AppointmentCommandPort {
        inout item bookingRequest : BookingRequest;
        inout item timeSlot : TimeSlot;
        inout item appointment : Appointment;
    }

    port def SlotQueryPort {
        inout item timeSlot : TimeSlot;
    }

    port def SlotBlockPort {
        inout item slotBlock : SlotBlock;
    }

    port def StaffInteractionPort {
        inout item slotBlock : SlotBlock;
        inout item credentials : Credentials;
    }

    port def AuthPort {
        inout item credentials : Credentials;
    }

    port def ReminderPort {
        inout item appointment : Appointment;
    }

    port def SmsPort {
        inout item message : Message;
    }

    port def WaitlistPort {
        inout item waitlistEntry : WaitlistEntry;
    }

    port def HisPort {
        inout item appointment : Appointment;
    }

    port def PatientDataPort {
        inout item patientRecord : PatientRecord;
    }

    // ---------------------------------------------------------------
    // Requirements (IDs preserved as short names)
    // ---------------------------------------------------------------
    requirement <'R-001'> bookOnlineAppointments {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
    }

    requirement <'R-002'> offerOnlyJointlyAvailableSlots {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
    }

    requirement <'R-003'> sendSmsReminder48h {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject reminderSubject : ReminderService;
        require constraint { reminderSubject.reminderLeadTimeHours == 48 }
    }

    requirement <'R-004'> staffBlockTimeSlots {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
    }

    requirement <'R-005'> transferConfirmedAppointmentsToHis {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
    }

    requirement <'R-006'> offerFreedSlotToWaitlist {
        doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
    }

    requirement <'R-007'> bookingPagesLoadQuickly {
        doc /* The booking pages should load quickly even at peak times. */
    }

    requirement <'R-008'> processPatientDataGdpr {
        doc /* Patient data shall be processed in accordance with the GDPR. */
    }

    requirement <'R-009'> staffTwoFactorLogin {
        doc /* Staff users shall log in with two-factor authentication. */
    }

    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
    }

    // ---------------------------------------------------------------
    // Component part definitions
    // ---------------------------------------------------------------
    part def PatientBookingPortal {
        port patientInteraction : ~PatientInteractionPort;
        port appointmentCommand : AppointmentCommandPort;
    }

    part def AppointmentManager {
        port commandIn : ~AppointmentCommandPort;
        port slotRequest : SlotQueryPort;
        port hisTransfer : HisPort;
        port waitlistRequest : WaitlistPort;
        port reminderSchedule : ReminderPort;
        port patientData : PatientDataPort;
    }

    part def SlotAvailabilityService {
        port slotService : ~SlotQueryPort;
        port blockInput : ~SlotBlockPort;
    }

    part def StaffConsole {
        port staffInteraction : ~StaffInteractionPort;
        port blockCommand : SlotBlockPort;
        port authRequest : AuthPort;
    }

    part def StaffAuthenticationService {
        port authService : ~AuthPort;
    }

    part def ReminderService {
        port reminderIn : ~ReminderPort;
        port smsOut : SmsPort;
        attribute reminderLeadTimeHours : Real = 48; // hours, relative to appointment start
    }

    part def WaitingListService {
        port waitlistIn : ~WaitlistPort;
        port offerSms : SmsPort;
    }

    part def HisIntegrationGateway {
        port hisTransfer : ~HisPort;
        port hisOut : HisPort;
    }

    part def PatientDataStore {
        port dataAccess : ~PatientDataPort;
    }

    part def PlatformRuntime {
    }

    // ---------------------------------------------------------------
    // External actor and system part definitions
    // ---------------------------------------------------------------
    part def Patient {
        port patientUi : PatientInteractionPort;
    }

    part def ClinicStaff {
        port staffUi : StaffInteractionPort;
    }

    part def HospitalInformationSystem {
        port hisIn : ~HisPort;
    }

    part def SmsProvider {
        port smsIn : ~SmsPort;
    }

    part def ClinicAppointmentBookingSystem {
        part patientBookingPortal : PatientBookingPortal;
        part appointmentManager : AppointmentManager;
        part slotAvailabilityService : SlotAvailabilityService;
        part staffConsole : StaffConsole;
        part staffAuthenticationService : StaffAuthenticationService;
        part reminderService : ReminderService;
        part waitingListService : WaitingListService;
        part hisIntegrationGateway : HisIntegrationGateway;
        part patientDataStore : PatientDataStore;
        part platformRuntime : PlatformRuntime;

        connect patientBookingPortal.appointmentCommand to appointmentManager.commandIn;
        connect appointmentManager.slotRequest to slotAvailabilityService.slotService;
        connect staffConsole.authRequest to staffAuthenticationService.authService;
        connect staffConsole.blockCommand to slotAvailabilityService.blockInput;
        connect appointmentManager.reminderSchedule to reminderService.reminderIn;
        connect appointmentManager.waitlistRequest to waitingListService.waitlistIn;
        connect appointmentManager.hisTransfer to hisIntegrationGateway.hisTransfer;
        connect appointmentManager.patientData to patientDataStore.dataAccess;
    }

    // ---------------------------------------------------------------
    // System context: system, actors, external connections, allocations
    // ---------------------------------------------------------------
    part def ClinicBookingContext {
        part clinicSystem : ClinicAppointmentBookingSystem;
        part patient : Patient;
        part clinicStaff : ClinicStaff;
        part hospitalInformationSystem : HospitalInformationSystem;
        part smsProvider : SmsProvider;

        connect patient.patientUi to clinicSystem.patientBookingPortal.patientInteraction;
        connect clinicStaff.staffUi to clinicSystem.staffConsole.staffInteraction;
        connect clinicSystem.hisIntegrationGateway.hisOut to hospitalInformationSystem.hisIn;
        connect clinicSystem.reminderService.smsOut to smsProvider.smsIn;
        connect clinicSystem.waitingListService.offerSms to smsProvider.smsIn;

        satisfy bookOnlineAppointments by clinicSystem.appointmentManager;
        satisfy bookOnlineAppointments by clinicSystem.patientBookingPortal;
        satisfy offerOnlyJointlyAvailableSlots by clinicSystem.slotAvailabilityService;
        satisfy sendSmsReminder48h by clinicSystem.reminderService;
        satisfy staffBlockTimeSlots by clinicSystem.staffConsole;
        satisfy staffBlockTimeSlots by clinicSystem.slotAvailabilityService;
        satisfy transferConfirmedAppointmentsToHis by clinicSystem.hisIntegrationGateway;
        satisfy offerFreedSlotToWaitlist by clinicSystem.waitingListService;
        satisfy bookingPagesLoadQuickly by clinicSystem.patientBookingPortal;
        satisfy processPatientDataGdpr by clinicSystem.patientDataStore;
        satisfy staffTwoFactorLogin by clinicSystem.staffAuthenticationService;
        satisfy highAvailability by clinicSystem.platformRuntime;
    }

    // ---------------------------------------------------------------
    // Verification cases
    // ---------------------------------------------------------------
    verification verifyOnlineBookingLifecycle {
        doc /* Method: test. End-to-end tests of booking, rescheduling and cancelling an appointment through the portal. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify bookOnlineAppointments; }
    }

    verification verifySlotIntersection {
        doc /* Method: test. Test cases where clinician or room is busy, confirming no slot is offered unless both are free. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify offerOnlyJointlyAvailableSlots; }
    }

    verification verifyReminderLeadTime {
        doc /* Method: test. Schedule appointments and confirm SMS dispatch occurs 48 hours before each appointment. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify sendSmsReminder48h; }
    }

    verification verifyStaffSlotBlocking {
        doc /* Method: demonstration. Staff block holiday and training periods and confirm the blocked slots are not offered to patients. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify staffBlockTimeSlots; }
    }

    verification verifyHisTransfer {
        doc /* Method: test. Confirm every confirmed appointment reaches the HIS interface with correct content. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify transferConfirmedAppointmentsToHis; }
    }

    verification verifyWaitingListOffer {
        doc /* Method: test. Cancel an appointment with waiting patients and confirm the freed slot is offered to them. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify offerFreedSlotToWaitlist; }
    }

    verification verifyBookingPageLoadTime {
        doc /* Method: test. Load testing at projected peak concurrency, measuring booking page load time against the agreed target. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify bookingPagesLoadQuickly; }
    }

    verification verifyGdprCompliance {
        doc /* Method: inspection. Review of data processing records, lawful basis, retention, access control and data subject rights handling. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify processPatientDataGdpr; }
    }

    verification verifyTwoFactorStaffLogin {
        doc /* Method: test. Confirm staff login fails without the second factor and succeeds with both factors. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify staffTwoFactorLogin; }
    }

    verification verifyHighAvailability {
        doc /* Method: analysis. Availability modelling of the redundant deployment and failover, checked against an agreed availability target. */
        subject sut : ClinicAppointmentBookingSystem;
        objective { verify highAvailability; }
    }
}
```