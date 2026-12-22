```sysml
package OutpatientAppointmentScheduling {

    doc /* Outpatient appointment scheduling system for a regional hospital with 14 clinics.
           The hospital information system (HIS) is external to the scheduling system. */

    import ScalarValues::*;

    // ------------------------------------------------------------------
    // Enumerations, items and ports
    // ------------------------------------------------------------------

    enum def AppointmentStatus {
        enum requested;
        enum confirmed;
        enum cancelled;
    }

    item def BookingRequest;
    item def SlotOffer;
    item def CancellationNotice;
    item def BlockedSlotRecord;
    item def Credentials;
    item def ConfirmedAppointment;
    item def SmsReminder;
    item def FreedSlotOffer;

    port def PatientPort {
        in item bookingRequest : BookingRequest;
        in item cancellationNotice : CancellationNotice;
        out item slotOffer : SlotOffer;
    }

    port def StaffPort {
        in item blockedSlot : BlockedSlotRecord;
        in item credentials : Credentials;
    }

    port def HisPort {
        out item confirmedAppointment : ConfirmedAppointment;
    }

    port def SmsPort {
        out item reminder : SmsReminder;
    }

    // ------------------------------------------------------------------
    // Domain part definitions
    // ------------------------------------------------------------------

    part def Clinic {
        attribute clinicId : String;
    }

    part def Clinician {
        attribute clinicianId : String;
    }

    part def ExaminationRoom {
        attribute roomId : String;
    }

    part def TimeSlot {
        attribute start : String;
        attribute durationMinutes : Integer;
        attribute isBlocked : Boolean = false;
    }

    part def Appointment {
        attribute appointmentId : String;
        attribute status : AppointmentStatus;
    }

    // ------------------------------------------------------------------
    // Subsystems of the scheduling system
    // ------------------------------------------------------------------

    part def BookingService {
        port patientPort : PatientPort;
        port staffPort : StaffPort;
        part clinicians : Clinician [*];
        part rooms : ExaminationRoom [*];
        part slots : TimeSlot [*];
    }

    part def AuthenticationService {
        port staffLoginPort : StaffPort;
        attribute requiredFactorCount : Integer = 2;
    }

    part def ReminderService {
        port smsPort : SmsPort;
    }

    part def HisInterfaceService {
        port hisPort : HisPort;
    }

    part def WaitingListService {
        attribute waitingPatientCount : Integer;
    }

    part def DataProtectionService {
        attribute gdprCompliant : Boolean;
    }

    part def HostingPlatform {
        attribute availabilityTarget : Real;   // TBD: numeric target not stated in source
    }

    part def SchedulingSystem {
        port patientPort : PatientPort;
        port staffPort : StaffPort;
        port hisPort : HisPort;
        port smsPort : SmsPort;

        part bookingService : BookingService;
        part authService : AuthenticationService;
        part reminderService : ReminderService;
        part hisInterface : HisInterfaceService;
        part waitingListService : WaitingListService;
        part dataProtection : DataProtectionService;
        part hosting : HostingPlatform;

        bind patientPort = bookingService.patientPort;
        bind staffPort = bookingService.staffPort;
        bind hisPort = hisInterface.hisPort;
        bind smsPort = reminderService.smsPort;
    }

    // ------------------------------------------------------------------
    // External actors and systems
    // ------------------------------------------------------------------

    part def PatientUser {
        port portal : ~PatientPort;
    }

    part def StaffUser {
        port staffTerminal : ~StaffPort;
    }

    part def HospitalInformationSystem {
        port schedulingPort : ~HisPort;
    }

    part def SmsGateway {
        port schedulingPort : ~SmsPort;
    }

    part def OutpatientSchedulingContext {
        attribute numberOfClinics : Integer = 14;

        part clinics : Clinic [14];
        part schedulingSystem : SchedulingSystem;
        part patient : PatientUser;
        part staff : StaffUser;
        part his : HospitalInformationSystem;
        part smsGateway : SmsGateway;

        connect schedulingSystem.patientPort to patient.portal;
        connect schedulingSystem.staffPort to staff.staffTerminal;
        connect schedulingSystem.hisPort to his.schedulingPort;
        connect schedulingSystem.smsPort to smsGateway.schedulingPort;
    }

    part outpatientContext : OutpatientSchedulingContext;

    // ------------------------------------------------------------------
    // Requirements
    // Note: the source document has no requirement IDs, so R-001 ... R-010
    // are assigned in document order.
    // ------------------------------------------------------------------

    requirement def HospitalRequirement {
        subject sut : SchedulingSystem;
    }

    requirement <'R-001'> r001_onlineBooking : HospitalRequirement {
        doc /* Patients shall be able to book, reschedule and cancel appointments online.
               Context (not a requirement): some clinics currently book by telephone only. */
        attribute canBook : Boolean;
        attribute canReschedule : Boolean;
        attribute canCancel : Boolean;
        require constraint { canBook and canReschedule and canCancel }
    }

    requirement <'R-002'> r002_slotAvailability : HospitalRequirement {
        doc /* The system shall only offer time slots in which the required clinician
               and examination room are both available. */
        attribute offeredSlotValid : Boolean;
        attribute clinicianAvailable : Boolean;
        attribute roomAvailable : Boolean;
        require constraint {
            (not offeredSlotValid) or (clinicianAvailable and roomAvailable)
        }
    }

    requirement <'R-003'> r003_smsReminder : HospitalRequirement {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        attribute reminderLeadTimeHours : Integer = 48;
        require constraint { reminderLeadTimeHours == 48 }
    }

    requirement <'R-004'> r004_blockSlots : HospitalRequirement {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
        attribute canBlockSlots : Boolean;
        require constraint { canBlockSlots }
    }

    requirement <'R-005'> r005_transferToHis : HospitalRequirement {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
        attribute confirmedTransferredToHis : Boolean;
        require constraint { confirmedTransferredToHis }
    }

    requirement <'R-006'> r006_waitingListOffer : HospitalRequirement {
        doc /* When an appointment is cancelled, the system shall offer the freed slot
               to patients on the waiting list. */
        attribute appointmentCancelled : Boolean;
        attribute freedSlotOffered : Boolean;
        require constraint { (not appointmentCancelled) or freedSlotOffered }
    }

    requirement <'R-007'> r007_pageLoadPerformance : HospitalRequirement {
        doc /* The booking pages should load quickly even at peak times.
               Limit not stated in source: TBD. */
        attribute pageLoadTimeSeconds : Real;
        attribute pageLoadLimitSeconds : Real;   // TBD
        require constraint { pageLoadTimeSeconds <= pageLoadLimitSeconds }
    }

    requirement <'R-008'> r008_gdprCompliance : HospitalRequirement {
        doc /* Patient data shall be processed in accordance with the GDPR. */
        attribute gdprCompliant : Boolean;
        require constraint { gdprCompliant }
    }

    requirement <'R-009'> r009_staffTwoFactorAuth : HospitalRequirement {
        doc /* Staff users shall log in with two-factor authentication. */
        attribute authenticationFactorCount : Integer;
        require constraint { authenticationFactorCount >= 2 }
    }

    requirement <'R-010'> r010_highAvailability : HospitalRequirement {
        doc /* The system should be highly available.
               Numeric availability target not stated in source: TBD. */
        attribute availability : Real;
        attribute availabilityTarget : Real;     // TBD
        require constraint { availability >= availabilityTarget }
    }

    // ------------------------------------------------------------------
    // Satisfaction relationships (one per requirement)
    // ------------------------------------------------------------------

    satisfy requirement r001_onlineBooking by outpatientContext.schedulingSystem.bookingService;
    satisfy requirement r002_slotAvailability by outpatientContext.schedulingSystem.bookingService;
    satisfy requirement r003_smsReminder by outpatientContext.schedulingSystem.reminderService;
    satisfy requirement r004_blockSlots by outpatientContext.schedulingSystem.bookingService;
    satisfy requirement r005_transferToHis by outpatientContext.schedulingSystem.hisInterface;
    satisfy requirement r006_waitingListOffer by outpatientContext.schedulingSystem.waitingListService;
    satisfy requirement r007_pageLoadPerformance by outpatientContext.schedulingSystem.bookingService;
    satisfy requirement r008_gdprCompliance by outpatientContext.schedulingSystem.dataProtection;
    satisfy requirement r009_staffTwoFactorAuth by outpatientContext.schedulingSystem.authService;
    satisfy requirement r010_highAvailability by outpatientContext.schedulingSystem.hosting;

    // ------------------------------------------------------------------
    // Verification cases (one per requirement)
    // ------------------------------------------------------------------

    verification vcR001_onlineBooking {
        doc /* Method: test. End-to-end booking, rescheduling and cancellation through the patient portal. */
        subject sut : SchedulingSystem;
        objective { verify requirement r001_onlineBooking; }
    }

    verification vcR002_slotAvailability {
        doc /* Method: test. Offered slots are checked against clinician and room availability. */
        subject sut : SchedulingSystem;
        objective { verify requirement r002_slotAvailability; }
    }

    verification vcR003_smsReminder {
        doc /* Method: test. Reminder timing is checked for appointments at 48 hours. */
        subject sut : SchedulingSystem;
        objective { verify requirement r003_smsReminder; }
    }

    verification vcR004_blockSlots {
        doc /* Method: test. Staff block holiday and training slots and the blocks are enforced. */
        subject sut : SchedulingSystem;
        objective { verify requirement r004_blockSlots; }
    }

    verification vcR005_transferToHis {
        doc /* Method: test. Confirmed appointments are received by the HIS interface. */
        subject sut : SchedulingSystem;
        objective { verify requirement r005_transferToHis; }
    }

    verification vcR006_waitingListOffer {
        doc /* Method: test. Cancelling an appointment triggers an offer of the freed slot. */
        subject sut : SchedulingSystem;
        objective { verify requirement r006_waitingListOffer; }
    }

    verification vcR007_pageLoadPerformance {
        doc /* Method: test. Booking page load time measured under peak-load simulation. */
        subject sut : SchedulingSystem;
        objective { verify requirement r007_pageLoadPerformance; }
    }

    verification vcR008_gdprCompliance {
        doc /* Method: inspection. Data processing and retention reviewed against GDPR. */
        subject sut : SchedulingSystem;
        objective { verify requirement r008_gdprCompliance; }
    }

    verification vcR009_staffTwoFactorAuth {
        doc /* Method: test. Staff login requires two authentication factors. */
        subject sut : SchedulingSystem;
        objective { verify requirement r009_staffTwoFactorAuth; }
    }

    verification vcR010_highAvailability {
        doc /* Method: analysis. Availability is estimated from component reliability and redundancy. */
        subject sut : SchedulingSystem;
        objective { verify requirement r010_highAvailability; }
    }
}
```