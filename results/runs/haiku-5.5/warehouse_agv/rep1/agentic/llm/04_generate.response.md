```sysml
package AgvFleetSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TransportOrder;
    item def OrderCompletionReport;
    item def MissionAssignment;
    item def VehicleStatus;
    item def MotionCommand;
    item def LiftCommand;
    item def BatteryStatus;
    item def SafetyStatus;
    item def ChargingRequest;

    // ---------------- Ports ----------------
    port def WmsOrderPort {
        inout item transportOrder : TransportOrder;
        inout item completionReport : OrderCompletionReport;
    }
    port def FleetVehiclePort {
        inout item missionAssignment : MissionAssignment;
        inout item vehicleStatus : VehicleStatus;
    }
    port def MotionCommandPort {
        inout item motionCommand : MotionCommand;
    }
    port def LiftCommandPort {
        inout item liftCommand : LiftCommand;
    }
    port def BatteryStatusPort {
        out item batteryStatus : BatteryStatus;
    }
    port def ChargingPort {
        inout item chargingRequest : ChargingRequest;
    }
    port def SafetyStatusPort {
        out item safetyStatus : SafetyStatus;
    }

    // ---------------- Structure ----------------
    part def WarehouseManagementSystem {
        port wmsOrderPort : WmsOrderPort;
    }

    part def ChargingStation {
        port chargingPort : ChargingPort;
    }

    part def FleetManager {
        port wmsPort : WmsOrderPort;
        port vehiclePort : FleetVehiclePort;
        attribute requiredThroughput : Real = 120;
    }

    part def NavigationUnit {
        port motionPort : MotionCommandPort;
        attribute maxSpeedUnloaded : Real = 2;
        attribute maxSpeedLoaded : Real = 1.2;
        attribute dropOffPositionAccuracy : Real = 10;
    }

    part def LiftUnit {
        port liftPort : LiftCommandPort;
        attribute ratedLoad : Real = 1000;
    }

    part def BatteryManager {
        port batteryPort : BatteryStatusPort;
        port chargingPort : ChargingPort;
        attribute chargeThreshold : Real = 20;
    }

    part def PersonDetectionSafety {
        port safetyPort : SafetyStatusPort;
        attribute personDetectionDistance : Real = 1;
    }

    part def VehicleController {
        port fleetPort : FleetVehiclePort;
        port motionPort : MotionCommandPort;
        port liftPort : LiftCommandPort;
        port batteryPort : ~BatteryStatusPort;
        port safetyPort : ~SafetyStatusPort;
    }

    part def AgvVehicle {
        part vehicleController : VehicleController;
        part navigationUnit : NavigationUnit;
        part liftUnit : LiftUnit;
        part batteryManager : BatteryManager;
        part personDetectionSafety : PersonDetectionSafety;

        connect vehicleController.motionPort to navigationUnit.motionPort;
        connect vehicleController.liftPort to liftUnit.liftPort;
        connect batteryManager.batteryPort to vehicleController.batteryPort;
        connect personDetectionSafety.safetyPort to vehicleController.safetyPort;
    }

    part def AgvFleetSystem {
        part fleetManager : FleetManager;
        part agvVehicle : AgvVehicle [1..*];
        part chargingStation : ChargingStation [1..*];
        part wms : WarehouseManagementSystem;

        connect wms.wmsOrderPort to fleetManager.wmsPort;
        connect fleetManager.vehiclePort to agvVehicle.vehicleController.fleetPort;
        connect agvVehicle.batteryManager.chargingPort to chargingStation.chargingPort;
    }

    part agvFleetSystem : AgvFleetSystem;

    // ---------------- Requirements ----------------
    requirement <'AGV-01'> transportOrderAssignment {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }

    requirement <'AGV-02'> guidelineFreeNavigation {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
    }

    requirement <'AGV-03'> liftLoadCapacity {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        subject liftUnit : LiftUnit;
        attribute maxLoad : Real = 1000;
        require constraint { liftUnit.ratedLoad <= maxLoad }
    }

    requirement <'AGV-04'> aisleOpposingDirectionExclusion {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
    }

    requirement <'AGV-05'> lowBatteryCharging {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        subject batteryManager : BatteryManager;
        attribute thresholdLimit : Real = 20;
        require constraint { batteryManager.chargeThreshold <= thresholdLimit }
    }

    requirement <'AGV-06'> orderCompletionReport {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }

    requirement <'AGV-07'> personDetectionStop {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        subject personDetectionSafety : PersonDetectionSafety;
        attribute detectionLimit : Real = 1;
        require constraint { personDetectionSafety.personDetectionDistance <= detectionLimit }
    }

    requirement <'AGV-08'> speedLimits {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        subject navigationUnit : NavigationUnit;
        attribute unloadedSpeedLimit : Real = 2;
        attribute loadedSpeedLimit : Real = 1.2;
        require constraint { navigationUnit.maxSpeedUnloaded <= unloadedSpeedLimit }
        require constraint { navigationUnit.maxSpeedLoaded <= loadedSpeedLimit }
    }

    requirement <'AGV-09'> fleetThroughput {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        subject fleetManager : FleetManager;
        attribute throughputLimit : Real = 120;
        require constraint { fleetManager.requiredThroughput >= throughputLimit }
    }

    requirement <'AGV-10'> dropOffPositionAccuracy {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        subject navigationUnit : NavigationUnit;
        attribute accuracyLimit : Real = 10;
        require constraint { navigationUnit.dropOffPositionAccuracy <= accuracyLimit }
    }

    requirement <'AGV-11'> commsLossSafeStop {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
    }

    // ---------------- Satisfaction ----------------
    satisfy transportOrderAssignment by agvFleetSystem.fleetManager;
    satisfy guidelineFreeNavigation by agvFleetSystem.agvVehicle.navigationUnit;
    satisfy liftLoadCapacity by agvFleetSystem.agvVehicle.liftUnit;
    satisfy aisleOpposingDirectionExclusion by agvFleetSystem.fleetManager;
    satisfy lowBatteryCharging by agvFleetSystem.agvVehicle.batteryManager;
    satisfy orderCompletionReport by agvFleetSystem.fleetManager;
    satisfy personDetectionStop by agvFleetSystem.agvVehicle.personDetectionSafety;
    satisfy speedLimits by agvFleetSystem.agvVehicle.navigationUnit;
    satisfy fleetThroughput by agvFleetSystem.fleetManager;
    satisfy dropOffPositionAccuracy by agvFleetSystem.agvVehicle.navigationUnit;
    satisfy commsLossSafeStop by agvFleetSystem.agvVehicle.vehicleController;

    // ---------------- Verification ----------------
    verification transportOrderAssignmentTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify transportOrderAssignment;
        }
    }

    verification guidelineFreeNavigationDemo {
        subject testSubject : AgvFleetSystem;
        objective {
            verify guidelineFreeNavigation;
        }
    }

    verification liftLoadRatingTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify liftLoadCapacity;
        }
    }

    verification aisleOpposingDirectionAnalysis {
        subject testSubject : AgvFleetSystem;
        objective {
            verify aisleOpposingDirectionExclusion;
        }
    }

    verification lowBatteryChargingTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify lowBatteryCharging;
        }
    }

    verification orderCompletionReportTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify orderCompletionReport;
        }
    }

    verification personDetectionStopTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify personDetectionStop;
        }
    }

    verification speedLimitMeasurement {
        subject testSubject : AgvFleetSystem;
        objective {
            verify speedLimits;
        }
    }

    verification throughputSimulation {
        subject testSubject : AgvFleetSystem;
        objective {
            verify fleetThroughput;
        }
    }

    verification dropOffAccuracyMeasurement {
        subject testSubject : AgvFleetSystem;
        objective {
            verify dropOffPositionAccuracy;
        }
    }

    verification commsLossSafeStopTest {
        subject testSubject : AgvFleetSystem;
        objective {
            verify commsLossSafeStop;
        }
    }
}
```