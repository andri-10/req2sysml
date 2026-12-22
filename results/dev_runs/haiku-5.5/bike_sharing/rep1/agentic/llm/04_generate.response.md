```sysml
package BikeSharingSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def UnlockRequest;
    item def DockEvent;
    item def AvailabilityReport;
    item def PaymentRequest;
    item def PaymentResult;
    item def BikeLockCommand;
    item def ChargeSupply;

    // ---------------- Port and interface definitions ----------------
    port def UnlockRequestPort {
        out item unlockRequest : UnlockRequest;
    }
    port def DockEventPort {
        out item dockEvent : DockEvent;
    }
    port def AvailabilityPort {
        out item availabilityReport : AvailabilityReport;
    }
    port def PaymentPort {
        out item paymentRequest : PaymentRequest;
    }
    port def PspLinkPort {
        inout item pspRequest : PaymentRequest;
        inout item pspResult : PaymentResult;
    }
    port def BikeLinkPort {
        inout item bikeLockCommand : BikeLockCommand;
    }
    port def ChargingPort {
        out item chargeSupply : ChargeSupply;
    }

    interface def PspInterface {
        end pspEnd : PspLinkPort;
        end pspExtEnd : ~PspLinkPort;
    }

    // ---------------- Component part definitions ----------------
    part def CustomerApp {
        port unlockRequestOut : UnlockRequestPort;
        port availabilityIn : ~AvailabilityPort;
    }

    part def StationTerminal {
        port cardReadOut : UnlockRequestPort;
    }

    part def DockingStation {
        attribute releaseTimeLimit : DurationValue = 3 [s];
        attribute ingressProtection : String = "IP65";
        port unlockCmdIn : ~UnlockRequestPort;
        port dockEventOut : DockEventPort;
        port bikeLink : BikeLinkPort;
        port chargeOut : ChargingPort;
    }

    part def Ebike {
        attribute assistedRangeMin : LengthValue = 50 [km];
        attribute ingressProtection : String = "IP65";
        port bikeLink : ~BikeLinkPort;
        port chargeIn : ~ChargingPort;
    }

    part def RentalService {
        port unlockRequestIn : ~UnlockRequestPort;
        port unlockCmdOut : UnlockRequestPort;
        port dockEventIn : ~DockEventPort;
        port paymentOut : PaymentPort;
    }

    part def AvailabilityService {
        port dockEventIn : ~DockEventPort;
        port availabilityOut : AvailabilityPort;
    }

    part def PaymentAdapter {
        port paymentRequestIn : ~PaymentPort;
        port pspLink : PspLinkPort;
    }

    part def PaymentServiceProvider {
        port pspLink : ~PspLinkPort;
    }

    part def User;

    // ---------------- System part definition ----------------
    part def BikeSharingSystem {
        part customerApp : CustomerApp;
        part stationTerminal : StationTerminal;
        part dockingStation : DockingStation;
        part ebike : Ebike;
        part rentalService : RentalService;
        part availabilityService : AvailabilityService;
        part paymentAdapter : PaymentAdapter;

        connect customerApp.unlockRequestOut to rentalService.unlockRequestIn;
        connect stationTerminal.cardReadOut to rentalService.unlockRequestIn;
        connect rentalService.unlockCmdOut to dockingStation.unlockCmdIn;
        connect dockingStation.dockEventOut to rentalService.dockEventIn;
        connect dockingStation.dockEventOut to availabilityService.dockEventIn;
        connect availabilityService.availabilityOut to customerApp.availabilityIn;
        connect rentalService.paymentOut to paymentAdapter.paymentRequestIn;
        connect dockingStation.bikeLink to ebike.bikeLink;
        connect dockingStation.chargeOut to ebike.chargeIn;
    }

    // ---------------- Top-level usages ----------------
    part bikeSharingSystem : BikeSharingSystem;
    part user : User;
    part paymentServiceProvider : PaymentServiceProvider;

    interface pspChannel : PspInterface connect
        pspEnd ::> bikeSharingSystem.paymentAdapter.pspLink
        to pspExtEnd ::> paymentServiceProvider.pspLink;

    // ---------------- Requirements ----------------
    requirement <'BS-01'> unlockByAppOrCard {
        doc /* Users shall be able to unlock a bike with the app or with a contactless card at the station terminal. */
    }

    requirement <'BS-02'> rentalEndOnDocking {
        doc /* The system shall end a rental when the bike is locked into any docking point. */
    }

    requirement <'BS-03'> dockedBatteryCharging {
        doc /* Docking stations shall charge the battery of each docked e-bike. */
    }

    requirement <'BS-04'> realTimeAvailability {
        doc /* The app shall show the number of available bikes and free docks at each station in real time. */
    }

    requirement <'BS-05'> endOfRentalCharge {
        doc /* The system shall charge the user through the PSP at the end of each rental. */
    }

    requirement <'BS-06'> bikeReleaseTime {
        doc /* A bike shall be released within 3 seconds after a valid unlock request. */
        subject dockingStation : DockingStation;
        attribute maxReleaseTime : DurationValue = 3 [s];
        require constraint { dockingStation.releaseTimeLimit <= maxReleaseTime }
    }

    requirement <'BS-07'> assistedRange {
        doc /* A fully charged e-bike shall provide at least 50 km of assisted range. */
        subject ebike : Ebike;
        attribute minAssistedRange : LengthValue = 50 [km];
        require constraint { ebike.assistedRangeMin >= minAssistedRange }
    }

    requirement <'BS-08'> noCardDataStorage {
        doc /* Payment card data shall never be stored by the operator's systems. */
    }

    requirement <'BS-09'> ingressProtectionRating {
        doc /* Stations and bikes shall be weatherproof to IP65. */
        subject dockingStation : DockingStation;
        attribute requiredIngressRating : String = "IP65";
        require constraint { dockingStation.ingressProtection == requiredIngressRating }
    }

    // ---------------- Satisfaction ----------------
    satisfy unlockByAppOrCard by bikeSharingSystem.customerApp;
    satisfy unlockByAppOrCard by bikeSharingSystem.stationTerminal;
    satisfy unlockByAppOrCard by bikeSharingSystem.rentalService;

    satisfy rentalEndOnDocking by bikeSharingSystem.dockingStation;
    satisfy rentalEndOnDocking by bikeSharingSystem.rentalService;

    satisfy dockedBatteryCharging by bikeSharingSystem.dockingStation;

    satisfy realTimeAvailability by bikeSharingSystem.availabilityService;

    satisfy endOfRentalCharge by bikeSharingSystem.paymentAdapter;

    satisfy bikeReleaseTime by bikeSharingSystem.dockingStation;

    satisfy assistedRange by bikeSharingSystem.ebike;

    satisfy noCardDataStorage by bikeSharingSystem.paymentAdapter;

    satisfy ingressProtectionRating by bikeSharingSystem.dockingStation;
    satisfy ingressProtectionRating by bikeSharingSystem.ebike;

    // ---------------- Verification ----------------
    verification verifyUnlockViaAppAndCard {
        doc /* Method: test. Execute end-to-end unlock scenarios using the app and a contactless card at a station terminal, and confirm that valid requests release a bike and invalid requests do not. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify unlockByAppOrCard;
        }
    }

    verification verifyRentalEndOnDocking {
        doc /* Method: test. Lock a bike into each docking point type and confirm the rental ends and the end time is recorded. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify rentalEndOnDocking;
        }
    }

    verification verifyDockedBatteryCharging {
        doc /* Method: test. Dock discharged e-bikes and measure battery state of charge over time to confirm charging occurs. */
        subject testSubject : DockingStation;
        objective {
            verify dockedBatteryCharging;
        }
    }

    verification verifyRealTimeAvailability {
        doc /* Method: test. Change dock occupancy and confirm the app shows updated bike and free-dock counts within the real-time latency budget. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify realTimeAvailability;
        }
    }

    verification verifyEndOfRentalCharge {
        doc /* Method: demonstration. Complete rentals against the PSP sandbox and confirm one charge per rental is requested at rental end. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify endOfRentalCharge;
        }
    }

    verification verifyBikeReleaseTime {
        doc /* Method: test. Measure elapsed time from a valid unlock request to physical release over repeated trials and confirm it is at most 3 s. */
        subject testSubject : DockingStation;
        objective {
            verify bikeReleaseTime;
        }
    }

    verification verifyAssistedRange {
        doc /* Method: test. Run a fully charged e-bike under the standard assisted-range test cycle and confirm at least 50 km is achieved. */
        subject testSubject : Ebike;
        objective {
            verify assistedRange;
        }
    }

    verification verifyNoCardDataStorage {
        doc /* Method: inspection. Inspect the data model, persistence layer, logs, and PSP messages to confirm no card data is stored or transmitted through operator systems. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify noCardDataStorage;
        }
    }

    verification verifyIp65Rating {
        doc /* Method: test. Test sample stations and bikes against IEC 60529 IP65 dust and water jet procedures. */
        subject testSubject : BikeSharingSystem;
        objective {
            verify ingressProtectionRating;
        }
    }
}
```