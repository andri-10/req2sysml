# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 2:24: no viable alternative at input '::'
[ERROR syntax] line 33:41: no viable alternative at input 'frame'
[ERROR syntax] line 317:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 5:36: Couldn't resolve reference to Classifier 'Real'.
[ERROR unresolved_reference] line 61:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 62:46: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 81:47: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 93:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 101:41: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 110:33: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 151:33: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 61:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 62:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 81:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 93:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 101:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 110:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 151:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
DM-1, DM-2, DM-3, DM-4, DM-5, DM-6, DM-7, DM-8, DM-9, DM-10, DM-11, DM-12

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package PipelineInspectionSystemModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ===== Value types =====
   5 |     attribute def DurationValue :> Real;
   6 | 
   7 |     // ===== Items =====
   8 |     item def GnssPosition;
   9 |     item def ObstacleReport;
  10 |     item def FlightModeCommand;
  11 |     item def RoutePlan;
  12 |     item def ThrustCommand;
  13 |     item def ThermalImage;
  14 |     item def AnomalyReport;
  15 |     item def BatteryStatus;
  16 |     item def ElectricalPower;
  17 |     item def LinkStatus;
  18 |     item def OperatorCommand;
  19 |     item def RadioFrame;
  20 | 
  21 |     // ===== Port definitions =====
  22 |     port def PositionPort { out item position : GnssPosition; }
  23 |     port def ObstaclePort { out item report : ObstacleReport; }
  24 |     port def SupervisorCommandPort { out item modeCommand : FlightModeCommand; }
  25 |     port def MissionPort { out item route : RoutePlan; }
  26 |     port def ThrustCommandPort { out item thrust : ThrustCommand; }
  27 |     port def ThermalImagePort { out item image : ThermalImage; }
  28 |     port def AnomalyPort { out item anomaly : AnomalyReport; }
  29 |     port def BatteryStatusPort { out item status : BatteryStatus; }
  30 |     port def PowerPort { out item power : ElectricalPower; }
  31 |     port def LinkStatusPort { out item linkStatus : LinkStatus; }
  32 |     port def OperatorCommandPort { out item command : OperatorCommand; }
  33 |     port def RadioLinkPort { inout item frame : RadioFrame; }
  34 |     port def OperatorInterfacePort {
  35 |         inout item command : OperatorCommand;
  36 |         inout item anomaly : AnomalyReport;
  37 |     }
  38 | 
  39 |     // ===== Interface definitions =====
  40 |     interface def PositionInterface { end supplier : PositionPort; end consumer : ~PositionPort; }
  41 |     interface def ObstacleInterface { end supplier : ObstaclePort; end consumer : ~ObstaclePort; }
  42 |     interface def SupervisorCommandInterface { end supplier : SupervisorCommandPort; end consumer : ~SupervisorCommandPort; }
  43 |     interface def ThrustInterface { end supplier : ThrustCommandPort; end consumer : ~ThrustCommandPort; }
  44 |     interface def ThermalImageInterface { end supplier : ThermalImagePort; end consumer : ~ThermalImagePort; }
  45 |     interface def AnomalyInterface { end supplier : AnomalyPort; end consumer : ~AnomalyPort; }
  46 |     interface def BatteryStatusInterface { end supplier : BatteryStatusPort; end consumer : ~BatteryStatusPort; }
  47 |     interface def PowerInterface { end supplier : PowerPort; end consumer : ~PowerPort; }
  48 |     interface def LinkStatusInterface { end supplier : LinkStatusPort; end consumer : ~LinkStatusPort; }
  49 |     interface def OperatorCommandInterface { end supplier : OperatorCommandPort; end consumer : ~OperatorCommandPort; }
  50 |     interface def RadioLinkInterface { end airSide : RadioLinkPort; end groundSide : RadioLinkPort; }
  51 |     interface def OperatorStationInterface { end operatorSide : OperatorInterfacePort; end stationSide : OperatorInterfacePort; }
  52 | 
  53 |     // ===== Part definitions =====
  54 |     part def FlightController {
  55 |         port positionIn : ~PositionPort;
  56 |         port obstacleIn : ~ObstaclePort;
  57 |         port supervisorIn : ~SupervisorCommandPort;
  58 |         port missionIn : ~MissionPort;
  59 |         port thrustOut : ThrustCommandPort;
  60 |         port positionOut : PositionPort;
  61 |         attribute maxAltitudeAgl : Real = 120;            // m above ground level
  62 |         attribute minAvoidanceObstacleSize : Real = 0.5;  // m
  63 |     }
  64 | 
  65 |     part def GnssReceiver {
  66 |         port positionOut : PositionPort;
  67 |     }
  68 | 
  69 |     part def ThermalCamera {
  70 |         port imageOut : ThermalImagePort;
  71 |     }
  72 | 
  73 |     part def AnomalyDetector {
  74 |         port imageIn : ~ThermalImagePort;
  75 |         port positionIn : ~PositionPort;
  76 |         port anomalyOut : AnomalyPort;
  77 |     }
  78 | 
  79 |     part def ObstacleSensor {
  80 |         port obstacleOut : ObstaclePort;
  81 |         attribute minDetectableObstacleSize : Real = 0.5; // m
  82 |     }
  83 | 
  84 |     part def BatteryPack {
  85 |         port chargeOut : BatteryStatusPort;
  86 |         port powerOut : PowerPort;
  87 |         attribute minEndurance : DurationValue = 40;      // minutes
  88 |     }
  89 | 
  90 |     part def PropulsionUnit {
  91 |         port thrustIn : ~ThrustCommandPort;
  92 |         port powerIn : ~PowerPort;
  93 |         attribute maxOperatingWind : Real = 12;           // m/s
  94 |     }
  95 | 
  96 |     part def SafetySupervisor {
  97 |         port batteryIn : ~BatteryStatusPort;
  98 |         port linkStatusIn : ~LinkStatusPort;
  99 |         port commandIn : ~OperatorCommandPort;
 100 |         port modeOut : SupervisorCommandPort;
 101 |         attribute rtlBatteryThreshold : Real = 25;        // %
 102 |         attribute rtlLinkLossTimeout : DurationValue = 10; // s
 103 |     }
 104 | 
 105 |     part def AirborneDatalinkTerminal {
 106 |         port anomalyIn : ~AnomalyPort;
 107 |         port commandOut : OperatorCommandPort;
 108 |         port linkStatusOut : LinkStatusPort;
 109 |         port radioPort : RadioLinkPort;
 110 |         attribute minRangeLos : Real = 5;                 // km
 111 |     }
 112 | 
 113 |     part def Drone {
 114 |         part flightController : FlightController;
 115 |         part gnssReceiver : GnssReceiver;
 116 |         part thermalCamera : ThermalCamera;
 117 |         part anomalyDetector : AnomalyDetector;
 118 |         part obstacleSensor : ObstacleSensor;
 119 |         part batteryPack : BatteryPack;
 120 |         part propulsionUnit : PropulsionUnit;
 121 |         part safetySupervisor : SafetySupervisor;
 122 |         part airborneLink : AirborneDatalinkTerminal;
 123 | 
 124 |         interface gnssToFlightController : PositionInterface
 125 |             connect supplier ::> gnssReceiver.positionOut to consumer ::> flightController.positionIn;
 126 |         interface gnssToDetector : PositionInterface
 127 |             connect supplier ::> gnssReceiver.positionOut to consumer ::> anomalyDetector.positionIn;
 128 |         interface cameraToDetector : ThermalImageInterface
 129 |             connect supplier ::> thermalCamera.imageOut to consumer ::> anomalyDetector.imageIn;
 130 |         interface detectorToLink : AnomalyInterface
 131 |             connect supplier ::> anomalyDetector.anomalyOut to consumer ::> airborneLink.anomalyIn;
 132 |         interface obstacleToFlightController : ObstacleInterface
 133 |             connect supplier ::> obstacleSensor.obstacleOut to consumer ::> flightController.obstacleIn;
 134 |         interface batteryToSupervisor : BatteryStatusInterface
 135 |             connect supplier ::> batteryPack.chargeOut to consumer ::> safetySupervisor.batteryIn;
 136 |         interface linkStatusToSupervisor : LinkStatusInterface
 137 |             connect supplier ::> airborneLink.linkStatusOut to consumer ::> safetySupervisor.linkStatusIn;
 138 |         interface commandToSupervisor : OperatorCommandInterface
 139 |             connect supplier ::> airborneLink.commandOut to consumer ::> safetySupervisor.commandIn;
 140 |         interface supervisorToFlightController : SupervisorCommandInterface
 141 |             connect supplier ::> safetySupervisor.modeOut to consumer ::> flightController.supervisorIn;
 142 |         interface flightControllerToPropulsion : ThrustInterface
 143 |             connect supplier ::> flightController.thrustOut to consumer ::> propulsionUnit.thrustIn;
 144 |         interface batteryToPropulsion : PowerInterface
 145 |             connect supplier ::> batteryPack.powerOut to consumer ::> propulsionUnit.powerIn;
 146 |     }
 147 | 
 148 |     part def GroundControlStation {
 149 |         port radioPort : RadioLinkPort;
 150 |         port operatorPort : OperatorInterfacePort;
 151 |         attribute minRangeLos : Real = 5;                 // km
 152 |     }
 153 | 
 154 |     part def Operator {
 155 |         port stationPort : OperatorInterfacePort;
 156 |     }
 157 | 
 158 |     part def PipelineInspectionSystem {
 159 |         part drone : Drone;
 160 |         part groundControlStation : GroundControlStation;
 161 |         part operator : Operator;
 162 | 
 163 |         interface radioLink : RadioLinkInterface
 164 |             connect airSide ::> drone.airborneLink.radioPort to groundSide ::> groundControlStation.radioPort;
 165 |         interface operatorToStation : OperatorStationInterface
 166 |             connect operatorSide ::> operator.stationPort to stationSide ::> groundControlStation.operatorPort;
 167 |     }
 168 | 
 169 |     // ===== System usage =====
 170 |     part pipelineInspectionSystem : PipelineInspectionSystem;
 171 | 
 172 |     // ===== Requirements =====
 173 |     requirement <'DM-1'> waypointRoute {
 174 |         doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
 175 |     }
 176 | 
 177 |     requirement <'DM-2'> thermalImaging {
 178 |         doc /* The drone shall capture thermal images of the pipeline during flight. */
 179 |     }
 180 | 
 181 |     requirement <'DM-3'> anomalyDetection {
 182 |         doc /* The system shall detect temperature anomalies that indicate possible leaks. */
 183 |     }
 184 | 
 185 |     requirement <'DM-4'> anomalyTransmission {
 186 |         doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
 187 |     }
 188 | 
 189 |     requirement <'DM-5'> lowBatteryReturn {
 190 |         doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
 191 |         require constraint { pipelineInspectionSystem.drone.safetySupervisor.rtlBatteryThreshold == 25 }
 192 |     }
 193 | 
 194 |     requirement <'DM-6'> linkLossReturn {
 195 |         doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
 196 |         require constraint { pipelineInspectionSystem.drone.safetySupervisor.rtlLinkLossTimeout == 10 }
 197 |     }
 198 | 
 199 |     requirement <'DM-7'> operatorAbort {
 200 |         doc /* The operator shall be able to abort the mission from the ground control station at any time. */
 201 |     }
 202 | 
 203 |     requirement <'DM-8'> flightEndurance {
 204 |         doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
 205 |         require constraint { pipelineInspectionSystem.drone.batteryPack.minEndurance >= 40 }
 206 |     }
 207 | 
 208 |     requirement <'DM-9'> datalinkRange {
 209 |         doc /* The datalink shall have a range of at least 5 km in line of sight. */
 210 |         require constraint { pipelineInspectionSystem.drone.airborneLink.minRangeLos >= 5 }
 211 |     }
 212 | 
 213 |     requirement <'DM-10'> obstacleAvoidance {
 214 |         doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
 215 |         require constraint { pipelineInspectionSystem.drone.flightController.minAvoidanceObstacleSize <= 0.5 }
 216 |     }
 217 | 
 218 |     requirement <'DM-11'> windOperation {
 219 |         doc /* The drone shall be operable in wind speeds up to 12 m/s. */
 220 |         require constraint { pipelineInspectionSystem.drone.propulsionUnit.maxOperatingWind >= 12 }
 221 |     }
 222 | 
 223 |     requirement <'DM-12'> altitudeCeiling {
 224 |         doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
 225 |         require constraint { pipelineInspectionSystem.drone.flightController.maxAltitudeAgl <= 120 }
 226 |     }
 227 | 
 228 |     // ===== Allocations =====
 229 |     satisfy waypointRoute by pipelineInspectionSystem.drone.flightController;
 230 |     satisfy waypointRoute by pipelineInspectionSystem.drone.gnssReceiver;
 231 |     satisfy thermalImaging by pipelineInspectionSystem.drone.thermalCamera;
 232 |     satisfy anomalyDetection by pipelineInspectionSystem.drone.anomalyDetector;
 233 |     satisfy anomalyTransmission by pipelineInspectionSystem.drone.airborneLink;
 234 |     satisfy anomalyTransmission by pipelineInspectionSystem.groundControlStation;
 235 |     satisfy lowBatteryReturn by pipelineInspectionSystem.drone.safetySupervisor;
 236 |     satisfy linkLossReturn by pipelineInspectionSystem.drone.safetySupervisor;
 237 |     satisfy operatorAbort by pipelineInspectionSystem.groundControlStation;
 238 |     satisfy flightEndurance by pipelineInspectionSystem.drone.batteryPack;
 239 |     satisfy datalinkRange by pipelineInspectionSystem.drone.airborneLink;
 240 |     satisfy obstacleAvoidance by pipelineInspectionSystem.drone.obstacleSensor;
 241 |     satisfy obstacleAvoidance by pipelineInspectionSystem.drone.flightController;
 242 |     satisfy windOperation by pipelineInspectionSystem.drone.propulsionUnit;
 243 |     satisfy altitudeCeiling by pipelineInspectionSystem.drone.flightController;
 244 | 
 245 |     // ===== Verification cases =====
 246 |     verification def WaypointFlightTest {
 247 |         doc /* Method: test. Fly a pre-planned GNSS waypoint route along a test pipeline and check that it is followed autonomously. */
 248 |         subject sut : PipelineInspectionSystem;
 249 |         objective { verify waypointRoute; }
 250 |     }
 251 | 
 252 |     verification def ThermalCaptureTest {
 253 |         doc /* Method: test. Verify that thermal images of the pipeline are captured during flight. */
 254 |         subject sut : PipelineInspectionSystem;
 255 |         objective { verify thermalImaging; }
 256 |     }
 257 | 
 258 |     verification def AnomalyDetectionTest {
 259 |         doc /* Method: test. Present known hot/cold spots and check that they are detected. */
 260 |         subject sut : PipelineInspectionSystem;
 261 |         objective { verify anomalyDetection; }
 262 |     }
 263 | 
 264 |     verification def AnomalyDownlinkTest {
 265 |         doc /* Method: test. Check that the GCS receives detected anomalies with correct GNSS position. */
 266 |         subject sut : PipelineInspectionSystem;
 267 |         objective { verify anomalyTransmission; }
 268 |     }
 269 | 
 270 |     verification def LowBatteryRtlTest {
 271 |         doc /* Method: test. Simulate battery charge falling below 25 % and verify automatic return to launch. */
 272 |         subject sut : PipelineInspectionSystem;
 273 |         objective { verify lowBatteryReturn; }
 274 |     }
 275 | 
 276 |     verification def LinkLossRtlTest {
 277 |         doc /* Method: test. Interrupt the datalink for more than 10 s and verify return to launch. */
 278 |         subject sut : PipelineInspectionSystem;
 279 |         objective { verify linkLossReturn; }
 280 |     }
 281 | 
 282 |     verification def OperatorAbortDemo {
 283 |         doc /* Method: demonstration. Issue abort from the GCS at several mission phases and observe the drone's response. */
 284 |         subject sut : PipelineInspectionSystem;
 285 |         objective { verify operatorAbort; }
 286 |     }
 287 | 
 288 |     verification def EnduranceTest {
 289 |         doc /* Method: test. Fly with the thermal payload until the battery is depleted and confirm at least 40 minutes. */
 290 |         subject sut : PipelineInspectionSystem;
 291 |         objective { verify flightEndurance; }
 292 |     }
 293 | 
 294 |     verification def DatalinkRangeTest {
 295 |         doc /* Method: test. Measure datalink performance at 5 km line of sight. */
 296 |         subject sut : PipelineInspectionSystem;
 297 |         objective { verify datalinkRange; }
 298 |     }
 299 | 
 300 |     verification def ObstacleAvoidanceTest {
 301 |         doc /* Method: test. Fly toward obstacles slightly larger than 0.5 m and verify avoidance. */
 302 |         subject sut : PipelineInspectionSystem;
 303 |         objective { verify obstacleAvoidance; }
 304 |     }
 305 | 
 306 |     verification def WindOperationTest {
 307 |         doc /* Method: analysis. Analyse control authority and power margin in 12 m/s wind, supported by flight tests when conditions permit. */
 308 |         subject sut : PipelineInspectionSystem;
 309 |         objective { verify windOperation; }
 310 |     }
 311 | 
 312 |     verification def AltitudeCeilingTest {
 313 |         doc /* Method: test. Command waypoints above 120 m AGL and verify the ceiling is not exceeded. */
 314 |         subject sut : PipelineInspectionSystem;
 315 |         objective { verify altitudeCeiling; }
 316 |     }
 317 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

