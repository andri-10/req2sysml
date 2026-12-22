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
[ERROR syntax] line 337:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 89:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 105:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 106:37: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 119:37: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 121:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 131:31: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 137:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 143:47: Couldn't resolve reference to Type 'Integer'.
[ERROR semantic] line 89:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 105:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 106:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 119:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 121:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 131:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 137:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 143:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
EL-1.1, EL-1.2, EL-1.3, EL-1.4, EL-1.5, EL-1.6, EL-2.1, EL-2.2, EL-2.3, EL-2.4, EL-2.5

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ElevatorGroupSystemModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------- Items ----------
   5 |     item def HallCall;
   6 |     item def FireSignal;
   7 |     item def CarStatus;
   8 |     item def CallAssignment;
   9 |     item def ButtonPress;
  10 |     item def MotionCommand;
  11 |     item def PositionFeedback;
  12 |     item def DoorCommand;
  13 |     item def DoorStatus;
  14 |     item def LoadMeasurement;
  15 |     item def OverloadIndication;
  16 |     item def SpeedMeasurement;
  17 |     item def VoiceChannel;
  18 | 
  19 |     // ---------- Port definitions ----------
  20 |     port def HallCallPort { out item hallCall : HallCall; }
  21 |     port def FireSignalPort { out item fireSignal : FireSignal; }
  22 |     port def CarCoordinationPort {
  23 |         inout item carStatus : CarStatus;
  24 |         inout item callAssignment : CallAssignment;
  25 |         inout item fireSignal : FireSignal;
  26 |     }
  27 |     port def PassengerInputPort { out item buttonPress : ButtonPress; }
  28 |     port def DriveControlPort {
  29 |         inout item motionCommand : MotionCommand;
  30 |         inout item positionFeedback : PositionFeedback;
  31 |     }
  32 |     port def DoorControlPort {
  33 |         inout item doorCommand : DoorCommand;
  34 |         inout item doorStatus : DoorStatus;
  35 |     }
  36 |     port def LoadPort { out item loadMeasurement : LoadMeasurement; }
  37 |     port def IndicationPort { out item overloadIndication : OverloadIndication; }
  38 |     port def SpeedPort { out item speedMeasurement : SpeedMeasurement; }
  39 |     port def VoiceLinkPort { inout item voiceChannel : VoiceChannel; }
  40 | 
  41 |     // ---------- Interface definitions ----------
  42 |     interface def HallCallInterface {
  43 |         end supplier : HallCallPort;
  44 |         end consumer : ~HallCallPort;
  45 |     }
  46 |     interface def FireSignalInterface {
  47 |         end supplier : FireSignalPort;
  48 |         end consumer : ~FireSignalPort;
  49 |     }
  50 |     interface def CarCoordinationInterface {
  51 |         end endA : CarCoordinationPort;
  52 |         end endB : CarCoordinationPort;
  53 |     }
  54 |     interface def PassengerInputInterface {
  55 |         end supplier : PassengerInputPort;
  56 |         end consumer : ~PassengerInputPort;
  57 |     }
  58 |     interface def DriveControlInterface {
  59 |         end endA : DriveControlPort;
  60 |         end endB : DriveControlPort;
  61 |     }
  62 |     interface def DoorControlInterface {
  63 |         end endA : DoorControlPort;
  64 |         end endB : DoorControlPort;
  65 |     }
  66 |     interface def LoadInterface {
  67 |         end supplier : LoadPort;
  68 |         end consumer : ~LoadPort;
  69 |     }
  70 |     interface def IndicationInterface {
  71 |         end supplier : IndicationPort;
  72 |         end consumer : ~IndicationPort;
  73 |     }
  74 |     interface def SpeedInterface {
  75 |         end supplier : SpeedPort;
  76 |         end consumer : ~SpeedPort;
  77 |     }
  78 |     interface def VoiceLinkInterface {
  79 |         end endA : VoiceLinkPort;
  80 |         end endB : VoiceLinkPort;
  81 |     }
  82 | 
  83 |     // ---------- Part definitions ----------
  84 |     part def GroupController {
  85 |         port hallCallIn : ~HallCallPort;
  86 |         port fireIn : ~FireSignalPort;
  87 |         port carLink : CarCoordinationPort;
  88 |         // seconds
  89 |         attribute maxAverageHallWaitTime : Real = 30;
  90 |     }
  91 | 
  92 |     part def HallCallPanel {
  93 |         port passengerIn : ~PassengerInputPort;
  94 |         port callOut : HallCallPort;
  95 |     }
  96 | 
  97 |     part def CarController {
  98 |         port groupLink : CarCoordinationPort;
  99 |         port panelIn : ~PassengerInputPort;
 100 |         port driveCmd : DriveControlPort;
 101 |         port doorCmd : DoorControlPort;
 102 |         port loadIn : ~LoadPort;
 103 |         port overloadIndication : IndicationPort;
 104 |         // % of rated load
 105 |         attribute overloadThreshold : Real = 110;
 106 |         attribute fireRecallFloor : Integer = 0;
 107 |     }
 108 | 
 109 |     part def CarOperatingPanel {
 110 |         port passengerIn : ~PassengerInputPort;
 111 |         port callOut : PassengerInputPort;
 112 |         port indicationIn : ~IndicationPort;
 113 |     }
 114 | 
 115 |     part def DriveSubsystem {
 116 |         port driveCtrl : DriveControlPort;
 117 |         port speedOut : SpeedPort;
 118 |         // m/s^2
 119 |         attribute maxAcceleration : Real = 1.0;
 120 |         // mm
 121 |         attribute levellingTolerance : Real = 5;
 122 |     }
 123 | 
 124 |     part def DoorSystem {
 125 |         port doorCtrl : DoorControlPort;
 126 |     }
 127 | 
 128 |     part def LoadSensor {
 129 |         port loadOut : LoadPort;
 130 |         // kg
 131 |         attribute ratedLoad : Real;
 132 |     }
 133 | 
 134 |     part def SafetyChain {
 135 |         port speedIn : ~SpeedPort;
 136 |         // % of rated speed
 137 |         attribute safetyGearTripThreshold : Real = 115;
 138 |     }
 139 | 
 140 |     part def EmergencyIntercom {
 141 |         port serviceLink : VoiceLinkPort;
 142 |         // hours
 143 |         attribute serviceCentreAvailability : Integer = 24;
 144 |     }
 145 | 
 146 |     part def FireAlarmSystem {
 147 |         port fireOut : FireSignalPort;
 148 |     }
 149 | 
 150 |     part def ServiceCentre {
 151 |         port voiceLink : VoiceLinkPort;
 152 |     }
 153 | 
 154 |     part def ElevatorCar {
 155 |         port groupLink : CarCoordinationPort;
 156 | 
 157 |         part carController : CarController;
 158 |         part carOperatingPanel : CarOperatingPanel;
 159 |         part driveSubsystem : DriveSubsystem;
 160 |         part doorSystem : DoorSystem;
 161 |         part loadSensor : LoadSensor;
 162 |         part safetyChain : SafetyChain;
 163 |         part emergencyIntercom : EmergencyIntercom;
 164 | 
 165 |         bind groupLink = carController.groupLink;
 166 | 
 167 |         interface carPanelToController : PassengerInputInterface
 168 |             connect carOperatingPanel.callOut to carController.panelIn;
 169 |         interface controllerToDrive : DriveControlInterface
 170 |             connect carController.driveCmd to driveSubsystem.driveCtrl;
 171 |         interface controllerToDoors : DoorControlInterface
 172 |             connect carController.doorCmd to doorSystem.doorCtrl;
 173 |         interface loadToController : LoadInterface
 174 |             connect loadSensor.loadOut to carController.loadIn;
 175 |         interface overloadToPanel : IndicationInterface
 176 |             connect carController.overloadIndication to carOperatingPanel.indicationIn;
 177 |         interface speedToSafety : SpeedInterface
 178 |             connect driveSubsystem.speedOut to safetyChain.speedIn;
 179 |     }
 180 | 
 181 |     part def ElevatorGroupSystem {
 182 |         part groupController : GroupController;
 183 |         part hallCallPanel : HallCallPanel;
 184 |         part elevatorCar : ElevatorCar[1..*];
 185 |         part fireAlarmSystem : FireAlarmSystem;
 186 |         part serviceCentre : ServiceCentre;
 187 | 
 188 |         interface hallCallToGroup : HallCallInterface
 189 |             connect hallCallPanel.callOut to groupController.hallCallIn;
 190 |         interface fireToGroup : FireSignalInterface
 191 |             connect fireAlarmSystem.fireOut to groupController.fireIn;
 192 |         interface groupToCarController : CarCoordinationInterface
 193 |             connect groupController.carLink to elevatorCar.carController.groupLink;
 194 |         interface intercomToService : VoiceLinkInterface
 195 |             connect elevatorCar.emergencyIntercom.serviceLink to serviceCentre.voiceLink;
 196 |     }
 197 | 
 198 |     part elevatorGroupSystem : ElevatorGroupSystem;
 199 | 
 200 |     // ---------- Requirements ----------
 201 |     requirement <'EL-1.1'> hallCallAssignment {
 202 |         doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
 203 |     }
 204 | 
 205 |     requirement <'EL-1.2'> directionalServing {
 206 |         doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
 207 |     }
 208 | 
 209 |     requirement <'EL-1.3'> doorReopen {
 210 |         doc /* The doors shall reopen when an obstruction is detected while closing. */
 211 |     }
 212 | 
 213 |     requirement <'EL-1.4'> overloadInhibit {
 214 |         doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
 215 |         subject controller : CarController;
 216 |         require constraint { controller.overloadThreshold == 110 }
 217 |     }
 218 | 
 219 |     requirement <'EL-1.5'> fireRecall {
 220 |         doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
 221 |     }
 222 | 
 223 |     requirement <'EL-1.6'> emergencyIntercomContact {
 224 |         doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
 225 |         subject intercom : EmergencyIntercom;
 226 |         require constraint { intercom.serviceCentreAvailability == 24 }
 227 |     }
 228 | 
 229 |     requirement <'EL-2.1'> waitingTime {
 230 |         doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
 231 |         subject controller : GroupController;
 232 |         require constraint { controller.maxAverageHallWaitTime <= 30 }
 233 |     }
 234 | 
 235 |     requirement <'EL-2.2'> levellingAccuracy {
 236 |         doc /* The car shall stop level with the landing within ±5 mm. */
 237 |         subject drive : DriveSubsystem;
 238 |         require constraint { drive.levellingTolerance <= 5 }
 239 |     }
 240 | 
 241 |     requirement <'EL-2.3'> carAcceleration {
 242 |         doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
 243 |         subject drive : DriveSubsystem;
 244 |         require constraint { drive.maxAcceleration <= 1.0 }
 245 |     }
 246 | 
 247 |     requirement <'EL-2.4'> safetyGearEngagement {
 248 |         doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
 249 |         subject chain : SafetyChain;
 250 |         require constraint { chain.safetyGearTripThreshold == 115 }
 251 |     }
 252 | 
 253 |     requirement <'EL-2.5'> standardCompliance {
 254 |         doc /* The installation shall comply with EN 81-20. */
 255 |     }
 256 | 
 257 |     // ---------- Satisfy (allocations) ----------
 258 |     satisfy hallCallAssignment by elevatorGroupSystem.groupController;
 259 |     satisfy directionalServing by elevatorGroupSystem.elevatorCar.carController;
 260 |     satisfy doorReopen by elevatorGroupSystem.elevatorCar.doorSystem;
 261 |     satisfy overloadInhibit by elevatorGroupSystem.elevatorCar.carController;
 262 |     satisfy overloadInhibit by elevatorGroupSystem.elevatorCar.loadSensor;
 263 |     satisfy fireRecall by elevatorGroupSystem.elevatorCar.carController;
 264 |     satisfy emergencyIntercomContact by elevatorGroupSystem.elevatorCar.emergencyIntercom;
 265 |     satisfy waitingTime by elevatorGroupSystem.groupController;
 266 |     satisfy levellingAccuracy by elevatorGroupSystem.elevatorCar.driveSubsystem;
 267 |     satisfy carAcceleration by elevatorGroupSystem.elevatorCar.driveSubsystem;
 268 |     satisfy safetyGearEngagement by elevatorGroupSystem.elevatorCar.safetyChain;
 269 |     satisfy standardCompliance by elevatorGroupSystem.elevatorCar;
 270 | 
 271 |     // ---------- Verification cases ----------
 272 |     verification def verifyHallCallAssignment {
 273 |         // method: test
 274 |         subject sut : ElevatorGroupSystem;
 275 |         objective { verify hallCallAssignment; }
 276 |     }
 277 | 
 278 |     verification def verifyDirectionalServing {
 279 |         // method: test
 280 |         subject sut : ElevatorGroupSystem;
 281 |         objective { verify directionalServing; }
 282 |     }
 283 | 
 284 |     verification def verifyDoorReopen {
 285 |         // method: test
 286 |         subject sut : ElevatorGroupSystem;
 287 |         objective { verify doorReopen; }
 288 |     }
 289 | 
 290 |     verification def verifyOverload {
 291 |         // method: test
 292 |         subject sut : ElevatorGroupSystem;
 293 |         objective { verify overloadInhibit; }
 294 |     }
 295 | 
 296 |     verification def verifyFireRecall {
 297 |         // method: test
 298 |         subject sut : ElevatorGroupSystem;
 299 |         objective { verify fireRecall; }
 300 |     }
 301 | 
 302 |     verification def verifyIntercom {
 303 |         // method: demonstration
 304 |         subject sut : ElevatorGroupSystem;
 305 |         objective { verify emergencyIntercomContact; }
 306 |     }
 307 | 
 308 |     verification def verifyWaitingTime {
 309 |         // method: analysis
 310 |         subject sut : ElevatorGroupSystem;
 311 |         objective { verify waitingTime; }
 312 |     }
 313 | 
 314 |     verification def verifyLevelling {
 315 |         // method: test
 316 |         subject sut : ElevatorGroupSystem;
 317 |         objective { verify levellingAccuracy; }
 318 |     }
 319 | 
 320 |     verification def verifyAcceleration {
 321 |         // method: test
 322 |         subject sut : ElevatorGroupSystem;
 323 |         objective { verify carAcceleration; }
 324 |     }
 325 | 
 326 |     verification def verifySafetyGear {
 327 |         // method: test
 328 |         subject sut : ElevatorGroupSystem;
 329 |         objective { verify safetyGearEngagement; }
 330 |     }
 331 | 
 332 |     verification def verifyStandardCompliance {
 333 |         // method: inspection
 334 |         subject sut : ElevatorGroupSystem;
 335 |         objective { verify standardCompliance; }
 336 |     }
 337 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

