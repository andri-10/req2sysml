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
[ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 3:24: no viable alternative at input '::'
[ERROR syntax] line 341:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 35:35: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 41:30: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 51:31: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 57:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 127:34: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 145:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 146:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 156:40: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 35:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 41:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 51:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 57:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 127:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 145:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 146:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 156:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
RC-F1, RC-F2, RC-F3, RC-F4, RC-F5, RC-F6, RC-N1, RC-N2, RC-N3, RC-N4, RC-N5

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ComponentInsertionCellModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ============================================================
   6 |     // Requirements
   7 |     // ============================================================
   8 | 
   9 |     requirement <'RC-F1'> pickAndInsert {
  10 |         doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
  11 |     }
  12 | 
  13 |     requirement <'RC-F2'> boardPoseDetermination {
  14 |         doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
  15 |     }
  16 | 
  17 |     requirement <'RC-F3'> missingComponentRejection {
  18 |         doc /* The cell shall reject boards on which a component is missing after insertion. */
  19 |     }
  20 | 
  21 |     requirement <'RC-F4'> finishedBoardTransport {
  22 |         doc /* The cell shall transport finished boards to the outfeed conveyor. */
  23 |     }
  24 | 
  25 |     requirement <'RC-F5'> operatorVariantSelection {
  26 |         doc /* The operator shall be able to select the product variant on the operator panel. */
  27 |     }
  28 | 
  29 |     requirement <'RC-F6'> shiftReporting {
  30 |         doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
  31 |     }
  32 | 
  33 |     requirement <'RC-N1'> speedReductionOnPersonEntry {
  34 |         doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
  35 |         attribute robotTcpSpeed : Real;   // mm/s
  36 |         require constraint { robotTcpSpeed <= 250 }
  37 |     }
  38 | 
  39 |     requirement <'RC-N2'> emergencyStopResponse {
  40 |         doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
  41 |         attribute stopTime : Real;   // ms
  42 |         require constraint { stopTime <= 500 }
  43 |     }
  44 | 
  45 |     requirement <'RC-N3'> contactForceLimit {
  46 |         doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
  47 |     }
  48 | 
  49 |     requirement <'RC-N4'> cycleTimeLimit {
  50 |         doc /* The cycle time per board shall not exceed 45 seconds. */
  51 |         attribute cycleTime : Real;   // seconds
  52 |         require constraint { cycleTime <= 45 }
  53 |     }
  54 | 
  55 |     requirement <'RC-N5'> placementAccuracy {
  56 |         doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
  57 |         attribute placementError : Real;   // mm
  58 |         require constraint { placementError <= 0.1 and placementError >= -0.1 }
  59 |     }
  60 | 
  61 |     // ============================================================
  62 |     // Items
  63 |     // ============================================================
  64 | 
  65 |     item def VariantSelection;
  66 |     item def MotionCommand;
  67 |     item def TransportCommand;
  68 |     item def InspectionResult;
  69 |     item def ProductionCount;
  70 |     item def StopSignal;
  71 |     item def Component;
  72 |     item def PoseData;
  73 |     item def CircuitBoard;
  74 | 
  75 |     // ============================================================
  76 |     // Port definitions
  77 |     // Convention: the defining side provides items (out / inout);
  78 |     // receiving ports are typed with the conjugate (~PortDef).
  79 |     // ============================================================
  80 | 
  81 |     port def OperatorInputPort {
  82 |         out item variantSelection : VariantSelection;
  83 |     }
  84 | 
  85 |     port def RobotCommandPort {
  86 |         out item motionCommand : MotionCommand;
  87 |     }
  88 | 
  89 |     port def TransportCommandPort {
  90 |         out item transportCommand : TransportCommand;
  91 |     }
  92 | 
  93 |     // Vision outputs both pose data and inspection results.
  94 |     port def VisionResultPort {
  95 |         out item poseData : PoseData;
  96 |         out item inspectionResult : InspectionResult;
  97 |     }
  98 | 
  99 |     port def MesReportPort {
 100 |         out item productionCount : ProductionCount;
 101 |     }
 102 | 
 103 |     port def SafetyInputPort {
 104 |         out item stopSignal : StopSignal;
 105 |     }
 106 | 
 107 |     port def SafetyStopPort {
 108 |         out item stopSignal : StopSignal;
 109 |     }
 110 | 
 111 |     port def ComponentFeedPort {
 112 |         out item component : Component;
 113 |     }
 114 | 
 115 |     port def BoardFlowPort {
 116 |         inout item circuitBoard : CircuitBoard;
 117 |     }
 118 | 
 119 |     // ============================================================
 120 |     // Internal part definitions
 121 |     // ============================================================
 122 | 
 123 |     part def CellController {
 124 |         doc /* Supervisory controller that sequences board handling, pick-and-place and inspection,
 125 |                applies the selected product variant, enforces the cycle-time budget, and accumulates
 126 |                good and rejected counts for MES reporting. */
 127 |         attribute maxCycleTime : Real = 45;   // s, from RC-N4
 128 | 
 129 |         port operatorInput : ~OperatorInputPort;
 130 |         port taskCommand : RobotCommandPort;
 131 |         port transportCommand : TransportCommandPort;
 132 |         port inspectionVerdict : ~VisionResultPort;
 133 |         port mesReport : MesReportPort;
 134 |     }
 135 | 
 136 |     part def OperatorPanel {
 137 |         doc /* Operator interface on which the product variant is selected. */
 138 |         port selection : OperatorInputPort;
 139 |     }
 140 | 
 141 |     part def SafetyController {
 142 |         doc /* Safety function that monitors the collaborative zone and the emergency stop input,
 143 |                commands speed reduction when a person enters the zone, and commands stop of all
 144 |                robot motion within the response time. */
 145 |         attribute reducedSpeedLimit : Real = 250;   // mm/s, from RC-N1
 146 |         attribute stopResponseTime : Real = 500;    // ms, from RC-N2
 147 | 
 148 |         port safetyInput : ~SafetyInputPort;
 149 |         port safetyCommand : SafetyStopPort;
 150 |     }
 151 | 
 152 |     part def PlacementRobot {
 153 |         doc /* Collaborative robot with gripper that picks components from the feeder and inserts them
 154 |                into the board at the pose determined by vision, within the placement tolerance and
 155 |                ISO/TS 15066 force limits. */
 156 |         attribute placementTolerance : Real = 0.1;   // mm, from RC-N5
 157 | 
 158 |         port motionCommand : ~RobotCommandPort;
 159 |         port stopCommand : ~SafetyStopPort;
 160 |         port componentFeed : ~ComponentFeedPort;
 161 |         port boardPose : ~VisionResultPort;
 162 |         port boardIn : BoardFlowPort;
 163 |     }
 164 | 
 165 |     part def VisionSystem {
 166 |         doc /* Camera-based system that determines the position and orientation of each board before
 167 |                insertion and inspects the populated board for missing components after insertion. */
 168 |         port boardIn : BoardFlowPort;
 169 |         port poseResult : VisionResultPort;
 170 |         port inspectionResult : VisionResultPort;
 171 |     }
 172 | 
 173 |     part def BoardTransport {
 174 |         doc /* Conveyor and transfer mechanism that moves boards through the cell, routes rejected boards
 175 |                away from the good flow, and delivers finished boards to the outfeed conveyor. */
 176 |         port transportCommand : ~TransportCommandPort;
 177 |         port boardFlow : BoardFlowPort;
 178 |         port outfeed : BoardFlowPort;
 179 |     }
 180 | 
 181 |     // ============================================================
 182 |     // Cell system (internal structure)
 183 |     // ============================================================
 184 | 
 185 |     part def ComponentInsertionCell {
 186 |         doc /* A robotic cell that takes circuit boards from an inbound flow, determines each board's pose
 187 |                with a vision system, inserts components picked from an external feeder with a collaborative
 188 |                robot, inspects the populated board, and transports good and rejected boards onward. */
 189 | 
 190 |         part cellController : CellController;
 191 |         part operatorPanel : OperatorPanel;
 192 |         part safetyController : SafetyController;
 193 |         part placementRobot : PlacementRobot;
 194 |         part visionSystem : VisionSystem;
 195 |         part boardTransport : BoardTransport;
 196 | 
 197 |         connect operatorPanel.selection to cellController.operatorInput;
 198 |         connect cellController.taskCommand to placementRobot.motionCommand;
 199 |         connect cellController.transportCommand to boardTransport.transportCommand;
 200 |         connect visionSystem.inspectionResult to cellController.inspectionVerdict;
 201 |         connect visionSystem.poseResult to placementRobot.boardPose;
 202 |         connect safetyController.safetyCommand to placementRobot.stopCommand;
 203 |     }
 204 | 
 205 |     // ============================================================
 206 |     // External parts and system context (boundary)
 207 |     // ============================================================
 208 | 
 209 |     part def ComponentFeeder {
 210 |         doc /* External component supply from which the robot picks components. */
 211 |         port componentOut : ComponentFeedPort;
 212 |     }
 213 | 
 214 |     part def OutfeedConveyor {
 215 |         doc /* External conveyor that receives finished boards from the cell. */
 216 |         port boardIn : ~BoardFlowPort;
 217 |     }
 218 | 
 219 |     part def Mes {
 220 |         doc /* External manufacturing execution system that receives shift production counts. */
 221 |         port reportIn : ~MesReportPort;
 222 |     }
 223 | 
 224 |     part def ComponentInsertionCellContext {
 225 |         doc /* Context of the cell: internal system plus external supply, outfeed and MES. */
 226 | 
 227 |         part cell : ComponentInsertionCell;
 228 |         part componentFeeder : ComponentFeeder;
 229 |         part outfeedConveyor : OutfeedConveyor;
 230 |         part mes : Mes;
 231 | 
 232 |         connect componentFeeder.componentOut to cell.placementRobot.componentFeed;
 233 |         connect cell.boardTransport.outfeed to outfeedConveyor.boardIn;
 234 |         connect cell.cellController.mesReport to mes.reportIn;
 235 | 
 236 |         // Allocations (satisfy requirement by system.part)
 237 |         satisfy pickAndInsert by cell.placementRobot;
 238 |         satisfy boardPoseDetermination by cell.visionSystem;
 239 |         satisfy missingComponentRejection by cell.visionSystem;
 240 |         satisfy finishedBoardTransport by cell.boardTransport;
 241 |         satisfy operatorVariantSelection by cell.operatorPanel;
 242 |         satisfy shiftReporting by cell.cellController;
 243 |         satisfy speedReductionOnPersonEntry by cell.safetyController;
 244 |         satisfy emergencyStopResponse by cell.safetyController;
 245 |         satisfy contactForceLimit by cell.placementRobot;
 246 |         satisfy cycleTimeLimit by cell.cellController;
 247 |         satisfy placementAccuracy by cell.placementRobot;
 248 |     }
 249 | 
 250 |     // ============================================================
 251 |     // Verification cases
 252 |     // ============================================================
 253 | 
 254 |     verification verifyPickAndInsert {
 255 |         doc /* Method: demonstration. Run the cell with a full feeder and confirm components are picked and inserted into the board. */
 256 |         subject system : ComponentInsertionCell;
 257 |         objective {
 258 |             verify pickAndInsert;
 259 |         }
 260 |     }
 261 | 
 262 |     verification verifyBoardPoseDetection {
 263 |         doc /* Method: test. Present boards at known offsets and rotations and compare vision-reported pose against reference measurements. */
 264 |         subject system : ComponentInsertionCell;
 265 |         objective {
 266 |             verify boardPoseDetermination;
 267 |         }
 268 |     }
 269 | 
 270 |     verification verifyMissingComponentReject {
 271 |         doc /* Method: test. Insert boards with deliberately omitted components and confirm each is rejected and routed to the reject path. */
 272 |         subject system : ComponentInsertionCell;
 273 |         objective {
 274 |             verify missingComponentRejection;
 275 |         }
 276 |     }
 277 | 
 278 |     verification verifyOutfeedTransport {
 279 |         doc /* Method: demonstration. Confirm finished boards arrive at the outfeed conveyor without damage or jams. */
 280 |         subject system : ComponentInsertionCell;
 281 |         objective {
 282 |             verify finishedBoardTransport;
 283 |         }
 284 |     }
 285 | 
 286 |     verification verifyVariantSelection {
 287 |         doc /* Method: test. Select each product variant on the operator panel and confirm the cell runs the matching program. */
 288 |         subject system : ComponentInsertionCell;
 289 |         objective {
 290 |             verify operatorVariantSelection;
 291 |         }
 292 |     }
 293 | 
 294 |     verification verifyShiftReport {
 295 |         doc /* Method: inspection. Compare good and reject counts received by the MES after a shift against the cell's counted totals. */
 296 |         subject system : ComponentInsertionCell;
 297 |         objective {
 298 |             verify shiftReporting;
 299 |         }
 300 |     }
 301 | 
 302 |     verification verifySpeedReduction {
 303 |         doc /* Method: test. Enter the collaborative zone during operation and measure robot TCP speed, confirming it does not exceed 250 mm/s. */
 304 |         subject system : ComponentInsertionCell;
 305 |         objective {
 306 |             verify speedReductionOnPersonEntry;
 307 |         }
 308 |     }
 309 | 
 310 |     verification verifyEmergencyStopTime {
 311 |         doc /* Method: test. Press the emergency stop during motion and measure the time to zero robot motion, confirming it is within 500 ms. */
 312 |         subject system : ComponentInsertionCell;
 313 |         objective {
 314 |             verify emergencyStopResponse;
 315 |         }
 316 |     }
 317 | 
 318 |     verification verifyContactForceCompliance {
 319 |         doc /* Method: analysis. Perform a collaborative-operation risk assessment with measured contact forces and pressures per body region against ISO/TS 15066 limits, supplemented by force measurement tests. */
 320 |         subject system : ComponentInsertionCell;
 321 |         objective {
 322 |             verify contactForceLimit;
 323 |         }
 324 |     }
 325 | 
 326 |     verification verifyCycleTime {
 327 |         doc /* Method: test. Measure the time per board over a production run and confirm the mean and maximum do not exceed 45 seconds. */
 328 |         subject system : ComponentInsertionCell;
 329 |         objective {
 330 |             verify cycleTimeLimit;
 331 |         }
 332 |     }
 333 | 
 334 |     verification verifyPlacementAccuracy {
 335 |         doc /* Method: test. Measure the positional offset of placed components on sample boards and confirm all lie within ±0.1 mm. */
 336 |         subject system : ComponentInsertionCell;
 337 |         objective {
 338 |             verify placementAccuracy;
 339 |         }
 340 |     }
 341 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

