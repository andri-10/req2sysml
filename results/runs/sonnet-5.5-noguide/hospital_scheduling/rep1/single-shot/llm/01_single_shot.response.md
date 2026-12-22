```sysml
package OutpatientSchedulingModel {
    import ScalarValues::*;

    // Requirement IDs are not given in the source, so R-001..R-010 follow document order.
    // Not modelled as requirements:
    //  - "Some clinics currently book by telephone only": context statement.
    //  - "The hospital wants to reduce no-shows": goal, addressed by the SMS reminder (R-003) and waiting-list reuse (R-006).

    // ---------- Basic types ----------
    item def AppointmentRecord;
    item def SmsMessage;
    item def SlotOffer;
    item def BookingRequest;
    item def StaffCredentials;

    // ---------- Ports ----------
    port def OnlineBookingPort {
        out item offers : SlotOffer;
        in item requests : BookingRequest;
    }
    port def StaffPort {
        in item credentials : StaffCredentials;
        in item blockRequests : BookingRequest;
    }
    port def HisPort {
        out item confirmedAppointments : AppointmentRecord;
    }
    port def SmsPort {
        out item reminders : SmsMessage;
    }

    // ---------- Domain parts ----------
    part def Clinic;
    part def Clinician;
    part def ExaminationRoom;
    part def Patient {
        port booking : ~OnlineBookingPort;
        port phone : ~SmsPort;
    }
    part def ClinicStaff {
        port staffAccess : ~StaffPort;
    }
    part def SmsGateway {
        port smsIn : ~SmsPort;
    }
    part def HospitalInformationSystem {
        doc /* External system holding patient records. */
        port hisIn : ~HisPort;
    }

    part def SchedulingSystem {
        attribute supportsOnlineBooking : Boolean = true;
        attribute supportsOnlineReschedule : Boolean = true;
        attribute supportsOnlineCancel : Boolean = true;
        attribute offersOnlyAvailableSlots : Boolean = true;
        attribute reminderLeadTimeHours : Real = 48;
        attribute supportsSlotBlocking : Boolean = true;
        attribute transfersConfirmedToHis : Boolean = true;
        attribute offersFreedSlotToWaitingList : Boolean = true;
        attribute pageLoadTimeP95Seconds : Real = 2.0;   // assumed target for "quickly"
        attribute gdprCompliant : Boolean = true;
        attribute staffTwoFactorRequired : Boolean = true;
        attribute availabilityPercent : Real = 99.9;     // assumed target for "highly available"

        port booking : OnlineBookingPort;
        port staffAccess : StaffPort;
        port his : HisPort;
        port sms : SmsPort;

        constraint reminderTiming { reminderLeadTimeHours == 48 }
        constraint slotOfferRule { offersOnlyAvailableSlots }
    }

    // ---------- Requirements ----------
    package Requirements {

        requirement <'R-001'> onlineBookingManagement {
            doc /* Patients shall be able to book, reschedule and cancel appointments online. */
            subject sys : SchedulingSystem;
            require constraint { sys.supportsOnlineBooking and sys.supportsOnlineReschedule and sys.supportsOnlineCancel }
        }
        requirement <'R-002'> offerOnlyAvailableSlots {
            doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
            subject sys : SchedulingSystem;
            require constraint { sys.offersOnlyAvailableSlots }
        }
        requirement <'R-003'> smsReminder {
            doc /* The system shall send an SMS reminder 48 hours before each appointment. */
            subject sys : SchedulingSystem;
            require constraint { sys.reminderLeadTimeHours == 48 }
        }
        requirement <'R-004'> blockTimeSlots {
            doc /* Clinic staff shall be able to block time slots for holidays and training. */
            subject sys : SchedulingSystem;
            require constraint { sys.supportsSlotBlocking }
        }
        requirement <'R-005'> transferToHis {
            doc /* Confirmed appointments shall be transferred to the hospital information system. */
            subject sys : SchedulingSystem;
            require constraint { sys.transfersConfirmedToHis }
        }
        requirement <'R-006'> offerFreedSlot {
            doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
            subject sys : SchedulingSystem;
            require constraint { sys.offersFreedSlotToWaitingList }
        }
        requirement <'R-007'> fastBookingPages {
            doc /* The booking pages should load quickly even at peak times.
                   Assumption: 95th percentile load time of at most 2 s at peak load. */
            subject sys : SchedulingSystem;
            require constraint { sys.pageLoadTimeP95Seconds <= 2.0 }
        }
        requirement <'R-008'> gdprCompliance {
            doc /* Patient data shall be processed in accordance with the GDPR. */
            subject sys : SchedulingSystem;
            require constraint { sys.gdprCompliant }
        }
        requirement <'R-009'> staffTwoFactor {
            doc /* Staff users shall log in with two-factor authentication. */
            subject sys : SchedulingSystem;
            require constraint { sys.staffTwoFactorRequired }
        }
        requirement <'R-010'> highAvailability {
            doc /* The system should be highly available.
                   Assumption: availability of at least 99.9 %. */
            subject sys : SchedulingSystem;
            require constraint { sys.availabilityPercent >= 99.9 }
        }
    }

    // ---------- System context ----------
    part def HospitalContext {
        part scheduler : SchedulingSystem;
        part his : HospitalInformationSystem;
        part smsGateway : SmsGateway;
        part patient : Patient;
        part staff : ClinicStaff;
        part clinics : Clinic[14];
        part clinicians : Clinician[1..*];
        part rooms : ExaminationRoom[1..*];

        connect scheduler.booking to patient.booking;
        connect scheduler.staffAccess to staff.staffAccess;
        connect scheduler.his to his.hisIn;
        connect scheduler.sms to smsGateway.smsIn;

        satisfy Requirements::onlineBookingManagement by scheduler;
        satisfy Requirements::offerOnlyAvailableSlots by scheduler;
        satisfy Requirements::smsReminder by scheduler;
        satisfy Requirements::blockTimeSlots by scheduler;
        satisfy Requirements::transferToHis by scheduler;
        satisfy Requirements::offerFreedSlot by scheduler;
        satisfy Requirements::fastBookingPages by scheduler;
        satisfy Requirements::gdprCompliance by scheduler;
        satisfy Requirements::staffTwoFactor by scheduler;
        satisfy Requirements::highAvailability by scheduler;
    }

    part hospitalContext : HospitalContext;

    // ---------- Verification cases ----------
    package Verification {

        verification def VerifyOnlineBookingManagement {
            doc /* Test: book, reschedule and cancel an appointment through the online interface. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::onlineBookingManagement; }
        }
        verification def VerifyOfferOnlyAvailableSlots {
            doc /* Test: with clinician or room unavailable, the slot must not be offered. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::offerOnlyAvailableSlots; }
        }
        verification def VerifySmsReminder {
            doc /* Test: confirm an appointment and check that an SMS is sent 48 h before it. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::smsReminder; }
        }
        verification def VerifyBlockTimeSlots {
            doc /* Test: staff block a slot for a holiday or training and the slot is no longer offered. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::blockTimeSlots; }
        }
        verification def VerifyTransferToHis {
            doc /* Test: a confirmed appointment appears in the HIS interface. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::transferToHis; }
        }
        verification def VerifyOfferFreedSlot {
            doc /* Test: cancel an appointment and check that waiting-list patients receive the offer. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::offerFreedSlot; }
        }
        verification def VerifyFastBookingPages {
            doc /* Load test: p95 page load time at most 2 s under peak load. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::fastBookingPages; }
        }
        verification def VerifyGdprCompliance {
            doc /* Review and audit: data protection impact assessment, consent, retention and access controls. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::gdprCompliance; }
        }
        verification def VerifyStaffTwoFactor {
            doc /* Test: staff login without a second factor is rejected. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::staffTwoFactor; }
        }
        verification def VerifyHighAvailability {
            doc /* Analysis and failover test: demonstrate at least 99.9 % availability. */
            subject sut : SchedulingSystem;
            objective { verify Requirements::highAvailability; }
        }
    }
}
```