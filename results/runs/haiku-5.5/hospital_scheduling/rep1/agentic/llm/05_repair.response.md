```sysml
package OnlineAppointmentSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def BookingRequest;
    item def Appointment;
    item def SlotOffer;
    item def FreedSlot;
    item def PatientRecord;
    item def StaffSession;
    item def TimeBlock;
    item def Credential;
    item def SmsMessage;

    // ---------------- Ports ----------------
    port def BookingPort {
        inout item bookingRequest : BookingRequest;
        inout item appointment : Appointment;
    }
    port def AvailabilityPort {
        inout item slotOffer : SlotOffer;
    }
    port def HisTransferPort {
        out item appointment : Appointment;
    }
    port def HisLinkPort {
        out item appointment : Appointment;
    }
    port def WaitingListPort {
        inout item freedSlot : FreedSlot;
    }
    port def DataAccessPort {
        inout item appointment : Appointment;
        inout item patientRecord : PatientRecord;
    }
    port def SmsPort {
        out item smsMessage : SmsMessage;
    }
    port def StaffAuthPort {
        in item credential : Credential;
    }
    port def StaffSessionPort {
        out item staffSession : StaffSession;
    }
    port def StaffBlockPort {
        in item timeBlock : TimeBlock;
    }

    // ---------------- Interfaces ----------------
    interface def HisTransferInterface {
        end sourceEnd : HisTransferPort;
        end targetEnd : ~HisLinkPort;
    }
    interface def SmsDeliveryInterface {
        end sourceEnd : SmsPort;
        end targetEnd : ~SmsPort;
    }

    // ---------------- External actors ----------------
    part def Patient {
        port bookingPort : BookingPort;
    }
    part def ClinicStaff {
        port loginPort : StaffAuthPort;
        port blockPort : StaffBlockPort;
    }
    part def HospitalInformationSystem {
        port hisLink : ~HisLinkPort;
    }
    part def SmsGateway {
        port smsPort : ~SmsPort;
    }

    // ---------------- Components ----------------
    part def BookingPortal {
        port bookingPort : BookingPort;
        attribute targetPageLoadTime : DurationValue;
    }
    part def AppointmentService {
        port bookingPort : BookingPort;
        port availabilityPort : AvailabilityPort;
        port hisPort : HisTransferPort;
        port waitingPort : WaitingListPort;
        port dataPort : DataAccessPort;
    }
    part def ResourceScheduler {
        port availabilityPort : ~AvailabilityPort;
        port staffSessionPort : ~StaffSessionPort;
        port staffBlockPort : ~StaffBlockPort;
    }
    part def WaitingListManager {
        port waitingPort : ~WaitingListPort;
    }
    part def ReminderService {
        port dataPort : DataAccessPort;
        port smsPort : SmsPort;
        attribute reminderLeadTime : DurationValue = 48 [h];
    }
    part def HisGateway {
        port hisPort : ~HisTransferPort;
        port hisLink : HisLinkPort;
    }
    part def StaffAccessControl {
        port loginPort : ~StaffAuthPort;
        port sessionPort : StaffSessionPort;
    }
    part def AppointmentDataStore {
        port dataPort : ~DataAccessPort;
    }

    // ---------------- System ----------------
    part def OnlineAppointmentSystem {
        part bookingPortal : BookingPortal;
        part appointmentService : AppointmentService;
        part resourceScheduler : ResourceScheduler;
        part waitingListManager : WaitingListManager;
        part reminderService : ReminderService;
        part hisGateway : HisGateway;
        part staffAccessControl : StaffAccessControl;
        part appointmentDataStore : AppointmentDataStore;

        connect bookingPortal.bookingPort to appointmentService.bookingPort;
        connect appointmentService.waitingPort to waitingListManager.waitingPort;
        connect reminderService.dataPort to appointmentDataStore.dataPort;
        connect staffAccessControl.sessionPort to resourceScheduler.staffSessionPort;

        interface confirmedToHis : HisTransferInterface connect
            sourceEnd ::> appointmentService.hisPort to targetEnd ::> hisGateway.hisPort;
        interface slotAvailability connect
            appointmentService.availabilityPort to resourceScheduler.availabilityPort;
        interface serviceData connect
            appointmentService.dataPort to appointmentDataStore.dataPort;
    }

    // ---------------- Top-level usages ----------------
    part onlineAppointmentSystem : OnlineAppointmentSystem;
    part patient : Patient;
    part clinicStaff : ClinicStaff;
    part hospitalInformationSystem : HospitalInformationSystem;
    part smsGateway : SmsGateway;

    // ---------------- Requirements ----------------
    requirement <'R-001'> onlineBooking {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
    }

    requirement <'R-002'> slotAvailabilityFilter {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
    }

    requirement <'R-003'> smsReminderLeadTime {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject reminderService : ReminderService;
        attribute leadTimeLimit : DurationValue = 48 [h];
        require constraint { reminderService.reminderLeadTime == leadTimeLimit }
    }

    requirement <'R-004'> staffTimeBlocking {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
    }

    requirement <'R-005'> hisTransfer {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
    }

    requirement <'R-006'> waitingListRelease {
        doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
    }

    requirement <'R-007'> bookingPageLoadPerformance {
        doc /* The booking pages should load quickly even at peak times. */
        subject bookingPortal : BookingPortal;
        attribute targetLoadTime : DurationValue;
    }

    requirement <'R-008'> gdprPatientDataProcessing {
        doc /* Patient data shall be processed in accordance with the GDPR. */
    }

    requirement <'R-009'> staffTwoFactorAuthentication {
        doc /* Staff users shall log in with two-factor authentication. */
    }

    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
    }

    // ---------------- Satisfaction ----------------
    satisfy onlineBooking by onlineAppointmentSystem.bookingPortal;
    satisfy onlineBooking by onlineAppointmentSystem.appointmentService;

    satisfy slotAvailabilityFilter by onlineAppointmentSystem.resourceScheduler;

    satisfy smsReminderLeadTime by onlineAppointmentSystem.reminderService;

    satisfy staffTimeBlocking by onlineAppointmentSystem.resourceScheduler;

    satisfy hisTransfer by onlineAppointmentSystem.hisGateway;

    satisfy waitingListRelease by onlineAppointmentSystem.waitingListManager;

    satisfy bookingPageLoadPerformance by onlineAppointmentSystem.bookingPortal;

    satisfy gdprPatientDataProcessing by onlineAppointmentSystem.appointmentDataStore;

    satisfy staffTwoFactorAuthentication by onlineAppointmentSystem.staffAccessControl;

    satisfy highAvailability by onlineAppointmentSystem.appointmentService;
    satisfy highAvailability by onlineAppointmentSystem.appointmentDataStore;

    // ---------------- Verification ----------------
    verification verifyOnlineBooking {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify onlineBooking;
        }
    }

    verification verifySlotAvailability {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify slotAvailabilityFilter;
        }
    }

    verification verifyReminderTiming {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify smsReminderLeadTime;
        }
    }

    verification verifyStaffBlocking {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify staffTimeBlocking;
        }
    }

    verification verifyHisTransfer {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify hisTransfer;
        }
    }

    verification verifyWaitingListOffer {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify waitingListRelease;
        }
    }

    verification verifyPageLoadPerformance {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify bookingPageLoadPerformance;
        }
    }

    verification verifyGdprCompliance {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify gdprPatientDataProcessing;
        }
    }

    verification verifyStaffTwoFactor {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify staffTwoFactorAuthentication;
        }
    }

    verification verifyHighAvailability {
        subject testSubject : OnlineAppointmentSystem;
        objective {
            verify highAvailability;
        }
    }
}
```