```sysml
package PipelineInspectionDroneSystem {
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ===== Value / attribute definitions =====
    attribute def GnssPosition {
        attribute latitude : Real;
        attribute longitude : Real;
        attribute altitude : Real;
    }
    attribute def Waypoint {
        attribute position : GnssPosition;
    }
    attribute def Route {
        attribute waypoints : Waypoint[1..*] ordered;
    }
    attribute def Anomaly {
        attribute position : GnssPosition;
        attribute temperatureDelta : Real;
    }
    attribute def ThermalImage;

    // ===== Item definitions =====
    item def AnomalyReport {
        attribute anomaly : Anomaly;
        attribute position : GnssPosition;
    }
    item def AbortCommand;
    item def ThermalFrame { attribute image : ThermalImage; }
    item def TelemetryData;
    item def RouteData { attribute route : Route; }

    // ===== Port definitions =====
    port def DatalinkPort {
        out item report : AnomalyReport;
        in item command : AbortCommand;
        out item telemetry : TelemetryData;
    }
    port def GnssPort {
        out item position : GnssPosition;
    }
    port def ImagePort {
        out item frame : ThermalFrame;
    }
    port def PowerPort;
    port def AnomalyPort {
        in item frame : ThermalFrame;
        out item anomaly : AnomalyReport;
    }

    // ===== Requirements =====
    requirement def SystemRequirement {
        doc /* Base requirement definition */
    }

    requirement <'DM-1'> autonomousRouteFlight : SystemRequirement {
        doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
    }
    requirement <'DM-2'> thermalImageCapture : SystemRequirement {
        doc /* The drone shall capture thermal images of the pipeline during flight. */
    }
    requirement <'DM-3'> anomalyDetection : SystemRequirement {
        doc /* The system shall detect temperature anomalies that indicate possible leaks. */
    }
    requirement <'DM-4'> anomalyTransmission : SystemRequirement {
        doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
    }
    requirement <'DM-5'> lowBatteryReturn : SystemRequirement {
        doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
        attribute batteryThreshold : Real = 25.0;
    }
    requirement <'DM-6'> datalinkLossReturn : SystemRequirement {
        doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
        attribute lossTimeout : Real = 10.0; // seconds
    }
    requirement <'DM-7'> operatorAbort : SystemRequirement {
        doc /* The operator shall be able to abort the mission from the ground control station at any time. */
    }
    requirement <'DM-8'> flightEndurance : SystemRequirement {
        doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
        attribute minEndurance : Real = 40.0; // minutes
    }
    requirement <'DM-9'> datalinkRange : SystemRequirement {
        doc /* The datalink shall have a range of at least 5 km in line of sight. */
        attribute minRange : Real = 5.0; // km
    }
    requirement <'DM-10'> collisionAvoidance : SystemRequirement {
        doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
        attribute minObstacleSize : Real = 0.5; // m
    }
    requirement <'DM-11'> windOperability : SystemRequirement {
        doc /* The drone shall be operable in wind speeds up to 12 m/s. */
        attribute maxWind : Real = 12.0; // m/s
    }
    requirement <'DM-12'> altitudeLimit : SystemRequirement {
        doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
        attribute maxAltitude : Real = 120.0; // m
    }

    // ===== Part definitions =====
    part def FlightController {
        port gnss : ~GnssPort;
        attribute batteryLevel : Real; // percent
        attribute datalinkLossTime : Real; // seconds
        attribute altitudeAGL : Real; // m
        attribute returnToLaunchActive : Boolean;
        attribute missionAborted : Boolean;
        attribute plannedRoute : Route;
        action followRoute;
        action returnToLaunch;
    }
    part def GnssReceiver {
        port gnssOut : GnssPort;
    }
    part def ThermalCamera {
        port imageOut : ImagePort;
    }
    part def AnomalyDetector {
        port detect : AnomalyPort;
        attribute anomalyThreshold : Real;
    }
    part def DatalinkRadio {
        port link : DatalinkPort;
        attribute lineOfSightRange : Real; // km
    }
    part def Battery {
        port power : PowerPort;
        attribute charge : Real; // percent
        attribute capacity : Real;
    }
    part def ObstacleSensor {
        attribute minDetectableSize : Real; // m
    }
    part def Quadcopter {
        attribute enduranceMin : Real; // minutes
        attribute maxWindSpeed : Real; // m/s
        attribute maxAltitudeAGL : Real; // m
        part flightController : FlightController;
        part gnssReceiver : GnssReceiver;
        part thermalCamera : ThermalCamera;
        part anomalyDetector : AnomalyDetector;
        part datalink : DatalinkRadio;
        part battery : Battery;
        part obstacleSensor : ObstacleSensor;

        connection gnssToFc : GnssLink connect gnssReceiver.gnssOut to flightController.gnss;
        connect thermalCamera.imageOut to anomalyDetector.detect.frame;
    }
    part def GroundControlStation {
        port link : ~DatalinkPort;
        action abortMission;
    }
    part def AirTrafficControl;
    part def AssetDatabase;

    connection def GnssLink {
        end source : GnssPort;
        end sink : ~GnssPort;
    }
    connection def DatalinkConnection {
        end drone : DatalinkPort;
        end station : ~DatalinkPort;
    }

    part def InspectionSystem {
        part drone : Quadcopter;
        part groundStation : GroundControlStation;
        part atc : AirTrafficControl;
        part assetDb : AssetDatabase;
        attribute inspectionDistance : Real = 20.0; // km

        connection radioLink : DatalinkConnection connect drone.datalink.link to groundStation.link;
    }

    // ===== Constraints =====
    constraint def MinValue {
        in value : Real;
        in limit : Real;
        value >= limit
    }
    constraint def MaxValue {
        in value : Real;
        in limit : Real;
        value <= limit
    }
    constraint def BelowThresholdImpliesRTL {
        in level : Real;
        in threshold : Real;
        in rtl : Boolean;
        level < threshold implies rtl
    }
    constraint def TimeoutImpliesRTL {
        in lossTime : Real;
        in timeout : Real;
        in rtl : Boolean;
        lossTime > timeout implies rtl
    }

    // ===== System usage =====
    part inspectionSystem : InspectionSystem {
        part redefines drone {
            assert constraint enduranceCheck : MinValue {
                in value = drone.enduranceMin;
                in limit = 40.0;
            }
        }
    }

    // ===== Satisfaction =====
    satisfy <'DM-1'> by inspectionSystem.drone.flightController;
    satisfy <'DM-2'> by inspectionSystem.drone.thermalCamera;
    satisfy <'DM-3'> by inspectionSystem.drone.anomalyDetector;
    satisfy <'DM-4'> by inspectionSystem.drone.datalink;
    satisfy <'DM-5'> by inspectionSystem.drone.flightController;
    satisfy <'DM-6'> by inspectionSystem.drone.flightController;
    satisfy <'DM-7'> by inspectionSystem.groundStation;
    satisfy <'DM-8'> by inspectionSystem.drone;
    satisfy <'DM-9'> by inspectionSystem.drone.datalink;
    satisfy <'DM-10'> by inspectionSystem.drone.obstacleSensor;
    satisfy <'DM-11'> by inspectionSystem.drone;
    satisfy <'DM-12'> by inspectionSystem.drone.flightController;

    // ===== Verification =====
    part def TestSubject;

    verification def VerificationCase {
        subject sut : InspectionSystem;
        objective { doc /* Verify the associated requirement */ }
        return verdict : VerdictKind;
    }

    verification def FlightTest :> VerificationCase;
    verification def BenchTest :> VerificationCase;
    verification def Analysis :> VerificationCase;

    verification <'VC-DM-1'> verifyAutonomousRouteFlight : FlightTest {
        objective { verify <'DM-1'>; }
    }
    verification <'VC-DM-2'> verifyThermalImageCapture : FlightTest {
        objective { verify <'DM-2'>; }
    }
    verification <'VC-DM-3'> verifyAnomalyDetection : BenchTest {
        objective { verify <'DM-3'>; }
    }
    verification <'VC-DM-4'> verifyAnomalyTransmission : FlightTest {
        objective { verify <'DM-4'>; }
    }
    verification <'VC-DM-5'> verifyLowBatteryReturn : FlightTest {
        objective { verify <'DM-5'>; }
    }
    verification <'VC-DM-6'> verifyDatalinkLossReturn : FlightTest {
        objective { verify <'DM-6'>; }
    }
    verification <'VC-DM-7'> verifyOperatorAbort : FlightTest {
        objective { verify <'DM-7'>; }
    }
    verification <'VC-DM-8'> verifyFlightEndurance : FlightTest {
        objective { verify <'DM-8'>; }
    }
    verification <'VC-DM-9'> verifyDatalinkRange : FlightTest {
        objective { verify <'DM-9'>; }
    }
    verification <'VC-DM-10'> verifyCollisionAvoidance : FlightTest {
        objective { verify <'DM-10'>; }
    }
    verification <'VC-DM-11'> verifyWindOperability : FlightTest {
        objective { verify <'DM-11'>; }
    }
    verification <'VC-DM-12'> verifyAltitudeLimit : FlightTest {
        objective { verify <'DM-12'>; }
    }
}
```