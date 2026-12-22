# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 2 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 3:2: mismatched input 'import' expecting '}'
[ERROR syntax] line 3:21: no viable alternative at input '::'
[ERROR syntax] line 369:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 82:28: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 90:34: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 91:36: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 99:38: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 100:31: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 101:30: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 115:31: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 128:43: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR unresolved_reference] line 137:35: Couldn't resolve reference to Type 'ScalarValues::Real'.
[ERROR semantic] line 82:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 90:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 91:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 99:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 100:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 101:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 115:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 128:3: An attribute must be typed by attribute definitions.
[ERROR semantic] line 137:3: An attribute must be typed by attribute definitions.

## Previous attempts
- attempt 1: 21 -> 21 errors

## Requirement IDs that MUST remain in the model
DM-1, DM-2, DM-3, DM-4, DM-5, DM-6, DM-7, DM-8, DM-9, DM-10, DM-11, DM-12

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package PipelineLeakMonitoringDroneModel {
   2 | 
   3 | 	import ScalarValues::*;
   4 | 
   5 | 	// ============================================================
   6 | 	// Items exchanged between parts
   7 | 	// ============================================================
   8 | 	item def FlightCommand;
   9 | 	item def AirframeState;
  10 | 	item def PowerStatus;
  11 | 	item def AvoidanceCommand;
  12 | 	item def ThermalFrame;
  13 | 	item def GeoPosition;
  14 | 	item def AnomalyReport;
  15 | 	item def Telemetry;
  16 | 	item def MissionCommand;
  17 | 	item def LinkStatus;
  18 | 
  19 | 	// ============================================================
  20 | 	// Port definitions (producer-side direction; consumers use ~)
  21 | 	// ============================================================
  22 | 	port def FlightCommandPort {
  23 | 		out item flightCommand : FlightCommand;
  24 | 	}
  25 | 
  26 | 	port def AirframeStatePort {
  27 | 		out item airframeState : AirframeState;
  28 | 	}
  29 | 
  30 | 	port def PowerStatusPort {
  31 | 		out item powerStatus : PowerStatus;
  32 | 	}
  33 | 
  34 | 	port def AvoidancePort {
  35 | 		out item avoidanceCommand : AvoidanceCommand;
  36 | 	}
  37 | 
  38 | 	port def ThermalFramePort {
  39 | 		out item thermalFrame : ThermalFrame;
  40 | 	}
  41 | 
  42 | 	port def GeoPositionPort {
  43 | 		out item geoPosition : GeoPosition;
  44 | 	}
  45 | 
  46 | 	port def AnomalyReportPort {
  47 | 		out item anomalyReport : AnomalyReport;
  48 | 	}
  49 | 
  50 | 	port def TelemetryPort {
  51 | 		out item telemetry : Telemetry;
  52 | 	}
  53 | 
  54 | 	port def MissionCommandPort {
  55 | 		out item missionCommand : MissionCommand;
  56 | 	}
  57 | 
  58 | 	port def LinkStatusPort {
  59 | 		out item linkStatus : LinkStatus;
  60 | 	}
  61 | 
  62 | 	port def DatalinkPort {
  63 | 		inout item telemetry : Telemetry;
  64 | 		inout item anomalyReport : AnomalyReport;
  65 | 		inout item missionCommand : MissionCommand;
  66 | 		inout item linkStatus : LinkStatus;
  67 | 	}
  68 | 
  69 | 	// ============================================================
  70 | 	// Radio link interface
  71 | 	// ============================================================
  72 | 	interface def RadioLink {
  73 | 		end port airSide : DatalinkPort;
  74 | 		end port groundSide : DatalinkPort;
  75 | 	}
  76 | 
  77 | 	// ============================================================
  78 | 	// Part definitions
  79 | 	// ============================================================
  80 | 	part def Airframe {
  81 | 		doc /* Multirotor or fixed-wing airframe with propulsion; controllable in wind up to 12 m/s. */
  82 | 		attribute maxWindSpeed : ScalarValues::Real = 12; // m/s, DM-11
  83 | 
  84 | 		port flightCommand : ~FlightCommandPort;
  85 | 		port airframeState : AirframeStatePort;
  86 | 	}
  87 | 
  88 | 	part def PowerSystem {
  89 | 		doc /* Battery and power distribution; measures battery charge; supports at least 40 min endurance with thermal payload. */
  90 | 		attribute minFlightEndurance : ScalarValues::Real = 40; // minutes, DM-8
  91 | 		attribute batteryChargePercent : ScalarValues::Real;    // %, DM-5
  92 | 
  93 | 		port powerStatus : PowerStatusPort;
  94 | 	}
  95 | 
  96 | 	part def FlightController {
  97 | 		doc /* Flight management: GNSS navigation, waypoint following, launch point storage, altitude ceiling,
  98 | 		return-to-launch on low battery or datalink loss, and operator abort execution. */
  99 | 		attribute returnBatteryThreshold : ScalarValues::Real = 25; // %, DM-5
 100 | 		attribute linkLossTimeout : ScalarValues::Real = 10;        // s, DM-6
 101 | 		attribute maxAltitudeAgl : ScalarValues::Real = 120;        // m, DM-12
 102 | 
 103 | 		port airframeCommand : FlightCommandPort;
 104 | 		port airframeState : ~AirframeStatePort;
 105 | 		port powerStatus : ~PowerStatusPort;
 106 | 		port avoidanceCommand : ~AvoidancePort;
 107 | 		port missionCommand : ~MissionCommandPort;
 108 | 		port linkStatus : ~LinkStatusPort;
 109 | 		port telemetry : TelemetryPort;
 110 | 		port position : GeoPositionPort;
 111 | 	}
 112 | 
 113 | 	part def ObstacleAvoidance {
 114 | 		doc /* Obstacle sensing and avoidance for obstacles larger than 0.5 m in the flight path. */
 115 | 		attribute minObstacleSize : ScalarValues::Real = 0.5; // m, DM-10
 116 | 
 117 | 		port avoidanceCommand : AvoidancePort;
 118 | 	}
 119 | 
 120 | 	part def ThermalImager {
 121 | 		doc /* Thermal camera payload capturing thermal frames of the pipeline during flight. */
 122 | 		port thermalFrames : ThermalFramePort;
 123 | 	}
 124 | 
 125 | 	part def AnomalyDetector {
 126 | 		doc /* Onboard analysis of thermal frames for temperature anomalies that may indicate leaks;
 127 | 		tags each anomaly with GNSS position. */
 128 | 		attribute temperatureAnomalyThreshold : ScalarValues::Real; // threshold not specified in source
 129 | 
 130 | 		port thermalFrames : ~ThermalFramePort;
 131 | 		port geoPosition : ~GeoPositionPort;
 132 | 		port anomalyReport : AnomalyReportPort;
 133 | 	}
 134 | 
 135 | 	part def Datalink {
 136 | 		doc /* Bidirectional airborne radio transceiver with at least 5 km line-of-sight range. */
 137 | 		attribute maxLineOfSightRange : ScalarValues::Real = 5; // km, DM-9
 138 | 
 139 | 		port airLink : DatalinkPort;
 140 | 		port anomalyReport : ~AnomalyReportPort;
 141 | 		port telemetry : ~TelemetryPort;
 142 | 		port missionCommand : MissionCommandPort;
 143 | 		port linkStatus : LinkStatusPort;
 144 | 	}
 145 | 
 146 | 	part def GroundControlStation {
 147 | 		doc /* External ground control station operated by the operator. Not decomposed. */
 148 | 		port groundLink : DatalinkPort;
 149 | 	}
 150 | 
 151 | 	// ============================================================
 152 | 	// System definition
 153 | 	// ============================================================
 154 | 	part def PipelineLeakMonitoringDrone {
 155 | 		doc /* Unmanned aerial system that autonomously flies a pre-planned GNSS route along a pipeline,
 156 | 		captures thermal images, detects temperature anomalies, and transmits each anomaly with its GNSS
 157 | 		position to the ground control station. */
 158 | 
 159 | 		part airframe : Airframe;
 160 | 		part powerSystem : PowerSystem;
 161 | 		part flightController : FlightController;
 162 | 		part obstacleAvoidance : ObstacleAvoidance;
 163 | 		part thermalImager : ThermalImager;
 164 | 		part anomalyDetector : AnomalyDetector;
 165 | 		part datalink : Datalink;
 166 | 		ref part groundControlStation : GroundControlStation;
 167 | 
 168 | 		connection flightCommandLink connect flightController.airframeCommand to airframe.flightCommand;
 169 | 		connection airframeStateLink connect airframe.airframeState to flightController.airframeState;
 170 | 		connection powerStatusLink connect powerSystem.powerStatus to flightController.powerStatus;
 171 | 		connection avoidanceLink connect obstacleAvoidance.avoidanceCommand to flightController.avoidanceCommand;
 172 | 		connection thermalFrameLink connect thermalImager.thermalFrames to anomalyDetector.thermalFrames;
 173 | 		connection positionTagLink connect flightController.position to anomalyDetector.geoPosition;
 174 | 		connection anomalyReportLink connect anomalyDetector.anomalyReport to datalink.anomalyReport;
 175 | 		connection telemetryLink connect flightController.telemetry to datalink.telemetry;
 176 | 		connection missionCommandLink connect datalink.missionCommand to flightController.missionCommand;
 177 | 		connection linkStatusLink connect datalink.linkStatus to flightController.linkStatus;
 178 | 
 179 | 		interface radioLink : RadioLink connect datalink.airLink to groundControlStation.groundLink;
 180 | 	}
 181 | 
 182 | 	part drone : PipelineLeakMonitoringDrone;
 183 | 
 184 | 	// ============================================================
 185 | 	// Requirements (IDs preserved as short names)
 186 | 	// ============================================================
 187 | 	requirement <'DM-1'> autonomousRouteFollowing {
 188 | 		doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
 189 | 		subject drone : PipelineLeakMonitoringDrone;
 190 | 	}
 191 | 
 192 | 	requirement <'DM-2'> thermalImageCapture {
 193 | 		doc /* The drone shall capture thermal images of the pipeline during flight. */
 194 | 		subject drone : PipelineLeakMonitoringDrone;
 195 | 	}
 196 | 
 197 | 	requirement <'DM-3'> temperatureAnomalyDetection {
 198 | 		doc /* The system shall detect temperature anomalies that indicate possible leaks. */
 199 | 		subject drone : PipelineLeakMonitoringDrone;
 200 | 	}
 201 | 
 202 | 	requirement <'DM-4'> anomalyTransmission {
 203 | 		doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
 204 | 		subject drone : PipelineLeakMonitoringDrone;
 205 | 	}
 206 | 
 207 | 	requirement <'DM-5'> lowBatteryReturnToLaunch {
 208 | 		doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
 209 | 		subject drone : PipelineLeakMonitoringDrone;
 210 | 		require constraint { drone.flightController.returnBatteryThreshold == 25 }
 211 | 	}
 212 | 
 213 | 	requirement <'DM-6'> linkLossReturnToLaunch {
 214 | 		doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
 215 | 		subject drone : PipelineLeakMonitoringDrone;
 216 | 		require constraint { drone.flightController.linkLossTimeout == 10 }
 217 | 	}
 218 | 
 219 | 	requirement <'DM-7'> operatorAbort {
 220 | 		doc /* The operator shall be able to abort the mission from the ground control station at any time. */
 221 | 		subject drone : PipelineLeakMonitoringDrone;
 222 | 	}
 223 | 
 224 | 	requirement <'DM-8'> flightEndurance {
 225 | 		doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
 226 | 		subject drone : PipelineLeakMonitoringDrone;
 227 | 		require constraint { drone.powerSystem.minFlightEndurance >= 40 }
 228 | 	}
 229 | 
 230 | 	requirement <'DM-9'> datalinkRange {
 231 | 		doc /* The datalink shall have a range of at least 5 km in line of sight. */
 232 | 		subject drone : PipelineLeakMonitoringDrone;
 233 | 		require constraint { drone.datalink.maxLineOfSightRange >= 5 }
 234 | 	}
 235 | 
 236 | 	requirement <'DM-10'> obstacleCollisionAvoidance {
 237 | 		doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
 238 | 		subject drone : PipelineLeakMonitoringDrone;
 239 | 		require constraint { drone.obstacleAvoidance.minObstacleSize == 0.5 }
 240 | 	}
 241 | 
 242 | 	requirement <'DM-11'> windOperability {
 243 | 		doc /* The drone shall be operable in wind speeds up to 12 m/s. */
 244 | 		subject drone : PipelineLeakMonitoringDrone;
 245 | 		require constraint { drone.airframe.maxWindSpeed == 12 }
 246 | 	}
 247 | 
 248 | 	requirement <'DM-12'> altitudeCeiling {
 249 | 		doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
 250 | 		subject drone : PipelineLeakMonitoringDrone;
 251 | 		require constraint { drone.flightController.maxAltitudeAgl <= 120 }
 252 | 	}
 253 | 
 254 | 	// ============================================================
 255 | 	// Satisfy relationships (one per allocation)
 256 | 	// ============================================================
 257 | 	satisfy autonomousRouteFollowing by drone.flightController;
 258 | 
 259 | 	satisfy thermalImageCapture by drone.thermalImager;
 260 | 
 261 | 	satisfy temperatureAnomalyDetection by drone.anomalyDetector;
 262 | 
 263 | 	satisfy anomalyTransmission by drone.anomalyDetector;
 264 | 	satisfy anomalyTransmission by drone.datalink;
 265 | 
 266 | 	satisfy lowBatteryReturnToLaunch by drone.flightController;
 267 | 	satisfy lowBatteryReturnToLaunch by drone.powerSystem;
 268 | 
 269 | 	satisfy linkLossReturnToLaunch by drone.flightController;
 270 | 	satisfy linkLossReturnToLaunch by drone.datalink;
 271 | 
 272 | 	satisfy operatorAbort by drone.flightController;
 273 | 	satisfy operatorAbort by drone.datalink;
 274 | 
 275 | 	satisfy flightEndurance by drone.powerSystem;
 276 | 	satisfy flightEndurance by drone.airframe;
 277 | 
 278 | 	satisfy datalinkRange by drone.datalink;
 279 | 
 280 | 	satisfy obstacleCollisionAvoidance by drone.obstacleAvoidance;
 281 | 
 282 | 	satisfy windOperability by drone.airframe;
 283 | 
 284 | 	satisfy altitudeCeiling by drone.flightController;
 285 | 
 286 | 	// ============================================================
 287 | 	// Verification cases
 288 | 	// ============================================================
 289 | 	verification verifyRouteFollowing {
 290 | 		doc /* Method: demonstration. Fly a pre-planned pipeline route with GNSS waypoints and confirm
 291 | 		autonomous tracking within the planned corridor. */
 292 | 		subject drone;
 293 | 		objective { verify autonomousRouteFollowing; }
 294 | 	}
 295 | 
 296 | 	verification verifyThermalCapture {
 297 | 		doc /* Method: test. Confirm that thermal frames of the pipeline are recorded throughout the flight. */
 298 | 		subject drone;
 299 | 		objective { verify thermalImageCapture; }
 300 | 	}
 301 | 
 302 | 	verification verifyAnomalyDetection {
 303 | 		doc /* Method: test. Use thermal reference targets with known temperature differences and confirm
 304 | 		detection of the anomalies. */
 305 | 		subject drone;
 306 | 		objective { verify temperatureAnomalyDetection; }
 307 | 	}
 308 | 
 309 | 	verification verifyAnomalyTransmission {
 310 | 		doc /* Method: demonstration. Confirm that detected anomalies arrive at the ground station with the
 311 | 		correct GNSS position. */
 312 | 		subject drone;
 313 | 		objective { verify anomalyTransmission; }
 314 | 	}
 315 | 
 316 | 	verification verifyBatteryReturn {
 317 | 		doc /* Method: test. Use hardware-in-the-loop battery simulation to confirm the return-to-launch is
 318 | 		triggered when charge drops below 25 %. */
 319 | 		subject drone;
 320 | 		objective { verify lowBatteryReturnToLaunch; }
 321 | 	}
 322 | 
 323 | 	verification verifyLinkLossReturn {
 324 | 		doc /* Method: test. Interrupt the datalink for longer than 10 s and confirm the return-to-launch is
 325 | 		triggered. */
 326 | 		subject drone;
 327 | 		objective { verify linkLossReturnToLaunch; }
 328 | 	}
 329 | 
 330 | 	verification verifyAbortCommand {
 331 | 		doc /* Method: demonstration. Issue an abort command from the ground station at several points in the
 332 | 		mission and confirm the drone aborts. */
 333 | 		subject drone;
 334 | 		objective { verify operatorAbort; }
 335 | 	}
 336 | 
 337 | 	verification verifyEndurance {
 338 | 		doc /* Method: test. Measure flight time to a safe battery reserve with the thermal payload installed
 339 | 		and confirm at least 40 minutes. */
 340 | 		subject drone;
 341 | 		objective { verify flightEndurance; }
 342 | 	}
 343 | 
 344 | 	verification verifyDatalinkRange {
 345 | 		doc /* Method: test. Conduct a line-of-sight range trial and confirm reliable communication at 5 km. */
 346 | 		subject drone;
 347 | 		objective { verify datalinkRange; }
 348 | 	}
 349 | 
 350 | 	verification verifyObstacleAvoidance {
 351 | 		doc /* Method: test. Place obstacles of 0.5 m and larger in the flight path and confirm collision-free
 352 | 		flight. */
 353 | 		subject drone;
 354 | 		objective { verify obstacleCollisionAvoidance; }
 355 | 	}
 356 | 
 357 | 	verification verifyWindOperation {
 358 | 		doc /* Method: test. Conduct flight tests at wind speeds up to 12 m/s and confirm controlled operation. */
 359 | 		subject drone;
 360 | 		objective { verify windOperability; }
 361 | 	}
 362 | 
 363 | 	verification verifyAltitudeLimit {
 364 | 		doc /* Method: test. Command flight profiles above 120 m AGL and confirm the drone does not exceed the
 365 | 		ceiling. */
 366 | 		subject drone;
 367 | 		objective { verify altitudeCeiling; }
 368 | 	}
 369 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

