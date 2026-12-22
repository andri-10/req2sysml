```sysml
package TruckFleetTelematics {

    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ---------- Basic types ----------
    attribute def Position {
        attribute latitude : Real;
        attribute longitude : Real;
    }
    attribute def TemperatureRange {
        attribute minTemp : Real;
        attribute maxTemp : Real;
    }
    attribute def TransportOrder;
    attribute def DeliveryConfirmation;
    attribute def DrivingRestTimes;
    attribute def TemperatureReading {
        attribute value : Real;
    }
    attribute def TelematicsRecord;

    // ---------- Port definitions ----------
    port def PositionPort { out item position : Position; }
    port def TemperaturePort { out item reading : TemperatureReading; }
    port def TachographPort { in item times : DrivingRestTimes; }
    port def OrderPort { in item order : TransportOrder; }
    port def BackendLinkPort {
        out item telemetry : TelematicsRecord;
        in item orders : TransportOrder;
    }
    port def DispatcherUIPort { out item mapView; out item alert; }
    port def TMSPort { out item confirmation : DeliveryConfirmation; }
    port def RestApiPort;

    // ---------- Part definitions ----------
    part def TelematicsUnit {
        attribute positionReportInterval : Real; // seconds
        attribute temperatureLogInterval : Real; // seconds
        attribute storageCapacityDays : Integer;
        attribute ignitionOn : Boolean;
        port positionOut : PositionPort;
        port tempOut : TemperaturePort;
        port tachoIn : TachographPort;
        port backendLink : BackendLinkPort;
        port orderOut : ~OrderPort;
    }
    part def CargoTemperatureSensor { port tempOut : TemperaturePort; }
    part def DigitalTachograph { port tachoOut : ~TachographPort; }
    part def InCabTablet { port orderIn : OrderPort; }
    part def GnssReceiver { port positionOut : PositionPort; }
    part def Truck {
        part telematicsUnit : TelematicsUnit;
        part tempSensor : CargoTemperatureSensor;
        part tachograph : DigitalTachograph;
        part tablet : InCabTablet;
        part gnss : GnssReceiver;
    }
    part def FleetBackend {
        attribute dataRetentionDays : Integer;
        port truckLink : ~BackendLinkPort;
        port dispatcherUI : DispatcherUIPort;
        port tmsOut : TMSPort;
        port restApi : RestApiPort;
    }
    part def LiveMapService;
    part def AlertService;
    part def AccessControlService;
    part def RestApiService;
    part def DispatcherConsole { port ui : ~DispatcherUIPort; }
    part def CustomerTMS { port tmsIn : ~TMSPort; }  // external
    part def ThirdPartyTMS { port api : ~RestApiPort; } // external
    part def FleetTelematicsSystem {
        part trucks : Truck[200];
        part backend : FleetBackend;
        part liveMap : LiveMapService;
        part alerts : AlertService;
        part accessControl : AccessControlService;
        part restApiService : RestApiService;
    }

    part fleetSystem : FleetTelematicsSystem {
        // internal connections
        connect trucks.telematicsUnit.backendLink to backend.truckLink;
    }
    part dispatcherConsole : DispatcherConsole;
    part customerTMS : CustomerTMS;
    part thirdPartyTMS : ThirdPartyTMS;

    connection dispatcherConn connect fleetSystem.backend.dispatcherUI to dispatcherConsole.ui;
    connection tmsConn connect fleetSystem.backend.tmsOut to customerTMS.tmsIn;
    connection thirdPartyConn connect fleetSystem.backend.restApi to thirdPartyTMS.api;

    // ---------- Requirements ----------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. */
        attribute reportInterval : Real = 60;
        require constraint { reportInterval <= 60 }
    }
    requirement <'FT-02'> temperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes. */
        attribute logInterval : Real = 120;
        require constraint { logInterval <= 120 }
    }
    requirement <'FT-03'> temperatureAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. */
    }
    requirement <'FT-04'> liveMap {
        doc /* Dispatchers shall see all trucks on a live map. */
    }
    requirement <'FT-05'> orderDelivery {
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
        attribute requiredDays : Integer = 30;
        require constraint { requiredDays >= 30 }
    }
    requirement <'FT-09'> locationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers. */
    }
    requirement <'FT-10'> restApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products. */
    }

    // ---------- Satisfaction ----------
    satisfy requirement positionReportingSat : positionReporting by fleetSystem.trucks.telematicsUnit;
    satisfy requirement temperatureLoggingSat : temperatureLogging by fleetSystem.trucks.telematicsUnit;
    satisfy requirement temperatureAlertSat : temperatureAlert by fleetSystem.alerts;
    satisfy requirement liveMapSat : liveMap by fleetSystem.liveMap;
    satisfy requirement orderDeliverySat : orderDelivery by fleetSystem.trucks.tablet;
    satisfy requirement tachographDownloadSat : tachographDownload by fleetSystem.trucks.telematicsUnit;
    satisfy requirement deliveryConfirmationSat : deliveryConfirmationForwarding by fleetSystem.backend;
    satisfy requirement offlineStorageSat : offlineStorage by fleetSystem.trucks.telematicsUnit;
    satisfy requirement locationPrivacySat : locationPrivacy by fleetSystem.accessControl;
    satisfy requirement restApiSat : restApi by fleetSystem.restApiService;

    // ---------- Verification ----------
    part def TestSystem;
    part testSystem : TestSystem;

    verification def VerificationCase_Base {
        subject sut : FleetTelematicsSystem;
        objective { doc /* Base verification case. */ }
    }

    verification def PositionReportingTest {
        subject sut : FleetTelematicsSystem;
        objective { verify positionReporting; }
    }
    verification def TemperatureLoggingTest {
        subject sut : FleetTelematicsSystem;
        objective { verify temperatureLogging; }
    }
    verification def TemperatureAlertTest {
        subject sut : FleetTelematicsSystem;
        objective { verify temperatureAlert; }
    }
    verification def LiveMapTest {
        subject sut : FleetTelematicsSystem;
        objective { verify liveMap; }
    }
    verification def OrderDeliveryTest {
        subject sut : FleetTelematicsSystem;
        objective { verify orderDelivery; }
    }
    verification def TachographDownloadTest {
        subject sut : FleetTelematicsSystem;
        objective { verify tachographDownload; }
    }
    verification def DeliveryConfirmationTest {
        subject sut : FleetTelematicsSystem;
        objective { verify deliveryConfirmationForwarding; }
    }
    verification def OfflineStorageTest {
        subject sut : FleetTelematicsSystem;
        objective { verify offlineStorage; }
    }
    verification def LocationPrivacyTest {
        subject sut : FleetTelematicsSystem;
        objective { verify locationPrivacy; }
    }
    verification def RestApiTest {
        subject sut : FleetTelematicsSystem;
        objective { verify restApi; }
    }
}
```