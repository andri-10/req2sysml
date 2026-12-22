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
[ERROR unresolved_reference] line 92:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 98:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 104:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 123:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 137:37: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 138:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 147:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 152:40: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 157:40: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 164:40: Couldn't resolve reference to Type 'String'.
[ERROR semantic] line 22:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 23:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 27:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 28:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 32:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 36:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 40:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 44:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 48:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 52:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 92:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 98:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 104:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 123:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 137:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 138:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 147:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 152:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 157:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 164:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
EL-1.1, EL-1.2, EL-1.3, EL-1.4, EL-1.5, EL-1.6, EL-2.1, EL-2.2, EL-2.3, EL-2.4, EL-2.5

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ElevatorInstallationModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------------------------------------------------------------
   5 |     // Items exchanged across ports and connections
   6 |     // ---------------------------------------------------------------
   7 |     item def HallCall;
   8 |     item def CarCall;
   9 |     item def CarAssignment;
  10 |     item def FireRecall;
  11 |     item def MotionCommand;
  12 |     item def DoorCommand;
  13 |     item def LoadReading;
  14 |     item def FireSignal;
  15 |     item def SafetyTrip;
  16 |     item def IntercomCall;
  17 | 
  18 |     // ---------------------------------------------------------------
  19 |     // Port definitions
  20 |     // ---------------------------------------------------------------
  21 |     port def CallPort {
  22 |         item hallCall : HallCall;
  23 |         item carCall : CarCall;
  24 |     }
  25 | 
  26 |     port def DispatchPort {
  27 |         item carAssignment : CarAssignment;
  28 |         item fireRecall : FireRecall;
  29 |     }
  30 | 
  31 |     port def MotionCommandPort {
  32 |         item motionCommand : MotionCommand;
  33 |     }
  34 | 
  35 |     port def DoorCommandPort {
  36 |         item doorCommand : DoorCommand;
  37 |     }
  38 | 
  39 |     port def LoadSignalPort {
  40 |         item loadReading : LoadReading;
  41 |     }
  42 | 
  43 |     port def FireSignalPort {
  44 |         item fireSignal : FireSignal;
  45 |     }
  46 | 
  47 |     port def IntercomPort {
  48 |         item intercomCall : IntercomCall;
  49 |     }
  50 | 
  51 |     port def SafetyTripPort {
  52 |         item safetyTrip : SafetyTrip;
  53 |     }
  54 | 
  55 |     // ---------------------------------------------------------------
  56 |     // Interface definitions
  57 |     // ---------------------------------------------------------------
  58 |     interface def DispatchInterface {
  59 |         end groupSide : DispatchPort;
  60 |         end carSide : DispatchPort;
  61 |     }
  62 | 
  63 |     // ---------------------------------------------------------------
  64 |     // Requirements (IDs preserved as short names)
  65 |     // ---------------------------------------------------------------
  66 |     requirement <'EL-1.1'> hallCallAssignment {
  67 |         doc /* The group controller shall assign each hall call to the elevator with the shortest estimated arrival time. */
  68 |     }
  69 | 
  70 |     requirement <'EL-1.2'> carCallDirectionSequencing {
  71 |         doc /* The elevator shall serve all registered car calls in its current direction of travel before reversing. */
  72 |     }
  73 | 
  74 |     requirement <'EL-1.3'> doorReopenOnObstruction {
  75 |         doc /* The doors shall reopen when an obstruction is detected while closing. */
  76 |     }
  77 | 
  78 |     requirement <'EL-1.4'> overloadDepartureInhibit {
  79 |         doc /* The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load. */
  80 |     }
  81 | 
  82 |     requirement <'EL-1.5'> fireRecallOperation {
  83 |         doc /* On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open. */
  84 |     }
  85 | 
  86 |     requirement <'EL-1.6'> emergencyIntercomAccess {
  87 |         doc /* Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car. */
  88 |     }
  89 | 
  90 |     requirement <'EL-2.1'> peakHallCallWaitingTime {
  91 |         doc /* The average waiting time for hall calls shall not exceed 30 seconds during peak traffic. */
  92 |         attribute averageHallWaitSeconds : Real;
  93 |         require constraint { averageHallWaitSeconds <= 30 }
  94 |     }
  95 | 
  96 |     requirement <'EL-2.2'> levellingAccuracy {
  97 |         doc /* The car shall stop level with the landing within ±5 mm. */
  98 |         attribute levellingErrorMm : Real;
  99 |         require constraint { levellingErrorMm <= 5 and levellingErrorMm >= -5 }
 100 |     }
 101 | 
 102 |     requirement <'EL-2.3'> accelerationLimit {
 103 |         doc /* Car acceleration shall not exceed 1.0 m/s² to ensure passenger comfort. */
 104 |         attribute carAccelerationMs2 : Real;
 105 |         require constraint { carAccelerationMs2 <= 1.0 }
 106 |     }
 107 | 
 108 |     requirement <'EL-2.4'> overspeedSafetyGear {
 109 |         doc /* The safety gear shall engage when the car speed exceeds 115 % of rated speed. */
 110 |     }
 111 | 
 112 |     requirement <'EL-2.5'> en81Compliance {
 113 |         doc /* The installation shall comply with EN 81-20. */
 114 |     }
 115 | 
 116 |     // ---------------------------------------------------------------
 117 |     // Component part definitions (internal to the installation)
 118 |     // ---------------------------------------------------------------
 119 |     part def GroupController {
 120 |         in port hallCallPort : CallPort;
 121 |         out port carDispatchPort : DispatchPort;
 122 |         in port fireSignalPort : FireSignalPort;
 123 |         attribute averageHallWaitLimit : Real = 30;   // seconds (EL-2.1)
 124 |     }
 125 | 
 126 |     part def CarController {
 127 |         in port carCallPort : CallPort;
 128 |         in port dispatchPort : DispatchPort;
 129 |         out port motionCmdPort : MotionCommandPort;
 130 |         out port doorCmdPort : DoorCommandPort;
 131 |         in port loadPort : LoadSignalPort;
 132 |     }
 133 | 
 134 |     part def DriveUnit {
 135 |         in port motionCmdPort : MotionCommandPort;
 136 |         in port safetyTripPort : SafetyTripPort;
 137 |         attribute maxAcceleration : Real = 1.0;      // m/s² (EL-2.3)
 138 |         attribute levellingTolerance : Real = 5;     // mm (EL-2.2)
 139 |     }
 140 | 
 141 |     part def DoorController {
 142 |         in port doorCmdPort : DoorCommandPort;
 143 |     }
 144 | 
 145 |     part def LoadMonitor {
 146 |         out port loadPort : LoadSignalPort;
 147 |         attribute overloadThreshold : Real = 110;    // % of rated load (EL-1.4)
 148 |     }
 149 | 
 150 |     part def SafetyGearAssembly {
 151 |         out port safetyTripPort : SafetyTripPort;
 152 |         attribute tripSpeedThreshold : Real = 115;   // % of rated speed (EL-2.4)
 153 |     }
 154 | 
 155 |     part def EmergencyIntercom {
 156 |         inout port intercomPort : IntercomPort;
 157 |         attribute serviceCentreHours : Integer = 24; // hours (EL-1.6)
 158 |     }
 159 | 
 160 |     // ---------------------------------------------------------------
 161 |     // Root system of interest
 162 |     // ---------------------------------------------------------------
 163 |     part def ElevatorInstallation {
 164 |         attribute complianceStandard : String = "EN 81-20";   // EL-2.5
 165 | 
 166 |         part groupController : GroupController;
 167 |         part carController : CarController;
 168 |         part driveUnit : DriveUnit;
 169 |         part doorController : DoorController;
 170 |         part loadMonitor : LoadMonitor;
 171 |         part safetyGearAssembly : SafetyGearAssembly;
 172 |         part emergencyIntercom : EmergencyIntercom;
 173 | 
 174 |         interface carAssignments : DispatchInterface connect groupController.carDispatchPort to carController.dispatchPort;
 175 |         connection motionCommands connect carController.motionCmdPort to driveUnit.motionCmdPort;
 176 |         connection doorCommands connect carController.doorCmdPort to doorController.doorCmdPort;
 177 |         connection loadSignal connect loadMonitor.loadPort to carController.loadPort;
 178 |         connection safetyTripSignal connect safetyGearAssembly.safetyTripPort to driveUnit.safetyTripPort;
 179 |     }
 180 | 
 181 |     // ---------------------------------------------------------------
 182 |     // External actors (outside the boundary)
 183 |     // ---------------------------------------------------------------
 184 |     part def Passenger {
 185 |         out port callPort : CallPort;
 186 |         inout port intercomPort : IntercomPort;
 187 |     }
 188 | 
 189 |     part def FireAlarmSystem {
 190 |         out port fireSignalPort : FireSignalPort;
 191 |     }
 192 | 
 193 |     part def ServiceCentre {
 194 |         inout port intercomPort : IntercomPort;
 195 |     }
 196 | 
 197 |     // ---------------------------------------------------------------
 198 |     // System context: root installation plus external actors,
 199 |     // inter-system connections and requirement allocations
 200 |     // ---------------------------------------------------------------
 201 |     part def ElevatorInstallationContext {
 202 |         part elevatorInstallation : ElevatorInstallation;
 203 |         part passenger : Passenger;             // external
 204 |         part fireAlarmSystem : FireAlarmSystem; // external
 205 |         part serviceCentre : ServiceCentre;     // external
 206 | 
 207 |         connection hallCallRequests connect passenger.callPort to elevatorInstallation.groupController.hallCallPort;
 208 |         connection carCallRequests connect passenger.callPort to elevatorInstallation.carController.carCallPort;
 209 |         connection fireRecallSignal connect fireAlarmSystem.fireSignalPort to elevatorInstallation.groupController.fireSignalPort;
 210 |         connection passengerIntercom connect passenger.intercomPort to elevatorInstallation.emergencyIntercom.intercomPort;
 211 |         connection serviceCentreLink connect elevatorInstallation.emergencyIntercom.intercomPort to serviceCentre.intercomPort;
 212 | 
 213 |         satisfy hallCallAssignment by elevatorInstallation.groupController;
 214 |         satisfy carCallDirectionSequencing by elevatorInstallation.carController;
 215 |         satisfy doorReopenOnObstruction by elevatorInstallation.doorController;
 216 |         satisfy overloadDepartureInhibit by elevatorInstallation.loadMonitor;
 217 |         satisfy overloadDepartureInhibit by elevatorInstallation.carController;
 218 |         satisfy fireRecallOperation by elevatorInstallation.groupController;
 219 |         satisfy emergencyIntercomAccess by elevatorInstallation.emergencyIntercom;
 220 |         satisfy peakHallCallWaitingTime by elevatorInstallation.groupController;
 221 |         satisfy levellingAccuracy by elevatorInstallation.driveUnit;
 222 |         satisfy accelerationLimit by elevatorInstallation.driveUnit;
 223 |         satisfy overspeedSafetyGear by elevatorInstallation.safetyGearAssembly;
 224 |         satisfy en81Compliance by elevatorInstallation;
 225 |     }
 226 | 
 227 |     // ---------------------------------------------------------------
 228 |     // Verification cases (methods recorded in doc comments)
 229 |     // ---------------------------------------------------------------
 230 |     verification verifyHallCallAssignment {
 231 |         doc /* Method: test. Simulate multi-car hall call scenarios and confirm each call is assigned to the car with the lowest estimated arrival time. */
 232 |         subject groupController : GroupController;
 233 |         objective {
 234 |             verify hallCallAssignment;
 235 |         }
 236 |     }
 237 | 
 238 |     verification verifyCarCallDirectionSequencing {
 239 |         doc /* Method: test. Register car calls in both directions and confirm all calls in the current direction are served before reversal. */
 240 |         subject carController : CarController;
 241 |         objective {
 242 |             verify carCallDirectionSequencing;
 243 |         }
 244 |     }
 245 | 
 246 |     verification verifyDoorReopenOnObstruction {
 247 |         doc /* Method: test. Introduce an obstruction during door closing on a test rig and confirm the doors reopen. */
 248 |         subject doorController : DoorController;
 249 |         objective {
 250 |             verify doorReopenOnObstruction;
 251 |         }
 252 |     }
 253 | 
 254 |     verification verifyOverloadDepartureInhibit {
 255 |         doc /* Method: test. Apply loads of 105 % and 111 % of rated load and confirm departure is inhibited and overload is indicated above 110 %. */
 256 |         subject loadMonitor : LoadMonitor;
 257 |         objective {
 258 |             verify overloadDepartureInhibit;
 259 |         }
 260 |     }
 261 | 
 262 |     verification verifyFireRecall {
 263 |         doc /* Method: demonstration. Issue a fire signal with cars at various floors and confirm all cars reach the ground floor and park with doors open. */
 264 |         subject groupController : GroupController;
 265 |         objective {
 266 |             verify fireRecallOperation;
 267 |         }
 268 |     }
 269 | 
 270 |     verification verifyEmergencyIntercom {
 271 |         doc /* Method: demonstration. Activate the in-car intercom and confirm a two-way connection to the 24-hour service centre. */
 272 |         subject emergencyIntercom : EmergencyIntercom;
 273 |         objective {
 274 |             verify emergencyIntercomAccess;
 275 |         }
 276 |     }
 277 | 
 278 |     verification verifyPeakHallCallWaitingTime {
 279 |         doc /* Method: analysis. Simulate peak traffic profiles and confirm the average hall call waiting time does not exceed 30 seconds. */
 280 |         subject groupController : GroupController;
 281 |         objective {
 282 |             verify peakHallCallWaitingTime;
 283 |         }
 284 |     }
 285 | 
 286 |     verification verifyLevellingAccuracy {
 287 |         doc /* Method: test. Measure car position relative to the landing at multiple stops and confirm all stops fall within ±5 mm. */
 288 |         subject driveUnit : DriveUnit;
 289 |         objective {
 290 |             verify levellingAccuracy;
 291 |         }
 292 |     }
 293 | 
 294 |     verification verifyAccelerationLimit {
 295 |         doc /* Method: test. Record car acceleration over representative trips and confirm it never exceeds 1.0 m/s². */
 296 |         subject driveUnit : DriveUnit;
 297 |         objective {
 298 |             verify accelerationLimit;
 299 |         }
 300 |     }
 301 | 
 302 |     verification verifyOverspeedSafetyGear {
 303 |         doc /* Method: test. Apply an overspeed condition on a test rig and confirm the safety gear engages above 115 % of rated speed. */
 304 |         subject safetyGearAssembly : SafetyGearAssembly;
 305 |         objective {
 306 |             verify overspeedSafetyGear;
 307 |         }
 308 |     }
 309 | 
 310 |     verification verifyEn8120Compliance {
 311 |         doc /* Method: inspection. Review design documentation, type-examination records, and installation checklists against EN 81-20 clauses. */
 312 |         subject elevatorInstallation : ElevatorInstallation;
 313 |         objective {
 314 |             verify en81Compliance;
 315 |         }
 316 |     }
 317 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

