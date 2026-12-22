```sysml
package AppointmentSchedulingModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TimeSlot;
    item def AppointmentRecord;
    item def SmsReminder;
    item def LoginCredentials;

    // ---------------- Ports ----------------
    port def AppointmentPort {
        out item appointment : AppointmentRecord;
    }
    port def SlotPort {
        out item slot : TimeSlot;
    }
    port def ReminderPort {
        out item reminder : SmsReminder;
    }
    port def HisPort {
        out item confirmed : AppointmentRecord;
    }
    port def LoginPort {
        out item credentials : LoginCredentials;
    }

    // ---------------- Structure: component types ----------------
    part def PatientPortal {
        port bookingOut : AppointmentPort;
    }

    part def ClinicStaffConsole {
        port blockOut : SlotPort;
        port loginOut : LoginPort;
    }

    part def AuthenticationService {
        port authIn : ~LoginPort;
        attribute factorCount : Integer;
    }

    part def AppointmentScheduler {
        port bookingIn : ~AppointmentPort;
        port blockIn : ~SlotPort;
        port waitOut : SlotPort;
        port reminderOut : ReminderPort;
        port hisOut : HisPort;
    }

    part def ReminderService {
        port reminderIn : ~ReminderPort;
        attribute leadTime : DurationValue;
    }

    part def WaitingListService {
        port waitIn : ~SlotPort;
    }

    part def HisGateway {
        port hisIn : ~HisPort;
    }

    // ---------------- Structure: system ----------------
    part def AppointmentSchedulingSystem {
        part patientPortal : PatientPortal;
        part staffConsole : ClinicStaffConsole;
        part authService : AuthenticationService;
        part scheduler : AppointmentScheduler;
        part reminderService : ReminderService;
        part waitingListService : WaitingListService;
        part hisGateway : HisGateway;

        connect patientPortal.bookingOut to scheduler.bookingIn;
        connect staffConsole.blockOut to scheduler.blockIn;
        connect staffConsole.loginOut to authService.authIn;
        connect scheduler.waitOut to waitingListService.waitIn;
        connect scheduler.reminderOut to reminderService.reminderIn;
        connect scheduler.hisOut to hisGateway.hisIn;
    }

    part appointmentSystem : AppointmentSchedulingSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> bookOnline {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
    }

    requirement <'R-002'> slotAvailability {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
    }

    requirement <'R-003'> smsReminder {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject reminderService : ReminderService;
        attribute requiredLeadTime : DurationValue = 48 [h];
        require constraint { reminderService.leadTime == requiredLeadTime }
    }

    requirement <'R-004'> blockSlots {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
    }

    requirement <'R-005'> hisTransfer {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
    }

    requirement <'R-006'> waitingListOffer {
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
        attribute requiredFactors : Integer = 2;
        require constraint { authService.factorCount == requiredFactors }
    }

    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
    }

    // ---------------- Satisfaction ----------------
    satisfy bookOnline by appointmentSystem.patientPortal;
    satisfy bookOnline by appointmentSystem.scheduler;

    satisfy slotAvailability by appointmentSystem.scheduler;

    satisfy smsReminder by appointmentSystem.reminderService;

    satisfy blockSlots by appointmentSystem.staffConsole;
    satisfy blockSlots by appointmentSystem.scheduler;

    satisfy hisTransfer by appointmentSystem.scheduler;
    satisfy hisTransfer by appointmentSystem.hisGateway;

    satisfy waitingListOffer by appointmentSystem.waitingListService;
    satisfy waitingListOffer by appointmentSystem.scheduler;

    satisfy bookingPageLoad by appointmentSystem.patientPortal;

    satisfy gdprCompliance by appointmentSystem.scheduler;
    satisfy gdprCompliance by appointmentSystem.hisGateway;

    satisfy twoFactorLogin by appointmentSystem.authService;

    satisfy highAvailability by appointmentSystem.scheduler;

    // ---------------- Verification ----------------
    verification verifyBookOnline {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify bookOnline;
        }
    }

    verification verifySlotAvailability {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify slotAvailability;
        }
    }

    verification verifySmsReminder {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify smsReminder;
        }
    }

    verification verifyBlockSlots {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify blockSlots;
        }
    }

    verification verifyHisTransfer {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify hisTransfer;
        }
    }

    verification verifyWaitingListOffer {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify waitingListOffer;
        }
    }

    verification verifyBookingPageLoad {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify bookingPageLoad;
        }
    }

    verification verifyGdprCompliance {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify gdprCompliance;
        }
    }

    verification verifyTwoFactorLogin {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify twoFactorLogin;
        }
    }

    verification verifyHighAvailability {
        subject testSubject : AppointmentSchedulingSystem;
        objective {
            verify highAvailability;
        }
    }
}
```