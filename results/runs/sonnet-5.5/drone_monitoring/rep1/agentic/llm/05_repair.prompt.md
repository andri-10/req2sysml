# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 29:37: no viable alternative at input 'frame'

## Requirement IDs that MUST remain in the model
DM-1, DM-2, DM-3, DM-4, DM-5, DM-6, DM-7, DM-8, DM-9, DM-10, DM-11, DM-12

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package PipelineInspectionSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def GnssPosition;
   8 |     item def BatteryStatus;
   9 |     item def ObstacleReport;
  10 |     item def LinkStatus;
  11 |     item def MissionCommand;
  12 |     item def PropulsionCommand;
  13 |     item def GnssSignal;
  14 |     item def ThermalImage;
  15 |     item def AnomalyReport;
  16 |     item def RadioFrame;
  17 |     item def OperatorInteraction;
  18 | 
  19 |     // ---------------- Ports ----------------
  20 |     port def PositionPort { out item position : GnssPosition; }
  21 |     port def BatteryStatusPort { out item status : BatteryStatus; }
  22 |     port def ObstaclePort { out item report : ObstacleReport; }
  23 |     port def LinkStatusPort { out item status : LinkStatus; }
  24 |     port def CommandPort { out item command : MissionCommand; }
  25 |     port def PropulsionCommandPort { out item command : PropulsionCommand; }
  26 |     port def GnssSignalPort { out item signal : GnssSignal; }
  27 |     port def ThermalImagePort { out item image : ThermalImage; }
  28 |     port def AnomalyPort { out item report : AnomalyReport; }
  29 |     port def RadioPort { inout item frame : RadioFrame; }
  30 |     port def OperatorPort { inout item interaction : OperatorInteraction; }
  31 | 
  32 |     // ---------------- Interfaces ----------------
  33 |     interface def PositionInterface {
  34 |         end source : PositionPort;
  35 |         end target : ~PositionPort;
  36 |     }
  37 |     interface def BatteryStatusInterface {
  38 |         end source : BatteryStatusPort;
  39 |         end target : ~BatteryStatusPort;
  40 |     }
  41 |     interface def ObstacleInterface {
  42 |         end source : ObstaclePort;
  43 |         end target : ~ObstaclePort;
  44 |     }
  45 |     interface def LinkStatusInterface {
  46 |         end source : LinkStatusPort;
  47 |         end target : ~LinkStatusPort;
  48 |     }
  49 |     interface def CommandInterface {
  50 |         end source : CommandPort;
  51 |         end target : ~CommandPort;
  52 |     }
  53 |     interface def PropulsionCommandInterface {
  54 |         end source : PropulsionCommandPort;
  55 |         end target : ~PropulsionCommandPort;
  56 |     }
  57 |     interface def ThermalImageInterface {
  58 |         end source : ThermalImagePort;
  59 |         end target : ~ThermalImagePort;
  60 |     }
  61 |     interface def AnomalyInterface {
  62 |         end source : AnomalyPort;
  63 |         end target : ~AnomalyPort;
  64 |     }
  65 |     interface def RadioInterface {
  66 |         end source : RadioPort;
  67 |         end target : RadioPort;
  68 |     }
  69 |     interface def OperatorInterface_ {
  70 |         end source : OperatorPort;
  71 |         end target : OperatorPort;
  72 |     }
  73 | 
  74 |     // ---------------- Part definitions ----------------
  75 |     part def FlightController {
  76 |         port positionIn : ~PositionPort;
  77 |         port batteryStatusIn : ~BatteryStatusPort;
  78 |         port obstacleIn : ~ObstaclePort;
  79 |         port linkStatusIn : ~LinkStatusPort;
  80 |         port missionCommandIn : ~CommandPort;
  81 |         port propulsionCmdOut : PropulsionCommandPort;
  82 |         attribute batteryReturnThreshold : Real = 25;
  83 |         attribute linkLossTimeout : DurationValue = 10 [s];
  84 |         attribute maxAltitudeAgl : LengthValue = 120 [m];
  85 |     }
  86 | 
  87 |     part def NavigationUnit {
  88 |         port positionOut : PositionPort;
  89 |         port gnssIn : ~GnssSignalPort;
  90 |     }
  91 | 
  92 |     part def PowerSystem {
  93 |         port batteryStatusOut : BatteryStatusPort;
  94 |     }
  95 | 
  96 |     part def PropulsionSystem {
  97 |         port propulsionCmdIn : ~PropulsionCommandPort;
  98 |     }
  99 | 
 100 |     part def ObstacleSensor {
 101 |         port obstacleOut : ObstaclePort;
 102 |         attribute minDetectableObstacleSize : LengthValue = 0.5 [m];
 103 |     }
 104 | 
 105 |     part def ThermalCamera {
 106 |         port imageOut : ThermalImagePort;
 107 |     }
 108 | 
 109 |     part def AnomalyDetector {
 110 |         port imageIn : ~ThermalImagePort;
 111 |         port positionIn : ~PositionPort;
 112 |         port anomalyOut : AnomalyPort;
 113 |     }
 114 | 
 115 |     part def DroneDatalinkTerminal {
 116 |         port anomalyIn : ~AnomalyPort;
 117 |         port commandOut : CommandPort;
 118 |         port linkStatusOut : LinkStatusPort;
 119 |         port radioLink : RadioPort;
 120 |         attribute minRange : LengthValue = 5 [km];
 121 |     }
 122 | 
 123 |     part def GroundDatalinkTerminal {
 124 |         port radioLink : RadioPort;
 125 |         port anomalyOut : AnomalyPort;
 126 |         port commandIn : ~CommandPort;
 127 |     }
 128 | 
 129 |     part def OperatorInterface {
 130 |         port anomalyIn : ~AnomalyPort;
 131 |         port commandOut : CommandPort;
 132 |         port operatorPort : OperatorPort;
 133 |     }
 134 | 
 135 |     part def Operator {
 136 |         port operatorPort : OperatorPort;
 137 |     }
 138 | 
 139 |     part def Drone {
 140 |         attribute flightEndurance : DurationValue = 40 [min];
 141 |         attribute maxOperationalWindSpeed : SpeedValue = 12 [m/s];
 142 | 
 143 |         part flightController : FlightController;
 144 |         part navigationUnit : NavigationUnit;
 145 |         part powerSystem : PowerSystem;
 146 |         part propulsionSystem : PropulsionSystem;
 147 |         part obstacleSensor : ObstacleSensor;
 148 |         part thermalCamera : ThermalCamera;
 149 |         part anomalyDetector : AnomalyDetector;
 150 |         part droneDatalink : DroneDatalinkTerminal;
 151 | 
 152 |         interface navToFlight : PositionInterface connect
 153 |             source ::> navigationUnit.positionOut to target ::> flightController.positionIn;
 154 |         interface navToDetector : PositionInterface connect
 155 |             source ::> navigationUnit.positionOut to target ::> anomalyDetector.positionIn;
 156 |         interface powerToFlight : BatteryStatusInterface connect
 157 |             source ::> powerSystem.batteryStatusOut to target ::> flightController.batteryStatusIn;
 158 |         interface obstacleToFlight : ObstacleInterface connect
 159 |             source ::> obstacleSensor.obstacleOut to target ::> flightController.obstacleIn;
 160 |         interface linkToFlight : LinkStatusInterface connect
 161 |             source ::> droneDatalink.linkStatusOut to target ::> flightController.linkStatusIn;
 162 |         interface commandToFlight : CommandInterface connect
 163 |             source ::> droneDatalink.commandOut to target ::> flightController.missionCommandIn;
 164 |         interface flightToPropulsion : PropulsionCommandInterface connect
 165 |             source ::> flightController.propulsionCmdOut to target ::> propulsionSystem.propulsionCmdIn;
 166 |         interface cameraToDetector : ThermalImageInterface connect
 167 |             source ::> thermalCamera.imageOut to target ::> anomalyDetector.imageIn;
 168 |         interface detectorToLink : AnomalyInterface connect
 169 |             source ::> anomalyDetector.anomalyOut to target ::> droneDatalink.anomalyIn;
 170 |     }
 171 | 
 172 |     part def GroundControlStation {
 173 |         part groundDatalink : GroundDatalinkTerminal;
 174 |         part operatorInterface : OperatorInterface;
 175 | 
 176 |         port operatorPort : OperatorPort;
 177 | 
 178 |         interface groundToOperatorInterface : AnomalyInterface connect
 179 |             source ::> groundDatalink.anomalyOut to target ::> operatorInterface.anomalyIn;
 180 |         interface operatorInterfaceToGround : CommandInterface connect
 181 |             source ::> operatorInterface.commandOut to target ::> groundDatalink.commandIn;
 182 |     }
 183 | 
 184 |     part def PipelineInspectionSystem {
 185 |         part drone : Drone;
 186 |         part groundControlStation : GroundControlStation;
 187 |         part operator : Operator;
 188 | 
 189 |         interface radioConnection : RadioInterface connect
 190 |             source ::> drone.droneDatalink.radioLink to target ::> groundControlStation.groundDatalink.radioLink;
 191 |         interface operatorToStation : OperatorInterface_ connect
 192 |             source ::> operator.operatorPort to target ::> groundControlStation.operatorInterface.operatorPort;
 193 |     }
 194 | 
 195 |     part pipelineInspectionSystem : PipelineInspectionSystem;
 196 | 
 197 |     // ---------------- Requirements ----------------
 198 |     requirement <'DM-1'> autonomousWaypointFlight {
 199 |         doc /* The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
 200 |     }
 201 | 
 202 |     requirement <'DM-2'> thermalImageCapture {
 203 |         doc /* The drone shall capture thermal images of the pipeline during flight. */
 204 |     }
 205 | 
 206 |     requirement <'DM-3'> anomalyDetection {
 207 |         doc /* The system shall detect temperature anomalies that indicate possible leaks. */
 208 |     }
 209 | 
 210 |     requirement <'DM-4'> anomalyTransmission {
 211 |         doc /* Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
 212 |     }
 213 | 
 214 |     requirement <'DM-5'> lowBatteryReturn {
 215 |         doc /* The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
 216 |         subject flightController : FlightController;
 217 |         attribute triggerLevel : Real = 25;
 218 |         require constraint { flightController.batteryReturnThreshold == triggerLevel }
 219 |     }
 220 | 
 221 |     requirement <'DM-6'> datalinkLossReturn {
 222 |         doc /* The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
 223 |         subject flightController : FlightController;
 224 |         attribute maxLossDuration : DurationValue = 10 [s];
 225 |         require constraint { flightController.linkLossTimeout == maxLossDuration }
 226 |     }
 227 | 
 228 |     requirement <'DM-7'> operatorAbort {
 229 |         doc /* The operator shall be able to abort the mission from the ground control station at any time. */
 230 |     }
 231 | 
 232 |     requirement <'DM-8'> flightEndurance {
 233 |         doc /* The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
 234 |         subject drone : Drone;
 235 |         attribute minEndurance : DurationValue = 40 [min];
 236 |         require constraint { drone.flightEndurance >= minEndurance }
 237 |     }
 238 | 
 239 |     requirement <'DM-9'> datalinkRange {
 240 |         doc /* The datalink shall have a range of at least 5 km in line of sight. */
 241 |         subject droneDatalink : DroneDatalinkTerminal;
 242 |         attribute requiredRange : LengthValue = 5 [km];
 243 |         require constraint { droneDatalink.minRange >= requiredRange }
 244 |     }
 245 | 
 246 |     requirement <'DM-10'> obstacleAvoidance {
 247 |         doc /* The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
 248 |         subject obstacleSensor : ObstacleSensor;
 249 |         attribute obstacleSizeLimit : LengthValue = 0.5 [m];
 250 |         require constraint { obstacleSensor.minDetectableObstacleSize <= obstacleSizeLimit }
 251 |     }
 252 | 
 253 |     requirement <'DM-11'> windOperation {
 254 |         doc /* The drone shall be operable in wind speeds up to 12 m/s. */
 255 |         subject drone : Drone;
 256 |         attribute requiredWindSpeed : SpeedValue = 12 [m/s];
 257 |         require constraint { drone.maxOperationalWindSpeed >= requiredWindSpeed }
 258 |     }
 259 | 
 260 |     requirement <'DM-12'> altitudeLimit {
 261 |         doc /* The drone shall not exceed a flight altitude of 120 m above ground level. */
 262 |         subject flightController : FlightController;
 263 |         attribute altitudeCeiling : LengthValue = 120 [m];
 264 |         require constraint { flightController.maxAltitudeAgl <= altitudeCeiling }
 265 |     }
 266 | 
 267 |     // ---------------- Satisfaction ----------------
 268 |     satisfy autonomousWaypointFlight by pipelineInspectionSystem.drone.flightController;
 269 |     satisfy autonomousWaypointFlight by pipelineInspectionSystem.drone.navigationUnit;
 270 |     satisfy thermalImageCapture by pipelineInspectionSystem.drone.thermalCamera;
 271 |     satisfy anomalyDetection by pipelineInspectionSystem.drone.anomalyDetector;
 272 |     satisfy anomalyTransmission by pipelineInspectionSystem.drone.droneDatalink;
 273 |     satisfy anomalyTransmission by pipelineInspectionSystem.groundControlStation.groundDatalink;
 274 |     satisfy lowBatteryReturn by pipelineInspectionSystem.drone.flightController;
 275 |     satisfy datalinkLossReturn by pipelineInspectionSystem.drone.flightController;
 276 |     satisfy operatorAbort by pipelineInspectionSystem.groundControlStation.operatorInterface;
 277 |     satisfy flightEndurance by pipelineInspectionSystem.drone.powerSystem;
 278 |     satisfy datalinkRange by pipelineInspectionSystem.drone.droneDatalink;
 279 |     satisfy obstacleAvoidance by pipelineInspectionSystem.drone.obstacleSensor;
 280 |     satisfy windOperation by pipelineInspectionSystem.drone.propulsionSystem;
 281 |     satisfy altitudeLimit by pipelineInspectionSystem.drone.flightController;
 282 | 
 283 |     // ---------------- Verification ----------------
 284 |     verification waypointFlightTest {
 285 |         subject testSubject : PipelineInspectionSystem;
 286 |         objective { verify autonomousWaypointFlight; }
 287 |     }
 288 |     verification thermalCaptureTest {
 289 |         subject testSubject : PipelineInspectionSystem;
 290 |         objective { verify thermalImageCapture; }
 291 |     }
 292 |     verification anomalyDetectionTest {
 293 |         subject testSubject : PipelineInspectionSystem;
 294 |         objective { verify anomalyDetection; }
 295 |     }
 296 |     verification anomalyDownlinkTest {
 297 |         subject testSubject : PipelineInspectionSystem;
 298 |         objective { verify anomalyTransmission; }
 299 |     }
 300 |     verification lowBatteryRtlTest {
 301 |         subject testSubject : PipelineInspectionSystem;
 302 |         objective { verify lowBatteryReturn; }
 303 |     }
 304 |     verification linkLossRtlTest {
 305 |         subject testSubject : PipelineInspectionSystem;
 306 |         objective { verify datalinkLossReturn; }
 307 |     }
 308 |     verification abortDemonstration {
 309 |         subject testSubject : PipelineInspectionSystem;
 310 |         objective { verify operatorAbort; }
 311 |     }
 312 |     verification enduranceTest {
 313 |         subject testSubject : PipelineInspectionSystem;
 314 |         objective { verify flightEndurance; }
 315 |     }
 316 |     verification datalinkRangeTest {
 317 |         subject testSubject : PipelineInspectionSystem;
 318 |         objective { verify datalinkRange; }
 319 |     }
 320 |     verification obstacleAvoidanceTest {
 321 |         subject testSubject : PipelineInspectionSystem;
 322 |         objective { verify obstacleAvoidance; }
 323 |     }
 324 |     verification windOperationTest {
 325 |         subject testSubject : PipelineInspectionSystem;
 326 |         objective { verify windOperation; }
 327 |     }
 328 |     verification altitudeLimitTest {
 329 |         subject testSubject : PipelineInspectionSystem;
 330 |         objective { verify altitudeLimit; }
 331 |     }
 332 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

