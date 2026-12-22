```sysml
package PipelineInspectionSystemModel {

    // ===== Value types =====
    attribute def Real;
    attribute def DurationValue :> Real;

    // ===== Items =====
    item def GnssPosition;
    item def ObstacleReport;
    item def FlightModeCommand;
    item def RoutePlan;
    item def ThrustCommand;
    item def ThermalImage;
    item def AnomalyReport;
    item def BatteryStatus;
    item def ElectricalPower;
    item def LinkStatus;
    item def OperatorCommand;
    item def RadioFrame;

    // ===== Port definitions =====
    port def PositionPort { out item position : GnssPosition; }
    port def ObstaclePort { out item report : ObstacleReport; }
    port def SupervisorCommandPort { out item modeCommand : FlightModeCommand; }
    port def MissionPort { out item route : RoutePlan; }
    port def ThrustCommandPort { out item thrust : ThrustCommand; }
    port def ThermalImagePort { out item image : ThermalImage; }
    port def AnomalyPort { out item anomaly : AnomalyReport; }
    port def BatteryStatusPort { out item status : BatteryStatus; }
    port def PowerPort { out item power : ElectricalPower; }
    port def LinkStatusPort { out item linkStatus : LinkStatus; }
    port def OperatorCommandPort { out item command : OperatorCommand; }
    port def RadioLinkPort { inout item radioFrame : RadioFrame; }
    port def OperatorInterfacePort {
        inout item command : OperatorCommand;
        inout item anomaly : AnomalyReport;
    }

    // ===== Interface definitions =====
    interface def PositionInterface { end supplier : PositionPort; end consumer : ~PositionPort; }
    interface def ObstacleInterface { end supplier : ObstaclePort; end consumer : ~ObstaclePort; }
    interface def SupervisorCommandInterface { end supplier : SupervisorCommandPort; end consumer : ~SupervisorCommandPort; }
    interface def ThrustInterface { end supplier : ThrustCommandPort; end consumer : ~ThrustCommandPort; }
    interface def ThermalImageInterface { end supplier : ThermalImagePort; end consumer : ~ThermalImagePort; }
    interface def AnomalyInterface { end supplier : AnomalyPort; end consumer : ~AnomalyPort; }
    interface def BatteryStatusInterface { end supplier : BatteryStatusPort; end consumer : ~BatteryStatusPort; }
    interface def PowerInterface { end supplier : PowerPort; end consumer : ~PowerPort; }
    interface def LinkStatusInterface { end supplier : LinkStatusPort; end consumer : ~LinkStatusPort; }
    interface def OperatorCommandInterface { end supplier : OperatorCommandPort; end consumer : ~OperatorCommandPort; }
    interface def RadioLinkInterface { end airSide : RadioLinkPort; end groundSide : RadioLinkPort; }
    interface def OperatorStationInterface { end operatorSide : OperatorInterfacePort; end stationSide : OperatorInterfacePort; }

    // ===== Part definitions =====
    part def FlightController {
        port positionIn : ~PositionPort;
        port obstacleIn : ~ObstaclePort;
        port supervisorIn : ~SupervisorCommandPort;
        port missionIn : ~MissionPort;
        port thrustOut : ThrustCommandPort;
        port positionOut : PositionPort;
        attribute maxAltitudeAgl : Real = 120;            // m above ground level
        attribute minAvoidanceObstacleSize : Real = 0.5;  // m
    }

    part def GnssReceiver {
        port positionOut : PositionPort;
    }

    part def ThermalCamera {
        port imageOut : ThermalImagePort;
    }

    part def AnomalyDetector {
        port imageIn : ~ThermalImagePort;
        port positionIn : ~PositionPort;
        port anomalyOut : AnomalyPort;
    }

    part def ObstacleSensor {
        port obstacleOut : ObstaclePort;
        attribute minDetectableObstacleSize : Real = 0.5; // m
    }

    part def BatteryPack {
        port chargeOut : BatteryStatusPort;
        port powerOut : PowerPort;
        attribute minEndurance : DurationValue = 40;      // minutes
    }

    part def PropulsionUnit {
        port thrustIn : ~ThrustCommandPort;
        port powerIn : ~PowerPort;
        attribute maxOperatingWind : Real = 12;           // m/s
    }

    part def SafetySupervisor {
        port batteryIn : ~BatteryStatusPort;
        port linkStatusIn : ~LinkStatusPort;
        port commandIn : ~OperatorCommandPort;
        port modeOut : SupervisorCommandPort;
        attribute rtlBatteryThreshold : Real = 25;        // %
        attribute rtlLinkLossTimeout : DurationValue = 10; // s
    }

    part def AirborneDatalinkTerminal {
        port anomalyIn : ~AnomalyPort;
        port commandOut : OperatorCommandPort;
        port linkStatusOut : LinkStatusPort;
        port radioPort : RadioLinkPort;
        attribute minRangeLos : Real = 5;                 // km
    }

    part def Drone {
        part flightController : FlightController;
        part gnssReceiver : GnssReceiver;
        part thermalCamera : ThermalCamera;
        part anomalyDetector : AnomalyDetector;
        part obstacleSensor : ObstacleSensor;
        part batteryPack : BatteryPack;
        part propulsionUnit : PropulsionUnit;
        part safetySupervisor : SafetySupervisor;
        part airborneLink : AirborneDatalinkTerminal;

        interface gnssToFlightController : PositionInterface
            connect supplier ::> gnssReceiver.positionOut to consumer ::> flightController.positionIn;
        interface gnssToDetector : PositionInterface
            connect supplier ::> gnssReceiver.positionOut to consumer ::> anomalyDetector.positionIn;
        interface cameraToDetector : ThermalImageInterface
            connect supplier ::> thermalCamera.imageOut to consumer ::> anomalyDetector.imageIn;
        interface detectorToLink : AnomalyInterface
            connect supplier ::> anomalyDetector.anomalyOut to consumer ::> airborneLink.anomalyIn;
        interface obstacleToFlightController : ObstacleInterface
            connect supplier ::> obstacleSensor.obstacleOut to consumer ::> flightController.obstacleIn;
        interface batteryToSupervisor : BatteryStatusInterface
            connect supplier ::> batteryPack.chargeOut to consumer ::> safetySupervisor.batteryIn;
        interface linkStatusToSupervisor : LinkStatusInterface
            connect supplier ::> airborneLink.linkStatusOut to consumer ::> safetySupervisor.linkStatusIn;
        interface commandToSupervisor : OperatorCommandInterface
            connect supplier ::> airborneLink.commandOut to consumer ::> safetySupervisor.commandIn;
        interface supervisorToFlightController : SupervisorCommandInterface
            connect supplier ::> safetySupervisor.modeOut to consumer ::> flightController.supervisorIn;
        interface flightControllerToPropulsion : ThrustInterface
            connect supplier ::> flightController.thrustOut to consumer ::> propulsionUnit.thrustIn;
        interface batteryToPropulsion : PowerInterface
            connect supplier ::> batteryPack.powerOut to consumer ::> propulsionUnit.powerIn;
    }

    part def GroundControlStation {
        port radioPort : RadioLinkPort;
        port operatorPort : OperatorInterfacePort;
        attribute minRangeLos : Real = 5;                 // km
    }

    part def Operator {
        port stationPort : OperatorInterfacePort;
    }

    part def PipelineInspectionSystem {
        part drone : Drone;
        part groundControlStation : GroundControlStation;
        part operator : Operator;

        interface radioLink : RadioLinkInterface
            connect airSide ::> drone.airborneLink.radioPort to groundSide ::> groundControlStation.radioPort;
        interface operatorToStation : OperatorStationInterface
            connect operatorSide ::> operator.stationPort to stationSide ::> groundControlStation.operatorPort;
    }

    // ===== System usage =====
    part pipelineInspectionSystem : PipelineInspectionSystem;

    // ===== Requirements =====
    requirement <'DM-1'> waypointRoute {
        doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }

    requirement <'DM-2'> thermalImaging {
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
        require constraint { pipelineInspectionSystem.drone.safetySupervisor.rtlBatteryThreshold == 25 }
    }

    requirement <'DM-6'> linkLossReturn {
        doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        require constraint { pipelineInspectionSystem.drone.safetySupervisor.rtlLinkLossTimeout == 10 }
    }

    requirement <'DM-7'> operatorAbort {
        doc /* The operator shall be able to abort the mission from the ground control station at any time. */
    }

    requirement <'DM-8'> flightEndurance {
        doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        require constraint { pipelineInspectionSystem.drone.batteryPack.minEndurance >= 40 }
    }

    requirement <'DM-9'> datalinkRange {
        doc /* The datalink shall have a range of at least 5 km in line of sight. */
        require constraint { pipelineInspectionSystem.drone.airborneLink.minRangeLos >= 5 }
    }

    requirement <'DM-10'> obstacleAvoidance {
        doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        require constraint { pipelineInspectionSystem.drone.flightController.minAvoidanceObstacleSize <= 0.5 }
    }

    requirement <'DM-11'> windOperation {
        doc /* The drone shall be operable in wind speeds up to 12 m/s. */
        require constraint { pipelineInspectionSystem.drone.propulsionUnit.maxOperatingWind >= 12 }
    }

    requirement <'DM-12'> altitudeCeiling {
        doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
        require constraint { pipelineInspectionSystem.drone.flightController.maxAltitudeAgl <= 120 }
    }

    // ===== Allocations =====
    satisfy waypointRoute by pipelineInspectionSystem.drone.flightController;
    satisfy waypointRoute by pipelineInspectionSystem.drone.gnssReceiver;
    satisfy thermalImaging by pipelineInspectionSystem.drone.thermalCamera;
    satisfy anomalyDetection by pipelineInspectionSystem.drone.anomalyDetector;
    satisfy anomalyTransmission by pipelineInspectionSystem.drone.airborneLink;
    satisfy anomalyTransmission by pipelineInspectionSystem.groundControlStation;
    satisfy lowBatteryReturn by pipelineInspectionSystem.drone.safetySupervisor;
    satisfy linkLossReturn by pipelineInspectionSystem.drone.safetySupervisor;
    satisfy operatorAbort by pipelineInspectionSystem.groundControlStation;
    satisfy flightEndurance by pipelineInspectionSystem.drone.batteryPack;
    satisfy datalinkRange by pipelineInspectionSystem.drone.airborneLink;
    satisfy obstacleAvoidance by pipelineInspectionSystem.drone.obstacleSensor;
    satisfy obstacleAvoidance by pipelineInspectionSystem.drone.flightController;
    satisfy windOperation by pipelineInspectionSystem.drone.propulsionUnit;
    satisfy altitudeCeiling by pipelineInspectionSystem.drone.flightController;

    // ===== Verification cases =====
    verification def WaypointFlightTest {
        doc /* Method: test. Fly a pre-planned GNSS waypoint route along a test pipeline and check that it is followed autonomously. */
        subject sut : PipelineInspectionSystem;
        objective { verify waypointRoute; }
    }

    verification def ThermalCaptureTest {
        doc /* Method: test. Verify that thermal images of the pipeline are captured during flight. */
        subject sut : PipelineInspectionSystem;
        objective { verify thermalImaging; }
    }

    verification def AnomalyDetectionTest {
        doc /* Method: test. Present known hot/cold spots and check that they are detected. */
        subject sut : PipelineInspectionSystem;
        objective { verify anomalyDetection; }
    }

    verification def AnomalyDownlinkTest {
        doc /* Method: test. Check that the GCS receives detected anomalies with correct GNSS position. */
        subject sut : PipelineInspectionSystem;
        objective { verify anomalyTransmission; }
    }

    verification def LowBatteryRtlTest {
        doc /* Method: test. Simulate battery charge falling below 25 % and verify automatic return to launch. */
        subject sut : PipelineInspectionSystem;
        objective { verify lowBatteryReturn; }
    }

    verification def LinkLossRtlTest {
        doc /* Method: test. Interrupt the datalink for more than 10 s and verify return to launch. */
        subject sut : PipelineInspectionSystem;
        objective { verify linkLossReturn; }
    }

    verification def OperatorAbortDemo {
        doc /* Method: demonstration. Issue abort from the GCS at several mission phases and observe the drone's response. */
        subject sut : PipelineInspectionSystem;
        objective { verify operatorAbort; }
    }

    verification def EnduranceTest {
        doc /* Method: test. Fly with the thermal payload until the battery is depleted and confirm at least 40 minutes. */
        subject sut : PipelineInspectionSystem;
        objective { verify flightEndurance; }
    }

    verification def DatalinkRangeTest {
        doc /* Method: test. Measure datalink performance at 5 km line of sight. */
        subject sut : PipelineInspectionSystem;
        objective { verify datalinkRange; }
    }

    verification def ObstacleAvoidanceTest {
        doc /* Method: test. Fly toward obstacles slightly larger than 0.5 m and verify avoidance. */
        subject sut : PipelineInspectionSystem;
        objective { verify obstacleAvoidance; }
    }

    verification def WindOperationTest {
        doc /* Method: analysis. Analyse control authority and power margin in 12 m/s wind, supported by flight tests when conditions permit. */
        subject sut : PipelineInspectionSystem;
        objective { verify windOperation; }
    }

    verification def AltitudeCeilingTest {
        doc /* Method: test. Command waypoints above 120 m AGL and verify the ceiling is not exceeded. */
        subject sut : PipelineInspectionSystem;
        objective { verify altitudeCeiling; }
    }
}
```