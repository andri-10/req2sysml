```sysml
package AGVFleetModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Attribute and item definitions =====
    attribute def TransportOrder {
        attribute orderId : String;
        attribute pickupLocation : String;
        attribute dropoffLocation : String;
    }
    attribute def CompletionReport {
        attribute orderId : String;
    }
    item def Pallet {
        attribute loadMass : MassValue;
    }
    item def EURPallet :> Pallet;
    item def Person;

    // ===== Port definitions =====
    port def OrderPort {
        out item completion : CompletionReport;
        in item order : TransportOrder;
    }
    port def WMSInterfacePort {
        out item order : TransportOrder;
        in item completion : CompletionReport;
    }
    port def FleetCommPort;
    port def AGVCommPort;
    port def ChargePort;

    // ===== Part definitions =====
    part def WarehouseManagementSystem {
        port wmsPort : WMSInterfacePort;
    }

    part def NavigationUnit {
        attribute positionAccuracy : LengthValue;
    }
    part def LiftMechanism {
        attribute ratedLoad : MassValue;
        action lift;
        action lower;
    }
    part def PersonDetector {
        attribute detectionRange : LengthValue;
    }
    part def Battery {
        attribute chargeLevel : Real; // percent
    }
    part def DriveUnit {
        attribute maxSpeedUnloaded : SpeedValue;
        attribute maxSpeedLoaded : SpeedValue;
    }

    part def AGV {
        attribute isLoaded : Boolean;
        attribute currentSpeed : SpeedValue;
        attribute batteryLevel : Real; // percent
        attribute maxSpeedUnloaded : SpeedValue;
        attribute maxSpeedLoaded : SpeedValue;
        attribute loadCapacity : MassValue;
        attribute dropoffAccuracy : LengthValue;
        attribute personStopDistance : LengthValue;
        attribute commConnected : Boolean;
        port commPort : AGVCommPort;
        port chargePort : ChargePort;
        part navigation : NavigationUnit;
        part lift : LiftMechanism;
        part detector : PersonDetector;
        part battery : Battery;
        part drive : DriveUnit;
        action navigateToLocation;
        action driveToCharger;
        action stopBeforeContact;
        action safeStop;
    }

    part def AisleSegment {
        attribute segmentId : String;
    }
    part def ChargingStation {
        attribute isFree : Boolean;
        port chargePort : ChargePort;
    }

    part def FleetManager {
        attribute throughput : Real; // pallet movements per hour
        port wmsPort : OrderPort;
        port agvComm : FleetCommPort;
        action receiveOrder;
        action assignOrder;
        action preventOpposingEntry;
        action reportCompletion;
    }

    part def AGVFleetSystem {
        attribute floorArea : Real; // square metres
        attribute palletMovementsPerHour : Real;
        part fleetManager : FleetManager;
        part agvs : AGV[1..*];
        part aisleSegments : AisleSegment[1..*];
        part chargingStations : ChargingStation[1..*];
    }

    // ===== Usages =====
    part wms : WarehouseManagementSystem;
    part agvFleet : AGVFleetSystem {
        attribute :>> floorArea = 18000;
    }

    connection wmsToFleet connect wms.wmsPort to agvFleet.fleetManager.wmsPort;

    // ===== Constraints =====
    constraint def MaxSpeedConstraint {
        in loaded : Boolean;
        in speed : SpeedValue;
        in vUnloaded : SpeedValue;
        in vLoaded : SpeedValue;
        (loaded and speed <= vLoaded) or (not loaded and speed <= vUnloaded)
    }
    constraint def LowBatteryConstraint {
        in level : Real;
        in threshold : Real;
        level < threshold
    }
    constraint def ThroughputConstraint {
        in rate : Real;
        in minRate : Real;
        rate >= minRate
    }
    constraint def AccuracyConstraint {
        in error : LengthValue;
        in tolerance : LengthValue;
        error <= tolerance
    }
    constraint def LoadConstraint {
        in load : MassValue;
        in maxLoad : MassValue;
        load <= maxLoad
    }
    constraint def PersonDistanceConstraint {
        in distance : LengthValue;
        in limit : LengthValue;
        distance <= limit
    }

    // ===== Requirements =====
    requirement <'AGV-01'> assignTransportOrders {
        doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. */
    }
    requirement <'AGV-02'> guidelineFreeNavigation {
        doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. */
    }
    requirement <'AGV-03'> palletLifting {
        doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. */
        attribute maxLoad : MassValue;
    }
    requirement <'AGV-04'> aisleDeconfliction {
        doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. */
    }
    requirement <'AGV-05'> lowBatteryCharging {
        doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. */
        attribute threshold : Real = 20;
    }
    requirement <'AGV-06'> reportCompletion {
        doc /* The fleet manager shall report the completion of each transport order to the WMS. */
    }
    requirement <'AGV-07'> personStop {
        doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. */
        attribute detectionDistance : LengthValue;
    }
    requirement <'AGV-08'> maxSpeed {
        doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. */
        attribute unloadedLimit : SpeedValue;
        attribute loadedLimit : SpeedValue;
    }
    requirement <'AGV-09'> throughputReq {
        doc /* The fleet shall handle at least 120 pallet movements per hour. */
        attribute minMovementsPerHour : Real = 120;
    }
    requirement <'AGV-10'> dropoffAccuracyReq {
        doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. */
        attribute tolerance : LengthValue;
    }
    requirement <'AGV-11'> commLossSafeStop {
        doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. */
    }

    // ===== Satisfaction =====
    satisfy requirement 'AGV-01' by agvFleet.fleetManager;
    satisfy requirement 'AGV-02' by agvFleet.agvs;
    satisfy requirement 'AGV-03' by agvFleet.agvs;
    satisfy requirement 'AGV-04' by agvFleet.fleetManager;
    satisfy requirement 'AGV-05' by agvFleet.agvs;
    satisfy requirement 'AGV-06' by agvFleet.fleetManager;
    satisfy requirement 'AGV-07' by agvFleet.agvs;
    satisfy requirement 'AGV-08' by agvFleet.agvs;
    satisfy requirement 'AGV-09' by agvFleet;
    satisfy requirement 'AGV-10' by agvFleet.agvs;
    satisfy requirement 'AGV-11' by agvFleet.agvs;

    // ===== Verification =====
    verification def VerificationCase_Base {
        subject sut : AGVFleetSystem;
        objective { doc /* Base verification definition. */ }
    }

    verification def VerifyAssignment :> VerificationCase_Base {
        objective { verify 'AGV-01'; }
    }
    verification def VerifyNavigation :> VerificationCase_Base {
        objective { verify 'AGV-02'; }
    }
    verification def VerifyLifting :> VerificationCase_Base {
        objective { verify 'AGV-03'; }
    }
    verification def VerifyAisleDeconfliction :> VerificationCase_Base {
        objective { verify 'AGV-04'; }
    }
    verification def VerifyCharging :> VerificationCase_Base {
        objective { verify 'AGV-05'; }
    }
    verification def VerifyReporting :> VerificationCase_Base {
        objective { verify 'AGV-06'; }
    }
    verification def VerifyPersonStop :> VerificationCase_Base {
        objective { verify 'AGV-07'; }
    }
    verification def VerifyMaxSpeed :> VerificationCase_Base {
        objective { verify 'AGV-08'; }
    }
    verification def VerifyThroughput :> VerificationCase_Base {
        objective { verify 'AGV-09'; }
    }
    verification def VerifyAccuracy :> VerificationCase_Base {
        objective { verify 'AGV-10'; }
    }
    verification def VerifyCommLoss :> VerificationCase_Base {
        objective { verify 'AGV-11'; }
    }

    verification verifyAssignment : VerifyAssignment;
    verification verifyNavigation : VerifyNavigation;
    verification verifyLifting : VerifyLifting;
    verification verifyAisleDeconfliction : VerifyAisleDeconfliction;
    verification verifyCharging : VerifyCharging;
    verification verifyReporting : VerifyReporting;
    verification verifyPersonStop : VerifyPersonStop;
    verification verifyMaxSpeed : VerifyMaxSpeed;
    verification verifyThroughput : VerifyThroughput;
    verification verifyAccuracy : VerifyAccuracy;
    verification verifyCommLoss : VerifyCommLoss;
}
```