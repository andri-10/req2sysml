```sysml
package StationBasedEBikeSharingModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def UnlockRequest;
    item def BikeReleaseStatus;
    item def RentalEndEvent;
    item def ChargeRequest;
    item def ChargeResult;
    item def AvailabilityInfo;
    item def PaymentCardData;

    port def UnlockPort {
        in item request : UnlockRequest;
        out item status : BikeReleaseStatus;
    }
    port def RentalEndPort {
        out item endEvent : RentalEndEvent;
    }
    port def PspPort {
        out item chargeRequest : ChargeRequest;
        in item chargeResult : ChargeResult;
    }
    port def DockPort {
        in item endEvent : RentalEndEvent;
        out item availability : AvailabilityInfo;
    }
    port def ChargingPort {
        out item chargeStatus : BikeReleaseStatus;
    }
    port def AvailabilityPort {
        out item availability : AvailabilityInfo;
    }
    port def CardReaderPort {
        in item cardData : PaymentCardData;
    }

    interface def UnlockLink {
        end userEnd : UnlockPort;
        end systemEnd : ~UnlockPort;
    }
    interface def PspLink {
        end systemEnd : PspPort;
        end pspEnd : ~PspPort;
    }

    // ---------------- Structure ----------------
    part def EBike {
        attribute maxAssistedRange : LengthValue;
        attribute weatherProtectionRating : Real;
        port unlockIn : ~UnlockPort;
        port endOut : RentalEndPort;
    }

    part def DockingStation {
        attribute dockCount : Integer;
        attribute weatherProtectionRating : Real;
        port unlockTerminal : UnlockPort;
        port cardReader : CardReaderPort;
        port dockIn : ~RentalEndPort;
        port availabilityOut : AvailabilityPort;
        port chargingOut : ChargingPort;
    }

    part def MobileApp {
        port availabilityIn : ~AvailabilityPort;
        port unlockOut : ~UnlockPort;
    }

    part def PaymentServiceProvider {
        port pspIn : ~PspPort;
    }

    part def RentalSystem {
        part bike : EBike [500];
        part station : DockingStation [50];
        part app : MobileApp;
        part psp : PaymentServiceProvider;
        part rentalCore : RentalCore;

        interface unlockLink : UnlockLink connect
            userEnd ::> app.unlockOut to systemEnd ::> station.unlockTerminal;
        connect station.dockIn to rentalCore.endIn;
        connect station.availabilityOut to app.availabilityIn;
        connect rentalCore.pspOut to psp.pspIn;
    }

    part def RentalCore {
        port endIn : ~RentalEndPort;
        port pspOut : PspPort;
    }

    part rentalSystem : RentalSystem;

    // ---------------- Requirements ----------------
    requirement <'BS-01'> unlockByAppOrCard {
        doc /* Users shall be able to unlock a bike with the app or with a contactless card at the station terminal. */
    }

    requirement <'BS-02'> endRentalOnDock {
        doc /* The system shall end a rental when the bike is locked into any docking point. */
    }

    requirement <'BS-03'> chargeDockedBike {
        doc /* Docking stations shall charge the battery of each docked e-bike. */
    }

    requirement <'BS-04'> realTimeAvailability {
        doc /* The app shall show the number of available bikes and free docks at each station in real time. */
    }

    requirement <'BS-05'> chargeUserViaPsp {
        doc /* The system shall charge the user through the PSP at the end of each rental. */
    }

    requirement <'BS-06'> bikeReleaseTime {
        doc /* A bike shall be released within 3 seconds after a valid unlock request. */
        subject station : DockingStation;
        attribute maxReleaseTime : DurationValue = 3 [s];
        attribute measuredReleaseTime : DurationValue;
        require constraint { measuredReleaseTime <= maxReleaseTime }
    }

    requirement <'BS-07'> assistedRange {
        doc /* A fully charged e-bike shall provide at least 50 km of assisted range. */
        subject bike : EBike;
        attribute minAssistedRange : LengthValue = 50 [km];
        require constraint { bike.maxAssistedRange >= minAssistedRange }
    }

    requirement <'BS-08'> noCardDataStorage {
        doc /* Payment card data shall never be stored by the operator's systems. */
    }

    requirement <'BS-09'> weatherproofing {
        doc /* Stations and bikes shall be weatherproof to IP65. */
        subject station : DockingStation;
        attribute requiredIpRating : Real = 65;
        require constraint { station.weatherProtectionRating >= requiredIpRating }
    }

    // ---------------- Satisfaction ----------------
    satisfy unlockByAppOrCard by rentalSystem.app;
    satisfy unlockByAppOrCard by rentalSystem.station;
    satisfy endRentalOnDock by rentalSystem.station;
    satisfy endRentalOnDock by rentalSystem.bike;
    satisfy endRentalOnDock by rentalSystem.rentalCore;
    satisfy chargeDockedBike by rentalSystem.station;
    satisfy realTimeAvailability by rentalSystem.app;
    satisfy realTimeAvailability by rentalSystem.station;
    satisfy chargeUserViaPsp by rentalSystem.rentalCore;
    satisfy chargeUserViaPsp by rentalSystem.psp;
    satisfy bikeReleaseTime by rentalSystem.station;
    satisfy assistedRange by rentalSystem.bike;
    satisfy noCardDataStorage by rentalSystem.psp;
    satisfy weatherproofing by rentalSystem.station;
    satisfy weatherproofing by rentalSystem.bike;

    // ---------------- Verification ----------------
    verification unlockVerification {
        subject testSubject : RentalSystem;
        objective {
            verify unlockByAppOrCard;
            verify bikeReleaseTime;
        }
    }

    verification rentalEndVerification {
        subject testSubject : RentalSystem;
        objective {
            verify endRentalOnDock;
            verify chargeUserViaPsp;
        }
    }

    verification availabilityAndChargingVerification {
        subject testSubject : RentalSystem;
        objective {
            verify chargeDockedBike;
            verify realTimeAvailability;
            verify noCardDataStorage;
        }
    }

    verification fleetPropertiesVerification {
        subject testSubject : RentalSystem;
        objective {
            verify assistedRange;
            verify weatherproofing;
        }
    }
}
```