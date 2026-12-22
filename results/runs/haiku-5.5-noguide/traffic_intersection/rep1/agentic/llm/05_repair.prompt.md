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
[ERROR syntax] line 336:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 153:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 169:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 177:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 186:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 187:45: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 153:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 169:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 177:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 186:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 187:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
TS-01, TS-02, TS-03, TS-04, TS-05, TS-06, TS-07, TS-08, TS-09, TS-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package AdaptiveTrafficSignalControllerModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ============================================================
   6 |     // Items
   7 |     // ============================================================
   8 |     item def DetectorCount;
   9 |     item def TrafficVolume;
  10 |     item def DetectorFailureStatus;
  11 |     item def PedestrianCall;
  12 |     item def TramApproach;
  13 |     item def PriorityRequest;
  14 |     item def SignalPlan;
  15 |     item def SignalPlanStatus;
  16 |     item def SignalState;
  17 |     item def FixedTimePlanCommand;
  18 |     item def FlashingAmberCommand;
  19 | 
  20 |     // ============================================================
  21 |     // Port definitions
  22 |     // Items are declared inout so that a port definition can be used
  23 |     // on both ends of a connection; direction is given by the
  24 |     // architecture's connection sources and targets.
  25 |     // ============================================================
  26 |     port def VehicleDetectorPort {
  27 |         inout item detectorCount : DetectorCount;
  28 |     }
  29 | 
  30 |     port def TrafficVolumePort {
  31 |         inout item trafficVolume : TrafficVolume;
  32 |     }
  33 | 
  34 |     port def DetectorFailurePort {
  35 |         inout item detectorFailure : DetectorFailureStatus;
  36 |     }
  37 | 
  38 |     port def PedestrianButtonPort {
  39 |         inout item pedestrianCall : PedestrianCall;
  40 |     }
  41 | 
  42 |     port def PedestrianCallPort {
  43 |         inout item pedestrianCall : PedestrianCall;
  44 |     }
  45 | 
  46 |     port def TramDetectionPort {
  47 |         inout item tramApproach : TramApproach;
  48 |     }
  49 | 
  50 |     port def PriorityRequestPort {
  51 |         inout item priorityRequest : PriorityRequest;
  52 |     }
  53 | 
  54 |     port def ControlModePort {
  55 |         inout item signalPlan : SignalPlan;
  56 |     }
  57 | 
  58 |     port def SignalStatusPort {
  59 |         inout item signalPlanStatus : SignalPlanStatus;
  60 |     }
  61 | 
  62 |     port def SignalOutputPort {
  63 |         inout item signalState : SignalState;
  64 |     }
  65 | 
  66 |     port def SignalHeadPort {
  67 |         inout item signalState : SignalState;
  68 |         inout item flashingAmberCommand : FlashingAmberCommand;
  69 |     }
  70 | 
  71 |     port def TmcLinkPort {
  72 |         inout item signalPlanStatus : SignalPlanStatus;
  73 |         inout item fixedTimePlanCommand : FixedTimePlanCommand;
  74 |         inout item detectorCount : DetectorCount;
  75 |     }
  76 | 
  77 |     port def FixedTimePlanPort {
  78 |         inout item fixedTimePlanCommand : FixedTimePlanCommand;
  79 |     }
  80 | 
  81 |     // ============================================================
  82 |     // Requirements
  83 |     // Short names carry the original requirement IDs.
  84 |     // ============================================================
  85 |     requirement <'TS-01'> reqAdaptiveGreenTimes {
  86 |         doc /* The controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
  87 |     }
  88 | 
  89 |     requirement <'TS-02'> reqPedestrianNextCycle {
  90 |         doc /* The controller shall serve a pedestrian request in the next signal cycle after the push button is pressed. */
  91 |     }
  92 | 
  93 |     requirement <'TS-03'> reqTramPriority {
  94 |         doc /* Approaching trams shall receive priority by extending or advancing their green phase. */
  95 |     }
  96 | 
  97 |     requirement <'TS-04'> reqTmcReportingInterval {
  98 |         doc /* The controller shall send its signal plan status and detector counts to the TMC every minute. */
  99 |     }
 100 | 
 101 |     requirement <'TS-05'> reqRemoteFixedTimeSwitch {
 102 |         doc /* The TMC shall be able to switch the controller to a predefined fixed-time plan remotely. */
 103 |     }
 104 | 
 105 |     requirement <'TS-06'> reqFlashingAmberResponse {
 106 |         doc /* The system shall switch all signals to flashing amber within 300 ms if conflicting green signals are detected. */
 107 |         subject monitor : ConflictMonitor;
 108 |         require constraint { monitor.conflictResponseTime <= 300 }
 109 |     }
 110 | 
 111 |     requirement <'TS-07'> reqPedestrianGreenDuration {
 112 |         doc /* Pedestrian green times shall be long enough to cross at a walking speed of 1.2 m/s. */
 113 |         subject sequencer : PhaseSequencer;
 114 |         require constraint { sequencer.pedestrianWalkingSpeed == 1.2 }
 115 |     }
 116 | 
 117 |     requirement <'TS-08'> reqDetectorFailureFallback {
 118 |         doc /* If all detectors fail, the controller shall fall back to the fixed-time plan. */
 119 |     }
 120 | 
 121 |     requirement <'TS-09'> reqEnvironmentalRange {
 122 |         doc /* The equipment shall operate between -25 °C and 60 °C. */
 123 |         subject equipment : TrafficSignalController;
 124 |         require constraint { equipment.operatingTemperatureMin >= -25 }
 125 |         require constraint { equipment.operatingTemperatureMax <= 60 }
 126 |     }
 127 | 
 128 |     requirement <'TS-10'> reqEn12675Compliance {
 129 |         doc /* The controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
 130 |     }
 131 | 
 132 |     // ============================================================
 133 |     // Internal part definitions (logical functions of the controller)
 134 |     // ============================================================
 135 |     part def VehicleDetectorInterface {
 136 |         port detectorIn : VehicleDetectorPort;
 137 |         port volumeOut : TrafficVolumePort;
 138 |         port countOut : VehicleDetectorPort;
 139 |         port failureOut : DetectorFailurePort;
 140 |     }
 141 | 
 142 |     part def PedestrianCallHandler {
 143 |         port buttonIn : PedestrianButtonPort;
 144 |         port callOut : PedestrianCallPort;
 145 |     }
 146 | 
 147 |     part def TramPriorityHandler {
 148 |         port tramIn : TramDetectionPort;
 149 |         port priorityOut : PriorityRequestPort;
 150 |     }
 151 | 
 152 |     part def PhaseSequencer {
 153 |         attribute pedestrianWalkingSpeed : Real = 1.2; // m/s
 154 |         port volumeIn : TrafficVolumePort;
 155 |         port pedCallIn : PedestrianCallPort;
 156 |         port priorityIn : PriorityRequestPort;
 157 |         port planIn : ControlModePort;
 158 |         port signalOut : SignalOutputPort;
 159 |         port statusOut : SignalStatusPort;
 160 |     }
 161 | 
 162 |     part def ControlModeManager {
 163 |         port tmcCommandIn : FixedTimePlanPort;
 164 |         port failureIn : DetectorFailurePort;
 165 |         port planOut : ControlModePort;
 166 |     }
 167 | 
 168 |     part def TmcCommunicationGateway {
 169 |         attribute reportingInterval : Real = 1; // minute
 170 |         port tmcLink : TmcLinkPort;
 171 |         port statusIn : SignalStatusPort;
 172 |         port countIn : VehicleDetectorPort;
 173 |         port commandOut : FixedTimePlanPort;
 174 |     }
 175 | 
 176 |     part def ConflictMonitor {
 177 |         attribute conflictResponseTime : Real = 300; // ms
 178 |         port signalIn : SignalOutputPort;
 179 |         port lampOut : SignalHeadPort;
 180 |     }
 181 | 
 182 |     // ============================================================
 183 |     // Controller equipment
 184 |     // ============================================================
 185 |     part def TrafficSignalController {
 186 |         attribute operatingTemperatureMin : Real = -25; // °C
 187 |         attribute operatingTemperatureMax : Real = 60;  // °C
 188 | 
 189 |         part vehicleDetectorInterface : VehicleDetectorInterface;
 190 |         part pedestrianCallHandler : PedestrianCallHandler;
 191 |         part tramPriorityHandler : TramPriorityHandler;
 192 |         part phaseSequencer : PhaseSequencer;
 193 |         part controlModeManager : ControlModeManager;
 194 |         part tmcCommunicationGateway : TmcCommunicationGateway;
 195 |         part conflictMonitor : ConflictMonitor;
 196 |     }
 197 | 
 198 |     // ============================================================
 199 |     // External part definitions
 200 |     // ============================================================
 201 |     part def TrafficManagementCentre {
 202 |         port tmcLink : TmcLinkPort;
 203 |     }
 204 | 
 205 |     part def VehicleDetectors {
 206 |         port detectorOut : VehicleDetectorPort;
 207 |     }
 208 | 
 209 |     part def PedestrianPushButton {
 210 |         port buttonOut : PedestrianButtonPort;
 211 |     }
 212 | 
 213 |     part def TramDetector {
 214 |         port tramOut : TramDetectionPort;
 215 |     }
 216 | 
 217 |     part def SignalHeads {
 218 |         port lampIn : SignalHeadPort;
 219 |     }
 220 | 
 221 |     // ============================================================
 222 |     // System
 223 |     // ============================================================
 224 |     part def AdaptiveTrafficSignalController {
 225 |         part trafficSignalController : TrafficSignalController;
 226 |         part trafficManagementCentre : TrafficManagementCentre;
 227 |         part vehicleDetectors : VehicleDetectors;
 228 |         part pedestrianPushButton : PedestrianPushButton;
 229 |         part tramDetector : TramDetector;
 230 |         part signalHeads : SignalHeads;
 231 | 
 232 |         // Connections
 233 |         connection detectorFeed connect vehicleDetectors.detectorOut to trafficSignalController.vehicleDetectorInterface.detectorIn;
 234 |         connection trafficVolumeFeed connect trafficSignalController.vehicleDetectorInterface.volumeOut to trafficSignalController.phaseSequencer.volumeIn;
 235 |         connection detectorCountReport connect trafficSignalController.vehicleDetectorInterface.countOut to trafficSignalController.tmcCommunicationGateway.countIn;
 236 |         connection detectorFailureFeed connect trafficSignalController.vehicleDetectorInterface.failureOut to trafficSignalController.controlModeManager.failureIn;
 237 |         connection pedestrianButtonFeed connect pedestrianPushButton.buttonOut to trafficSignalController.pedestrianCallHandler.buttonIn;
 238 |         connection pedestrianCallFeed connect trafficSignalController.pedestrianCallHandler.callOut to trafficSignalController.phaseSequencer.pedCallIn;
 239 |         connection tramDetectionFeed connect tramDetector.tramOut to trafficSignalController.tramPriorityHandler.tramIn;
 240 |         connection priorityRequestFeed connect trafficSignalController.tramPriorityHandler.priorityOut to trafficSignalController.phaseSequencer.priorityIn;
 241 |         connection controlPlanFeed connect trafficSignalController.controlModeManager.planOut to trafficSignalController.phaseSequencer.planIn;
 242 |         connection signalStatusReport connect trafficSignalController.phaseSequencer.statusOut to trafficSignalController.tmcCommunicationGateway.statusIn;
 243 |         connection signalOutputFeed connect trafficSignalController.phaseSequencer.signalOut to trafficSignalController.conflictMonitor.signalIn;
 244 |         connection lampDrive connect trafficSignalController.conflictMonitor.lampOut to signalHeads.lampIn;
 245 |         connection tmcLinkConnection connect trafficManagementCentre.tmcLink to trafficSignalController.tmcCommunicationGateway.tmcLink;
 246 |         connection fixedTimeCommand connect trafficSignalController.tmcCommunicationGateway.commandOut to trafficSignalController.controlModeManager.tmcCommandIn;
 247 | 
 248 |         // Requirement satisfaction (one per allocation)
 249 |         satisfy reqAdaptiveGreenTimes by trafficSignalController.phaseSequencer;
 250 | 
 251 |         satisfy reqPedestrianNextCycle by trafficSignalController.pedestrianCallHandler;
 252 |         satisfy reqPedestrianNextCycle by trafficSignalController.phaseSequencer;
 253 | 
 254 |         satisfy reqTramPriority by trafficSignalController.tramPriorityHandler;
 255 |         satisfy reqTramPriority by trafficSignalController.phaseSequencer;
 256 | 
 257 |         satisfy reqTmcReportingInterval by trafficSignalController.tmcCommunicationGateway;
 258 | 
 259 |         satisfy reqRemoteFixedTimeSwitch by trafficSignalController.tmcCommunicationGateway;
 260 |         satisfy reqRemoteFixedTimeSwitch by trafficSignalController.controlModeManager;
 261 | 
 262 |         satisfy reqFlashingAmberResponse by trafficSignalController.conflictMonitor;
 263 | 
 264 |         satisfy reqPedestrianGreenDuration by trafficSignalController.phaseSequencer;
 265 | 
 266 |         satisfy reqDetectorFailureFallback by trafficSignalController.vehicleDetectorInterface;
 267 |         satisfy reqDetectorFailureFallback by trafficSignalController.controlModeManager;
 268 | 
 269 |         satisfy reqEnvironmentalRange by trafficSignalController;
 270 | 
 271 |         satisfy reqEn12675Compliance by trafficSignalController.conflictMonitor;
 272 |     }
 273 | 
 274 |     // ============================================================
 275 |     // Verification cases
 276 |     // ============================================================
 277 |     verification verifyAdaptiveGreenTimes {
 278 |         doc /* Method: test. Simulate varying detector volumes and check that green times change in response. */
 279 |         subject sut : AdaptiveTrafficSignalController;
 280 |         objective { verify reqAdaptiveGreenTimes; }
 281 |     }
 282 | 
 283 |     verification verifyPedestrianNextCycle {
 284 |         doc /* Method: test. Press the pedestrian button in a cycle and confirm the pedestrian phase is served in the next cycle. */
 285 |         subject sut : AdaptiveTrafficSignalController;
 286 |         objective { verify reqPedestrianNextCycle; }
 287 |     }
 288 | 
 289 |     verification verifyTramPriority {
 290 |         doc /* Method: test. Inject a tram approach and check that the green is extended or advanced for the tram phase. */
 291 |         subject sut : AdaptiveTrafficSignalController;
 292 |         objective { verify reqTramPriority; }
 293 |     }
 294 | 
 295 |     verification verifyTmcReportingInterval {
 296 |         doc /* Method: test. Monitor the TMC link over a long run and check that status and detector counts arrive every 1 minute. */
 297 |         subject sut : AdaptiveTrafficSignalController;
 298 |         objective { verify reqTmcReportingInterval; }
 299 |     }
 300 | 
 301 |     verification verifyRemoteFixedTimeSwitch {
 302 |         doc /* Method: demonstration. Send a fixed-time plan command from a TMC test client and confirm the controller switches plans. */
 303 |         subject sut : AdaptiveTrafficSignalController;
 304 |         objective { verify reqRemoteFixedTimeSwitch; }
 305 |     }
 306 | 
 307 |     verification verifyFlashingAmberResponse {
 308 |         doc /* Method: test. Inject conflicting green signals and measure the time to flashing amber; it must be 300 ms or less. */
 309 |         subject sut : AdaptiveTrafficSignalController;
 310 |         objective { verify reqFlashingAmberResponse; }
 311 |     }
 312 | 
 313 |     verification verifyPedestrianGreenDuration {
 314 |         doc /* Method: analysis. Check that pedestrian green = crossing distance / 1.2 m/s for all crossings, including the minimum green setting. */
 315 |         subject sut : AdaptiveTrafficSignalController;
 316 |         objective { verify reqPedestrianGreenDuration; }
 317 |     }
 318 | 
 319 |     verification verifyDetectorFailureFallback {
 320 |         doc /* Method: test. Fail all vehicle detector inputs and confirm the controller falls back to the fixed-time plan. */
 321 |         subject sut : AdaptiveTrafficSignalController;
 322 |         objective { verify reqDetectorFailureFallback; }
 323 |     }
 324 | 
 325 |     verification verifyEnvironmentalRange {
 326 |         doc /* Method: test. Operate the equipment in a climatic chamber at -25 °C and 60 °C and confirm correct function. */
 327 |         subject sut : AdaptiveTrafficSignalController;
 328 |         objective { verify reqEnvironmentalRange; }
 329 |     }
 330 | 
 331 |     verification verifyEn12675Compliance {
 332 |         doc /* Method: inspection. Audit the functional-safety evidence (hazard analysis, safety function design, and test records) against EN 12675. */
 333 |         subject sut : AdaptiveTrafficSignalController;
 334 |         objective { verify reqEn12675Compliance; }
 335 |     }
 336 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

