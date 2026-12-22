```sysml
package PipelineInspectionDroneModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and ports ----------------
    item def AnomalyReport {
        attribute gnssPosition : String;
    }
    item def MissionCommand;
    item def ThermalImage;

    port def ImagePort {
        out item image : ThermalImage;
    }
    port def ReportPort {
        out item report : AnomalyReport;
    }
    port def GroundLinkPort {
        out item anomalyReport : AnomalyReport;
        in item missionCommand : MissionCommand;
    }

    interface def GroundLinkInterface {
        end droneEnd : GroundLinkPort;
        end stationEnd : ~GroundLinkPort;
    }

    // ---------------- Structure ----------------
    part def ThermalCamera {
        port imageOut : ImagePort;
    }
    part def AnomalyDetector {
        port imageIn : ~ImagePort;
        port reportOut : ReportPort;
    }
    part def DatalinkModule {
        port reportIn : ~ReportPort;
        port airPort : GroundLinkPort;
        attribute datalinkLossTimeout : DurationValue;
        attribute lineOfSightRange : LengthValue;
    }
    part def BatteryManager {
        attribute returnThresholdPercent : Real;
    }
    part def CollisionAvoidance {
        attribute detectableObstacleSize : LengthValue;
    }
    part def NavigationUnit;
    part def FlightController {
        attribute altitudeLimit : LengthValue;
    }
    part def PipelineInspectionDrone {
        attribute flightEndurance : DurationValue;
        attribute maxWindSpeed : SpeedValue;

        part flightController : FlightController;
        part navigation : NavigationUnit;
        part thermalCamera : ThermalCamera;
        part anomalyDetector : AnomalyDetector;
        part datalink : DatalinkModule;
        part batteryManager : BatteryManager;
        part collisionAvoidance : CollisionAvoidance;

        connect thermalCamera.imageOut to anomalyDetector.imageIn;
        connect anomalyDetector.reportOut to datalink.reportIn;
    }
    part def GroundControlStation {
        port groundPort : ~GroundLinkPort;
    }
    part def PipelineInspectionSystem {
        attribute typicalFlightDistance : LengthValue = 20 [km];

        part drone : PipelineInspectionDrone;
        part groundControlStation : GroundControlStation;

        interface groundLink : GroundLinkInterface connect
            droneEnd ::> drone.datalink.airPort to stationEnd ::> groundControlStation.groundPort;
    }

    part inspectionSystem : PipelineInspectionSystem;

    // ---------------- Requirements ----------------
    requirement <'DM-1'> routeFlight {
        doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }

    requirement <'DM-2'> captureThermalImages {
        doc /* The drone shall capture thermal images of the pipeline during flight. */
    }

    requirement <'DM-3'> detectTemperatureAnomalies {
        doc /* The system shall detect temperature anomalies that indicate possible leaks. */
    }

    requirement <'DM-4'> transmitAnomalyReports {
        doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
    }

    requirement <'DM-5'> returnOnLowBattery {
        doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
        subject batteryManager : BatteryManager;
        attribute threshold : Real = 25;
        require constraint { batteryManager.returnThresholdPercent == threshold }
    }

    requirement <'DM-6'> returnOnDatalinkLoss {
        doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        subject datalink : DatalinkModule;
        attribute maxLossTime : DurationValue = 10 [s];
        require constraint { datalink.datalinkLossTimeout <= maxLossTime }
    }

    requirement <'DM-7'> operatorAbort {
        doc /* The operator shall be able to abort the mission from the ground control station at any time. */
    }

    requirement <'DM-8'> minimumFlightEndurance {
        doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        subject drone : PipelineInspectionDrone;
        attribute minEndurance : DurationValue = 40 [min];
        require constraint { drone.flightEndurance >= minEndurance }
    }

    requirement <'DM-9'> datalinkRange {
        doc /* The datalink shall have a range of at least 5 km in line of sight. */
        subject datalink : DatalinkModule;
        attribute minRange : LengthValue = 5 [km];
        require constraint { datalink.lineOfSightRange >= minRange }
    }

    requirement <'DM-10'> obstacleAvoidance {
        doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        subject collisionAvoidance : CollisionAvoidance;
        attribute maxObstacleSize : LengthValue = 0.5 [m];
        require constraint { collisionAvoidance.detectableObstacleSize <= maxObstacleSize }
    }

    requirement <'DM-11'> windOperability {
        doc /* The drone shall be operable in wind speeds up to 12 m/s. */
        subject drone : PipelineInspectionDrone;
        attribute requiredWind : SpeedValue = 12 [m/s];
        require constraint { drone.maxWindSpeed >= requiredWind }
    }

    requirement <'DM-12'> altitudeLimit {
        doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
        subject flightController : FlightController;
        attribute maxAltitudeLimit : LengthValue = 120 [m];
        require constraint { flightController.altitudeLimit <= maxAltitudeLimit }
    }

    // ---------------- Satisfaction ----------------
    satisfy routeFlight by inspectionSystem.drone.navigation;
    satisfy routeFlight by inspectionSystem.drone.flightController;
    satisfy captureThermalImages by inspectionSystem.drone.thermalCamera;
    satisfy detectTemperatureAnomalies by inspectionSystem.drone.anomalyDetector;
    satisfy transmitAnomalyReports by inspectionSystem.drone.anomalyDetector;
    satisfy transmitAnomalyReports by inspectionSystem.drone.datalink;
    satisfy returnOnLowBattery by inspectionSystem.drone.batteryManager;
    satisfy returnOnLowBattery by inspectionSystem.drone.flightController;
    satisfy returnOnDatalinkLoss by inspectionSystem.drone.datalink;
    satisfy returnOnDatalinkLoss by inspectionSystem.drone.flightController;
    satisfy operatorAbort by inspectionSystem.groundControlStation;
    satisfy operatorAbort by inspectionSystem.drone.flightController;
    satisfy minimumFlightEndurance by inspectionSystem.drone;
    satisfy datalinkRange by inspectionSystem.drone.datalink;
    satisfy obstacleAvoidance by inspectionSystem.drone.collisionAvoidance;
    satisfy windOperability by inspectionSystem.drone;
    satisfy altitudeLimit by inspectionSystem.drone.flightController;

    // ---------------- Verification ----------------
    verification flightMissionTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify routeFlight;
            verify captureThermalImages;
            verify detectTemperatureAnomalies;
            verify transmitAnomalyReports;
            verify operatorAbort;
        }
    }

    verification linkAndBatteryTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify returnOnLowBattery;
            verify returnOnDatalinkLoss;
            verify datalinkRange;
            verify minimumFlightEndurance;
        }
    }

    verification environmentAndSafetyTest {
        subject testSubject : PipelineInspectionSystem;
        objective {
            verify obstacleAvoidance;
            verify windOperability;
            verify altitudeLimit;
        }
    }
}
```