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
[ERROR syntax] line 56:18: no viable alternative at input 'variant'
[ERROR syntax] line 56:26: no viable alternative at input ':'
[ERROR syntax] line 63:18: no viable alternative at input 'state'
[ERROR semantic] line 56:18: A variant must be an owned member of a variation.
[ERROR semantic] line 63:18: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 63:18: A state must be typed by state definitions.

## Requirement IDs that MUST remain in the model
RC-F1, RC-F2, RC-F3, RC-F4, RC-F5, RC-F6, RC-N1, RC-N2, RC-N3, RC-N4, RC-N5

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package PcbInsertionCellModel {
   2 |     private import ScalarValues::*;
   3 | 
   4 |     // ---------------- Items ----------------
   5 |     item def CircuitBoard;
   6 |     item def ElectronicComponent;
   7 |     item def RobotCommand;
   8 |     item def RobotStatus;
   9 |     item def SpeedLimitCommand;
  10 |     item def SafeStopCommand;
  11 |     item def VisionRequest;
  12 |     item def BoardPose;
  13 |     item def InspectionResult;
  14 |     item def TransportCommand;
  15 |     item def TransportStatus;
  16 |     item def VariantSelection;
  17 |     item def CellStatus;
  18 |     item def ShiftReport;
  19 |     item def SafetyState;
  20 |     item def OperatorInput;
  21 |     item def PresenceSignal;
  22 |     item def EmergencyStopSignal;
  23 | 
  24 |     // ---------------- Port definitions ----------------
  25 |     port def RobotControlPort {
  26 |         out item command : RobotCommand;
  27 |         in item status : RobotStatus;
  28 |     }
  29 |     port def SafetyRobotPort {
  30 |         out item speedLimit : SpeedLimitCommand;
  31 |         out item safeStop : SafeStopCommand;
  32 |     }
  33 |     port def ComponentFlowPort {
  34 |         out item component : ElectronicComponent;
  35 |     }
  36 |     port def BoardAccessPort {
  37 |         inout item board : CircuitBoard;
  38 |         inout item component : ElectronicComponent;
  39 |     }
  40 |     port def BoardViewPort {
  41 |         out item board : CircuitBoard;
  42 |     }
  43 |     port def VisionControlPort {
  44 |         out item request : VisionRequest;
  45 |         in item pose : BoardPose;
  46 |         in item result : InspectionResult;
  47 |     }
  48 |     port def TransportControlPort {
  49 |         out item command : TransportCommand;
  50 |         in item status : TransportStatus;
  51 |     }
  52 |     port def BoardFlowPort {
  53 |         out item board : CircuitBoard;
  54 |     }
  55 |     port def PanelPort {
  56 |         out item variant : VariantSelection;
  57 |         in item status : CellStatus;
  58 |     }
  59 |     port def MesPort {
  60 |         out item report : ShiftReport;
  61 |     }
  62 |     port def SafetyStatePort {
  63 |         out item state : SafetyState;
  64 |     }
  65 |     port def OperatorInteractionPort {
  66 |         out item input : OperatorInput;
  67 |         in item status : CellStatus;
  68 |     }
  69 |     port def PresencePort {
  70 |         out item presence : PresenceSignal;
  71 |     }
  72 |     port def EmergencyStopPort {
  73 |         out item stop : EmergencyStopSignal;
  74 |     }
  75 | 
  76 |     // ---------------- Interface definitions ----------------
  77 |     interface def RobotControlInterface {
  78 |         end controller : RobotControlPort;
  79 |         end robot : ~RobotControlPort;
  80 |     }
  81 |     interface def SafetyRobotInterface {
  82 |         end safety : SafetyRobotPort;
  83 |         end robot : ~SafetyRobotPort;
  84 |     }
  85 |     interface def ComponentFlowInterface {
  86 |         end supplier : ComponentFlowPort;
  87 |         end consumer : ~ComponentFlowPort;
  88 |     }
  89 |     interface def BoardAccessInterface {
  90 |         end robotSide : BoardAccessPort;
  91 |         end stationSide : BoardAccessPort;
  92 |     }
  93 |     interface def BoardViewInterface {
  94 |         end viewed : BoardViewPort;
  95 |         end viewer : ~BoardViewPort;
  96 |     }
  97 |     interface def VisionControlInterface {
  98 |         end controller : VisionControlPort;
  99 |         end vision : ~VisionControlPort;
 100 |     }
 101 |     interface def TransportControlInterface {
 102 |         end controller : TransportControlPort;
 103 |         end transport : ~TransportControlPort;
 104 |     }
 105 |     interface def BoardFlowInterface {
 106 |         end source : BoardFlowPort;
 107 |         end sink : ~BoardFlowPort;
 108 |     }
 109 |     interface def PanelInterface {
 110 |         end panel : PanelPort;
 111 |         end controller : ~PanelPort;
 112 |     }
 113 |     interface def MesInterface {
 114 |         end controller : MesPort;
 115 |         end mes : ~MesPort;
 116 |     }
 117 |     interface def SafetyStateInterface {
 118 |         end safety : SafetyStatePort;
 119 |         end controller : ~SafetyStatePort;
 120 |     }
 121 |     interface def OperatorInteractionInterface {
 122 |         end operator : OperatorInteractionPort;
 123 |         end panel : ~OperatorInteractionPort;
 124 |     }
 125 |     interface def PresenceInterface {
 126 |         end scanner : PresencePort;
 127 |         end safety : ~PresencePort;
 128 |     }
 129 |     interface def EmergencyStopInterface {
 130 |         end button : EmergencyStopPort;
 131 |         end safety : ~EmergencyStopPort;
 132 |     }
 133 | 
 134 |     // ---------------- Part definitions ----------------
 135 |     part def InsertionRobot {
 136 |         doc /* Collaborative robot arm with gripper. Picks components from the feeder and inserts them into the board. Limits speed and contact force in the collaborative zone and stops on a safety command. */
 137 |         port controlPort : ~RobotControlPort;
 138 |         port safetyIn : ~SafetyRobotPort;
 139 |         port componentIn : ~ComponentFlowPort;
 140 |         port insertionPort : BoardAccessPort;
 141 |         attribute collaborativeSpeedLimit : Real = 250;   // mm/s
 142 |         attribute placementAccuracy : Real = 0.1;         // mm
 143 |         attribute contactForceLimitStandard : String = "ISO/TS 15066";
 144 |     }
 145 | 
 146 |     part def ComponentFeeder {
 147 |         doc /* Presents components at a defined pick position for the robot. */
 148 |         port componentOut : ComponentFlowPort;
 149 |     }
 150 | 
 151 |     part def BoardVisionSystem {
 152 |         doc /* Camera and image processing. Determines board position and orientation before insertion and inspects for missing components after insertion. */
 153 |         port boardView : ~BoardViewPort;
 154 |         port visionControl : ~VisionControlPort;
 155 |     }
 156 | 
 157 |     part def BoardTransport {
 158 |         doc /* Moves boards into working position, holds them, diverts rejected boards to a reject bin and transfers good boards to the outfeed conveyor. */
 159 |         port transportControl : ~TransportControlPort;
 160 |         port stationAccess : BoardAccessPort;
 161 |         port stationView : BoardViewPort;
 162 |         port outfeedPort : BoardFlowPort;
 163 |     }
 164 | 
 165 |     part def CellController {
 166 |         doc /* Sequences the process, applies the selected variant, decides on rejection, counts good and rejected boards and reports them to the MES after each shift. */
 167 |         port robotCtrl : RobotControlPort;
 168 |         port visionCtrl : VisionControlPort;
 169 |         port transportCtrl : TransportControlPort;
 170 |         port panelPort : ~PanelPort;
 171 |         port mesPort : MesPort;
 172 |         port safetyStatusIn : ~SafetyStatePort;
 173 |         attribute maxCycleTime : Real = 45;   // s
 174 |         attribute goodBoardCount : Integer;
 175 |         attribute rejectedBoardCount : Integer;
 176 |     }
 177 | 
 178 |     part def OperatorPanel {
 179 |         doc /* Operator interface for selecting the product variant and showing cell status. */
 180 |         port userPort : ~OperatorInteractionPort;
 181 |         port controllerPort : PanelPort;
 182 |     }
 183 | 
 184 |     part def ZoneScanner {
 185 |         doc /* Safety-rated sensor that detects a person entering the collaborative zone. */
 186 |         port presenceOut : PresencePort;
 187 |     }
 188 | 
 189 |     part def EmergencyStopButton {
 190 |         doc /* Emergency stop push button. */
 191 |         port stopOut : EmergencyStopPort;
 192 |     }
 193 | 
 194 |     part def SafetyController {
 195 |         doc /* Safety logic evaluating presence and emergency stop signals; commands speed limit and safe stop directly to the robot and reports safety state. */
 196 |         port presenceIn : ~PresencePort;
 197 |         port stopIn : ~EmergencyStopPort;
 198 |         port robotSafetyOut : SafetyRobotPort;
 199 |         port statusOut : SafetyStatePort;
 200 |         attribute maxStopTime : Real = 500;               // ms
 201 |         attribute collaborativeSpeedLimit : Real = 250;   // mm/s
 202 |     }
 203 | 
 204 |     // External actors
 205 |     part def Operator {
 206 |         doc /* External: person who selects the product variant. */
 207 |         port panelInteraction : OperatorInteractionPort;
 208 |     }
 209 |     part def Mes {
 210 |         doc /* External: manufacturing execution system receiving shift reports. */
 211 |         port reportIn : ~MesPort;
 212 |     }
 213 |     part def OutfeedConveyor {
 214 |         doc /* External: downstream conveyor receiving finished boards. */
 215 |         port boardIn : ~BoardFlowPort;
 216 |     }
 217 | 
 218 |     // ---------------- System ----------------
 219 |     part def PcbInsertionCell {
 220 |         doc /* Collaborative robotic cell that inserts components into circuit boards. */
 221 | 
 222 |         part insertionRobot : InsertionRobot;
 223 |         part componentFeeder : ComponentFeeder;
 224 |         part boardVision : BoardVisionSystem;
 225 |         part boardTransport : BoardTransport;
 226 |         part cellController : CellController;
 227 |         part operatorPanel : OperatorPanel;
 228 |         part zoneScanner : ZoneScanner;
 229 |         part emergencyStop : EmergencyStopButton;
 230 |         part safetyController : SafetyController;
 231 | 
 232 |         // external (outside the system boundary)
 233 |         part operator : Operator;
 234 |         part mes : Mes;
 235 |         part outfeedConveyor : OutfeedConveyor;
 236 | 
 237 |         interface robotControlLink : RobotControlInterface
 238 |             connect cellController.robotCtrl to insertionRobot.controlPort;
 239 |         interface robotSafetyLink : SafetyRobotInterface
 240 |             connect safetyController.robotSafetyOut to insertionRobot.safetyIn;
 241 |         interface componentSupply : ComponentFlowInterface
 242 |             connect componentFeeder.componentOut to insertionRobot.componentIn;
 243 |         interface insertionAccess : BoardAccessInterface
 244 |             connect insertionRobot.insertionPort to boardTransport.stationAccess;
 245 |         interface boardObservation : BoardViewInterface
 246 |             connect boardTransport.stationView to boardVision.boardView;
 247 |         interface visionControlLink : VisionControlInterface
 248 |             connect cellController.visionCtrl to boardVision.visionControl;
 249 |         interface transportControlLink : TransportControlInterface
 250 |             connect cellController.transportCtrl to boardTransport.transportControl;
 251 |         interface outfeedLink : BoardFlowInterface
 252 |             connect boardTransport.outfeedPort to outfeedConveyor.boardIn;
 253 |         interface panelLink : PanelInterface
 254 |             connect operatorPanel.controllerPort to cellController.panelPort;
 255 |         interface operatorLink : OperatorInteractionInterface
 256 |             connect operator.panelInteraction to operatorPanel.userPort;
 257 |         interface mesReportLink : MesInterface
 258 |             connect cellController.mesPort to mes.reportIn;
 259 |         interface presenceLink : PresenceInterface
 260 |             connect zoneScanner.presenceOut to safetyController.presenceIn;
 261 |         interface emergencyStopLink : EmergencyStopInterface
 262 |             connect emergencyStop.stopOut to safetyController.stopIn;
 263 |         interface safetyStatusLink : SafetyStateInterface
 264 |             connect safetyController.statusOut to cellController.safetyStatusIn;
 265 |     }
 266 | 
 267 |     part pcbInsertionCell : PcbInsertionCell;
 268 | 
 269 |     // ---------------- Requirements ----------------
 270 |     requirement <'RC-F1'> pickAndInsert {
 271 |         doc /* The robot shall pick components from the feeder and insert them into the circuit board. */
 272 |     }
 273 |     requirement <'RC-F2'> boardPoseDetermination {
 274 |         doc /* The vision system shall determine the position and orientation of each circuit board before insertion. */
 275 |     }
 276 |     requirement <'RC-F3'> rejectMissingComponent {
 277 |         doc /* The cell shall reject boards on which a component is missing after insertion. */
 278 |     }
 279 |     requirement <'RC-F4'> transportToOutfeed {
 280 |         doc /* The cell shall transport finished boards to the outfeed conveyor. */
 281 |     }
 282 |     requirement <'RC-F5'> variantSelection {
 283 |         doc /* The operator shall be able to select the product variant on the operator panel. */
 284 |     }
 285 |     requirement <'RC-F6'> shiftReporting {
 286 |         doc /* The cell shall report the number of good and rejected boards to the MES after each shift. */
 287 |     }
 288 |     requirement <'RC-N1'> collaborativeZoneSpeed {
 289 |         doc /* The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone. */
 290 |         attribute robotSpeedInCollaborativeZone : Real;   // mm/s
 291 |         require constraint { robotSpeedInCollaborativeZone == 250 }
 292 |     }
 293 |     requirement <'RC-N2'> emergencyStopTime {
 294 |         doc /* Pressing an emergency stop button shall stop all robot motion within 500 ms. */
 295 |         attribute emergencyStopDuration : Real;   // ms
 296 |         require constraint { emergencyStopDuration <= 500 }
 297 |     }
 298 |     requirement <'RC-N3'> contactForceLimit {
 299 |         doc /* The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066. */
 300 |     }
 301 |     requirement <'RC-N4'> cycleTimeLimit {
 302 |         doc /* The cycle time per board shall not exceed 45 seconds. */
 303 |         attribute cycleTimePerBoard : Real;   // s
 304 |         require constraint { cycleTimePerBoard <= 45 }
 305 |     }
 306 |     requirement <'RC-N5'> placementAccuracyReq {
 307 |         doc /* Components shall be placed with a positional accuracy of ±0.1 mm. */
 308 |         attribute positionalDeviation : Real;   // mm
 309 |         require constraint { positionalDeviation >= -0.1 and positionalDeviation <= 0.1 }
 310 |     }
 311 | 
 312 |     // ---------------- Allocations (satisfy) ----------------
 313 |     satisfy pickAndInsert by pcbInsertionCell.insertionRobot;
 314 |     satisfy pickAndInsert by pcbInsertionCell.componentFeeder;
 315 | 
 316 |     satisfy boardPoseDetermination by pcbInsertionCell.boardVision;
 317 | 
 318 |     satisfy rejectMissingComponent by pcbInsertionCell.boardVision;
 319 |     satisfy rejectMissingComponent by pcbInsertionCell.cellController;
 320 |     satisfy rejectMissingComponent by pcbInsertionCell.boardTransport;
 321 | 
 322 |     satisfy transportToOutfeed by pcbInsertionCell.boardTransport;
 323 | 
 324 |     satisfy variantSelection by pcbInsertionCell.operatorPanel;
 325 | 
 326 |     satisfy shiftReporting by pcbInsertionCell.cellController;
 327 | 
 328 |     satisfy collaborativeZoneSpeed by pcbInsertionCell.zoneScanner;
 329 |     satisfy collaborativeZoneSpeed by pcbInsertionCell.safetyController;
 330 |     satisfy collaborativeZoneSpeed by pcbInsertionCell.insertionRobot;
 331 | 
 332 |     satisfy emergencyStopTime by pcbInsertionCell.emergencyStop;
 333 |     satisfy emergencyStopTime by pcbInsertionCell.safetyController;
 334 | 
 335 |     satisfy contactForceLimit by pcbInsertionCell.insertionRobot;
 336 | 
 337 |     satisfy cycleTimeLimit by pcbInsertionCell.cellController;
 338 |     satisfy cycleTimeLimit by pcbInsertionCell.insertionRobot;
 339 | 
 340 |     satisfy placementAccuracyReq by pcbInsertionCell.insertionRobot;
 341 |     satisfy placementAccuracyReq by pcbInsertionCell.boardVision;
 342 | 
 343 |     // ---------------- Verification cases ----------------
 344 |     verification def VerifyPickAndInsert {
 345 |         doc /* Method: demonstration. Run the cell with a test variant and check that components are picked from the feeder and inserted into the board. */
 346 |         subject cell : PcbInsertionCell;
 347 |         objective { verify pickAndInsert; }
 348 |     }
 349 |     verification def VerifyBoardPoseDetection {
 350 |         doc /* Method: test. Present boards at varied positions and orientations and compare the reported pose with a reference measurement. */
 351 |         subject cell : PcbInsertionCell;
 352 |         objective { verify boardPoseDetermination; }
 353 |     }
 354 |     verification def VerifyMissingComponentReject {
 355 |         doc /* Method: test. Run boards with a deliberately omitted component and check that each one is detected and diverted to the reject bin. */
 356 |         subject cell : PcbInsertionCell;
 357 |         objective { verify rejectMissingComponent; }
 358 |     }
 359 |     verification def VerifyOutfeedTransport {
 360 |         doc /* Method: demonstration. Check that good boards arrive on the outfeed conveyor. */
 361 |         subject cell : PcbInsertionCell;
 362 |         objective { verify transportToOutfeed; }
 363 |     }
 364 |     verification def VerifyVariantSelection {
 365 |         doc /* Method: demonstration. Select each variant on the operator panel and check that the cell runs that variant. */
 366 |         subject cell : PcbInsertionCell;
 367 |         objective { verify variantSelection; }
 368 |     }
 369 |     verification def VerifyShiftReport {
 370 |         doc /* Method: test. Run a shift with known good and rejected board counts and compare them with the report received by the MES. */
 371 |         subject cell : PcbInsertionCell;
 372 |         objective { verify shiftReporting; }
 373 |     }
 374 |     verification def VerifyCollaborativeSpeed {
 375 |         doc /* Method: test. Enter the collaborative zone and measure the robot tool speed, which shall be 250 mm/s. */
 376 |         subject cell : PcbInsertionCell;
 377 |         objective { verify collaborativeZoneSpeed; }
 378 |     }
 379 |     verification def VerifyEmergencyStopTime {
 380 |         doc /* Method: test. Press the emergency stop during motion and measure the time until all robot motion has stopped, at most 500 ms. */
 381 |         subject cell : PcbInsertionCell;
 382 |         objective { verify emergencyStopTime; }
 383 |     }
 384 |     verification def VerifyContactForce {
 385 |         doc /* Method: test. Measure contact force and pressure with a calibrated device on the body regions listed in ISO/TS 15066 and compare with the limits. Support with a risk analysis. */
 386 |         subject cell : PcbInsertionCell;
 387 |         objective { verify contactForceLimit; }
 388 |     }
 389 |     verification def VerifyCycleTime {
 390 |         doc /* Method: test. Measure the cycle time per board over a representative production run. No cycle may exceed 45 s. */
 391 |         subject cell : PcbInsertionCell;
 392 |         objective { verify cycleTimeLimit; }
 393 |     }
 394 |     verification def VerifyPlacementAccuracy {
 395 |         doc /* Method: test. Measure placed component positions against nominal on a test series. Deviations shall be within ±0.1 mm. */
 396 |         subject cell : PcbInsertionCell;
 397 |         objective { verify placementAccuracyReq; }
 398 |     }
 399 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

