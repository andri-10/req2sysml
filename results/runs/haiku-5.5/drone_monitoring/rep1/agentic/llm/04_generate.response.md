```sysml
package PipelineInspectionDroneModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def ActuatorCommand;
    item def FlightCommand;
    item def GnssFix;
    item def PowerStatus;
    item def ThermalImage;
    item def AnomalyReport;
    item def GroundLinkFrame;
    item def LinkStatus;
    item def MissionCommand;

    port def ActuatorCommandPort {
        in item cmd : ActuatorCommand;
    }
    port def FlightCommandPort {
        out item cmd : FlightCommand;
    }
    port def NavigationDataPort {
        out item fix : GnssFix;
    }
    port def PowerStatusPort {
        out item status : PowerStatus;
    }
    port def ThermalImagePort {
        out item image : ThermalImage;
    }
    port def AnomalyReportPort {
        out item report : AnomalyReport;
    }
    port def GroundLinkPort {
        inout item frame : GroundLinkFrame;
    }
    port def LinkStatusPort {
        out item status : LinkStatus;
    }
    port def MissionCommandPort {
        out item cmd : MissionCommand;
    }

    // ---------------- Structure ----------------
    part def Airframe {
        port actuatorCmd : ActuatorCommandPort;
        attribute maxWindSpeed : Real = 12 [m/s];
    }

    part def PowerSystem {
        port powerStatus : PowerStatusPort;
        attribute flightEndurance : DurationValue = 40 [min];
    }

    part def FlightController {
        port missionCmd : ~FlightCommandPort;
        port failsafeCmd : ~FlightCommandPort;
        port avoidanceCmd : ~FlightCommandPort;
        port actuatorCmd : ActuatorCommandPort;
        port navData : NavigationDataPort;
        attribute maxAltitudeAgl : Real = 120 [m];
    }

    part def ThermalPayload {
        port thermalImages : ThermalImagePort;
    }

    part def AnomalyDetector {
        port thermalImages : ~ThermalImagePort;
        port gnssFix : ~NavigationDataPort;
        port anomalyReports : AnomalyReportPort;
    }

    part def DatalinkTransceiver {
        port anomalyIn : ~AnomalyReportPort;
        port groundLink : GroundLinkPort;
        port missionCmdOut : MissionCommandPort;
        port linkStatus : LinkStatusPort;
        attribute maxLineOfSightRange : Real = 5 [km];
    }

    part def FailsafeManager {
        port powerStatus : ~PowerStatusPort;
        port linkStatus : ~LinkStatusPort;
        port failsafeCmd : FlightCommandPort;
        attribute batteryReturnThreshold : Real = 25 [%];
        attribute linkLossTimeout : DurationValue = 10 [s];
    }

    part def MissionManager {
        port groundCmd : ~MissionCommandPort;
        port flightCmd : FlightCommandPort;
    }

    part def CollisionAvoidance {
        port navData : ~NavigationDataPort;
        port avoidanceCmd : FlightCommandPort;
        attribute minObstacleSize : Real = 0.5 [m];
    }

    part def GroundControlStation {
        port groundLink : GroundLinkPort;
    }

    part def PipelineInspectionDrone {
        part airframe : Airframe;
        part powerSystem : PowerSystem;
        part flightController : FlightController;
        part thermalPayload : ThermalPayload;
        part anomalyDetector : AnomalyDetector;
        part datalinkTransceiver : DatalinkTransceiver;
        part failsafeManager : FailsafeManager;
        part missionManager : MissionManager;
        part collisionAvoidance : CollisionAvoidance;

        connect thermalPayload.thermalImages to anomalyDetector.thermalImages;
        connect flightController.navData to anomalyDetector.gnssFix;
        connect flightController.navData to collisionAvoidance.navData;
        connect anomalyDetector.anomalyReports to datalinkTransceiver.anomalyIn;
        connect datalinkTransceiver.linkStatus to failsafeManager.linkStatus;
        connect powerSystem.powerStatus to failsafeManager.powerStatus;
        connect failsafeManager.failsafeCmd to flightController.failsafeCmd;
        connect missionManager.flightCmd to flightController.missionCmd;
        connect collisionAvoidance.avoidanceCmd to flightController.avoidanceCmd;
        connect flightController.actuatorCmd to airframe.actuatorCmd;
        connect datalinkTransceiver.missionCmdOut to missionManager.groundCmd;
    }

    part def GroundStationSystem {
        part groundControlStation : GroundControlStation;
    }

    part pipelineInspectionDrone : PipelineInspectionDrone;

    // ---------------- Requirements ----------------
    requirement <'DM-1'> autonomousRouteFollowing {
        doc /* DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }

    requirement <'DM-2'> thermalImageCapture {
        doc /* DM-2 The drone shall capture thermal images of the pipeline during flight. */
    }

    requirement <'DM-3'> temperatureAnomalyDetection {
        doc /* DM-3 The system shall detect temperature anomalies that indicate possible leaks. */
    }

    requirement <'DM-4'> anomalyTransmission {
        doc /* DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
    }

    requirement <'DM-5'> batteryReturnToLaunch {
        doc /* DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
        subject failsafeManager : FailsafeManager;
        attribute batteryThreshold : Real = 25 [%];
        require constraint { failsafeManager.batteryReturnThreshold == batteryThreshold }
    }

    requirement <'DM-6'> linkLossReturnToLaunch {
        doc /* DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        subject failsafeManager : FailsafeManager;
        attribute linkLossLimit : DurationValue = 10 [s];
        require constraint { failsafeManager.linkLossTimeout > linkLossLimit }
    }

    requirement <'DM-7'> operatorMissionAbort {
        doc /* DM-7 The operator shall be able to abort the mission from the ground control station at any time. */
    }

    requirement <'DM-8'> flightEnduranceRequirement {
        doc /* DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        subject powerSystem : PowerSystem;
        attribute minEndurance : DurationValue = 40 [min];
        require constraint { powerSystem.flightEndurance >= minEndurance }
    }

    requirement <'DM-9'> datalinkRange {
        doc /* DM-9 The datalink shall have a range of at least 5 km in line of sight. */
        subject datalinkTransceiver : DatalinkTransceiver;
        attribute minRange : Real = 5 [km];
        require constraint { datalinkTransceiver.maxLineOfSightRange >= minRange }
    }

    requirement <'DM-10'> obstacleAvoidance {
        doc /* DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        subject collisionAvoidance : CollisionAvoidance;
        attribute obstacleLimit : Real = 0.5 [m];
        require constraint { collisionAvoidance.minObstacleSize > obstacleLimit }
    }

    requirement <'DM-11'> windOperability {
        doc /* DM-11 The drone shall be operable in wind speeds up to 12 m/s. */
        subject airframe : Airframe;
        attribute maxWind : Real = 12 [m/s];
        require constraint { airframe.maxWindSpeed <= maxWind }
    }

    requirement <'DM-12'> altitudeCeiling {
        doc /* DM-12 The drone shall not exceed a flight altitude of 120 m above ground level. */
        subject flightController : FlightController;
        attribute maxAltitude : Real = 120 [m];
        require constraint { flightController.maxAltitudeAgl <= maxAltitude }
    }

    // ---------------- Satisfaction ----------------
    satisfy autonomousRouteFollowing by pipelineInspectionDrone.flightController;
    satisfy thermalImageCapture by pipelineInspectionDrone.thermalPayload;
    satisfy temperatureAnomalyDetection by pipelineInspectionDrone.anomalyDetector;
    satisfy anomalyTransmission by pipelineInspectionDrone.datalinkTransceiver;
    satisfy batteryReturnToLaunch by pipelineInspectionDrone.failsafeManager;
    satisfy linkLossReturnToLaunch by pipelineInspectionDrone.failsafeManager;
    satisfy operatorMissionAbort by pipelineInspectionDrone.missionManager;
    satisfy flightEnduranceRequirement by pipelineInspectionDrone.powerSystem;
    satisfy datalinkRange by pipelineInspectionDrone.datalinkTransceiver;
    satisfy obstacleAvoidance by pipelineInspectionDrone.collisionAvoidance;
    satisfy windOperability by pipelineInspectionDrone.airframe;
    satisfy altitudeCeiling by pipelineInspectionDrone.flightController;

    // ---------------- Verification ----------------
    verification routeFollowingTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify autonomousRouteFollowing;
        }
    }

    verification thermalCaptureTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify thermalImageCapture;
        }
    }

    verification anomalyDetectionTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify temperatureAnomalyDetection;
        }
    }

    verification anomalyTransmissionTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify anomalyTransmission;
        }
    }

    verification batteryReturnTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify batteryReturnToLaunch;
        }
    }

    verification linkLossReturnTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify linkLossReturnToLaunch;
        }
    }

    verification abortCommandTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify operatorMissionAbort;
        }
    }

    verification enduranceTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify flightEnduranceRequirement;
        }
    }

    verification datalinkRangeTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify datalinkRange;
        }
    }

    verification obstacleAvoidanceTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify obstacleAvoidance;
        }
    }

    verification windOperabilityTest {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify windOperability;
        }
    }

    verification altitudeLimitAnalysis {
        subject testSubject : PipelineInspectionDrone;
        objective {
            verify altitudeCeiling;
        }
    }
}
```