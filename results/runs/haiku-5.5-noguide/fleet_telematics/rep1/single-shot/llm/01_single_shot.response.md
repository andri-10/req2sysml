```sysml
package TruckFleetTelematics {
    doc /* Telematics system for a fleet of 200 refrigerated trucks operating across the EU.
           Supports dispatchers and drivers. The customer TMS is external. */

    import ScalarValues::*;

    // ---------- Item definitions ----------
    item def PositionReport {
        attribute latitude : Real;
        attribute longitude : Real;
        attribute timestamp : Integer;
    }

    item def TemperatureSample {
        attribute celsius : Real;
        attribute timestamp : Integer;
    }

    item def TemperatureRange {
        attribute minCelsius : Real;
        attribute maxCelsius : Real;
    }

    item def Alert {
        attribute message : String;
    }

    item def TransportOrder {
        attribute orderId : String;
    }

    item def TachographRecord {
        attribute drivingMinutes : Integer;
        attribute restMinutes : Integer;
    }

    item def DeliveryConfirmation {
        attribute orderId : String;
    }

    // ---------- Port definitions ----------
    port def PositionPort {
        out item report : PositionReport;
    }

    port def TemperaturePort {
        out item sample : TemperatureSample;
    }

    port def AlertPort {
        out item alert : Alert;
    }

    port def OrderPort {
        out item order : TransportOrder;
    }

    port def TachoPort {
        out item record : TachographRecord;
    }

    port def DeliveryPort {
        out item confirmation : DeliveryConfirmation;
    }

    port def ApiPort {
        inout item payload : String;
    }

    // ---------- Part definitions ----------
    part def TelematicsUnit {
        attribute reportingIntervalS : Real = 60;     // FT-01
        attribute loggingIntervalS : Real = 120;      // FT-02
        attribute retentionDays : Integer = 30;       // FT-08

        port positionOut : PositionPort;
        port temperatureIn : ~TemperaturePort;
        port temperatureUplink : TemperaturePort;
        port tachoIn : ~TachoPort;
        port orderOut : OrderPort;
        port deliveryOut : DeliveryPort;
    }

    part def CargoTemperatureSensor {
        port temperatureOut : TemperaturePort;
    }

    part def DigitalTachograph {
        port tachoOut : TachoPort;
    }

    part def InCabTablet {
        port orderIn : ~OrderPort;
    }

    part def Truck {
        attribute ignitionOn : Boolean;

        part telematicsUnit : TelematicsUnit;
        part cargoSensor : CargoTemperatureSensor;
        part tachograph : DigitalTachograph;
        part driverTablet : InCabTablet;

        connect cargoSensor.temperatureOut to telematicsUnit.temperatureIn;
        connect tachograph.tachoOut to telematicsUnit.tachoIn;
        connect telematicsUnit.orderOut to driverTablet.orderIn;
    }

    part def Backend {
        port positionIn : ~PositionPort;
        port temperatureIn : ~TemperaturePort;
        port deliveryIn : ~DeliveryPort;
        port deliveryOut : DeliveryPort;
        port mapOut : PositionPort;
        port alertOut : AlertPort;
        port apiPort : ApiPort;
    }

    part def DispatcherConsole {
        port mapIn : ~PositionPort;
        port alertIn : ~AlertPort;
    }

    part def CustomerTMS {
        doc /* External system owned by the customer. */
        port deliveryIn : ~DeliveryPort;
    }

    part def ThirdPartyTMS {
        doc /* External third-party TMS product integrating via REST API (FT-10). */
        port apiPort : ~ApiPort;
    }

    part def TelematicsSystem {
        attribute fleetSize : Integer = 200;

        part truck : Truck [200];
        part backend : Backend;
        part dispatcherConsole : DispatcherConsole;
        part customerTMS : CustomerTMS;
        part thirdPartyTMS : ThirdPartyTMS [0..*];

        connect truck.telematicsUnit.positionOut to backend.positionIn;
        connect truck.telematicsUnit.temperatureUplink to backend.temperatureIn;
        connect truck.telematicsUnit.deliveryOut to backend.deliveryIn;
        connect backend.deliveryOut to customerTMS.deliveryIn;
        connect backend.mapOut to dispatcherConsole.mapIn;
        connect backend.alertOut to dispatcherConsole.alertIn;
        connect backend.apiPort to thirdPartyTMS.apiPort;
    }

    // ---------- System instance ----------
    part telematicsSystem : TelematicsSystem;

    // ---------- Requirements ----------
    requirement <'FT-01'> reportPosition {
        doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on. */
        subject telematicsSystem : TelematicsSystem;
        attribute reportingIntervalS : Real = 60;
        require constraint { reportingIntervalS == 60 }
    }

    requirement <'FT-02'> logCargoTemperature {
        doc /* The system shall log the cargo temperature every 2 minutes. */
        subject telematicsSystem : TelematicsSystem;
        attribute loggingIntervalS : Real = 120;
        require constraint { loggingIntervalS == 120 }
    }

    requirement <'FT-03'> alertOnTemperatureExcursion {
        doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. */
        subject telematicsSystem : TelematicsSystem;
        attribute shipmentRange : TemperatureRange;
        attribute measured : TemperatureSample;
        attribute alertRaised : Boolean;
        require constraint {
            (measured.celsius < shipmentRange.minCelsius or measured.celsius > shipmentRange.maxCelsius) implies alertRaised
        }
    }

    requirement <'FT-04'> showLiveMap {
        doc /* Dispatchers shall see all trucks on a live map. */
        subject telematicsSystem : TelematicsSystem;
        attribute fleetSize : Integer = 200;
        attribute trucksOnMap : Integer;
        require constraint { trucksOnMap == fleetSize }
    }

    requirement <'FT-05'> deliverOrdersToDriver {
        doc /* Drivers shall receive new transport orders on the in-cab tablet. */
        subject telematicsSystem : TelematicsSystem;
        attribute orderDelivered : Boolean;
        require constraint { orderDelivered }
    }

    requirement <'FT-06'> downloadTachographData {
        doc /* The system shall download driving and rest times from the digital tachograph. */
        subject telematicsSystem : TelematicsSystem;
        attribute tachographRecord : TachographRecord;
        require constraint { tachographRecord.drivingMinutes >= 0 and tachographRecord.restMinutes >= 0 }
    }

    requirement <'FT-07'> forwardDeliveryConfirmation {
        doc /* Delivery confirmations shall be forwarded to the customer TMS. */
        subject telematicsSystem : TelematicsSystem;
        attribute forwardedToCustomerTMS : Boolean;
        require constraint { forwardedToCustomerTMS }
    }

    requirement <'FT-08'> storeDataOffline {
        doc /* The telematics unit shall store up to 30 days of data while out of network coverage. */
        subject telematicsSystem : TelematicsSystem;
        attribute retentionDays : Integer = 30;
        require constraint { retentionDays <= 30 }
    }

    requirement <'FT-09'> restrictLocationVisibility {
        doc /* Driver location data outside working hours shall not be visible to dispatchers. */
        subject telematicsSystem : TelematicsSystem;
        attribute outsideWorkingHours : Boolean;
        attribute visibleToDispatcher : Boolean;
        require constraint { outsideWorkingHours implies not visibleToDispatcher }
    }

    requirement <'FT-10'> provideRestApi {
        doc /* The backend shall provide a REST API for integration with third-party TMS products. */
        subject telematicsSystem : TelematicsSystem;
        attribute restApiAvailable : Boolean;
        require constraint { restApiAvailable }
    }

    // ---------- Satisfaction relationships ----------
    satisfy reportPosition by telematicsSystem.truck.telematicsUnit;
    satisfy logCargoTemperature by telematicsSystem.truck.telematicsUnit;
    satisfy alertOnTemperatureExcursion by telematicsSystem.backend;
    satisfy showLiveMap by telematicsSystem.dispatcherConsole;
    satisfy deliverOrdersToDriver by telematicsSystem.truck.driverTablet;
    satisfy downloadTachographData by telematicsSystem.truck.tachograph;
    satisfy forwardDeliveryConfirmation by telematicsSystem.backend;
    satisfy storeDataOffline by telematicsSystem.truck.telematicsUnit;
    satisfy restrictLocationVisibility by telematicsSystem.backend;
    satisfy provideRestApi by telematicsSystem.backend;

    // ---------- Verification cases ----------
    verification def VerifyReportPosition {
        subject telematicsSystem : TelematicsSystem;
        objective { verify reportPosition; }
    }

    verification def VerifyLogCargoTemperature {
        subject telematicsSystem : TelematicsSystem;
        objective { verify logCargoTemperature; }
    }

    verification def VerifyAlertOnTemperatureExcursion {
        subject telematicsSystem : TelematicsSystem;
        objective { verify alertOnTemperatureExcursion; }
    }

    verification def VerifyShowLiveMap {
        subject telematicsSystem : TelematicsSystem;
        objective { verify showLiveMap; }
    }

    verification def VerifyDeliverOrdersToDriver {
        subject telematicsSystem : TelematicsSystem;
        objective { verify deliverOrdersToDriver; }
    }

    verification def VerifyDownloadTachographData {
        subject telematicsSystem : TelematicsSystem;
        objective { verify downloadTachographData; }
    }

    verification def VerifyForwardDeliveryConfirmation {
        subject telematicsSystem : TelematicsSystem;
        objective { verify forwardDeliveryConfirmation; }
    }

    verification def VerifyStoreDataOffline {
        subject telematicsSystem : TelematicsSystem;
        objective { verify storeDataOffline; }
    }

    verification def VerifyRestrictLocationVisibility {
        subject telematicsSystem : TelematicsSystem;
        objective { verify restrictLocationVisibility; }
    }

    verification def VerifyProvideRestApi {
        subject telematicsSystem : TelematicsSystem;
        objective { verify provideRestApi; }
    }
}
```