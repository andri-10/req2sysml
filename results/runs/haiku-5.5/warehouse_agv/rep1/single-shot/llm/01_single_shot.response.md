```sysml
package AgvFleetModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TransportOrder;
    item def OrderReport;
    item def PositionCommand;
    item def PalletLoad;
    item def HeartbeatMessage;

    port def WmsPort {
        in item order : TransportOrder;
        out item report : OrderReport;
    }
    port def FleetControlPort {
        out item assignment : TransportOrder;
        in item report : OrderReport;
        in item heartbeat : HeartbeatMessage;
    }
    port def AgvControlPort {
        in item assignment : TransportOrder;
        out item heartbeat : HeartbeatMessage;
    }
    port def ChargingPort {
        out item chargeRequest : PositionCommand;
    }
    port def AisleSegmentPort {
        out item reservation : PositionCommand;
    }
    port def ObstacleSensorPort {
        out item detection : PositionCommand;
    }
    port def LiftPort {
        out item load : PalletLoad;
    }

    interface def FleetLink {
        end fleetEnd : FleetControlPort;
        end agvEnd : ~AgvControlPort;
    }

    // ---------------- Structure ----------------
    part def FleetManager {
        port wmsPort : WmsPort;
        port agvPort : FleetControlPort;
        attribute maxAgvCount : Integer;
    }

    part def Navigation {
        attribute positionAccuracy : LengthValue;
    }

    part def LiftMechanism {
        attribute maxLoad : MassValue;
        port liftPort : LiftPort;
    }

    part def BatteryManager {
        attribute batteryLevelPercent : Real;
        port chargingPort : ChargingPort;
    }

    part def SafetySystem {
        attribute detectionRange : LengthValue;
        port obstaclePort : ObstacleSensorPort;
    }

    part def SpeedController {
        attribute maxSpeedUnloaded : SpeedValue;
        attribute maxSpeedLoaded : SpeedValue;
    }

    part def AisleManager {
        port aisleReservation : AisleSegmentPort;
    }

    part def CommLossHandler {
        attribute commTimeout : TimeValue;
        port agvLink : AgvControlPort;
    }

    part def Agv {
        part navigation : Navigation;
        part lift : LiftMechanism;
        part battery : BatteryManager;
        part safety : SafetySystem;
        part speedControl : SpeedController;
        part commHandler : CommLossHandler;
        port fleetPort : AgvControlPort;
    }

    part def AgvFleet {
        part fleetManager : FleetManager;
        part agv1 : Agv;
        part agv2 : Agv;
        part aisleManager : AisleManager;

        interface fleetToAgv1 : FleetLink connect
            fleetEnd ::> fleetManager.agvPort to agvEnd ::> agv1.fleetPort;
        interface fleetToAgv2 : FleetLink connect
            fleetEnd ::> fleetManager.agvPort to agvEnd ::> agv2.fleetPort;
    }

    part agvFleet : AgvFleet;

    // ---------------- Requirements ----------------
    requirement <'AGV-01'> transportOrderAssignment {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }

    requirement <'AGV-02'> guideLineFreeNavigation {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
    }

    requirement <'AGV-03'> palletLiftCapacity {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        subject lift : LiftMechanism;
        attribute maxLoadLimit : MassValue = 1000 [kg];
        require constraint { lift.maxLoad >= maxLoadLimit }
    }

    requirement <'AGV-04'> aisleDeadlockPrevention {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
    }

    requirement <'AGV-05'> lowBatteryCharging {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        subject battery : BatteryManager;
        attribute batteryThreshold : Real = 20;
        require constraint { battery.batteryLevelPercent < batteryThreshold }
    }

    requirement <'AGV-06'> orderCompletionReport {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }

    requirement <'AGV-07'> personDetectionStop {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        subject safety : SafetySystem;
        attribute requiredDetectionRange : LengthValue = 1 [m];
        require constraint { safety.detectionRange >= requiredDetectionRange }
    }

    requirement <'AGV-08'> speedLimits {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        subject speedControl : SpeedController;
        attribute maxUnloadedSpeed : SpeedValue = 2 [m/s];
        attribute maxLoadedSpeed : SpeedValue = 1.2 [m/s];
        require constraint {
            speedControl.maxSpeedUnloaded <= maxUnloadedSpeed and
            speedControl.maxSpeedLoaded <= maxLoadedSpeed
        }
    }

    requirement <'AGV-09'> fleetThroughput {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        subject fleetManager : FleetManager;
        attribute minMovementsPerHour : Real = 120;
    }

    requirement <'AGV-10'> dropOffPositionAccuracy {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        subject navigation : Navigation;
        attribute accuracyLimit : LengthValue = 0.01 [m];
        require constraint { navigation.positionAccuracy <= accuracyLimit }
    }

    requirement <'AGV-11'> commLossSafeStop {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
        subject commHandler : CommLossHandler;
    }

    // ---------------- Satisfaction ----------------
    satisfy transportOrderAssignment by agvFleet.fleetManager;
    satisfy transportOrderAssignment by agvFleet.agv1;
    satisfy transportOrderAssignment by agvFleet.agv2;
    satisfy guideLineFreeNavigation by agvFleet.agv1.navigation;
    satisfy guideLineFreeNavigation by agvFleet.agv2.navigation;
    satisfy palletLiftCapacity by agvFleet.agv1.lift;
    satisfy palletLiftCapacity by agvFleet.agv2.lift;
    satisfy aisleDeadlockPrevention by agvFleet.aisleManager;
    satisfy aisleDeadlockPrevention by agvFleet.fleetManager;
    satisfy lowBatteryCharging by agvFleet.agv1.battery;
    satisfy lowBatteryCharging by agvFleet.agv2.battery;
    satisfy orderCompletionReport by agvFleet.fleetManager;
    satisfy personDetectionStop by agvFleet.agv1.safety;
    satisfy personDetectionStop by agvFleet.agv2.safety;
    satisfy speedLimits by agvFleet.agv1.speedControl;
    satisfy speedLimits by agvFleet.agv2.speedControl;
    satisfy fleetThroughput by agvFleet.fleetManager;
    satisfy fleetThroughput by agvFleet.agv1;
    satisfy fleetThroughput by agvFleet.agv2;
    satisfy dropOffPositionAccuracy by agvFleet.agv1.navigation;
    satisfy dropOffPositionAccuracy by agvFleet.agv2.navigation;
    satisfy commLossSafeStop by agvFleet.agv1.commHandler;
    satisfy commLossSafeStop by agvFleet.agv2.commHandler;

    // ---------------- Verification ----------------
    verification transportOrderAssignmentTest {
        subject testSubject : AgvFleet;
        objective {
            verify transportOrderAssignment;
        }
    }

    verification guideLineFreeNavigationTest {
        subject testSubject : AgvFleet;
        objective {
            verify guideLineFreeNavigation;
        }
    }

    verification palletLiftCapacityTest {
        subject testSubject : AgvFleet;
        objective {
            verify palletLiftCapacity;
        }
    }

    verification aisleDeadlockPreventionTest {
        subject testSubject : AgvFleet;
        objective {
            verify aisleDeadlockPrevention;
        }
    }

    verification lowBatteryChargingTest {
        subject testSubject : AgvFleet;
        objective {
            verify lowBatteryCharging;
        }
    }

    verification orderCompletionReportTest {
        subject testSubject : AgvFleet;
        objective {
            verify orderCompletionReport;
        }
    }

    verification personDetectionStopTest {
        subject testSubject : AgvFleet;
        objective {
            verify personDetectionStop;
        }
    }

    verification speedLimitsTest {
        subject testSubject : AgvFleet;
        objective {
            verify speedLimits;
        }
    }

    verification fleetThroughputTest {
        subject testSubject : AgvFleet;
        objective {
            verify fleetThroughput;
        }
    }

    verification dropOffPositionAccuracyTest {
        subject testSubject : AgvFleet;
        objective {
            verify dropOffPositionAccuracy;
        }
    }

    verification commLossSafeStopTest {
        subject testSubject : AgvFleet;
        objective {
            verify commLossSafeStop;
        }
    }
}
```