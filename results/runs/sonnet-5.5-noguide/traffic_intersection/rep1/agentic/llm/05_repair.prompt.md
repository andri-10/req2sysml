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
[ERROR syntax] line 317:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 69:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 81:37: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 88:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 94:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 105:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 106:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 205:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 211:34: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 221:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 222:36: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 69:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 81:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 88:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 94:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 105:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 106:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 205:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 211:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 221:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 222:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
TS-01, TS-02, TS-03, TS-04, TS-05, TS-06, TS-07, TS-08, TS-09, TS-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package TrafficSignalControllerModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------- Items ----------
   5 |     item def VehicleCount;
   6 |     item def PedestrianRequest;
   7 |     item def PedestrianDemand;
   8 |     item def TramApproachMessage;
   9 |     item def TramPriorityRequest;
  10 |     item def OperatingMode;
  11 |     item def ModeCommand;
  12 |     item def SignalGroupCommand;
  13 |     item def SignalPlanStatus;
  14 |     item def DetectorCounts;
  15 |     item def StatusReport;
  16 |     item def SignalState;
  17 |     item def FlashingAmberCommand;
  18 |     item def LampDriveCommand;
  19 | 
  20 |     // ---------- Port definitions ----------
  21 |     port def DetectorDataPort { out item vehicleCount : VehicleCount; }
  22 |     port def PedestrianRequestPort { out item pedestrianRequest : PedestrianRequest; }
  23 |     port def PedestrianDemandPort { out item pedestrianDemand : PedestrianDemand; }
  24 |     port def TramApproachPort { out item tramApproachMessage : TramApproachMessage; }
  25 |     port def TramPriorityPort { out item tramPriorityRequest : TramPriorityRequest; }
  26 |     port def OperatingModePort { out item operatingMode : OperatingMode; }
  27 |     port def ModeCommandPort { out item modeCommand : ModeCommand; }
  28 |     port def SignalCommandPort { out item signalGroupCommand : SignalGroupCommand; }
  29 |     port def PlanStatusPort {
  30 |         out item signalPlanStatus : SignalPlanStatus;
  31 |         out item detectorCounts : DetectorCounts;
  32 |     }
  33 |     port def TmcLinkPort {
  34 |         inout item statusReport : StatusReport;
  35 |         inout item modeCommand : ModeCommand;
  36 |     }
  37 |     port def SignalStatePort { out item signalState : SignalState; }
  38 |     port def FlashCommandPort { out item flashingAmberCommand : FlashingAmberCommand; }
  39 |     port def SignalDrivePort { out item lampDriveCommand : LampDriveCommand; }
  40 | 
  41 |     // ---------- Interface definitions ----------
  42 |     interface def DetectorDataInterface { end supplier : DetectorDataPort; end consumer : ~DetectorDataPort; }
  43 |     interface def PedestrianRequestInterface { end supplier : PedestrianRequestPort; end consumer : ~PedestrianRequestPort; }
  44 |     interface def PedestrianDemandInterface { end supplier : PedestrianDemandPort; end consumer : ~PedestrianDemandPort; }
  45 |     interface def TramApproachInterface { end supplier : TramApproachPort; end consumer : ~TramApproachPort; }
  46 |     interface def TramPriorityInterface { end supplier : TramPriorityPort; end consumer : ~TramPriorityPort; }
  47 |     interface def OperatingModeInterface { end supplier : OperatingModePort; end consumer : ~OperatingModePort; }
  48 |     interface def ModeCommandInterface { end supplier : ModeCommandPort; end consumer : ~ModeCommandPort; }
  49 |     interface def SignalCommandInterface { end supplier : SignalCommandPort; end consumer : ~SignalCommandPort; }
  50 |     interface def PlanStatusInterface { end supplier : PlanStatusPort; end consumer : ~PlanStatusPort; }
  51 |     interface def TmcLinkInterface { end tmcSide : TmcLinkPort; end gatewaySide : ~TmcLinkPort; }
  52 |     interface def SignalStateInterface { end supplier : SignalStatePort; end consumer : ~SignalStatePort; }
  53 |     interface def FlashCommandInterface { end supplier : FlashCommandPort; end consumer : ~FlashCommandPort; }
  54 |     interface def SignalDriveInterface { end supplier : SignalDrivePort; end consumer : ~SignalDrivePort; }
  55 | 
  56 |     // ---------- Part definitions ----------
  57 |     part def PhaseController {
  58 |         port detectorIn : ~DetectorDataPort;
  59 |         port pedDemandIn : ~PedestrianDemandPort;
  60 |         port priorityIn : ~TramPriorityPort;
  61 |         port modeIn : ~OperatingModePort;
  62 |         port commandOut : SignalCommandPort;
  63 |         port statusOut : PlanStatusPort;
  64 |     }
  65 | 
  66 |     part def PedestrianService {
  67 |         port requestIn : ~PedestrianRequestPort;
  68 |         port demandOut : PedestrianDemandPort;
  69 |         attribute designWalkingSpeed : Real = 1.2; // m/s
  70 |     }
  71 | 
  72 |     part def TramPriorityService {
  73 |         port tramIn : ~TramApproachPort;
  74 |         port priorityOut : TramPriorityPort;
  75 |     }
  76 | 
  77 |     part def OperatingModeSupervisor {
  78 |         port detectorIn : ~DetectorDataPort;
  79 |         port tmcCommandIn : ~ModeCommandPort;
  80 |         port modeOut : OperatingModePort;
  81 |         attribute fixedTimePlanId : String;
  82 |     }
  83 | 
  84 |     part def TmcGateway {
  85 |         port statusIn : ~PlanStatusPort;
  86 |         port tmcLink : ~TmcLinkPort;
  87 |         port modeCommandOut : ModeCommandPort;
  88 |         attribute reportingInterval : Real = 1; // minute
  89 |     }
  90 | 
  91 |     part def ConflictMonitor {
  92 |         port stateIn : ~SignalStatePort;
  93 |         port flashOut : FlashCommandPort;
  94 |         attribute maxSwitchOverTime : Real = 300; // ms
  95 |     }
  96 | 
  97 |     part def SignalOutputStage {
  98 |         port commandIn : ~SignalCommandPort;
  99 |         port flashIn : ~FlashCommandPort;
 100 |         port driveOut : SignalDrivePort;
 101 |         port stateOut : SignalStatePort;
 102 |     }
 103 | 
 104 |     part def ControllerCabinet {
 105 |         attribute minOperatingTemperature : Real = -25; // degC
 106 |         attribute maxOperatingTemperature : Real = 60;  // degC
 107 |     }
 108 | 
 109 |     // External parts
 110 |     part def VehicleDetector {
 111 |         port detectorOut : DetectorDataPort;
 112 |     }
 113 | 
 114 |     part def PedestrianPushButton {
 115 |         port requestOut : PedestrianRequestPort;
 116 |     }
 117 | 
 118 |     part def TramDetector {
 119 |         port tramOut : TramApproachPort;
 120 |     }
 121 | 
 122 |     part def TrafficManagementCentre {
 123 |         port tmcLink : TmcLinkPort;
 124 |     }
 125 | 
 126 |     part def SignalHead {
 127 |         port driveIn : ~SignalDrivePort;
 128 |     }
 129 | 
 130 |     // ---------- System ----------
 131 |     part def TrafficSignalController {
 132 |         // Internal parts
 133 |         part phaseController : PhaseController;
 134 |         part pedestrianService : PedestrianService;
 135 |         part tramPriorityService : TramPriorityService;
 136 |         part operatingModeSupervisor : OperatingModeSupervisor;
 137 |         part tmcGateway : TmcGateway;
 138 |         part conflictMonitor : ConflictMonitor;
 139 |         part signalOutputStage : SignalOutputStage;
 140 |         part controllerCabinet : ControllerCabinet;
 141 | 
 142 |         // External parts
 143 |         part vehicleDetector : VehicleDetector [1..*];
 144 |         part pedestrianPushButton : PedestrianPushButton [1..*];
 145 |         part tramDetector : TramDetector [1..*];
 146 |         part trafficManagementCentre : TrafficManagementCentre;
 147 |         part signalHead : SignalHead [1..*];
 148 | 
 149 |         // Connections
 150 |         interface detectorToPhaseController : DetectorDataInterface
 151 |             connect vehicleDetector.detectorOut to phaseController.detectorIn;
 152 |         interface detectorToSupervisor : DetectorDataInterface
 153 |             connect vehicleDetector.detectorOut to operatingModeSupervisor.detectorIn;
 154 |         interface buttonToPedestrianService : PedestrianRequestInterface
 155 |             connect pedestrianPushButton.requestOut to pedestrianService.requestIn;
 156 |         interface pedestrianServiceToPhaseController : PedestrianDemandInterface
 157 |             connect pedestrianService.demandOut to phaseController.pedDemandIn;
 158 |         interface tramDetectorToTramService : TramApproachInterface
 159 |             connect tramDetector.tramOut to tramPriorityService.tramIn;
 160 |         interface tramServiceToPhaseController : TramPriorityInterface
 161 |             connect tramPriorityService.priorityOut to phaseController.priorityIn;
 162 |         interface supervisorToPhaseController : OperatingModeInterface
 163 |             connect operatingModeSupervisor.modeOut to phaseController.modeIn;
 164 |         interface tmcToGateway : TmcLinkInterface
 165 |             connect trafficManagementCentre.tmcLink to tmcGateway.tmcLink;
 166 |         interface gatewayToSupervisor : ModeCommandInterface
 167 |             connect tmcGateway.modeCommandOut to operatingModeSupervisor.tmcCommandIn;
 168 |         interface phaseControllerToGateway : PlanStatusInterface
 169 |             connect phaseController.statusOut to tmcGateway.statusIn;
 170 |         interface phaseControllerToOutputStage : SignalCommandInterface
 171 |             connect phaseController.commandOut to signalOutputStage.commandIn;
 172 |         interface outputStageToSignalHead : SignalDriveInterface
 173 |             connect signalOutputStage.driveOut to signalHead.driveIn;
 174 |         interface outputStageToConflictMonitor : SignalStateInterface
 175 |             connect signalOutputStage.stateOut to conflictMonitor.stateIn;
 176 |         interface conflictMonitorToOutputStage : FlashCommandInterface
 177 |             connect conflictMonitor.flashOut to signalOutputStage.flashIn;
 178 |     }
 179 | 
 180 |     part trafficSignalController : TrafficSignalController;
 181 | 
 182 |     // ---------- Requirements ----------
 183 |     requirement <'TS-01'> adaptGreenTimes {
 184 |         doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
 185 |     }
 186 | 
 187 |     requirement <'TS-02'> servePedestrianNextCycle {
 188 |         doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
 189 |     }
 190 | 
 191 |     requirement <'TS-03'> tramPriority {
 192 |         doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
 193 |     }
 194 | 
 195 |     requirement <'TS-04'> reportToTmc {
 196 |         doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
 197 |     }
 198 | 
 199 |     requirement <'TS-05'> remoteFixedTimeSwitch {
 200 |         doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
 201 |     }
 202 | 
 203 |     requirement <'TS-06'> flashingAmberOnConflict {
 204 |         doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
 205 |         attribute switchOverTime : Real; // ms
 206 |         require constraint { switchOverTime <= 300 }
 207 |     }
 208 | 
 209 |     requirement <'TS-07'> pedestrianGreenDuration {
 210 |         doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
 211 |         attribute walkingSpeed : Real; // m/s
 212 |         require constraint { walkingSpeed == 1.2 }
 213 |     }
 214 | 
 215 |     requirement <'TS-08'> detectorFailureFallback {
 216 |         doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
 217 |     }
 218 | 
 219 |     requirement <'TS-09'> operatingTemperatureRange {
 220 |         doc /* The equipment shall operate between -25 °C and 60 °C. */
 221 |         attribute minTemperature : Real; // degC
 222 |         attribute maxTemperature : Real; // degC
 223 |         require constraint { minTemperature == -25 }
 224 |         require constraint { maxTemperature == 60 }
 225 |     }
 226 | 
 227 |     requirement <'TS-10'> en12675Compliance {
 228 |         doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
 229 |     }
 230 | 
 231 |     // ---------- Allocations (satisfy) ----------
 232 |     satisfy adaptGreenTimes by trafficSignalController.phaseController;
 233 | 
 234 |     satisfy servePedestrianNextCycle by trafficSignalController.pedestrianService;
 235 |     satisfy servePedestrianNextCycle by trafficSignalController.phaseController;
 236 | 
 237 |     satisfy tramPriority by trafficSignalController.tramPriorityService;
 238 |     satisfy tramPriority by trafficSignalController.phaseController;
 239 | 
 240 |     satisfy reportToTmc by trafficSignalController.tmcGateway;
 241 | 
 242 |     satisfy remoteFixedTimeSwitch by trafficSignalController.tmcGateway;
 243 |     satisfy remoteFixedTimeSwitch by trafficSignalController.operatingModeSupervisor;
 244 | 
 245 |     satisfy flashingAmberOnConflict by trafficSignalController.conflictMonitor;
 246 |     satisfy flashingAmberOnConflict by trafficSignalController.signalOutputStage;
 247 | 
 248 |     satisfy pedestrianGreenDuration by trafficSignalController.pedestrianService;
 249 | 
 250 |     satisfy detectorFailureFallback by trafficSignalController.operatingModeSupervisor;
 251 | 
 252 |     satisfy operatingTemperatureRange by trafficSignalController.controllerCabinet;
 253 | 
 254 |     satisfy en12675Compliance by trafficSignalController.conflictMonitor;
 255 |     satisfy en12675Compliance by trafficSignalController.signalOutputStage;
 256 | 
 257 |     // ---------- Verification ----------
 258 |     verification def VerifyAdaptiveGreenTimes {
 259 |         doc /* Method: test. Replay varied detector volume profiles in a simulation or hardware-in-the-loop setup. Check that the green times adapt to the volumes. */
 260 |         subject controllerUnderTest : TrafficSignalController;
 261 |         objective { verify adaptGreenTimes; }
 262 |     }
 263 | 
 264 |     verification def VerifyPedestrianServedNextCycle {
 265 |         doc /* Method: test. Press the push button at different points of the cycle. Check that the pedestrian phase is served in the next cycle. */
 266 |         subject controllerUnderTest : TrafficSignalController;
 267 |         objective { verify servePedestrianNextCycle; }
 268 |     }
 269 | 
 270 |     verification def VerifyTramPriority {
 271 |         doc /* Method: test. Inject tram approach messages at different cycle positions. Check green extension or advancement. */
 272 |         subject controllerUnderTest : TrafficSignalController;
 273 |         objective { verify tramPriority; }
 274 |     }
 275 | 
 276 |     verification def VerifyTmcReporting {
 277 |         doc /* Method: test. Monitor the TMC link over several minutes. Check that status and detector counts arrive every minute. */
 278 |         subject controllerUnderTest : TrafficSignalController;
 279 |         objective { verify reportToTmc; }
 280 |     }
 281 | 
 282 |     verification def VerifyRemoteFixedTimeSwitch {
 283 |         doc /* Method: demonstration. Send the fixed-time command from a TMC simulator. Demonstrate the switch to the predefined plan. */
 284 |         subject controllerUnderTest : TrafficSignalController;
 285 |         objective { verify remoteFixedTimeSwitch; }
 286 |     }
 287 | 
 288 |     verification def VerifyFlashingAmberTiming {
 289 |         doc /* Method: test. Inject conflicting greens at the output stage. Measure the time to flashing amber on all signals (at most 300 ms). */
 290 |         subject controllerUnderTest : TrafficSignalController;
 291 |         objective { verify flashingAmberOnConflict; }
 292 |     }
 293 | 
 294 |     verification def VerifyPedestrianGreenDuration {
 295 |         doc /* Method: analysis. Calculate the minimum pedestrian green from the crossing length at 1.2 m/s. Compare it with the configured green times. */
 296 |         subject controllerUnderTest : TrafficSignalController;
 297 |         objective { verify pedestrianGreenDuration; }
 298 |     }
 299 | 
 300 |     verification def VerifyDetectorFailureFallback {
 301 |         doc /* Method: test. Disconnect or fail all detectors. Check the automatic fall back to the fixed-time plan. */
 302 |         subject controllerUnderTest : TrafficSignalController;
 303 |         objective { verify detectorFailureFallback; }
 304 |     }
 305 | 
 306 |     verification def VerifyTemperatureRange {
 307 |         doc /* Method: test. Run a climatic chamber test from -25 °C to 60 °C with functional checks. */
 308 |         subject controllerUnderTest : TrafficSignalController;
 309 |         objective { verify operatingTemperatureRange; }
 310 |     }
 311 | 
 312 |     verification def VerifyEn12675Compliance {
 313 |         doc /* Method: inspection. Review the design and the safety documentation against EN 12675, including the independent monitoring concept. */
 314 |         subject controllerUnderTest : TrafficSignalController;
 315 |         objective { verify en12675Compliance; }
 316 |     }
 317 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

