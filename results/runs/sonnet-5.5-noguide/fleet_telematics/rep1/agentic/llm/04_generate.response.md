```sysml
package FleetTelematicsModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def TemperatureReading;
    item def PositionReport;
    item def TemperatureLog;
    item def TachographData;
    item def ShipmentTemperatureRange;
    item def TemperatureAlert;
    item def TransportOrder;
    item def DeliveryConfirmation;

    // ---------- Port definitions ----------
    port def TemperatureSensorPort {
        out item temperatureReading : TemperatureReading;
    }
    port def TachographPort {
        out item tachographData : TachographData;
    }
    port def TelemetryPort {
        out item positionReport : PositionReport;
        out item temperatureLog : TemperatureLog;
        out item tachographData : TachographData;
    }
    port def PositionPort {
        out item positionReport : PositionReport;
    }
    port def TemperatureLogPort {
        out item temperatureLog : TemperatureLog;
    }
    port def RangePort {
        out item shipmentTemperatureRange : ShipmentTemperatureRange;
    }
    port def AlertPort {
        out item temperatureAlert : TemperatureAlert;
    }
    port def OrderPort {
        out item transportOrder : TransportOrder;
    }
    port def ConfirmationPort {
        out item deliveryConfirmation : DeliveryConfirmation;
    }
    port def RestApiPort {
        inout item deliveryConfirmation : DeliveryConfirmation;
    }

    // ---------- Interface definitions ----------
    interface def TemperatureSensorInterface {
        end supplier : TemperatureSensorPort;
        end consumer : ~TemperatureSensorPort;
    }
    interface def TachographInterface {
        end supplier : TachographPort;
        end consumer : ~TachographPort;
    }
    interface def TelemetryInterface {
        end supplier : TelemetryPort;
        end consumer : ~TelemetryPort;
    }
    interface def PositionInterface {
        end supplier : PositionPort;
        end consumer : ~PositionPort;
    }
    interface def TemperatureLogInterface {
        end supplier : TemperatureLogPort;
        end consumer : ~TemperatureLogPort;
    }
    interface def RangeInterface {
        end supplier : RangePort;
        end consumer : ~RangePort;
    }
    interface def AlertInterface {
        end supplier : AlertPort;
        end consumer : ~AlertPort;
    }
    interface def OrderInterface {
        end supplier : OrderPort;
        end consumer : ~OrderPort;
    }
    interface def ConfirmationInterface {
        end supplier : ConfirmationPort;
        end consumer : ~ConfirmationPort;
    }
    interface def RestApiInterface {
        end endA : RestApiPort;
        end endB : ~RestApiPort;
    }

    // ---------- Part definitions (inside the system boundary) ----------
    part def TelematicsUnit {
        doc /* Truck-mounted unit. Reports position while the ignition is on, logs cargo temperature,
               downloads tachograph data and buffers all data locally while out of network coverage. */
        attribute positionReportInterval : Integer = 60;      // unit: seconds (FT-01)
        attribute temperatureLogInterval : Integer = 2;       // unit: minutes (FT-02)
        attribute offlineStorageDuration : Integer = 30;      // unit: days (FT-08)

        port sensorIn : ~TemperatureSensorPort;
        port tachoIn : ~TachographPort;
        port telemetryOut : TelemetryPort;
    }

    part def InCabTablet {
        doc /* Driver tablet. Shows new transport orders and lets the driver confirm deliveries. */
        port orderIn : ~OrderPort;
        port confirmationOut : ConfirmationPort;
    }

    part def TelemetryService {
        doc /* Backend ingestion and storage of position reports, temperature logs and tachograph data.
               Tags each position report with a working-hours status. */
        port telemetryIn : ~TelemetryPort;
        port positionOut : PositionPort;
        port temperatureOut : TemperatureLogPort;
    }

    part def AlertService {
        doc /* Compares logged cargo temperature with the shipment temperature range and raises
               an alert for the dispatcher when the range is left. */
        port temperatureIn : ~TemperatureLogPort;
        port rangeIn : ~RangePort;
        port alertOut : AlertPort;
    }

    part def VisibilityFilter {
        doc /* Privacy gate. Passes driver location data to dispatcher-facing functions only
               for positions reported within working hours. */
        port positionIn : ~PositionPort;
        port visiblePositionOut : PositionPort;
    }

    part def OrderService {
        doc /* Manages transport orders and delivers them to the in-cab tablet. Supplies the shipment
               temperature range to alerting, receives delivery confirmations and forwards them. */
        port orderOut : OrderPort;
        port rangeOut : RangePort;
        port confirmationIn : ~ConfirmationPort;
        port confirmationOut : ConfirmationPort;
    }

    part def DispatcherConsole {
        doc /* Dispatcher user interface. Shows all trucks on a live map and presents temperature alerts. */
        port positionIn : ~PositionPort;
        port alertIn : ~AlertPort;
    }

    part def TmsIntegrationApi {
        doc /* REST API of the backend for third-party TMS products. Forwards delivery confirmations
               to the customer TMS. */
        port confirmationIn : ~ConfirmationPort;
        port tmsOut : RestApiPort;
    }

    // ---------- Part definitions (outside the system boundary) ----------
    part def CargoTemperatureSensor {
        doc /* External sensor measuring cargo temperature. */
        port tempOut : TemperatureSensorPort;
    }

    part def DigitalTachograph {
        doc /* External vehicle tachograph holding driving and rest times. */
        port dataOut : TachographPort;
    }

    part def CustomerTms {
        doc /* External customer transport management system receiving delivery confirmations. */
        port apiPort : ~RestApiPort;
    }

    // ---------- System ----------
    part def FleetTelematicsSystem {
        doc /* Fleet telematics system: telematics unit, in-cab tablet and fleet backend. */
        part telematicsUnit : TelematicsUnit;
        part inCabTablet : InCabTablet;
        part telemetryService : TelemetryService;
        part alertService : AlertService;
        part visibilityFilter : VisibilityFilter;
        part orderService : OrderService;
        part dispatcherConsole : DispatcherConsole;
        part tmsIntegrationApi : TmsIntegrationApi;

        interface telematicsToTelemetry : TelemetryInterface
            connect telematicsUnit.telemetryOut to telemetryService.telemetryIn;
        interface telemetryToFilter : PositionInterface
            connect telemetryService.positionOut to visibilityFilter.positionIn;
        interface filterToConsole : PositionInterface
            connect visibilityFilter.visiblePositionOut to dispatcherConsole.positionIn;
        interface telemetryToAlert : TemperatureLogInterface
            connect telemetryService.temperatureOut to alertService.temperatureIn;
        interface orderToAlert : RangeInterface
            connect orderService.rangeOut to alertService.rangeIn;
        interface alertToConsole : AlertInterface
            connect alertService.alertOut to dispatcherConsole.alertIn;
        interface orderToTablet : OrderInterface
            connect orderService.orderOut to inCabTablet.orderIn;
        interface tabletToOrder : ConfirmationInterface
            connect inCabTablet.confirmationOut to orderService.confirmationIn;
        interface orderToTmsApi : ConfirmationInterface
            connect orderService.confirmationOut to tmsIntegrationApi.confirmationIn;
    }

    // ---------- Operational context (system plus external elements) ----------
    part def FleetOperationalContext {
        part fleetSystem : FleetTelematicsSystem;
        part cargoTemperatureSensor : CargoTemperatureSensor;
        part digitalTachograph : DigitalTachograph;
        part customerTms : CustomerTms;

        interface sensorToTelematics : TemperatureSensorInterface
            connect cargoTemperatureSensor.tempOut to fleetSystem.telematicsUnit.sensorIn;
        interface tachographToTelematics : TachographInterface
            connect digitalTachograph.dataOut to fleetSystem.telematicsUnit.tachoIn;
        interface apiToCustomerTms : RestApiInterface
            connect fleetSystem.tmsIntegrationApi.tmsOut to customerTms.apiPort;
    }

    part fleetContext : FleetOperationalContext;

    // ---------- Requirements ----------
    requirement <'FT-01'> positionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
        require constraint {
            doc /* position report interval = 60 s */
            fleetContext.fleetSystem.telematicsUnit.positionReportInterval == 60
        }
    }

    requirement <'FT-02'> temperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
        require constraint {
            doc /* cargo temperature logging interval = 2 minutes */
            fleetContext.fleetSystem.telematicsUnit.temperatureLogInterval == 2
        }
    }

    requirement <'FT-03'> temperatureAlerting {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
    }

    requirement <'FT-04'> liveMap {
        doc /* Dispatchers shall see all trucks on a live map (FT-04). */
    }

    requirement <'FT-05'> orderDelivery {
        doc /* Drivers shall receive new transport orders on the in-cab tablet (FT-05). */
    }

    requirement <'FT-06'> tachographDownload {
        doc /* The system shall download driving and rest times from the digital tachograph (FT-06). */
    }

    requirement <'FT-07'> deliveryConfirmationForwarding {
        doc /* Delivery confirmations shall be forwarded to the customer TMS (FT-07). */
    }

    requirement <'FT-08'> offlineStorage {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). */
        require constraint {
            doc /* offline data storage duration >= 30 days */
            fleetContext.fleetSystem.telematicsUnit.offlineStorageDuration >= 30
        }
    }

    requirement <'FT-09'> locationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
    }

    requirement <'FT-10'> restApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
    }

    // ---------- Allocations ----------
    satisfy 'FT-01' by fleetContext.fleetSystem.telematicsUnit;
    satisfy 'FT-01' by fleetContext.fleetSystem.telemetryService;
    satisfy 'FT-02' by fleetContext.fleetSystem.telematicsUnit;
    satisfy 'FT-03' by fleetContext.fleetSystem.alertService;
    satisfy 'FT-04' by fleetContext.fleetSystem.dispatcherConsole;
    satisfy 'FT-05' by fleetContext.fleetSystem.orderService;
    satisfy 'FT-05' by fleetContext.fleetSystem.inCabTablet;
    satisfy 'FT-06' by fleetContext.fleetSystem.telematicsUnit;
    satisfy 'FT-07' by fleetContext.fleetSystem.orderService;
    satisfy 'FT-07' by fleetContext.fleetSystem.tmsIntegrationApi;
    satisfy 'FT-08' by fleetContext.fleetSystem.telematicsUnit;
    satisfy 'FT-09' by fleetContext.fleetSystem.visibilityFilter;
    satisfy 'FT-10' by fleetContext.fleetSystem.tmsIntegrationApi;

    // ---------- Verification cases ----------
    verification verifyPositionInterval {
        doc /* Method: test. With ignition on, record position report timestamps at the backend over a long
               period and check a 60 s interval. Check that no reports are sent with ignition off. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-01';
        }
    }

    verification verifyTemperatureLoggingInterval {
        doc /* Method: test. Feed a simulated temperature signal and check that log entries are created every 2 minutes. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-02';
        }
    }

    verification verifyTemperatureAlert {
        doc /* Method: test. Inject temperature values above and below the shipment range and check that the
               dispatcher console receives alerts only when the range is left. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-03';
        }
    }

    verification verifyLiveMap {
        doc /* Method: demonstration. Demonstrate with several simulated trucks that all of them appear and
               update on the live map. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-04';
        }
    }

    verification verifyOrderDelivery {
        doc /* Method: demonstration. Create a transport order and show that it appears on the in-cab tablet. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-05';
        }
    }

    verification verifyTachographDownload {
        doc /* Method: test. Connect a tachograph simulator and compare the data arriving at the backend
               with the source data. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-06';
        }
    }

    verification verifyDeliveryForwarding {
        doc /* Method: test. Confirm a delivery on the tablet and check that a mock customer TMS receives
               the confirmation. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-07';
        }
    }

    verification verifyOfflineStorage {
        doc /* Method: test. Operate the telematics unit without network coverage for 30 days of simulated data,
               then restore coverage and check that all records are uploaded without loss. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-08';
        }
    }

    verification verifyLocationPrivacy {
        doc /* Method: test. Send positions inside and outside working hours and check that the dispatcher
               console and its data access never show the out-of-hours positions. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-09';
        }
    }

    verification verifyRestApi {
        doc /* Method: inspection. Inspect the published REST API specification and run an integration test
               with a sample third-party TMS client. */
        subject sut : FleetOperationalContext;
        objective {
            verify 'FT-10';
        }
    }
}
```