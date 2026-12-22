```sysml
package AppointmentBookingModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Items =====
    item def BookingRequest;
    item def BookingResponse;
    item def WaitingListOffer;
    item def BlockRequest;
    item def Credentials;
    item def SecondFactorCode;
    item def SessionToken;
    item def SmsMessage;
    item def AppointmentRecord;
    item def SlotQuery;
    item def SlotList;
    item def SlotReservation;
    item def CancellationEvent;
    item def PatientRecord;
    item def WaitingListEntry;

    // ===== Port definitions =====
    port def PatientInteractionPort {
        inout item bookingRequest : BookingRequest;
        inout item bookingResponse : BookingResponse;
        inout item waitingListOffer : WaitingListOffer;
    }
    port def StaffInteractionPort {
        inout item blockRequest : BlockRequest;
        inout item credentials : Credentials;
        inout item secondFactorCode : SecondFactorCode;
    }
    port def BookingServicePort {
        inout item bookingRequest : BookingRequest;
        inout item bookingResponse : BookingResponse;
        inout item slotQuery : SlotQuery;
        inout item slotList : SlotList;
    }
    port def AvailabilityPort {
        inout item blockRequest : BlockRequest;
        inout item slotQuery : SlotQuery;
        inout item slotList : SlotList;
        inout item slotReservation : SlotReservation;
    }
    port def AuthenticationPort {
        inout item credentials : Credentials;
        inout item secondFactorCode : SecondFactorCode;
        inout item sessionToken : SessionToken;
    }
    port def WaitingListPort {
        inout item cancellationEvent : CancellationEvent;
    }
    port def PatientNotificationPort {
        inout item waitingListOffer : WaitingListOffer;
    }
    port def HisAdapterPort {
        inout item appointmentRecord : AppointmentRecord;
    }
    port def HisInterfacePort {
        inout item appointmentRecord : AppointmentRecord;
    }
    port def SmsDeliveryPort {
        inout item smsMessage : SmsMessage;
    }
    port def DataAccessPort {
        inout item appointmentRecord : AppointmentRecord;
        inout item patientRecord : PatientRecord;
        inout item waitingListEntry : WaitingListEntry;
    }

    // ===== Interface definitions =====
    interface def PatientInteractionInterface {
        end a : PatientInteractionPort;
        end b : PatientInteractionPort;
    }
    interface def StaffInteractionInterface {
        end a : StaffInteractionPort;
        end b : StaffInteractionPort;
    }
    interface def BookingInterface {
        end a : BookingServicePort;
        end b : BookingServicePort;
    }
    interface def AvailabilityInterface {
        end a : AvailabilityPort;
        end b : AvailabilityPort;
    }
    interface def AuthenticationInterface {
        end a : AuthenticationPort;
        end b : AuthenticationPort;
    }
    interface def WaitingListInterface {
        end a : WaitingListPort;
        end b : WaitingListPort;
    }
    interface def HisAdapterInterface {
        end a : HisAdapterPort;
        end b : HisAdapterPort;
    }
    interface def HisInterface {
        end a : HisInterfacePort;
        end b : HisInterfacePort;
    }
    interface def SmsInterface {
        end a : SmsDeliveryPort;
        end b : SmsDeliveryPort;
    }
    interface def DataAccessInterface {
        end a : DataAccessPort;
        end b : DataAccessPort;
    }

    // ===== External actors / systems =====
    part def Patient {
        doc /* External actor who books, reschedules, cancels appointments and joins the waiting list. */
        attribute isExternal : Boolean = true;
        port portalAccess : PatientInteractionPort;
    }
    part def ClinicStaff {
        doc /* External actor who blocks time slots and logs in with two-factor authentication. */
        attribute isExternal : Boolean = true;
        port consoleAccess : StaffInteractionPort;
    }
    part def SmsGateway {
        doc /* External SMS provider used to deliver reminders to patients. */
        attribute isExternal : Boolean = true;
        port smsIn : SmsDeliveryPort;
    }
    part def HospitalInformationSystem {
        doc /* External hospital information system (HIS) receiving confirmed appointments. */
        attribute isExternal : Boolean = true;
        port hisIn : HisInterfacePort;
    }

    // ===== Internal components =====
    part def PatientPortal {
        doc /* Web front end for patients; caching and scalable delivery for peak-time load. */
        port patientUi : PatientInteractionPort;
        port bookingOut : BookingServicePort;
    }
    part def StaffConsole {
        doc /* Web front end for staff to block and unblock slots after two-factor authentication. */
        port staffUi : StaffInteractionPort;
        port authOut : AuthenticationPort;
        port availabilityOut : AvailabilityPort;
    }
    part def StaffAuthenticationService {
        doc /* Authenticates staff users with password plus a second factor and issues sessions. */
        attribute requiredFactors : Integer = 2;
        port authIn : AuthenticationPort;
    }
    part def AvailabilityService {
        doc /* Maintains clinician, room and blocked-slot data and computes slots where both are free. */
        port availabilityIn : AvailabilityPort;
    }
    part def BookingService {
        doc /* Core logic for booking, rescheduling and cancelling appointments. */
        port bookingIn : BookingServicePort;
        port availabilityClient : AvailabilityPort;
        port waitingListClient : WaitingListPort;
        port hisClient : HisAdapterPort;
        port storeClient : DataAccessPort;
    }
    part def WaitingListService {
        doc /* Maintains the waiting list and offers freed slots upon cancellation events. */
        port cancellationIn : WaitingListPort;
        port offerOut : PatientNotificationPort;
        port storeClient : DataAccessPort;
    }
    part def ReminderService {
        doc /* Schedules and sends SMS reminders before each appointment. */
        attribute reminderLeadTime : DurationValue = 48 [h];
        port storeClient : DataAccessPort;
        port smsOut : SmsDeliveryPort;
    }
    part def HisAdapter {
        doc /* Transfers confirmed appointments to the HIS, with retry on failure. */
        port adapterIn : HisAdapterPort;
        port hisOut : HisInterfacePort;
    }
    part def AppointmentDataStore {
        doc /* Persistent, replicated, access-controlled storage with GDPR measures. */
        port dataIn : DataAccessPort;
    }

    part def AppointmentBookingSystem {
        doc /* Web-based clinic appointment booking system. */
        part patientPortal : PatientPortal;
        part staffConsole : StaffConsole;
        part staffAuth : StaffAuthenticationService;
        part availabilityService : AvailabilityService;
        part bookingService : BookingService;
        part waitingListService : WaitingListService;
        part reminderService : ReminderService;
        part hisAdapter : HisAdapter;
        part dataStore : AppointmentDataStore;
    }

    part def BookingContext {
        part patient : Patient;
        part clinicStaff : ClinicStaff;
        part smsGateway : SmsGateway;
        part his : HospitalInformationSystem;
        part appointmentBookingSystem : AppointmentBookingSystem;

        interface patientToPortal : PatientInteractionInterface
            connect patient.portalAccess to appointmentBookingSystem.patientPortal.patientUi;
        interface staffToConsole : StaffInteractionInterface
            connect clinicStaff.consoleAccess to appointmentBookingSystem.staffConsole.staffUi;
        interface portalToBooking : BookingInterface
            connect appointmentBookingSystem.patientPortal.bookingOut to appointmentBookingSystem.bookingService.bookingIn;
        interface consoleToAuth : AuthenticationInterface
            connect appointmentBookingSystem.staffConsole.authOut to appointmentBookingSystem.staffAuth.authIn;
        interface consoleToAvailability : AvailabilityInterface
            connect appointmentBookingSystem.staffConsole.availabilityOut to appointmentBookingSystem.availabilityService.availabilityIn;
        interface bookingToAvailability : AvailabilityInterface
            connect appointmentBookingSystem.bookingService.availabilityClient to appointmentBookingSystem.availabilityService.availabilityIn;
        interface bookingToWaitingList : WaitingListInterface
            connect appointmentBookingSystem.bookingService.waitingListClient to appointmentBookingSystem.waitingListService.cancellationIn;
        interface bookingToHisAdapter : HisAdapterInterface
            connect appointmentBookingSystem.bookingService.hisClient to appointmentBookingSystem.hisAdapter.adapterIn;
        interface adapterToHis : HisInterface
            connect appointmentBookingSystem.hisAdapter.hisOut to his.hisIn;
        // Port types differ (PatientNotificationPort vs PatientInteractionPort); an adapter in the portal is assumed.
        interface waitingListToPatient
            connect appointmentBookingSystem.waitingListService.offerOut to appointmentBookingSystem.patientPortal.patientUi;
        interface reminderToSms : SmsInterface
            connect appointmentBookingSystem.reminderService.smsOut to smsGateway.smsIn;
        interface bookingToStore : DataAccessInterface
            connect appointmentBookingSystem.bookingService.storeClient to appointmentBookingSystem.dataStore.dataIn;
        interface waitingListToStore : DataAccessInterface
            connect appointmentBookingSystem.waitingListService.storeClient to appointmentBookingSystem.dataStore.dataIn;
        interface reminderToStore : DataAccessInterface
            connect appointmentBookingSystem.reminderService.storeClient to appointmentBookingSystem.dataStore.dataIn;
    }

    part bookingContext : BookingContext;

    // ===== Requirements =====
    requirement <'R-001'> bookRescheduleCancel {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
    }
    requirement <'R-002'> offerOnlyAvailableSlots {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
    }
    requirement <'R-003'> smsReminder {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject reminderSvc : ReminderService;
        require constraint { reminderSvc.reminderLeadTime == 48 [h] }
    }
    requirement <'R-004'> blockTimeSlots {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
    }
    requirement <'R-005'> transferToHis {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
    }
    requirement <'R-006'> offerFreedSlotToWaitingList {
        doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
    }
    requirement <'R-007'> bookingPagePerformance {
        doc /* The booking pages should load quickly even at peak times. */
    }
    requirement <'R-008'> gdprCompliance {
        doc /* Patient data shall be processed in accordance with the GDPR. */
    }
    requirement <'R-009'> twoFactorStaffLogin {
        doc /* Staff users shall log in with two-factor authentication. */
        subject authSvc : StaffAuthenticationService;
        require constraint { authSvc.requiredFactors == 2 }
    }
    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
    }

    // ===== Satisfy =====
    satisfy bookRescheduleCancel by bookingContext.appointmentBookingSystem.patientPortal;
    satisfy bookRescheduleCancel by bookingContext.appointmentBookingSystem.bookingService;
    satisfy offerOnlyAvailableSlots by bookingContext.appointmentBookingSystem.availabilityService;
    satisfy smsReminder by bookingContext.appointmentBookingSystem.reminderService;
    satisfy blockTimeSlots by bookingContext.appointmentBookingSystem.staffConsole;
    satisfy blockTimeSlots by bookingContext.appointmentBookingSystem.availabilityService;
    satisfy transferToHis by bookingContext.appointmentBookingSystem.hisAdapter;
    satisfy offerFreedSlotToWaitingList by bookingContext.appointmentBookingSystem.waitingListService;
    satisfy bookingPagePerformance by bookingContext.appointmentBookingSystem.patientPortal;
    satisfy gdprCompliance by bookingContext.appointmentBookingSystem.dataStore;
    satisfy twoFactorStaffLogin by bookingContext.appointmentBookingSystem.staffAuth;
    satisfy highAvailability by bookingContext.appointmentBookingSystem.patientPortal;
    satisfy highAvailability by bookingContext.appointmentBookingSystem.bookingService;
    satisfy highAvailability by bookingContext.appointmentBookingSystem.dataStore;

    // ===== Verification =====
    verification def bookRescheduleCancelTest {
        doc /* End-to-end tests of booking, rescheduling and cancelling via the portal. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify bookRescheduleCancel; }
    }
    verification def slotAvailabilityTest {
        doc /* Test that offered slots exclude times where clinician or room is unavailable. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify offerOnlyAvailableSlots; }
    }
    verification def reminderTimingTest {
        doc /* Test with simulated clock and SMS gateway that reminders are sent 48 hours before the appointment. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify smsReminder; }
    }
    verification def slotBlockingDemo {
        doc /* Demonstrate staff blocking a slot for holiday and training and that it is no longer offered. (demonstration) */
        subject sut : AppointmentBookingSystem;
        objective { verify blockTimeSlots; }
    }
    verification def hisTransferTest {
        doc /* Test transfer of confirmed appointments to a HIS simulator, including retry. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify transferToHis; }
    }
    verification def waitingListOfferTest {
        doc /* Cancel an appointment and check that waiting-list patients receive an offer. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify offerFreedSlotToWaitingList; }
    }
    verification def peakLoadTest {
        doc /* Load test of booking pages at peak volume against the agreed page-load target. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify bookingPagePerformance; }
    }
    verification def gdprReview {
        doc /* Review of data processing, retention, erasure, consent and encryption against GDPR. (inspection) */
        subject sut : AppointmentBookingSystem;
        objective { verify gdprCompliance; }
    }
    verification def twoFactorLoginTest {
        doc /* Verify staff cannot access the console without a valid second factor. (test) */
        subject sut : AppointmentBookingSystem;
        objective { verify twoFactorStaffLogin; }
    }
    verification def availabilityAnalysis {
        doc /* Availability analysis of the redundant deployment and failover test against the agreed availability target. (analysis) */
        subject sut : AppointmentBookingSystem;
        objective { verify highAvailability; }
    }
}
```