```sysml
package PipelineLeakMonitoringDroneModel {

	// ============================================================
	// Scalar value type (local, no library import required)
	// ============================================================
	attribute def RealValue;

	// ============================================================
	// Items exchanged between parts
	// ============================================================
	item def FlightCommand;
	item def AirframeState;
	item def PowerStatus;
	item def AvoidanceCommand;
	item def ThermalFrame;
	item def GeoPosition;
	item def AnomalyReport;
	item def Telemetry;
	item def MissionCommand;
	item def LinkStatus;

	// ============================================================
	// Port definitions (producer-side direction; consumers use ~)
	// ============================================================
	port def FlightCommandPort {
		out item flightCommand : FlightCommand;
	}

	port def AirframeStatePort {
		out item airframeState : AirframeState;
	}

	port def PowerStatusPort {
		out item powerStatus : PowerStatus;
	}

	port def AvoidancePort {
		out item avoidanceCommand : AvoidanceCommand;
	}

	port def ThermalFramePort {
		out item thermalFrame : ThermalFrame;
	}

	port def GeoPositionPort {
		out item geoPosition : GeoPosition;
	}

	port def AnomalyReportPort {
		out item anomalyReport : AnomalyReport;
	}

	port def TelemetryPort {
		out item telemetry : Telemetry;
	}

	port def MissionCommandPort {
		out item missionCommand : MissionCommand;
	}

	port def LinkStatusPort {
		out item linkStatus : LinkStatus;
	}

	port def DatalinkPort {
		inout item telemetry : Telemetry;
		inout item anomalyReport : AnomalyReport;
		inout item missionCommand : MissionCommand;
		inout item linkStatus : LinkStatus;
	}

	// ============================================================
	// Radio link interface
	// ============================================================
	interface def RadioLink {
		end port airSide : DatalinkPort;
		end port groundSide : DatalinkPort;
	}

	// ============================================================
	// Part definitions
	// ============================================================
	part def Airframe {
		doc /* Multirotor or fixed-wing airframe with propulsion; controllable in wind up to 12 m/s. */
		attribute maxWindSpeed : RealValue = 12; // m/s, DM-11

		port flightCommand : ~FlightCommandPort;
		port airframeState : AirframeStatePort;
	}

	part def PowerSystem {
		doc /* Battery and power distribution; measures battery charge; supports at least 40 min endurance with thermal payload. */
		attribute minFlightEndurance : RealValue = 40; // minutes, DM-8
		attribute batteryChargePercent : RealValue;    // %, DM-5

		port powerStatus : PowerStatusPort;
	}

	part def FlightController {
		doc /* Flight management: GNSS navigation, waypoint following, launch point storage, altitude ceiling,
		return-to-launch on low battery or datalink loss, and operator abort execution. */
		attribute returnBatteryThreshold : RealValue = 25; // %, DM-5
		attribute linkLossTimeout : RealValue = 10;        // s, DM-6
		attribute maxAltitudeAgl : RealValue = 120;        // m, DM-12

		port airframeCommand : FlightCommandPort;
		port airframeState : ~AirframeStatePort;
		port powerStatus : ~PowerStatusPort;
		port avoidanceCommand : ~AvoidancePort;
		port missionCommand : ~MissionCommandPort;
		port linkStatus : ~LinkStatusPort;
		port telemetry : TelemetryPort;
		port position : GeoPositionPort;
	}

	part def ObstacleAvoidance {
		doc /* Obstacle sensing and avoidance for obstacles larger than 0.5 m in the flight path. */
		attribute minObstacleSize : RealValue = 0.5; // m, DM-10

		port avoidanceCommand : AvoidancePort;
	}

	part def ThermalImager {
		doc /* Thermal camera payload capturing thermal frames of the pipeline during flight. */
		port thermalFrames : ThermalFramePort;
	}

	part def AnomalyDetector {
		doc /* Onboard analysis of thermal frames for temperature anomalies that may indicate leaks;
		tags each anomaly with GNSS position. */
		attribute temperatureAnomalyThreshold : RealValue; // threshold not specified in source

		port thermalFrames : ~ThermalFramePort;
		port geoPosition : ~GeoPositionPort;
		port anomalyReport : AnomalyReportPort;
	}

	part def Datalink {
		doc /* Bidirectional airborne radio transceiver with at least 5 km line-of-sight range. */
		attribute maxLineOfSightRange : RealValue = 5; // km, DM-9

		port airLink : DatalinkPort;
		port anomalyReport : ~AnomalyReportPort;
		port telemetry : ~TelemetryPort;
		port missionCommand : MissionCommandPort;
		port linkStatus : LinkStatusPort;
	}

	part def GroundControlStation {
		doc /* External ground control station operated by the operator. Not decomposed. */
		port groundLink : DatalinkPort;
	}

	// ============================================================
	// System definition
	// ============================================================
	part def PipelineLeakMonitoringDrone {
		doc /* Unmanned aerial system that autonomously flies a pre-planned GNSS route along a pipeline,
		captures thermal images, detects temperature anomalies, and transmits each anomaly with its GNSS
		position to the ground control station. */

		part airframe : Airframe;
		part powerSystem : PowerSystem;
		part flightController : FlightController;
		part obstacleAvoidance : ObstacleAvoidance;
		part thermalImager : ThermalImager;
		part anomalyDetector : AnomalyDetector;
		part datalink : Datalink;
		ref part groundControlStation : GroundControlStation;

		connection flightCommandLink connect flightController.airframeCommand to airframe.flightCommand;
		connection airframeStateLink connect airframe.airframeState to flightController.airframeState;
		connection powerStatusLink connect powerSystem.powerStatus to flightController.powerStatus;
		connection avoidanceLink connect obstacleAvoidance.avoidanceCommand to flightController.avoidanceCommand;
		connection thermalFrameLink connect thermalImager.thermalFrames to anomalyDetector.thermalFrames;
		connection positionTagLink connect flightController.position to anomalyDetector.geoPosition;
		connection anomalyReportLink connect anomalyDetector.anomalyReport to datalink.anomalyReport;
		connection telemetryLink connect flightController.telemetry to datalink.telemetry;
		connection missionCommandLink connect datalink.missionCommand to flightController.missionCommand;
		connection linkStatusLink connect datalink.linkStatus to flightController.linkStatus;

		interface radioLink : RadioLink connect datalink.airLink to groundControlStation.groundLink;
	}

	part drone : PipelineLeakMonitoringDrone;

	// ============================================================
	// Requirements (IDs preserved as short names)
	// ============================================================
	requirement <'DM-1'> autonomousRouteFollowing {
		doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
		subject drone : PipelineLeakMonitoringDrone;
	}

	requirement <'DM-2'> thermalImageCapture {
		doc /* The drone shall capture thermal images of the pipeline during flight. */
		subject drone : PipelineLeakMonitoringDrone;
	}

	requirement <'DM-3'> temperatureAnomalyDetection {
		doc /* The system shall detect temperature anomalies that indicate possible leaks. */
		subject drone : PipelineLeakMonitoringDrone;
	}

	requirement <'DM-4'> anomalyTransmission {
		doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
		subject drone : PipelineLeakMonitoringDrone;
	}

	requirement <'DM-5'> lowBatteryReturnToLaunch {
		doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.flightController.returnBatteryThreshold == 25 }
	}

	requirement <'DM-6'> linkLossReturnToLaunch {
		doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.flightController.linkLossTimeout == 10 }
	}

	requirement <'DM-7'> operatorAbort {
		doc /* The operator shall be able to abort the mission from the ground control station at any time. */
		subject drone : PipelineLeakMonitoringDrone;
	}

	requirement <'DM-8'> flightEndurance {
		doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.powerSystem.minFlightEndurance >= 40 }
	}

	requirement <'DM-9'> datalinkRange {
		doc /* The datalink shall have a range of at least 5 km in line of sight. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.datalink.maxLineOfSightRange >= 5 }
	}

	requirement <'DM-10'> obstacleCollisionAvoidance {
		doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.obstacleAvoidance.minObstacleSize == 0.5 }
	}

	requirement <'DM-11'> windOperability {
		doc /* The drone shall be operable in wind speeds up to 12 m/s. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.airframe.maxWindSpeed == 12 }
	}

	requirement <'DM-12'> altitudeCeiling {
		doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
		subject drone : PipelineLeakMonitoringDrone;
		require constraint { drone.flightController.maxAltitudeAgl <= 120 }
	}

	// ============================================================
	// Satisfy relationships (one per allocation)
	// ============================================================
	satisfy autonomousRouteFollowing by drone.flightController;

	satisfy thermalImageCapture by drone.thermalImager;

	satisfy temperatureAnomalyDetection by drone.anomalyDetector;

	satisfy anomalyTransmission by drone.anomalyDetector;
	satisfy anomalyTransmission by drone.datalink;

	satisfy lowBatteryReturnToLaunch by drone.flightController;
	satisfy lowBatteryReturnToLaunch by drone.powerSystem;

	satisfy linkLossReturnToLaunch by drone.flightController;
	satisfy linkLossReturnToLaunch by drone.datalink;

	satisfy operatorAbort by drone.flightController;
	satisfy operatorAbort by drone.datalink;

	satisfy flightEndurance by drone.powerSystem;
	satisfy flightEndurance by drone.airframe;

	satisfy datalinkRange by drone.datalink;

	satisfy obstacleCollisionAvoidance by drone.obstacleAvoidance;

	satisfy windOperability by drone.airframe;

	satisfy altitudeCeiling by drone.flightController;

	// ============================================================
	// Verification cases
	// ============================================================
	verification verifyRouteFollowing {
		doc /* Method: demonstration. Fly a pre-planned pipeline route with GNSS waypoints and confirm
		autonomous tracking within the planned corridor. */
		subject drone;
		objective { verify autonomousRouteFollowing; }
	}

	verification verifyThermalCapture {
		doc /* Method: test. Confirm that thermal frames of the pipeline are recorded throughout the flight. */
		subject drone;
		objective { verify thermalImageCapture; }
	}

	verification verifyAnomalyDetection {
		doc /* Method: test. Use thermal reference targets with known temperature differences and confirm
		detection of the anomalies. */
		subject drone;
		objective { verify temperatureAnomalyDetection; }
	}

	verification verifyAnomalyTransmission {
		doc /* Method: demonstration. Confirm that detected anomalies arrive at the ground station with the
		correct GNSS position. */
		subject drone;
		objective { verify anomalyTransmission; }
	}

	verification verifyBatteryReturn {
		doc /* Method: test. Use hardware-in-the-loop battery simulation to confirm the return-to-launch is
		triggered when charge drops below 25 %. */
		subject drone;
		objective { verify lowBatteryReturnToLaunch; }
	}

	verification verifyLinkLossReturn {
		doc /* Method: test. Interrupt the datalink for longer than 10 s and confirm the return-to-launch is
		triggered. */
		subject drone;
		objective { verify linkLossReturnToLaunch; }
	}

	verification verifyAbortCommand {
		doc /* Method: demonstration. Issue an abort command from the ground station at several points in the
		mission and confirm the drone aborts. */
		subject drone;
		objective { verify operatorAbort; }
	}

	verification verifyEndurance {
		doc /* Method: test. Measure flight time to a safe battery reserve with the thermal payload installed
		and confirm at least 40 minutes. */
		subject drone;
		objective { verify flightEndurance; }
	}

	verification verifyDatalinkRange {
		doc /* Method: test. Conduct a line-of-sight range trial and confirm reliable communication at 5 km. */
		subject drone;
		objective { verify datalinkRange; }
	}

	verification verifyObstacleAvoidance {
		doc /* Method: test. Place obstacles of 0.5 m and larger in the flight path and confirm collision-free
		flight. */
		subject drone;
		objective { verify obstacleCollisionAvoidance; }
	}

	verification verifyWindOperation {
		doc /* Method: test. Conduct flight tests at wind speeds up to 12 m/s and confirm controlled operation. */
		subject drone;
		objective { verify windOperability; }
	}

	verification verifyAltitudeLimit {
		doc /* Method: test. Command flight profiles above 120 m AGL and confirm the drone does not exceed the
		ceiling. */
		subject drone;
		objective { verify altitudeCeiling; }
	}
}
```