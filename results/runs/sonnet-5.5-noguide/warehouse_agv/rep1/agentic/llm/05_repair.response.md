```sysml
package AgvFleetSystem {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Items =====
    item def TransportOrder;
    item def OrderCompletion;
    item def TransportAssignment;
    item def RouteRequest;
    item def RouteReservation;
    item def AgvStatus;
    item def LinkState;
    item def MotionCommand;
    item def LiftCommand;
    item def StopCommand;
    item def ChargeRequest;
    item def ElectricalEnergy;

    // ===== Port definitions =====
    port def WmsInterfacePort {
        inout item transportOrder : TransportOrder;
        inout item orderCompletion : OrderCompletion;
    }
    port def FleetLinkPort {
        inout item transportAssignment : TransportAssignment;
        inout item routeReservation : RouteReservation;
        inout item agvStatus : AgvStatus;
    }
    port def RouteCoordinationPort {
        inout item routeRequest : RouteRequest;
        inout item routeReservation : RouteReservation;
    }
    port def AgvMissionPort {
        inout item transportAssignment : TransportAssignment;
        inout item routeReservation : RouteReservation;
        inout item agvStatus : AgvStatus;
    }
    port def LinkStatePort {
        out item linkState : LinkState;
    }
    port def MotionCommandPort {
        out item motionCommand : MotionCommand;
    }
    port def LiftCommandPort {
        out item liftCommand : LiftCommand;
    }
    port def ChargeRequestPort {
        out item chargeRequest : ChargeRequest;
    }
    port def SafetyStopPort {
        out item stopCommand : StopCommand;
    }
    port def ChargingPort {
        inout item electricalEnergy : ElectricalEnergy;
    }

    // ===== Interface definitions =====
    interface def WmsOrderInterface {
        end port wmsSide : WmsInterfacePort;
        end port fleetSide : WmsInterfacePort;
    }
    interface def FleetWirelessInterface {
        end port fleetSide : FleetLinkPort;
        end port agvSide : FleetLinkPort;
    }
    interface def RouteCoordinationInterface {
        end port orderSide : RouteCoordinationPort;
        end port trafficSide : RouteCoordinationPort;
    }
    interface def AgvInternalInterface {
        end port sourceSide;
        end port targetSide;
    }
    interface def ChargingInterface {
        end port agvSide : ChargingPort;
        end port stationSide : ChargingPort;
    }

    // ===== Part definitions =====
    part def Wms {
        port fleetInterface : WmsInterfacePort;
    }

    part def OrderManager {
        port wmsInterface : WmsInterfacePort;
        port trafficLink : RouteCoordinationPort;
    }

    part def TrafficManager {
        port orderLink : RouteCoordinationPort;
    }

    part def FleetManager {
        port agvLink : FleetLinkPort;
        attribute requiredThroughput : Real = 120; // pallet movements per hour (AGV-09)
        part orderManager : OrderManager;
        part trafficManager : TrafficManager;
    }

    part def AgvCommUnit {
        port fleetLink : FleetLinkPort;
        port missionLink : AgvMissionPort;
        port linkStateOut : LinkStatePort;
    }

    part def NavigationUnit {
        port missionLink : AgvMissionPort;
        port motionCmdOut : MotionCommandPort;
        port liftCmdOut : LiftCommandPort;
        port chargeRequestIn : ~ChargeRequestPort;
        attribute dropOffPositionTolerance : Real = 10; // mm (AGV-10)
    }

    part def LoadHandler {
        port liftCmdIn : ~LiftCommandPort;
        attribute ratedLoad : Real = 1000; // kg (AGV-03)
        attribute placementAccuracy : Real = 10; // mm (AGV-10)
    }

    part def DriveUnit {
        port motionCmdIn : ~MotionCommandPort;
        port safetyStopIn : ~SafetyStopPort;
        attribute maxSpeedUnloaded : Real = 2; // m/s (AGV-08)
        attribute maxSpeedLoaded : Real = 1.2; // m/s (AGV-08)
    }

    part def PowerManager {
        port chargeRequestOut : ChargeRequestPort;
        port chargerPort : ChargingPort;
        attribute chargeTriggerLevel : Real = 20; // % (AGV-05)
    }

    part def SafetyController {
        port linkStateIn : ~LinkStatePort;
        port stopOut : SafetyStopPort;
        attribute personStopDistance : Real = 1; // m (AGV-07)
    }

    part def Agv {
        attribute movementsPerHourTarget : Real; // pallet movements per hour (AGV-09)
        part commUnit : AgvCommUnit;
        part navigationUnit : NavigationUnit;
        part loadHandler : LoadHandler;
        part driveUnit : DriveUnit;
        part powerManager : PowerManager;
        part safetyController : SafetyController;

        interface commToNavigation : AgvInternalInterface connect
            sourceSide ::> commUnit.missionLink to targetSide ::> navigationUnit.missionLink;
        interface commToSafety : AgvInternalInterface connect
            sourceSide ::> commUnit.linkStateOut to targetSide ::> safetyController.linkStateIn;
        interface navigationToDrive : AgvInternalInterface connect
            sourceSide ::> navigationUnit.motionCmdOut to targetSide ::> driveUnit.motionCmdIn;
        interface navigationToLoadHandler : AgvInternalInterface connect
            sourceSide ::> navigationUnit.liftCmdOut to targetSide ::> loadHandler.liftCmdIn;
        interface safetyToDrive : AgvInternalInterface connect
            sourceSide ::> safetyController.stopOut to targetSide ::> driveUnit.safetyStopIn;
        interface powerToNavigation : AgvInternalInterface connect
            sourceSide ::> powerManager.chargeRequestOut to targetSide ::> navigationUnit.chargeRequestIn;
    }

    part def ChargingStation {
        port agvPort : ChargingPort;
    }

    part def AgvFleetSystemDef;

    // ===== Requirements =====
    requirement <'AGV-01'> orderAssignment {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }
    requirement <'AGV-02'> guidelessNavigation {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
    }
    requirement <'AGV-03'> palletLifting {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        attribute palletLoad : Real; // kg
        require constraint { palletLoad <= 1000 }
    }
    requirement <'AGV-04'> opposingTrafficPrevention {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
    }
    requirement <'AGV-05'> lowBatteryCharging {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        attribute chargingTriggerLevel : Real; // %
        require constraint { chargingTriggerLevel <= 20 }
    }
    requirement <'AGV-06'> completionReporting {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }
    requirement <'AGV-07'> personStop {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        attribute personDetectionDistance : Real; // m
        require constraint { personDetectionDistance <= 1 }
    }
    requirement <'AGV-08'> maxSpeed {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        attribute maxSpeedUnloaded : Real; // m/s
        attribute maxSpeedLoaded : Real; // m/s
        require constraint { maxSpeedUnloaded <= 2 }
        require constraint { maxSpeedLoaded <= 1.2 }
    }
    requirement <'AGV-09'> fleetThroughput {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        attribute throughput : Real; // pallet movements per hour
        require constraint { throughput >= 120 }
    }
    requirement <'AGV-10'> positioningAccuracy {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        attribute positioningError : Real; // mm, absolute deviation
        require constraint { positioningError <= 10 }
    }
    requirement <'AGV-11'> commLossSafeStop {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
    }

    // ===== System =====
    part agvFleetSystem : AgvFleetSystemDef {
        part wms : Wms;
        part fleetManager : FleetManager;
        part agv : Agv[1..*];
        part chargingStation : ChargingStation[1..*];

        interface wmsToOrderManager : WmsOrderInterface connect
            wmsSide ::> wms.fleetInterface to fleetSide ::> fleetManager.orderManager.wmsInterface;
        interface orderToTraffic : RouteCoordinationInterface connect
            orderSide ::> fleetManager.orderManager.trafficLink to trafficSide ::> fleetManager.trafficManager.orderLink;
        interface fleetToAgv : FleetWirelessInterface connect
            fleetSide ::> fleetManager.agvLink to agvSide ::> agv.commUnit.fleetLink;
        interface agvToCharger : ChargingInterface connect
            agvSide ::> agv.powerManager.chargerPort to stationSide ::> chargingStation.agvPort;

        satisfy 'AGV-01' by agvFleetSystem.fleetManager.orderManager;
        satisfy 'AGV-02' by agvFleetSystem.agv.navigationUnit;
        satisfy 'AGV-03' by agvFleetSystem.agv.loadHandler;
        satisfy 'AGV-04' by agvFleetSystem.fleetManager.trafficManager;
        satisfy 'AGV-05' by agvFleetSystem.agv.powerManager;
        satisfy 'AGV-05' by agvFleetSystem.agv.navigationUnit;
        satisfy 'AGV-05' by agvFleetSystem.chargingStation;
        satisfy 'AGV-06' by agvFleetSystem.fleetManager.orderManager;
        satisfy 'AGV-07' by agvFleetSystem.agv.safetyController;
        satisfy 'AGV-07' by agvFleetSystem.agv.driveUnit;
        satisfy 'AGV-08' by agvFleetSystem.agv.driveUnit;
        satisfy 'AGV-09' by agvFleetSystem.fleetManager;
        satisfy 'AGV-09' by agvFleetSystem.agv;
        satisfy 'AGV-10' by agvFleetSystem.agv.navigationUnit;
        satisfy 'AGV-10' by agvFleetSystem.agv.loadHandler;
        satisfy 'AGV-11' by agvFleetSystem.agv.commUnit;
        satisfy 'AGV-11' by agvFleetSystem.agv.safetyController;
    }

    // ===== Verification cases =====
    verification def VerificationCase;

    verification orderAssignmentTest : VerificationCase {
        doc /* Inject WMS orders; check assignment to an available AGV and completion report to the WMS. Method: test. */
        subject sut : FleetManager;
        objective {
            verify 'AGV-01';
            verify 'AGV-06';
        }
    }
    verification guidelessNavigationDemo : VerificationCase {
        doc /* Demonstrate pick-up and drop-off runs on a floor without guide lines. Method: demonstration. */
        subject sut : Agv;
        objective { verify 'AGV-02'; }
    }
    verification palletLoadTest : VerificationCase {
        doc /* Lift and lower a EUR pallet loaded to 1,000 kg. Method: test. */
        subject sut : LoadHandler;
        objective { verify 'AGV-03'; }
    }
    verification opposingTrafficSimulation : VerificationCase {
        doc /* Simulate head-on route requests in one aisle segment; opposing entry never granted. Method: analysis. */
        subject sut : TrafficManager;
        objective { verify 'AGV-04'; }
    }
    verification lowBatteryChargingTest : VerificationCase {
        doc /* Lower battery below 20 % and check the AGV drives to a free charging station. Method: test. */
        subject sut : Agv;
        objective { verify 'AGV-05'; }
    }
    verification personStopTest : VerificationCase {
        doc /* Present a person dummy at 1 m in direction of travel at maximum speed; AGV stops before contact. Method: test. */
        subject sut : Agv;
        objective { verify 'AGV-07'; }
    }
    verification speedLimitTest : VerificationCase {
        doc /* Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s). Method: test. */
        subject sut : DriveUnit;
        objective { verify 'AGV-08'; }
    }
    verification throughputSimulation : VerificationCase {
        doc /* Discrete-event simulation plus site trial showing at least 120 movements per hour. Method: analysis. */
        subject sut : AgvFleetSystemDef;
        objective { verify 'AGV-09'; }
    }
    verification positioningAccuracyTest : VerificationCase {
        doc /* Measure pallet pose at drop-off over repeated runs; within ±10 mm. Method: test. */
        subject sut : Agv;
        objective { verify 'AGV-10'; }
    }
    verification commLossTest : VerificationCase {
        doc /* Interrupt fleet link during motion; AGV stops safely, stays stopped, resumes only after reconnection. Method: test. */
        subject sut : Agv;
        objective { verify 'AGV-11'; }
    }
}
```