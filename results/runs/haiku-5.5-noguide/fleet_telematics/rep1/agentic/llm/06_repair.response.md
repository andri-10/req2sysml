```sysml
package FleetTelematicsModel {

    // ---------- Items ----------
    item def PositionReport;
    item def TemperatureReading;
    item def TachographRecord;
    item def TransportOrder;
    item def DeliveryConfirmation;
    item def ShipmentTemperatureRange;
    item def TemperatureAlert;

    // ---------- Value types ----------
    attribute def DurationValue {
        attribute magnitude : ScalarValues::Real;
        attribute unit : ScalarValues::String;
    }

    // ---------- Port definitions ----------
    port def PositionReportPort { ref item positionReport : PositionReport; }
    port def TemperatureReportPort { ref item temperatureReading : TemperatureReading; }
    port def CargoSensorPort { ref item sensorReading : TemperatureReading; }
    port def TachographPort { ref item tachographRecord : TachographRecord; }
    port def MapFeedPort { ref item mapPosition : PositionReport; }
    port def AlertPort { ref item alert : TemperatureAlert; }
    port def ShipmentRangePort { ref item shipmentRange : ShipmentTemperatureRange; }
    port def TransportOrderPort { ref item transportOrder : TransportOrder; }
    port def DeliveryConfirmationPort { ref item deliveryConfirmation : DeliveryConfirmation; }
    port def CustomerTmsPort { ref item confirmation : DeliveryConfirmation; }
    port def RestApiPort {
        ref item apiTransportOrder : TransportOrder;
        ref item apiDeliveryConfirmation : DeliveryConfirmation;
    }

    // ---------- Part definitions (inside boundary) ----------
    part def TelematicsUnit {
        doc /* Truck-mounted unit that reports position, logs cargo temperature, downloads tachograph data, and buffers data during loss of network coverage. */
        port positionOut : PositionReportPort;
        port temperatureOut : TemperatureReportPort;
        port sensorIn : CargoSensorPort;
        port tachographIn : TachographPort;

        attribute positionReportInterval : DurationValue {
            :>> magnitude = 60;
            :>> unit = "s";
        }
        attribute cargoLogInterval : DurationValue {
            :>> magnitude = 2;
            :>> unit = "min";
        }
        attribute offlineRetentionLimit : DurationValue {
            :>> magnitude = 30;
            :>> unit = "d";
        }
    }

    part def FleetDataService {
        doc /* Backend service that ingests position and temperature data from trucks, stores it, and supplies it to the alerting, filtering, and map functions. */
        port positionIn : PositionReportPort;
        port temperatureIn : TemperatureReportPort;
        port positionOut : MapFeedPort;
        port temperatureOut : TemperatureReportPort;
    }

    part def TemperatureAlertService {
        doc /* Compares each cargo temperature reading with the range set for the shipment and raises an alert to the dispatcher when the range is left. */
        port temperatureIn : TemperatureReportPort;
        port rangeIn : ShipmentRangePort;
        port alertOut : AlertPort;
    }

    part def LocationVisibilityFilter {
        doc /* Removes driver location data recorded outside working hours before it is made available to dispatchers. */
        port positionIn : MapFeedPort;
        port filteredOut : MapFeedPort;
        attribute workingHoursDefinition : ScalarValues::String;
    }

    part def TransportOrderService {
        doc /* Manages transport orders, including the shipment temperature range, and sends new orders to drivers' tablets and to the REST API. */
        port orderOut : TransportOrderPort;
        port rangeOut : ShipmentRangePort;
        port apiIn : RestApiPort;
    }

    part def DriverTablet {
        doc /* In-cab tablet application that receives transport orders for the driver and captures delivery confirmations. */
        port orderIn : TransportOrderPort;
        port confirmationOut : DeliveryConfirmationPort;
    }

    part def DeliveryConfirmationForwarder {
        doc /* Receives delivery confirmations from drivers and forwards them to the customer TMS. */
        port confirmationIn : DeliveryConfirmationPort;
        port tmsOut : CustomerTmsPort;
    }

    part def TmsRestApi {
        doc /* REST API exposed by the backend so that third-party TMS products can integrate with transport orders and delivery data. */
        port requestIn : RestApiPort;
        port serviceOut : RestApiPort;
    }

    part def DispatcherConsole {
        doc /* Dispatcher web interface that displays all trucks on a live map and shows temperature alerts. */
        port mapIn : MapFeedPort;
        port alertIn : AlertPort;
    }

    // ---------- Part definitions (outside boundary) ----------
    part def CargoTemperatureSensor {
        doc /* External sensor that measures cargo temperature inside the trailer. */
        port readingOut : CargoSensorPort;
    }

    part def Tachograph {
        doc /* External digital tachograph that holds driving and rest time records. */
        port recordOut : TachographPort;
    }

    part def CustomerTms {
        doc /* External transport management system of the customer that receives delivery confirmations. */
        port confirmationIn : CustomerTmsPort;
    }

    part def ThirdPartyTms {
        doc /* External third-party TMS product that integrates through the REST API. */
        port requestOut : RestApiPort;
    }

    // ---------- System ----------
    part def FleetTelematicsSystem {
        doc /* FleetTelematicsSystem collects position, cargo temperature, and tachograph data from trucks, stores and shares it through a fleet backend, and supports dispatch and customer integration. */

        // Inside boundary
        part telematicsUnit : TelematicsUnit;
        part fleetDataService : FleetDataService;
        part temperatureAlertService : TemperatureAlertService;
        part locationVisibilityFilter : LocationVisibilityFilter;
        part transportOrderService : TransportOrderService;
        part driverTablet : DriverTablet;
        part deliveryConfirmationForwarder : DeliveryConfirmationForwarder;
        part tmsRestApi : TmsRestApi;
        part dispatcherConsole : DispatcherConsole;

        // Outside boundary
        part cargoTemperatureSensor : CargoTemperatureSensor;
        part tachograph : Tachograph;
        part customerTms : CustomerTms;
        part thirdPartyTms : ThirdPartyTms;

        // Connections
        connection cargoSensorLink connect cargoTemperatureSensor.readingOut to telematicsUnit.sensorIn;
        connection tachographLink connect tachograph.recordOut to telematicsUnit.tachographIn;
        connection truckPositionFeed connect telematicsUnit.positionOut to fleetDataService.positionIn;
        connection truckTemperatureFeed connect telematicsUnit.temperatureOut to fleetDataService.temperatureIn;
        connection temperatureToAlert connect fleetDataService.temperatureOut to temperatureAlertService.temperatureIn;
        connection shipmentRangeLink connect transportOrderService.rangeOut to temperatureAlertService.rangeIn;
        connection alertToDispatcher connect temperatureAlertService.alertOut to dispatcherConsole.alertIn;
        connection positionToFilter connect fleetDataService.positionOut to locationVisibilityFilter.positionIn;
        connection filteredMapFeed connect locationVisibilityFilter.filteredOut to dispatcherConsole.mapIn;
        connection orderToTablet connect transportOrderService.orderOut to driverTablet.orderIn;
        connection confirmationFromTablet connect driverTablet.confirmationOut to deliveryConfirmationForwarder.confirmationIn;
        connection confirmationToCustomerTms connect deliveryConfirmationForwarder.tmsOut to customerTms.confirmationIn;
        connection thirdPartyRequests connect thirdPartyTms.requestOut to tmsRestApi.requestIn;
        connection restApiToOrders connect tmsRestApi.serviceOut to transportOrderService.apiIn;

        // Allocations (requirement satisfaction)
        satisfy requirement <'FT-01'> by telematicsUnit;
        satisfy requirement <'FT-02'> by telematicsUnit;
        satisfy requirement <'FT-03'> by temperatureAlertService;
        satisfy requirement <'FT-04'> by dispatcherConsole;
        satisfy requirement <'FT-04'> by fleetDataService;
        satisfy requirement <'FT-05'> by transportOrderService;
        satisfy requirement <'FT-05'> by driverTablet;
        satisfy requirement <'FT-06'> by telematicsUnit;
        satisfy requirement <'FT-07'> by deliveryConfirmationForwarder;
        satisfy requirement <'FT-08'> by telematicsUnit;
        satisfy requirement <'FT-09'> by locationVisibilityFilter;
        satisfy requirement <'FT-10'> by tmsRestApi;
    }

    // ---------- Requirements ----------
    requirement <'FT-01'> reqPositionReporting {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
        subject unit : TelematicsUnit;
        require constraint { unit.positionReportInterval.magnitude == 60 }
    }

    requirement <'FT-02'> reqCargoTemperatureLogging {
        doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
        subject unit : TelematicsUnit;
        require constraint { unit.cargoLogInterval.magnitude == 2 }
    }

    requirement <'FT-03'> reqTemperatureExcursionAlert {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
    }

    requirement <'FT-04'> reqLiveFleetMap {
        doc /* Dispatchers shall see all trucks on a live map (FT-04). */
    }

    requirement <'FT-05'> reqTransportOrderDelivery {
        doc /* Drivers shall receive new transport orders on the in-cab tablet (FT-05). */
    }

    requirement <'FT-06'> reqTachographDownload {
        doc /* The system shall download driving and rest times from the digital tachograph (FT-06). */
    }

    requirement <'FT-07'> reqDeliveryConfirmationForwarding {
        doc /* Delivery confirmations shall be forwarded to the customer TMS (FT-07). */
    }

    requirement <'FT-08'> reqOfflineDataRetention {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). */
        subject unit : TelematicsUnit;
        require constraint { unit.offlineRetentionLimit.magnitude <= 30 }
    }

    requirement <'FT-09'> reqDriverLocationPrivacy {
        doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
    }

    requirement <'FT-10'> reqTmsRestApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
    }

    // ---------- Verification cases ----------
    verification verifyPositionReportingInterval {
        doc /* Method: test. With ignition on, log position messages over several hours and confirm a 60-second period, and no reports with ignition off. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-01'>; }
    }

    verification verifyCargoTemperatureLogging {
        doc /* Method: test. Connect a simulated cargo sensor and confirm log entries at 2-minute intervals. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-02'>; }
    }

    verification verifyTemperatureExcursionAlert {
        doc /* Method: test. Inject readings inside and outside the shipment range and confirm alerts reach the dispatcher console only for out-of-range values. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-03'>; }
    }

    verification demonstrateLiveFleetMap {
        doc /* Method: demonstration. Operate simulated trucks and show all trucks appear on the dispatcher live map with current positions. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-04'>; }
    }

    verification verifyOrderDeliveryToTablet {
        doc /* Method: test. Create a transport order and confirm it appears on the target driver tablet. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-05'>; }
    }

    verification verifyTachographDownload {
        doc /* Method: test. Connect a tachograph test card or simulator and confirm records are downloaded and available in the backend. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-06'>; }
    }

    verification verifyDeliveryConfirmationForwarding {
        doc /* Method: test. Submit a delivery confirmation and confirm receipt by the customer TMS test endpoint. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-07'>; }
    }

    verification analyzeOfflineRetention {
        doc /* Method: analysis. Verify buffer capacity and purge policy support at least 30-day retention for the worst-case reporting rate, and test an outage-and-recovery scenario. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-08'>; }
    }

    verification inspectWorkingHoursFilter {
        doc /* Method: inspection. Review filter logic and run tests with positions inside and outside working hours, confirming out-of-hours positions never reach the dispatcher console. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-09'>; }
    }

    verification verifyRestApiIntegration {
        doc /* Method: test. Run a reference third-party TMS client against the REST API and confirm it can exchange transport orders and delivery data. */
        subject sut : FleetTelematicsSystem;
        objective { verify requirement <'FT-10'>; }
    }
}
```