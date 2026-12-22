```sysml
package TruckFleetTelematicsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def PositionReport;
    item def TemperatureRecord;
    item def TemperatureAlert;
    item def TransportOrder;
    item def TachographData;
    item def DeliveryConfirmation;
    item def MapData;
    item def ApiRequest;

    // ---------------- Ports ----------------
    port def PositionPort {
        out item position : PositionReport;
    }
    port def TemperaturePort {
        out item record : TemperatureRecord;
    }
    port def AlertPort {
        out item alert : TemperatureAlert;
    }
    port def OrderPort {
        out item order : TransportOrder;
    }
    port def TachographPort {
        out item data : TachographData;
    }
    port def DeliveryPort {
        out item confirmation : DeliveryConfirmation;
    }
    port def MapPort {
        out item map : MapData;
    }
    port def ApiPort {
        in item request : ApiRequest;
    }

    // ---------------- Structure ----------------
    part def TelematicsUnit {
        port positionOut : PositionPort;
        port temperatureOut : TemperaturePort;
        port tachographIn : ~TachographPort;
        port orderIn : ~OrderPort;
        attribute positionReportInterval : DurationValue;
        attribute temperatureLogInterval : DurationValue;
        attribute offlineStorageDays : Real;
        attribute ignitionOn : Boolean;
    }
    part def CargoTemperatureSensor {
        port temperatureOut : TemperaturePort;
    }
    part def DigitalTachograph {
        port tachographOut : TachographPort;
    }
    part def InCabTablet {
        port orderIn : ~OrderPort;
    }
    part def FleetBackend {
        port positionIn : ~PositionPort;
        port temperatureIn : ~TemperaturePort;
        port alertOut : AlertPort;
        port orderOut : OrderPort;
        port mapOut : MapPort;
        port deliveryOut : DeliveryPort;
        port apiPort : ApiPort;
        attribute alertEnabled : Boolean;
        attribute offHoursLocationVisible : Boolean;
        attribute fleetSize : Integer;
    }
    part def DispatcherConsole {
        port alertIn : ~AlertPort;
        port mapIn : ~MapPort;
    }
    part def ExternalTMS {
        port deliveryIn : ~DeliveryPort;
        port apiOut : ~ApiPort;
    }
    part def TruckFleetTelematicsSystem {
        part telematicsUnit : TelematicsUnit;
        part temperatureSensor : CargoTemperatureSensor;
        part tachograph : DigitalTachograph;
        part tablet : InCabTablet;
        part backend : FleetBackend;
        part dispatcherConsole : DispatcherConsole;
        part tms : ExternalTMS;

        connect telematicsUnit.positionOut to backend.positionIn;
        connect telematicsUnit.temperatureOut to backend.temperatureIn;
        connect tachograph.tachographOut to telematicsUnit.tachographIn;
        connect backend.orderOut to tablet.orderIn;
        connect backend.alertOut to dispatcherConsole.alertIn;
        connect backend.mapOut to dispatcherConsole.mapIn;
        connect backend.deliveryOut to tms.deliveryIn;
        connect backend.apiPort to tms.apiOut;
    }

    part truckFleetTelematicsSystem : TruckFleetTelematicsSystem;

    // ---------------- Requirements ----------------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. */
        subject unit : TelematicsUnit;
        attribute maxInterval : DurationValue = 60 [s];
        require constraint { unit.positionReportInterval <= maxInterval }
    }

    requirement <'FT-02'> cargoTemperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes. */
        subject unit : TelematicsUnit;
        attribute maxInterval : DurationValue = 2 [min];
        require constraint { unit.temperatureLogInterval <= maxInterval }
    }

    requirement <'FT-03'> temperatureRangeAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. */
    }

    requirement <'FT-04'> liveMap {
        doc /* Dispatchers shall see all trucks on a live map. */
    }

    requirement <'FT-05'> transportOrderDelivery {
        doc /* Drivers shall receive new transport orders on the in-cab tablet. */
    }

    requirement <'FT-06'> tachographDownload {
        doc /* The system shall download driving and rest times from the digital tachograph. */
    }

    requirement <'FT-07'> deliveryConfirmationForwarding {
        doc /* Delivery confirmations shall be forwarded to the customer TMS. */
    }

    requirement <'FT-08'> offlineStorage {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage. */
        subject unit : TelematicsUnit;
        attribute minStorageDays : Real = 30;
        require constraint { unit.offlineStorageDays >= minStorageDays }
    }

    requirement <'FT-09'> offHoursPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers. */
        subject backendSubject : FleetBackend;
        require constraint { backendSubject.offHoursLocationVisible == false }
    }

    requirement <'FT-10'> restApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products. */
    }

    // ---------------- Satisfaction ----------------
    satisfy positionReporting by truckFleetTelematicsSystem.telematicsUnit;
    satisfy positionReporting by truckFleetTelematicsSystem.backend;
    satisfy cargoTemperatureLogging by truckFleetTelematicsSystem.telematicsUnit;
    satisfy cargoTemperatureLogging by truckFleetTelematicsSystem.temperatureSensor;
    satisfy temperatureRangeAlert by truckFleetTelematicsSystem.backend;
    satisfy temperatureRangeAlert by truckFleetTelematicsSystem.dispatcherConsole;
    satisfy liveMap by truckFleetTelematicsSystem.backend;
    satisfy liveMap by truckFleetTelematicsSystem.dispatcherConsole;
    satisfy transportOrderDelivery by truckFleetTelematicsSystem.backend;
    satisfy transportOrderDelivery by truckFleetTelematicsSystem.tablet;
    satisfy tachographDownload by truckFleetTelematicsSystem.tachograph;
    satisfy tachographDownload by truckFleetTelematicsSystem.telematicsUnit;
    satisfy deliveryConfirmationForwarding by truckFleetTelematicsSystem.backend;
    satisfy deliveryConfirmationForwarding by truckFleetTelematicsSystem.tms;
    satisfy offlineStorage by truckFleetTelematicsSystem.telematicsUnit;
    satisfy offHoursPrivacy by truckFleetTelematicsSystem.backend;
    satisfy restApi by truckFleetTelematicsSystem.backend;

    // ---------------- Verification ----------------
    verification positionReportingTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify positionReporting;
        }
    }

    verification temperatureLoggingTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify cargoTemperatureLogging;
        }
    }

    verification temperatureAlertTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify temperatureRangeAlert;
        }
    }

    verification liveMapTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify liveMap;
        }
    }

    verification transportOrderTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify transportOrderDelivery;
        }
    }

    verification tachographDownloadTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify tachographDownload;
        }
    }

    verification deliveryForwardingTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify deliveryConfirmationForwarding;
        }
    }

    verification offlineStorageTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify offlineStorage;
        }
    }

    verification offHoursPrivacyTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify offHoursPrivacy;
        }
    }

    verification restApiTest {
        subject testSubject : TruckFleetTelematicsSystem;
        objective {
            verify restApi;
        }
    }
}
```