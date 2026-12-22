```sysml
package FleetTelematicsSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def PositionReport;
    item def TemperatureLogRecord;
    item def TachographRecord;
    item def TemperatureSample;
    item def PositionFix;
    item def IgnitionState;
    item def TransportOrder;
    item def DeliveryConfirmation;
    item def VisiblePosition;
    item def TemperatureAlert;

    // ---------------- Ports ----------------
    port def TruckBackendPort {
        out item positionReport : PositionReport;
        out item temperatureLogRecord : TemperatureLogRecord;
        out item tachographRecord : TachographRecord;
    }
    port def TabletBackendPort {
        in item transportOrder : TransportOrder;
        out item deliveryConfirmation : DeliveryConfirmation;
    }
    port def DispatcherPort {
        out item visiblePosition : VisiblePosition;
        out item temperatureAlert : TemperatureAlert;
    }
    port def TmsRestPort {
        out item transportOrder : TransportOrder;
        in item deliveryConfirmation : DeliveryConfirmation;
    }
    port def TachographDataPort {
        out item tachographRecord : TachographRecord;
    }
    port def TemperatureSensorPort {
        out item temperatureSample : TemperatureSample;
    }
    port def PositionInputPort {
        out item positionFix : PositionFix;
    }
    port def IgnitionSignalPort {
        out item ignitionState : IgnitionState;
    }

    // ---------------- Interfaces ----------------
    interface def TruckBackendInterface {
        end truckEnd : TruckBackendPort;
        end backendEnd : ~TruckBackendPort;
    }
    interface def TabletBackendInterface {
        end tabletEnd : ~TabletBackendPort;
        end backendEnd : TabletBackendPort;
    }
    interface def DispatcherInterface {
        end backendEnd : DispatcherPort;
        end consoleEnd : ~DispatcherPort;
    }
    interface def TmsRestInterface {
        end backendEnd : TmsRestPort;
        end clientEnd : ~TmsRestPort;
    }
    interface def TachographInterface {
        end sourceEnd : TachographDataPort;
        end sinkEnd : ~TachographDataPort;
    }
    interface def TemperatureSensorInterface {
        end sourceEnd : TemperatureSensorPort;
        end sinkEnd : ~TemperatureSensorPort;
    }
    interface def PositionInterface {
        end sourceEnd : PositionInputPort;
        end sinkEnd : ~PositionInputPort;
    }
    interface def IgnitionInterface {
        end sourceEnd : IgnitionSignalPort;
        end sinkEnd : ~IgnitionSignalPort;
    }

    // ---------------- Part definitions ----------------
    part def TelematicsUnit {
        port backendLink : TruckBackendPort;
        port tachographPort : ~TachographDataPort;
        port temperaturePort : ~TemperatureSensorPort;
        port positionPort : ~PositionInputPort;
        port ignitionPort : ~IgnitionSignalPort;
        attribute positionReportInterval : DurationValue = 60 [s];
        attribute temperatureLogInterval : DurationValue = 2 [min];
        attribute offlineStorageDuration : DurationValue = 720 [h];
    }
    part def InCabTablet {
        port backendLink : ~TabletBackendPort;
    }
    part def TelemetryIngestService;
    part def TemperatureAlertService;
    part def LocationPrivacyFilter;
    part def OrderDispatchService;
    part def TmsIntegrationApi;
    part def FleetBackend {
        port truckLink : ~TruckBackendPort;
        port tabletLink : TabletBackendPort;
        port dispatcherLink : DispatcherPort;
        port tmsApi : TmsRestPort;
        part telemetryIngestService : TelemetryIngestService;
        part temperatureAlertService : TemperatureAlertService;
        part locationPrivacyFilter : LocationPrivacyFilter;
        part orderDispatchService : OrderDispatchService;
        part tmsIntegrationApi : TmsIntegrationApi;
    }
    part def DispatcherConsole {
        port backendLink : ~DispatcherPort;
    }
    part def DigitalTachograph {
        port dataOut : TachographDataPort;
    }
    part def CargoTemperatureSensor {
        port sampleOut : TemperatureSensorPort;
    }
    part def PositionSource {
        port fixOut : PositionInputPort;
        port ignitionOut : IgnitionSignalPort;
    }
    part def CustomerTms {
        port apiClient : ~TmsRestPort;
    }

    part def FleetTelematicsSystem {
        part telematicsUnit : TelematicsUnit;
        part inCabTablet : InCabTablet;
        part fleetBackend : FleetBackend;
        part dispatcherConsole : DispatcherConsole;
        part digitalTachograph : DigitalTachograph;
        part cargoTemperatureSensor : CargoTemperatureSensor;
        part positionSource : PositionSource;
        part customerTms : CustomerTms;

        interface truckToBackend : TruckBackendInterface connect
            truckEnd ::> telematicsUnit.backendLink to backendEnd ::> fleetBackend.truckLink;
        interface tabletToBackend : TabletBackendInterface connect
            tabletEnd ::> inCabTablet.backendLink to backendEnd ::> fleetBackend.tabletLink;
        interface backendToDispatcher : DispatcherInterface connect
            backendEnd ::> fleetBackend.dispatcherLink to consoleEnd ::> dispatcherConsole.backendLink;
        interface backendToTms : TmsRestInterface connect
            backendEnd ::> fleetBackend.tmsApi to clientEnd ::> customerTms.apiClient;
        interface tachographToTelematics : TachographInterface connect
            sourceEnd ::> digitalTachograph.dataOut to sinkEnd ::> telematicsUnit.tachographPort;
        interface sensorToTelematics : TemperatureSensorInterface connect
            sourceEnd ::> cargoTemperatureSensor.sampleOut to sinkEnd ::> telematicsUnit.temperaturePort;
        interface positionToTelematics : PositionInterface connect
            sourceEnd ::> positionSource.fixOut to sinkEnd ::> telematicsUnit.positionPort;
        interface ignitionToTelematics : IgnitionInterface connect
            sourceEnd ::> positionSource.ignitionOut to sinkEnd ::> telematicsUnit.ignitionPort;
    }

    part fleetTelematicsSystem : FleetTelematicsSystem;

    // ---------------- Requirements ----------------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
        subject telematics : TelematicsUnit;
        attribute positionIntervalLimit : DurationValue = 60 [s];
        require constraint { telematics.positionReportInterval == positionIntervalLimit }
    }

    requirement <'FT-02'> cargoTemperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
        subject telematics : TelematicsUnit;
        attribute temperatureIntervalLimit : DurationValue = 2 [min];
        require constraint { telematics.temperatureLogInterval == temperatureIntervalLimit }
    }

    requirement <'FT-03'> temperatureRangeAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
    }

    requirement <'FT-04'> liveMapDisplay {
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
        subject telematics : TelematicsUnit;
        attribute storageDurationLimit : DurationValue = 720 [h];
        require constraint { telematics.offlineStorageDuration <= storageDurationLimit }
    }

    requirement <'FT-09'> driverLocationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
    }

    requirement <'FT-10'> restApiIntegration {
        doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
    }

    // ---------------- Satisfaction ----------------
    satisfy positionReporting by fleetTelematicsSystem.telematicsUnit;
    satisfy cargoTemperatureLogging by fleetTelematicsSystem.telematicsUnit;
    satisfy temperatureRangeAlert by fleetTelematicsSystem.fleetBackend.temperatureAlertService;
    satisfy liveMapDisplay by fleetTelematicsSystem.dispatcherConsole;
    satisfy transportOrderDelivery by fleetTelematicsSystem.fleetBackend.orderDispatchService;
    satisfy transportOrderDelivery by fleetTelematicsSystem.inCabTablet;
    satisfy tachographDownload by fleetTelematicsSystem.telematicsUnit;
    satisfy deliveryConfirmationForwarding by fleetTelematicsSystem.fleetBackend.tmsIntegrationApi;
    satisfy offlineDataStorage by fleetTelematicsSystem.telematicsUnit;
    satisfy driverLocationPrivacy by fleetTelematicsSystem.fleetBackend.locationPrivacyFilter;
    satisfy restApiIntegration by fleetTelematicsSystem.fleetBackend.tmsIntegrationApi;

    // ---------------- Verification ----------------
    verification positionIntervalTest {
        doc /* With ignition on, measure the interval between position reports at the backend; expect 60 s. Verify no reports with ignition off. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify positionReporting;
        }
    }

    verification temperatureLogIntervalTest {
        doc /* Check timestamps of logged cargo temperature records for 2-minute spacing. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify cargoTemperatureLogging;
        }
    }

    verification temperatureAlertTest {
        doc /* Inject temperature values inside and outside the shipment range and verify that the dispatcher receives an alert only when outside. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify temperatureRangeAlert;
        }
    }

    verification liveMapDemonstration {
        doc /* Demonstrate that all active trucks appear on the live map and update. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify liveMapDisplay;
        }
    }

    verification orderDeliveryTest {
        doc /* Create a transport order and verify it appears on the target tablet. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify transportOrderDelivery;
        }
    }

    verification tachographDownloadTest {
        doc /* Connect to a tachograph (or simulator) and verify that driving and rest times are downloaded and reach the backend. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify tachographDownload;
        }
    }

    verification deliveryForwardingTest {
        doc /* Submit a delivery confirmation and verify that it is received by a customer TMS test endpoint. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify deliveryConfirmationForwarding;
        }
    }

    verification offlineBufferTest {
        doc /* Simulate loss of coverage for 30 days and verify that no data is lost and that it is uploaded on reconnection. Complement with a storage-sizing analysis. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify offlineDataStorage;
        }
    }

    verification privacyFilterTest {
        doc /* Record positions inside and outside working hours and verify that only in-hours positions are visible to dispatchers. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify driverLocationPrivacy;
        }
    }

    verification restApiTest {
        doc /* Exercise the REST API with a third-party TMS client and verify the documented endpoints and behaviour. */
        subject testSubject : FleetTelematicsSystem;
        objective {
            verify restApiIntegration;
        }
    }
}
```