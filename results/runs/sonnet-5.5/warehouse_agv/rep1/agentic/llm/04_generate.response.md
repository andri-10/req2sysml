```sysml
package AgvTransportSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TransportOrder;
    item def CompletionReport;
    item def MissionCommand;
    item def AgvStatus;
    item def SegmentRequest;
    item def SegmentGrant;
    item def LinkState;
    item def Goal;
    item def PathSetpoint;
    item def Pose;
    item def SpeedSetpoint;
    item def LiftCommand;
    item def LiftStatus;
    item def BatteryLevel;
    item def SafetyStop;
    item def PersonSignature;
    item def ElectricalEnergy;

    // ---------------- Ports ----------------
    port def TransportOrderPort {
        out item order : TransportOrder;
    }
    port def OrderReportPort {
        out item report : CompletionReport;
    }
    port def FleetLinkPort {
        inout item missionCommand : MissionCommand;
        inout item agvStatus : AgvStatus;
        inout item segmentRequest : SegmentRequest;
        inout item segmentGrant : SegmentGrant;
    }
    port def CtrlLinkPort {
        inout item missionCommand : MissionCommand;
        inout item agvStatus : AgvStatus;
        inout item segmentRequest : SegmentRequest;
        inout item segmentGrant : SegmentGrant;
        inout item linkState : LinkState;
    }
    port def NavPort {
        inout item goal : Goal;
        inout item pathSetpoint : PathSetpoint;
        inout item pose : Pose;
    }
    port def DriveCommandPort {
        out item speedSetpoint : SpeedSetpoint;
    }
    port def LiftCommandPort {
        inout item liftCommand : LiftCommand;
        inout item liftStatus : LiftStatus;
    }
    port def BatteryStatusPort {
        out item batteryLevel : BatteryLevel;
    }
    port def BatteryPowerPort {
        out item energy : ElectricalEnergy;
    }
    port def SafetyStatusPort {
        out item safetyStop : SafetyStop;
    }
    port def PersonDetectionPort {
        in item personSignature : PersonSignature;
    }
    port def ChargingPowerPort {
        out item energy : ElectricalEnergy;
    }

    // ---------------- Structure ----------------
    part def WarehouseManagementSystem {
        port orderPort : TransportOrderPort;
        port reportPort : ~OrderReportPort;
    }
    part def Person;

    part def FleetManager {
        port orderIn : ~TransportOrderPort;
        port reportOut : OrderReportPort;
        port agvLink : FleetLinkPort;
    }

    part def FleetCommUnit {
        port fleetLink : FleetLinkPort;
        port commToCtrl : CtrlLinkPort;
    }

    part def VehicleController {
        port ctrlToComm : CtrlLinkPort;
        port navCmd : NavPort;
        port driveCmd : DriveCommandPort;
        port liftCmd : LiftCommandPort;
        port batteryIn : ~BatteryStatusPort;
        port safetyIn : ~SafetyStatusPort;
        attribute maxSpeedUnloaded : SpeedValue = 2 [m/s];
        attribute maxSpeedLoaded : SpeedValue = 1.2 [m/s];
        attribute chargeThreshold : Real = 20;
    }

    part def NavigationUnit {
        port navLink : ~NavPort;
    }

    part def DriveUnit {
        port driveIn : ~DriveCommandPort;
        port safeStopIn : ~SafetyStatusPort;
        port driveEnergy : ~BatteryPowerPort;
    }

    part def LiftUnit {
        port liftIn : ~LiftCommandPort;
        port liftEnergy : ~BatteryPowerPort;
        attribute ratedLoad : MassValue = 1000 [kg];
        attribute placementAccuracy : LengthValue = 0.01 [m];
    }

    part def SafetyUnit {
        port safetyOut : SafetyStatusPort;
        port personSense : PersonDetectionPort;
        attribute detectionDistance : LengthValue = 1 [m];
    }

    part def BatteryManager {
        port batteryOut : BatteryStatusPort;
        port powerOut : BatteryPowerPort;
        port chargeIn : ~ChargingPowerPort;
    }

    part def Agv {
        port fleetLink : FleetLinkPort;
        port chargePort : ~ChargingPowerPort;
        attribute maxPalletLoad : MassValue = 1000 [kg];

        part fleetCommUnit : FleetCommUnit;
        part vehicleController : VehicleController;
        part navigationUnit : NavigationUnit;
        part driveUnit : DriveUnit;
        part liftUnit : LiftUnit;
        part safetyUnit : SafetyUnit;
        part batteryManager : BatteryManager;

        bind fleetLink = fleetCommUnit.fleetLink;
        bind chargePort = batteryManager.chargeIn;

        connect fleetCommUnit.commToCtrl to vehicleController.ctrlToComm;
        connect vehicleController.navCmd to navigationUnit.navLink;
        connect vehicleController.driveCmd to driveUnit.driveIn;
        connect vehicleController.liftCmd to liftUnit.liftIn;
        connect batteryManager.batteryOut to vehicleController.batteryIn;
        connect safetyUnit.safetyOut to vehicleController.safetyIn;
        connect safetyUnit.safetyOut to driveUnit.safeStopIn;
        connect batteryManager.powerOut to driveUnit.driveEnergy;
        connect batteryManager.powerOut to liftUnit.liftEnergy;
    }

    part def ChargingStation {
        port chargeOut : ChargingPowerPort;
    }

    part def AgvTransportSystem {
        attribute palletMovementsPerHour : Real;

        part wms : WarehouseManagementSystem;
        part person : Person;
        part fleetManager : FleetManager;
        part agv : Agv[1..*];
        part chargingStation : ChargingStation[1..*];

        connect wms.orderPort to fleetManager.orderIn;
        connect fleetManager.reportOut to wms.reportPort;
        connect fleetManager.agvLink to agv.fleetLink;
        connect chargingStation.chargeOut to agv.chargePort;
    }

    part agvTransportSystem : AgvTransportSystem;

    // ---------------- Requirements ----------------
    requirement <'AGV-01'> transportOrderAssignment {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }

    requirement <'AGV-02'> guidelessNavigation {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
    }

    requirement <'AGV-03'> palletLifting {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        subject liftUnit : LiftUnit;
        attribute palletLoadLimit : MassValue = 1000 [kg];
        require constraint { liftUnit.ratedLoad >= palletLoadLimit }
    }

    requirement <'AGV-04'> aisleDeconfliction {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
    }

    requirement <'AGV-05'> chargingTrigger {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        subject vehicleController : VehicleController;
        attribute batteryLimit : Real = 20;
        require constraint { vehicleController.chargeThreshold <= batteryLimit }
    }

    requirement <'AGV-06'> orderCompletionReport {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }

    requirement <'AGV-07'> personStop {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        subject safetyUnit : SafetyUnit;
        attribute distanceLimit : LengthValue = 1 [m];
        require constraint { safetyUnit.detectionDistance >= distanceLimit }
    }

    requirement <'AGV-08'> speedLimits {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        subject vehicleController : VehicleController;
        attribute unloadedLimit : SpeedValue = 2 [m/s];
        attribute loadedLimit : SpeedValue = 1.2 [m/s];
        require constraint { vehicleController.maxSpeedUnloaded <= unloadedLimit }
        require constraint { vehicleController.maxSpeedLoaded <= loadedLimit }
    }

    requirement <'AGV-09'> fleetThroughput {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        subject sys : AgvTransportSystem;
        attribute minThroughput : Real = 120;
        require constraint { sys.palletMovementsPerHour >= minThroughput }
    }

    requirement <'AGV-10'> palletPlacementAccuracy {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        subject liftUnit : LiftUnit;
        attribute accuracyLimit : LengthValue = 0.01 [m];
        require constraint { liftUnit.placementAccuracy <= accuracyLimit }
    }

    requirement <'AGV-11'> commLossSafeStop {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
    }

    // ---------------- Satisfaction ----------------
    satisfy transportOrderAssignment by agvTransportSystem.fleetManager;
    satisfy guidelessNavigation by agvTransportSystem.agv.navigationUnit;
    satisfy palletLifting by agvTransportSystem.agv.liftUnit;
    satisfy aisleDeconfliction by agvTransportSystem.fleetManager;
    satisfy chargingTrigger by agvTransportSystem.agv.vehicleController;
    satisfy orderCompletionReport by agvTransportSystem.fleetManager;
    satisfy personStop by agvTransportSystem.agv.safetyUnit;
    satisfy speedLimits by agvTransportSystem.agv.vehicleController;
    satisfy fleetThroughput by agvTransportSystem.fleetManager;
    satisfy fleetThroughput by agvTransportSystem.agv;
    satisfy palletPlacementAccuracy by agvTransportSystem.agv.liftUnit;
    satisfy commLossSafeStop by agvTransportSystem.agv.vehicleController;

    // ---------------- Verification ----------------
    verification verifyOrderAssignment {
        doc /* Test: inject transport orders from a WMS simulator; check assignment to available AGVs and completion reports. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify transportOrderAssignment;
            verify orderCompletionReport;
        }
    }

    verification verifyGuidelessNavigation {
        doc /* Demonstration: AGV reaches pick-up, drop-off and charging locations without guide lines. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify guidelessNavigation;
        }
    }

    verification verifyPalletLifting {
        doc /* Test: lift and lower EUR pallets loaded up to 1,000 kg. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify palletLifting;
        }
    }

    verification verifyAisleDeconfliction {
        doc /* Test: two AGVs request the same aisle segment in opposite directions; only one is granted. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify aisleDeconfliction;
        }
    }

    verification verifyChargingTrigger {
        doc /* Test: lower battery level below 20 % and verify drive to a free charging station. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify chargingTrigger;
        }
    }

    verification verifyPersonStop {
        doc /* Test: present a person or test body within 1 m in the direction of travel; AGV stops before contact. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify personStop;
        }
    }

    verification verifySpeedLimits {
        doc /* Test: measure maximum speed unloaded and loaded. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify speedLimits;
        }
    }

    verification verifyThroughput {
        doc /* Analysis: discrete-event simulation, confirmed in a site acceptance run. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify fleetThroughput;
        }
    }

    verification verifyPlacementAccuracy {
        doc /* Test: measure pallet position at drop-off locations over repeated cycles. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify palletPlacementAccuracy;
        }
    }

    verification verifyCommLossBehaviour {
        doc /* Test: interrupt the wireless link; AGV stops safely, waits and resumes after reconnection. */
        subject testSubject : AgvTransportSystem;
        objective {
            verify commLossSafeStop;
        }
    }
}
```