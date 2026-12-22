```sysml
package TruckFleetTelematicsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def PositionReport;
    item def TemperatureSample;
    item def TemperatureAlert;
    item def TransportOrder;
    item def TachographRecord;
    item def DeliveryConfirmation;
    item def ApiRequest;

    // ---------------- Ports ----------------
    port def ReportPort {
        out item position : PositionReport;
    }
    port def TelemetryPort {
        out item sample : TemperatureSample;
    }
    port def AlertPort {
        out item alert : TemperatureAlert;
    }
    port def OrderPort {
        out item order : TransportOrder;
    }
    port def TachoPort {
        out item record : TachographRecord;
    }
    port def ConfirmationPort {
        out item confirmation : DeliveryConfirmation;
    }
    port def ApiPort {
        out item request : ApiRequest;
    }

    // ---------------- Structure ----------------
    part def TelematicsUnit {
        port positionOut : ReportPort;
        port temperatureOut : TelemetryPort;
        port tachoIn : ~TachoPort;
        attribute reportInterval : DurationValue = 60 [s];
        attribute logInterval : DurationValue = 120 [s];
        attribute offlineStorage : DurationValue = 2592000 [s];
    }

    part def TachographInterface {
        port tachoOut : TachoPort;
    }

    part def TabletDevice {
        port orderIn : ~OrderPort;
        port confirmationOut : ConfirmationPort;
    }

    part def TruckPlatform {
        part unit : TelematicsUnit;
        part tachograph : TachographInterface;
        part tablet : TabletDevice;

        connect tachograph.tachoOut to unit.tachoIn;
    }

    part def FleetBackend {
        port positionIn : ~ReportPort;
        port temperatureIn : ~TelemetryPort;
        port alertOut : AlertPort;
        port mapOut : ReportPort;
        port orderOut : OrderPort;
        port confirmationIn : ~ConfirmationPort;
        port tmsOut : ConfirmationPort;
        port apiIn : ~ApiPort;
    }

    part def DispatcherConsole {
        port alertIn : ~AlertPort;
        port mapIn : ~ReportPort;
    }

    part def CustomerTms {
        port confirmationIn : ~ConfirmationPort;
        port apiOut : ApiPort;
    }

    part def TruckFleetTelematicsSystem {
        attribute fleetSize : Integer = 200;

        part truck : TruckPlatform;
        part backend : FleetBackend;
        part dispatcherConsole : DispatcherConsole;
        part customerTms : CustomerTms;

        connect truck.unit.positionOut to backend.positionIn;
        connect truck.unit.temperatureOut to backend.temperatureIn;
        connect backend.orderOut to truck.tablet.orderIn;
        connect truck.tablet.confirmationOut to backend.confirmationIn;
        connect backend.tmsOut to customerTms.confirmationIn;
        connect customerTms.apiOut to backend.apiIn;
        connect backend.alertOut to dispatcherConsole.alertIn;
        connect backend.mapOut to dispatcherConsole.mapIn;
    }

    part truckFleet : TruckFleetTelematicsSystem;

    // ---------------- Requirements ----------------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. */
        subject unit : TelematicsUnit;
        attribute maxReportInterval : DurationValue = 60 [s];
        require constraint { unit.reportInterval <= maxReportInterval }
    }

    requirement <'FT-02'> temperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes. */
        subject unit : TelematicsUnit;
        attribute maxLogInterval : DurationValue = 120 [s];
        require constraint { unit.logInterval <= maxLogInterval }
    }

    requirement <'FT-03'> cargoTemperatureAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. */
    }

    requirement <'FT-04'> dispatcherLiveMap {
        doc /* Dispatchers shall see all trucks on a live map. */
    }

    requirement <'FT-05'> driverOrderReceipt {
        doc /* Drivers shall receive new transport orders on the in-cab tablet. */
    }

    requirement <'FT-06'> tachographDownload {
        doc /* The system shall download driving and rest times from the digital tachograph. */
    }

    requirement <'FT-07'> deliveryConfirmationForwarding {
        doc /* Delivery confirmations shall be forwarded to the customer TMS. */
    }

    requirement <'FT-08'> offlineDataStorage {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage. */
        subject unit : TelematicsUnit;
        attribute minOfflineStorage : DurationValue = 2592000 [s];
        require constraint { unit.offlineStorage >= minOfflineStorage }
    }

    requirement <'FT-09'> driverLocationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers. */
    }

    requirement <'FT-10'> restApiIntegration {
        doc /* The backend shall provide a REST API for integration with third-party TMS products. */
    }

    // ---------------- Satisfaction ----------------
    satisfy positionReporting by truckFleet.truck.unit;
    satisfy temperatureLogging by truckFleet.truck.unit;
    satisfy cargoTemperatureAlert by truckFleet.backend;
    satisfy cargoTemperatureAlert by truckFleet.dispatcherConsole;
    satisfy dispatcherLiveMap by truckFleet.dispatcherConsole;
    satisfy driverOrderReceipt by truckFleet.truck.tablet;
    satisfy driverOrderReceipt by truckFleet.backend;
    satisfy tachographDownload by truckFleet.truck.tachograph;
    satisfy deliveryConfirmationForwarding by truckFleet.backend;
    satisfy offlineDataStorage by truckFleet.truck.unit;
    satisfy driverLocationPrivacy by truckFleet.backend;
    satisfy restApiIntegration by truckFleet.backend;

    // ---------------- Verification ----------------
    verification verifyPositionReporting {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify positionReporting;
        }
    }

    verification verifyTemperatureLogging {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify temperatureLogging;
        }
    }

    verification verifyCargoTemperatureAlert {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify cargoTemperatureAlert;
        }
    }

    verification verifyDispatcherLiveMap {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify dispatcherLiveMap;
        }
    }

    verification verifyDriverOrderReceipt {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify driverOrderReceipt;
        }
    }

    verification verifyTachographDownload {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify tachographDownload;
        }
    }

    verification verifyDeliveryConfirmationForwarding {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify deliveryConfirmationForwarding;
        }
    }

    verification verifyOfflineDataStorage {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify offlineDataStorage;
        }
    }

    verification verifyDriverLocationPrivacy {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify driverLocationPrivacy;
        }
    }

    verification verifyRestApiIntegration {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify restApiIntegration;
        }
    }
}
```