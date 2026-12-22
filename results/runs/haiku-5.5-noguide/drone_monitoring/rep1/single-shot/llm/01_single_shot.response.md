```sysml
package PipelineInspectionDroneSystem {
	import ScalarValues::*;
	import ISQ::*;
	import SI::*;

	// ---------- Items ----------
	item def GnssPosition {
		attribute latitude : Real;
		attribute longitude : Real;
		attribute altitude : LengthValue;
	}

	item def ThermalImage {
		attribute gnssPosition : GnssPosition;
	}

	item def AnomalyReport {
		attribute gnssPosition : GnssPosition;
		attribute temperatureDeltaK : Real;
	}

	item def DatalinkMessage {
		attribute payload : String;
	}

	item def MissionCommand {
		attribute abortRequested : Boolean;
	}

	// ---------- Port definitions ----------
	port def ThermalImagePort {
		out item image : ThermalImage;
	}

	port def AnomalyReportPort {
		out item report : AnomalyReport;
	}

	port def GnssWaypointPort {
		out item waypoint : GnssPosition;
	}

	port def MissionCommandPort {
		out item command : MissionCommand;
	}

	port def DatalinkPort {
		inout item message : DatalinkMessage;
	}

	// ---------- Part definitions ----------
	part def Drone {
		attribute inFlight : Boolean;
		attribute thermalCaptureActive : Boolean;
		attribute returningToLaunch : Boolean;
		attribute autonomousWaypointFlight : Boolean;
		attribute batteryChargePercent : Real;        // %
		attribute flightEndurance : TimeValue;
		attribute altitudeAGL : LengthValue;
		attribute maxOperableWindSpeed : Real;        // m/s
	}

	part def ThermalCamera {
		port imageOut : ThermalImagePort;
		attribute capturing : Boolean;
	}

	part def AnomalyDetector {
		port imageIn : ~ThermalImagePort;
		port reportOut : AnomalyReportPort;
		attribute anomalyDetectionEnabled : Boolean;
		attribute anomalyDetected : Boolean;
	}

	part def NavigationSystem {
		port waypointOut : GnssWaypointPort;
	}

	part def FlightController {
		port waypointIn : ~GnssWaypointPort;
		port commandIn : ~MissionCommandPort;
	}

	part def Datalink {
		port reportIn : ~AnomalyReportPort;
		port linkPort : DatalinkPort;
		attribute lineOfSightRange : LengthValue;
		attribute lossDuration : TimeValue;
		attribute reportTransmittedWithGnss : Boolean;
	}

	part def GroundControlStation {
		port linkPort : ~DatalinkPort;
		port commandOut : MissionCommandPort;
		attribute abortAvailable : Boolean;
	}

	part def ObstacleAvoidance {
		attribute minimumAvoidedObstacleSize : LengthValue;
	}

	// ---------- System ----------
	part def PipelineInspectionDroneSystem {
		part drone : Drone;
		part thermalCamera : ThermalCamera;
		part anomalyDetector : AnomalyDetector;
		part navigation : NavigationSystem;
		part flightController : FlightController;
		part datalink : Datalink;
		part groundControlStation : GroundControlStation;
		part obstacleAvoidance : ObstacleAvoidance;

		// Connections
		connect thermalCamera.imageOut to anomalyDetector.imageIn;
		connect anomalyDetector.reportOut to datalink.reportIn;
		connect datalink.linkPort to groundControlStation.linkPort;
		connect navigation.waypointOut to flightController.waypointIn;
		connect groundControlStation.commandOut to flightController.commandIn;

		// Satisfaction relationships
		satisfy requirement flyRoute by navigation;
		satisfy requirement flyRoute by flightController;
		satisfy requirement captureThermal by thermalCamera;
		satisfy requirement detectAnomaly by anomalyDetector;
		satisfy requirement transmitAnomaly by datalink;
		satisfy requirement returnOnLowBattery by flightController;
		satisfy requirement returnOnLowBattery by drone;
		satisfy requirement returnOnDatalinkLoss by flightController;
		satisfy requirement returnOnDatalinkLoss by datalink;
		satisfy requirement operatorAbort by groundControlStation;
		satisfy requirement endurance by drone;
		satisfy requirement datalinkRangeReq by datalink;
		satisfy requirement avoidObstacles by obstacleAvoidance;
		satisfy requirement windOperability by drone;
		satisfy requirement altitudeLimit by flightController;
	}

	// ---------- Requirements ----------
	requirement <'DM-1'> flyRoute {
		doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
		subject sys : PipelineInspectionDroneSystem;
		require constraint { sys.drone.autonomousWaypointFlight == true }
	}

	requirement <'DM-2'> captureThermal {
		doc /* The drone shall capture thermal images of the pipeline during flight. */
		subject sys : PipelineInspectionDroneSystem;
		require constraint { sys.drone.inFlight implies sys.drone.thermalCaptureActive }
	}

	requirement <'DM-3'> detectAnomaly {
		doc /* The system shall detect temperature anomalies that indicate possible leaks. */
		subject sys : PipelineInspectionDroneSystem;
		require constraint { sys.anomalyDetector.anomalyDetectionEnabled == true }
	}

	requirement <'DM-4'> transmitAnomaly {
		doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
		subject sys : PipelineInspectionDroneSystem;
		require constraint { sys.anomalyDetector.anomalyDetected implies sys.datalink.reportTransmittedWithGnss }
	}

	requirement <'DM-5'> returnOnLowBattery {
		doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
		subject sys : PipelineInspectionDroneSystem;
		attribute batteryThreshold : Real = 25;   // %
		require constraint {
			(sys.drone.batteryChargePercent < batteryThreshold) implies sys.drone.returningToLaunch
		}
	}

	requirement <'DM-6'> returnOnDatalinkLoss {
		doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
		subject sys : PipelineInspectionDroneSystem;
		attribute datalinkLossTimeout : TimeValue = 10 [s];
		require constraint {
			(sys.datalink.lossDuration > datalinkLossTimeout) implies sys.drone.returningToLaunch
		}
	}

	requirement <'DM-7'> operatorAbort {
		doc /* The operator shall be able to abort the mission from the ground control station at any time. */
		subject sys : PipelineInspectionDroneSystem;
		require constraint { sys.groundControlStation.abortAvailable == true }
	}

	requirement <'DM-8'> endurance {
		doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
		subject sys : PipelineInspectionDroneSystem;
		attribute requiredEndurance : TimeValue = 40 [min];
		require constraint { sys.drone.flightEndurance >= requiredEndurance }
	}

	requirement <'DM-9'> datalinkRangeReq {
		doc /* The datalink shall have a range of at least 5 km in line of sight. */
		subject sys : PipelineInspectionDroneSystem;
		attribute requiredRange : LengthValue = 5 [km];
		require constraint { sys.datalink.lineOfSightRange >= requiredRange }
	}

	requirement <'DM-10'> avoidObstacles {
		doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
		subject sys : PipelineInspectionDroneSystem;
		attribute obstacleSize : LengthValue = 0.5 [m];
		require constraint { sys.obstacleAvoidance.minimumAvoidedObstacleSize <= obstacleSize }
	}

	requirement <'DM-11'> windOperability {
		doc /* The drone shall be operable in wind speeds up to 12 m/s. */
		subject sys : PipelineInspectionDroneSystem;
		attribute requiredWindSpeed : Real = 12;   // m/s
		require constraint { sys.drone.maxOperableWindSpeed >= requiredWindSpeed }
	}

	requirement <'DM-12'> altitudeLimit {
		doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
		subject sys : PipelineInspectionDroneSystem;
		attribute maxAltitude : LengthValue = 120 [m];
		require constraint { sys.drone.altitudeAGL <= maxAltitude }
	}

	// ---------- Verification cases (one per requirement) ----------
	verification def VC_DM1 {
		doc /* Autonomous flight test over a 20 km pipeline route with GNSS waypoints, no operator input. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement flyRoute; }
	}

	verification def VC_DM2 {
		doc /* Inspection flight; verify thermal image capture log during flight. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement captureThermal; }
	}

	verification def VC_DM3 {
		doc /* Test with calibrated heat sources on pipeline mock; verify anomaly detection. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement detectAnomaly; }
	}

	verification def VC_DM4 {
		doc /* Inject anomaly; verify report received at ground station with GNSS position. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement transmitAnomaly; }
	}

	verification def VC_DM5 {
		doc /* Discharge battery in flight; verify automatic return at below 25 % charge. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement returnOnLowBattery; }
	}

	verification def VC_DM6 {
		doc /* Simulate datalink loss for 10 s and longer; verify return to launch. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement returnOnDatalinkLoss; }
	}

	verification def VC_DM7 {
		doc /* Issue abort command from ground station at varied mission phases; verify response. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement operatorAbort; }
	}

	verification def VC_DM8 {
		doc /* Full-payload endurance flight test; verify duration of at least 40 minutes. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement endurance; }
	}

	verification def VC_DM9 {
		doc /* Line-of-sight range test; verify link maintained at 5 km. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement datalinkRangeReq; }
	}

	verification def VC_DM10 {
		doc /* Place 0.5 m obstacles in flight path; verify avoidance. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement avoidObstacles; }
	}

	verification def VC_DM11 {
		doc /* Flight in controlled wind up to 12 m/s; verify safe operation. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement windOperability; }
	}

	verification def VC_DM12 {
		doc /* Terrain-following flight; verify AGL altitude does not exceed 120 m. */
		subject sut : PipelineInspectionDroneSystem;
		objective { verify requirement altitudeLimit; }
	}
}
```