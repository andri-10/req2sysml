```sysml
package OutpatientSchedulingModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and interfaces ----------------
    item def BookingRequest;
    item def AppointmentRecord;
    item def SlotBlock;
    item def ReminderSms;
    item def SlotOffer;

    port def BookingPort {
        out item request : BookingRequest;
    }
    port def AppointmentPort {
        out item appointment : AppointmentRecord;
    }
    port def BlockPort {
        out item slotBlock : SlotBlock;
    }
    port def ReminderPort {
        out item sms : ReminderSms;
    }
    port def OfferPort {
        out item offer : SlotOffer;
    }

    // ---------------- Structure ----------------
    part def BookingPortal {
        port bookingOut : BookingPort;
        port offerIn : ~OfferPort;
        attribute pageLoadTime : DurationValue;
    }
    part def SchedulingEngine {
        port bookingIn : ~BookingPort;
        port blockIn : ~BlockPort;
        port appointmentOut : AppointmentPort;
        port reminderOut : ReminderPort;
        port offerOut : OfferPort;
        attribute offersOnlyAvailableSlots : Boolean;
    }
    part def StaffConsole {
        port blockOut : BlockPort;
        attribute supportsSlotBlocking : Boolean;
    }
    part def ReminderService {
        port reminderIn : ~ReminderPort;
        attribute reminderLeadTime : DurationValue;
    }
    part def WaitingListManager {
        attribute offersFreedSlots : Boolean;
    }
    part def HisConnector {
        port appointmentIn : ~AppointmentPort;
        attribute transfersConfirmedAppointments : Boolean;
    }
    part def AuthenticationService {
        attribute twoFactorEnabled : Boolean;
    }
    part def DataProtectionModule {
        attribute gdprCompliant : Boolean;
    }
    part def HostingPlatform {
        attribute availability : Real;
    }
    part def OnlineAppointmentManager {
        attribute supportsBooking : Boolean;
        attribute supportsRescheduling : Boolean;
        attribute supportsCancellation : Boolean;
    }

    part def OutpatientSchedulingSystem {
        part portal : BookingPortal;
        part appointmentManager : OnlineAppointmentManager;
        part engine : SchedulingEngine;
        part staffConsole : StaffConsole;
        part reminderService : ReminderService;
        part waitingList : WaitingListManager;
        part hisConnector : HisConnector;
        part authentication : AuthenticationService;
        part dataProtection : DataProtectionModule;
        part platform : HostingPlatform;

        connect portal.bookingOut to engine.bookingIn;
        connect staffConsole.blockOut to engine.blockIn;
        connect engine.reminderOut to reminderService.reminderIn;
        connect engine.appointmentOut to hisConnector.appointmentIn;
        connect engine.offerOut to portal.offerIn;
    }

    part outpatientSchedulingSystem : OutpatientSchedulingSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> onlineAppointmentHandling {
        doc /* Patients shall be able to book, reschedule and cancel appointments online. */
        subject manager : OnlineAppointmentManager;
        require constraint { manager.supportsBooking and manager.supportsRescheduling and manager.supportsCancellation }
    }

    requirement <'R-002'> offerOnlyAvailableSlots {
        doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
        subject engine : SchedulingEngine;
        require constraint { engine.offersOnlyAvailableSlots }
    }

    requirement <'R-003'> smsReminder {
        doc /* The system shall send an SMS reminder 48 hours before each appointment. */
        subject reminderService : ReminderService;
        attribute requiredLeadTime : DurationValue = 48 [h];
        require constraint { reminderService.reminderLeadTime == requiredLeadTime }
    }

    requirement <'R-004'> blockTimeSlots {
        doc /* Clinic staff shall be able to block time slots for holidays and training. */
        subject console : StaffConsole;
        require constraint { console.supportsSlotBlocking }
    }

    requirement <'R-005'> transferToHis {
        doc /* Confirmed appointments shall be transferred to the hospital information system. */
        subject connector : HisConnector;
        require constraint { connector.transfersConfirmedAppointments }
    }

    requirement <'R-006'> offerFreedSlot {
        doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
        subject waitingList : WaitingListManager;
        require constraint { waitingList.offersFreedSlots }
    }

    requirement <'R-007'> fastPageLoad {
        doc /* The booking pages should load quickly even at peak times. */
        subject portal : BookingPortal;
        attribute maxPageLoadTime : DurationValue = 2 [s];
        require constraint { portal.pageLoadTime <= maxPageLoadTime }
    }

    requirement <'R-008'> gdprCompliance {
        doc /* Patient data shall be processed in accordance with the GDPR. */
        subject protection : DataProtectionModule;
        require constraint { protection.gdprCompliant }
    }

    requirement <'R-009'> staffTwoFactorLogin {
        doc /* Staff users shall log in with two-factor authentication. */
        subject authentication : AuthenticationService;
        require constraint { authentication.twoFactorEnabled }
    }

    requirement <'R-010'> highAvailability {
        doc /* The system should be highly available. */
        subject platform : HostingPlatform;
        attribute minAvailability : Real = 99.9;
        require constraint { platform.availability >= minAvailability }
    }

    // ---------------- Satisfaction ----------------
    satisfy onlineAppointmentHandling by outpatientSchedulingSystem.appointmentManager;
    satisfy onlineAppointmentHandling by outpatientSchedulingSystem.portal;
    satisfy offerOnlyAvailableSlots by outpatientSchedulingSystem.engine;
    satisfy smsReminder by outpatientSchedulingSystem.reminderService;
    satisfy smsReminder by outpatientSchedulingSystem.engine;
    satisfy blockTimeSlots by outpatientSchedulingSystem.staffConsole;
    satisfy blockTimeSlots by outpatientSchedulingSystem.engine;
    satisfy transferToHis by outpatientSchedulingSystem.hisConnector;
    satisfy offerFreedSlot by outpatientSchedulingSystem.waitingList;
    satisfy fastPageLoad by outpatientSchedulingSystem.portal;
    satisfy fastPageLoad by outpatientSchedulingSystem.platform;
    satisfy gdprCompliance by outpatientSchedulingSystem.dataProtection;
    satisfy staffTwoFactorLogin by outpatientSchedulingSystem.authentication;
    satisfy highAvailability by outpatientSchedulingSystem.platform;

    // ---------------- Verification ----------------
    verification onlineAppointmentHandlingTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify onlineAppointmentHandling;
        }
    }

    verification availableSlotsTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify offerOnlyAvailableSlots;
        }
    }

    verification smsReminderTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify smsReminder;
        }
    }

    verification blockTimeSlotsTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify blockTimeSlots;
        }
    }

    verification hisTransferTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify transferToHis;
        }
    }

    verification waitingListOfferTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify offerFreedSlot;
        }
    }

    verification pageLoadPerformanceTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify fastPageLoad;
        }
    }

    verification gdprAuditTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify gdprCompliance;
        }
    }

    verification twoFactorLoginTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify staffTwoFactorLogin;
        }
    }

    verification availabilityTest {
        subject testSubject : OutpatientSchedulingSystem;
        objective {
            verify highAvailability;
        }
    }
}
```