```sysml
package PipelineInspectionSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def GnssPosition;
    item def BatteryStatus;
    item def ObstacleReport;
    item def LinkStatus;
    item def MissionCommand;
    item def PropulsionCommand;
    item def GnssSignal;
    item def ThermalImage;
    item def AnomalyReport;
    item def RadioFrame;
    item def OperatorInteraction;

    // ---------------- Ports ----------------
    port def PositionPort { out item position : GnssPosition; }
    port def BatteryStatusPort { out item status : BatteryStatus; }
    port def ObstaclePort { out item report : ObstacleReport; }
    port def LinkStatusPort { out item status : LinkStatus; }
    port def CommandPort { out item command : MissionCommand; }
    port def PropulsionCommandPort { out item command : PropulsionCommand; }
    port def GnssSignalPort { out item signal : GnssSignal; }
    port def ThermalImagePort { out item image : ThermalImage; }
    port def AnomalyPort { out item report : AnomalyReport; }
    port def RadioPort { inout item radioFrame : RadioFrame; }
    port def OperatorPort { inout item interaction : OperatorInteraction; }

    // ---------------- Interfaces ----------------
    interface def PositionInterface {
        end source : PositionPort;
        end target : ~PositionPort;
    }
    interface def BatteryStatusInterface {
        end source : BatteryStatusPort;
        end target : ~BatteryStatusPort;
    }
    interface def ObstacleInterface {
        end source : ObstaclePort;
        end target : ~ObstaclePort;
    }
    interface def LinkStatusInterface {
        end source : LinkStatusPort;
        end target : ~LinkStatusPort;
    }
    interface def CommandInterface {
        end source : CommandPort;
        end target : ~CommandPort;
    }
    interface def PropulsionCommandInterface {
        end source : PropulsionCommandPort;
        end target : ~PropulsionCommandPort;
    }
    interface def ThermalImageInterface {
        end source : ThermalImagePort;
        end target : ~ThermalImagePort;
    }
    interface def AnomalyInterface {
        end source : AnomalyPort;
        end target : ~AnomalyPort;
    }
    interface def RadioInterface {
        end source : RadioPort;
        end target : RadioPort;
    }
    interface def OperatorInterface_ {
        end source : OperatorPort;
        end target : OperatorPort;
    }

    // ---------------- Part definitions ----------------
    part def FlightController {
        port positionIn : ~PositionPort;
        port batteryStatusIn : ~BatteryStatusPort;
        port obstacleIn : ~ObstaclePort;
        port linkStatusIn : ~LinkStatusPort;
        port missionCommandIn : ~CommandPort;
        port propulsionCmdOut : PropulsionCommandPort;
        attribute batteryReturnThreshold : Real = 25;
        attribute linkLossTimeout : DurationValue = 10 [s];
        attribute maxAltitudeAgl : LengthValue = 120 [m];
    }

    part def NavigationUnit {
        port positionOut : PositionPort;
        port gnssIn : ~GnssSignalPort;
    }

    part def PowerSystem {
        port batteryStatusOut : BatteryStatusPort;
    }

    part def PropulsionSystem {
        port propulsionCmdIn : ~PropulsionCommandPort;
    }

    part def ObstacleSensor {
        port obstacleOut : ObstaclePort;
        attribute minDetectableObstacleSize : LengthValue = 0.5 [m];
    }

    part def ThermalCamera {
        port imageOut : ThermalImagePort;
    }

    part def AnomalyDetector {
        port imageIn : ~ThermalImagePort;
        port positionIn : ~PositionPort;
        port anomalyOut : AnomalyPort;
    }

    part def DroneDatalinkTerminal {
        port anomalyIn : ~AnomalyPort;
        port commandOut : CommandPort;
        port linkStatusOut : LinkStatusPort;
        port radioLink : RadioPort;
        attribute minRange : LengthValue = 5 [km];
    }

    part def GroundDatalinkTerminal {
        port radioLink : RadioPort;
        port anomalyOut : AnomalyPort;
        port commandIn : ~CommandPort;
    }

    part def OperatorInterface {
        port anomalyIn : ~AnomalyPort;
        port commandOut : CommandPort;
        port operatorPort : OperatorPort;
    }

    part def Operator {
        port operatorPort : OperatorPort;
    }

    part def Drone {
        attribute flightEndurance : DurationValue = 40 [min];
        attribute maxOperationalWindSpeed : SpeedValue = 12 [m/s];

        part flightController : FlightController;
        part navigationUnit : NavigationUnit;
        part powerSystem : PowerSystem;
        part propulsionSystem : PropulsionSystem;
        part obstacleSensor : ObstacleSensor;
        part thermalCamera : ThermalCamera;
        part anomalyDetector : AnomalyDetector;
        part droneDatalink : DroneDatalinkTerminal;

        interface navToFlight : PositionInterface connect
            source ::> navigationUnit.positionOut to target ::> flightController.positionIn;
        interface navToDetector : PositionInterface connect
            source ::> navigationUnit.positionOut to target ::> anomalyDetector.positionIn;
        interface powerToFlight : BatteryStatusInterface connect
            source ::> powerSystem.batteryStatusOut to target ::> flightController.batteryStatusIn;
        interface obstacleToFlight : ObstacleInterface connect
            source ::> obstacleSensor.obstacleOut to target ::> flightController.obstacleIn;
        interface linkToFlight : LinkStatusInterface connect
            source ::> droneDatalink.linkStatusOut to target ::> flightController.linkStatusIn;
        interface commandToFlight : CommandInterface connect
            source ::> droneDatalink.commandOut to target ::> flightController.missionCommandIn;
        interface flightToPropulsion : PropulsionCommandInterface connect
            source ::> flightController.propulsionCmdOut to target ::> propulsionSystem.propulsionCmdIn;
        interface cameraToDetector : ThermalImageInterface connect
            source ::> thermalCamera.imageOut to target ::> anomalyDetector.imageIn;
        interface detectorToLink : AnomalyInterface connect
            source ::> anomalyDetector.anomalyOut to target ::> droneDatalink.anomalyIn;
    }

    part def GroundControlStation {
        part groundDatalink : GroundDatalinkTerminal;
        part operatorInterface : OperatorInterface;

        port operatorPort : OperatorPort;

        interface groundToOperatorInterface : AnomalyInterface connect
            source ::> groundDatalink.anomalyOut to target ::> operatorInterface.anomalyIn;
        interface operatorInterfaceToGround : CommandInterface connect
            source ::> operatorInterface.commandOut to target ::> groundDatalink.commandIn;
    }

    part def PipelineInspectionSystem {
        part drone : Drone;
        part groundControlStation : GroundControlStation;
        part operator : Operator;

        interface radioConnection : RadioInterface connect
            source ::> drone.droneDatalink.radioLink to target ::> groundControlStation.groundDatalink.radioLink;
        interface operatorToStation : OperatorInterface_ connect
            source ::> operator.operatorPort to target ::> groundControlStation.operatorInterface.operatorPort;
    }

    part pipelineInspectionSystem : PipelineInspectionSystem;

    // ---------------- Requirements ----------------
    requirement <'DM-1'> autonomousWaypointFlight {
        doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }

    requirement <'DM-2'> thermalImageCapture {
        doc /* The drone shall capture thermal images of the pipeline during flight. */
    }

    requirement <'DM-3'> anomalyDetection {
        doc /* The system shall detect temperature anomalies that indicate possible leaks. */
    }

    requirement <'DM-4'> anomalyTransmission {
        doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
    }

    requirement <'DM-5'> lowBatteryReturn {
        doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
        subject flightController : FlightController;
        attribute triggerLevel : Real = 25;
        require constraint { flightController.batteryReturnThreshold == triggerLevel }
    }

    requirement <'DM-6'> datalinkLossReturn {
        doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        subject flightController : FlightController;
        attribute maxLossDuration : DurationValue = 10 [s];
        require constraint { flightController.linkLossTimeout == maxLossDuration }
    }

    requirement <'DM-7'> operatorAbort {
        doc /* The operator shall be able to abort the mission from the ground control station at any time. */
    }

    requirement <'DM-8'> flightEndurance {
        doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        subject drone : Drone;
        attribute minEndurance : DurationValue = 40 [min];
        require constraint { drone.flightEndurance >= minEndurance }
    }

    requirement <'DM-9'> datalinkRange {
        doc /* The datalink shall have a range of at least 5 km in line of sight. */
        subject droneDatalink : DroneDatalinkTerminal;
        attribute requiredRange : LengthValue = 5 [km];
        require constraint { droneDatalink.minRange >= requiredRange }
    }

    requirement <'DM-10'> obstacleAvoidance {
        doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        subject obstacleSensor : ObstacleSensor;
        attribute obstacleSizeLimit : LengthValue = 0.5 [m];
        require constraint { obstacleSensor.minDetectableObstacleSize <= obstacleSizeLimit }
    }

    requirement <'DM-11'> windOperation {
        doc /* The drone shall be operable in wind speeds up to 12 m/s. */
        subject drone : Drone;
        attribute requiredWindSpeed : SpeedValue = 12 [m/s];
        require constraint { drone.maxOperationalWindSpeed >= requiredWindSpeed }
    }

    requirement <'DM-12'> altitudeLimit {
        doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
        subject flightController : FlightController;
        attribute altitudeCeiling : LengthValue = 120 [m];
        require constraint { flightController.maxAltitudeAgl <= altitudeCeiling }
    }

    // ---------------- Satisfaction ----------------
    satisfy autonomousWaypointFlight by pipelineInspectionSystem.drone.flightController;
    satisfy autonomousWaypointFlight by pipelineInspectionSystem.drone.navigationUnit;
    satisfy thermalImageCapture by pipelineInspectionSystem.drone.thermalCamera;
    satisfy anomalyDetection by pipelineInspectionSystem.drone.anomalyDetector;
    satisfy anomalyTransmission by pipelineInspectionSystem.drone.droneDatalink;
    satisfy anomalyTransmission by pipelineInspectionSystem.groundControlStation.groundDatalink;
    satisfy lowBatteryReturn by pipelineInspectionSystem.drone.flightController;
    satisfy datalinkLossReturn by pipelineInspectionSystem.drone.flightController;
    satisfy operatorAbort by pipelineInspectionSystem.groundControlStation.operatorInterface;
    satisfy flightEndurance by pipelineInspectionSystem.drone.powerSystem;
    satisfy datalinkRange by pipelineInspectionSystem.drone.droneDatalink;
    satisfy obstacleAvoidance by pipelineInspectionSystem.drone.obstacleSensor;
    satisfy windOperation by pipelineInspectionSystem.drone.propulsionSystem;
    satisfy altitudeLimit by pipelineInspectionSystem.drone.flightController;

    // ---------------- Verification ----------------
    verification waypointFlightTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify autonomousWaypointFlight; }
    }
    verification thermalCaptureTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify thermalImageCapture; }
    }
    verification anomalyDetectionTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify anomalyDetection; }
    }
    verification anomalyDownlinkTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify anomalyTransmission; }
    }
    verification lowBatteryRtlTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify lowBatteryReturn; }
    }
    verification linkLossRtlTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify datalinkLossReturn; }
    }
    verification abortDemonstration {
        subject testSubject : PipelineInspectionSystem;
        objective { verify operatorAbort; }
    }
    verification enduranceTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify flightEndurance; }
    }
    verification datalinkRangeTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify datalinkRange; }
    }
    verification obstacleAvoidanceTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify obstacleAvoidance; }
    }
    verification windOperationTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify windOperation; }
    }
    verification altitudeLimitTest {
        subject testSubject : PipelineInspectionSystem;
        objective { verify altitudeLimit; }
    }
}
```