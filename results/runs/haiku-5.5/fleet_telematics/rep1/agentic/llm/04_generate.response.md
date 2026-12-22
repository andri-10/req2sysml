```sysml
package FleetTelematicsSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def PositionReport;
    item def TemperatureSample;
    item def DrivingRestRecord;
    item def TruckPosition;
    item def DispatcherAlert;
    item def TransportOrder;
    item def DeliveryConfirmation;
    item def ApiRequest;

    // ---------------- Ports ----------------
    port def PositionReportPort {
        out item position : PositionReport;
    }
    port def TemperaturePort {
        out item sample : TemperatureSample;
    }
    port def TachographPort {
        out item record : DrivingRestRecord;
    }
    port def TruckPositionPort {
        out item truckPosition : TruckPosition;
    }
    port def AlertPort {
        out item alert : DispatcherAlert;
    }
    port def OrderPort {
        out item transportOrder : TransportOrder;
    }
    port def DeliveryConfirmationPort {
        out item confirmation : DeliveryConfirmation;
    }
    port def ApiPort {
        out item request : ApiRequest;
    }

    // ---------------- Component part definitions ----------------
    part def TelematicsUnit {
        port positionOut : PositionReportPort;
        port temperatureOut : TemperaturePort;
        port tachographIn : ~TachographPort;

        // FT-01: 60 s position reporting interval
        attribute positionReportingInterval : DurationValue = 60 [s];
        // FT-02: 2 minute cargo temperature logging interval
        attribute cargoLoggingInterval : DurationValue = 2 [min];
        // FT-08: 30 days expressed as 720 h (day unit not predefined)
        attribute offlineStorageLimit : DurationValue = 720 [h];
    }

    part def FleetTrackingService {
        port positionIn : ~PositionReportPort;
        port truckPositionOut : TruckPositionPort;
    }

    part def CargoAlertService {
        port temperatureIn : ~TemperaturePort;
        port alertOut : AlertPort;
    }

    part def OrderDispatchService {
        port orderOut : OrderPort;
    }

    part def TmsIntegrationAdapter {
        port confirmationIn : ~DeliveryConfirmationPort;
        port tmsOut : DeliveryConfirmationPort;
    }

    part def FleetApiGateway {
        port apiIn : ~ApiPort;
    }

    part def DispatcherInterface {
        port alertIn : ~AlertPort;
        port mapIn : ~TruckPositionPort;
    }

    // ---------------- External part definitions ----------------
    part def DriverTablet {
        port orderIn : ~OrderPort;
        port confirmationOut : DeliveryConfirmationPort;
    }

    part def DigitalTachograph {
        port tachoOut : TachographPort;
    }

    part def CustomerTms {
        port confirmationIn : ~DeliveryConfirmationPort;
    }

    part def ThirdPartyTms {
        port apiOut : ApiPort;
    }

    // ---------------- System structure ----------------
    part def FleetTelematicsSystem {
        // Internal components
        part telematicsUnit : TelematicsUnit;
        part fleetTrackingService : FleetTrackingService;
        part cargoAlertService : CargoAlertService;
        part orderDispatchService : OrderDispatchService;
        part tmsIntegrationAdapter : TmsIntegrationAdapter;
        part fleetApiGateway : FleetApiGateway;
        part dispatcherInterface : DispatcherInterface;

        // External components (outside system boundary)
        part driverTablet : DriverTablet;
        part digitalTachograph : DigitalTachograph;
        part customerTms : CustomerTms;
        part thirdPartyTms : ThirdPartyTms;

        // Connections
        connect telematicsUnit.positionOut to fleetTrackingService.positionIn;
        connect telematicsUnit.temperatureOut to cargoAlertService.temperatureIn;
        connect digitalTachograph.tachoOut to telematicsUnit.tachographIn;
        connect orderDispatchService.orderOut to driverTablet.orderIn;
        connect driverTablet.confirmationOut to tmsIntegrationAdapter.confirmationIn;
        connect tmsIntegrationAdapter.tmsOut to customerTms.confirmationIn;
        connect cargoAlertService.alertOut to dispatcherInterface.alertIn;
        connect fleetTrackingService.truckPositionOut to dispatcherInterface.mapIn;
        connect thirdPartyTms.apiOut to fleetApiGateway.apiIn;
    }

    part fleetTelematicsSystem : FleetTelematicsSystem;

    // ---------------- Requirements ----------------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
        subject unit : TelematicsUnit;
        attribute reportingInterval : DurationValue = 60 [s];
        require constraint { unit.positionReportingInterval == reportingInterval }
    }

    requirement <'FT-02'> cargoTemperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
        subject unit : TelematicsUnit;
        attribute loggingInterval : DurationValue = 2 [min];
        require constraint { unit.cargoLoggingInterval == loggingInterval }
    }

    requirement <'FT-03'> cargoTemperatureAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
    }

    requirement <'FT-04'> dispatcherLiveMap {
        doc /* Dispatchers shall see all trucks on a live map (FT-04). */
    }

    requirement <'FT-05'> transportOrderDelivery {
        doc /* Drivers shall receive new transport orders on the in-cab tablet (FT-05). */
    }

    requirement <'FT-06'> tachographDownload {
        doc /* The system shall download driving and rest times from the digital tachograph (FT-06). */
    }

    requirement <'FT-07'> deliveryConfirmationForwarding {
        doc /* Delivery confirmations shall be forwarded to the customer TMS (FT-07). */
    }

    requirement <'FT-08'> offlineDataStorage {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). */
        subject unit : TelematicsUnit;
        attribute maxRetention : DurationValue = 720 [h];
        require constraint { unit.offlineStorageLimit <= maxRetention }
    }

    requirement <'FT-09'> workingHoursLocationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
    }

    requirement <'FT-10'> thirdPartyRestApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
    }

    // ---------------- Satisfaction ----------------
    satisfy positionReporting by fleetTelematicsSystem.telematicsUnit;
    satisfy cargoTemperatureLogging by fleetTelematicsSystem.telematicsUnit;
    satisfy cargoTemperatureAlert by fleetTelematicsSystem.cargoAlertService;
    satisfy dispatcherLiveMap by fleetTelematicsSystem.dispatcherInterface;
    satisfy transportOrderDelivery by fleetTelematicsSystem.orderDispatchService;
    satisfy tachographDownload by fleetTelematicsSystem.telematicsUnit;
    satisfy deliveryConfirmationForwarding by fleetTelematicsSystem.tmsIntegrationAdapter;
    satisfy offlineDataStorage by fleetTelematicsSystem.telematicsUnit;
    satisfy workingHoursLocationPrivacy by fleetTelematicsSystem.fleetTrackingService;
    satisfy thirdPartyRestApi by fleetTelematicsSystem.fleetApiGateway;

    // ---------------- Verification ----------------
    verification verifyPositionReportingInterval {
        doc /* Run the unit with ignition on for at least 30 minutes against a backend stub and check 60 s intervals. Confirm no reports with ignition off. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify positionReporting;
        }
    }

    verification verifyTemperatureLoggingInterval {
        doc /* Run the unit with a temperature sensor simulator for at least one hour and confirm log entries every 2 minutes. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify cargoTemperatureLogging;
        }
    }

    verification verifyTemperatureExcursionAlert {
        doc /* Inject temperature samples inside and outside a shipment range and confirm alerts reach the dispatcher only when the range is left. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify cargoTemperatureAlert;
        }
    }

    verification verifyDispatcherLiveMap {
        doc /* With simulated trucks reporting, show that the dispatcher map displays every active truck. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify dispatcherLiveMap;
        }
    }

    verification verifyTransportOrderDelivery {
        doc /* Create a transport order for a truck and confirm it appears on the driver tablet and is acknowledged by the backend. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify transportOrderDelivery;
        }
    }

    verification verifyTachographDownload {
        doc /* Connect the unit to a tachograph simulator with known records and confirm the downloaded data matches the source. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify tachographDownload;
        }
    }

    verification verifyDeliveryConfirmationForwarding {
        doc /* Submit a delivery confirmation from the driver tablet and confirm it arrives at the customer TMS stub with correct content. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify deliveryConfirmationForwarding;
        }
    }

    verification verifyOfflineDataStorage {
        doc /* Disable network coverage on the unit for 30 days of simulated time, restore it, and confirm all buffered data is delivered without loss. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify offlineDataStorage;
        }
    }

    verification verifyWorkingHoursLocationPrivacy {
        doc /* Generate position data outside configured working hours and confirm dispatcher-facing interfaces and API responses do not expose it. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify workingHoursLocationPrivacy;
        }
    }

    verification verifyThirdPartyRestApi {
        doc /* Execute the documented REST endpoints from a sample third-party TMS client and check responses against the published API specification. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify thirdPartyRestApi;
        }
    }
}
```