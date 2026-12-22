```sysml
package AgvFleetModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TransportOrder;
    item def CompletionReport;
    item def ChargeRequest;
    item def AisleRequest;
    item def AisleGrant;
    item def Pallet;
    item def NavigationCommand;
    item def StatusMessage;

    // ---------------- Ports ----------------
    port def OrderPort {
        out item order : TransportOrder;
    }
    port def ReportPort {
        out item report : CompletionReport;
    }
    port def AgvCommandPort {
        out item command : NavigationCommand;
    }
    port def AgvStatusPort {
        out item status : StatusMessage;
    }

    // ---------------- Structure ----------------
    part def Wms {
        port orderOut : OrderPort;
        port reportIn : ~ReportPort;
    }

    part def NavigationSystem {
        attribute usesGuideLines : Boolean = false;
        attribute positioningAccuracy : LengthValue;
    }
    part def LiftMechanism {
        attribute maxLoad : MassValue;
        attribute palletType : String;
    }
    part def DriveUnit {
        attribute maxSpeedUnloaded : SpeedValue;
        attribute maxSpeedLoaded : SpeedValue;
    }
    part def Battery {
        attribute batteryLevel : Real;
        attribute chargeThreshold : Real;
    }
    part def PersonDetector {
        attribute detectionRange : LengthValue;
    }
    part def SafetyController {
        attribute stopDistance : LengthValue;
        attribute stopsOnCommLoss : Boolean;
    }
    part def CommModule {
        port statusOut : AgvStatusPort;
        port commandIn : ~AgvCommandPort;
        attribute connected : Boolean;
    }

    part def Agv {
        port statusOut : AgvStatusPort;
        port commandIn : ~AgvCommandPort;
        attribute loaded : Boolean;
        attribute currentSpeed : SpeedValue;
        attribute positionAccuracy : LengthValue;
        attribute chargesBelowThreshold : Boolean;

        part navigation : NavigationSystem;
        part lift : LiftMechanism;
        part drive : DriveUnit;
        part battery : Battery;
        part personDetector : PersonDetector;
        part safetyController : SafetyController;
        part comm : CommModule;
    }

    part def OrderManager;
    part def TrafficManager {
        attribute oppositeEntryPrevented : Boolean;
    }
    part def ChargingScheduler;
    part def ChargingStation {
        attribute occupied : Boolean;
    }

    part def FleetManager {
        port orderIn : ~OrderPort;
        port reportOut : ReportPort;
        port agvCommandOut : AgvCommandPort;
        port agvStatusIn : ~AgvStatusPort;
        attribute throughput : Real;

        part orderManager : OrderManager;
        part trafficManager : TrafficManager;
        part chargingScheduler : ChargingScheduler;
    }

    part def AgvFleetSystem {
        attribute floorArea : Real = 18000;
        attribute palletMovementsPerHour : Real;

        part fleetManager : FleetManager;
        part agv : Agv[1..*];
        part chargingStation : ChargingStation[1..*];
    }

    part def Warehouse {
        part wms : Wms;
        part fleet : AgvFleetSystem;

        connect wms.orderOut to fleet.fleetManager.orderIn;
        connect fleet.fleetManager.reportOut to wms.reportIn;
    }

    part agvFleet : AgvFleetSystem;
    part warehouse : Warehouse;

    // ---------------- Requirements ----------------
    requirement <'AGV-01'> receiveAndAssignOrders {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }

    requirement <'AGV-02'> navigateWithoutGuideLines {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
        subject navigation : NavigationSystem;
        require constraint { navigation.usesGuideLines == false }
    }

    requirement <'AGV-03'> liftEurPallets {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        subject lift : LiftMechanism;
        attribute requiredLoad : MassValue = 1000 [kg];
        require constraint { lift.maxLoad >= requiredLoad }
    }

    requirement <'AGV-04'> preventOppositeAisleEntry {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
        subject trafficManager : TrafficManager;
        require constraint { trafficManager.oppositeEntryPrevented == true }
    }

    requirement <'AGV-05'> driveToChargingStation {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        subject battery : Battery;
        attribute thresholdPercent : Real = 20;
        require constraint { battery.chargeThreshold >= thresholdPercent }
    }

    requirement <'AGV-06'> reportOrderCompletion {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }

    requirement <'AGV-07'> stopForPersons {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        subject personDetector : PersonDetector;
        attribute requiredRange : LengthValue = 1 [m];
        require constraint { personDetector.detectionRange >= requiredRange }
    }

    requirement <'AGV-08'> maximumSpeed {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        subject drive : DriveUnit;
        attribute limitUnloaded : SpeedValue = 2 [m/s];
        attribute limitLoaded : SpeedValue = 1.2 [m/s];
        require constraint { drive.maxSpeedUnloaded <= limitUnloaded }
        require constraint { drive.maxSpeedLoaded <= limitLoaded }
    }

    requirement <'AGV-09'> fleetThroughput {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        subject fleet : AgvFleetSystem;
        attribute minMovements : Real = 120;
        require constraint { fleet.palletMovementsPerHour >= minMovements }
    }

    requirement <'AGV-10'> palletPositioningAccuracy {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        subject navigation : NavigationSystem;
        attribute maxError : LengthValue = 0.01 [m];
        require constraint { navigation.positioningAccuracy <= maxError }
    }

    requirement <'AGV-11'> safeStopOnCommLoss {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
        subject safetyController : SafetyController;
        require constraint { safetyController.stopsOnCommLoss == true }
    }

    // ---------------- Satisfaction ----------------
    satisfy receiveAndAssignOrders by agvFleet.fleetManager.orderManager;
    satisfy navigateWithoutGuideLines by agvFleet.agv.navigation;
    satisfy liftEurPallets by agvFleet.agv.lift;
    satisfy preventOppositeAisleEntry by agvFleet.fleetManager.trafficManager;
    satisfy driveToChargingStation by agvFleet.agv.battery;
    satisfy driveToChargingStation by agvFleet.fleetManager.chargingScheduler;
    satisfy driveToChargingStation by agvFleet.chargingStation;
    satisfy reportOrderCompletion by agvFleet.fleetManager;
    satisfy stopForPersons by agvFleet.agv.personDetector;
    satisfy stopForPersons by agvFleet.agv.safetyController;
    satisfy maximumSpeed by agvFleet.agv.drive;
    satisfy fleetThroughput by agvFleet;
    satisfy palletPositioningAccuracy by agvFleet.agv.navigation;
    satisfy safeStopOnCommLoss by agvFleet.agv.safetyController;
    satisfy safeStopOnCommLoss by agvFleet.agv.comm;

    // ---------------- Verification ----------------
    verification orderHandlingTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify receiveAndAssignOrders;
            verify reportOrderCompletion;
        }
    }

    verification navigationTest {
        subject testSubject : Agv;
        objective {
            verify navigateWithoutGuideLines;
            verify palletPositioningAccuracy;
        }
    }

    verification liftTest {
        subject testSubject : Agv;
        objective {
            verify liftEurPallets;
        }
    }

    verification aisleTrafficTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify preventOppositeAisleEntry;
        }
    }

    verification chargingTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify driveToChargingStation;
        }
    }

    verification personSafetyTest {
        subject testSubject : Agv;
        objective {
            verify stopForPersons;
        }
    }

    verification speedTest {
        subject testSubject : Agv;
        objective {
            verify maximumSpeed;
        }
    }

    verification throughputTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify fleetThroughput;
        }
    }

    verification communicationLossTest {
        subject testSubject : Agv;
        objective {
            verify safeStopOnCommLoss;
        }
    }
}
```