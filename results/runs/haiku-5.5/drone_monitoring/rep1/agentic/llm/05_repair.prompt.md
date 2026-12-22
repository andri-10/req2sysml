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
[ERROR syntax] line 36:20: no viable alternative at input 'frame'
[ERROR syntax] line 87:55: no viable alternative at input '%'
[ERROR syntax] line 156:9: no viable alternative at input 'attribute'
[ERROR syntax] line 156:49: no viable alternative at input '%'
[ERROR syntax] line 157:9: mismatched input 'require' expecting '}'
[ERROR syntax] line 158:5: missing EOF at '}'
[ERROR unresolved_reference] line 157:30: Couldn't resolve reference to Element 'failsafeManager'.
[ERROR unresolved_reference] line 157:46: Couldn't resolve reference to Element 'batteryReturnThreshold'.
[ERROR unresolved_reference] line 157:72: Couldn't resolve reference to Element 'batteryThreshold'.

## Requirement IDs that MUST remain in the model
DM-1, DM-2, DM-3, DM-4, DM-5, DM-6, DM-7, DM-8, DM-9, DM-10, DM-11, DM-12

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package PipelineInspectionDroneModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Interfaces ----------------
   7 |     item def ActuatorCommand;
   8 |     item def FlightCommand;
   9 |     item def GnssFix;
  10 |     item def PowerStatus;
  11 |     item def ThermalImage;
  12 |     item def AnomalyReport;
  13 |     item def GroundLinkFrame;
  14 |     item def LinkStatus;
  15 |     item def MissionCommand;
  16 | 
  17 |     port def ActuatorCommandPort {
  18 |         in item cmd : ActuatorCommand;
  19 |     }
  20 |     port def FlightCommandPort {
  21 |         out item cmd : FlightCommand;
  22 |     }
  23 |     port def NavigationDataPort {
  24 |         out item fix : GnssFix;
  25 |     }
  26 |     port def PowerStatusPort {
  27 |         out item status : PowerStatus;
  28 |     }
  29 |     port def ThermalImagePort {
  30 |         out item image : ThermalImage;
  31 |     }
  32 |     port def AnomalyReportPort {
  33 |         out item report : AnomalyReport;
  34 |     }
  35 |     port def GroundLinkPort {
  36 |         inout item frame : GroundLinkFrame;
  37 |     }
  38 |     port def LinkStatusPort {
  39 |         out item status : LinkStatus;
  40 |     }
  41 |     port def MissionCommandPort {
  42 |         out item cmd : MissionCommand;
  43 |     }
  44 | 
  45 |     // ---------------- Structure ----------------
  46 |     part def Airframe {
  47 |         port actuatorCmd : ActuatorCommandPort;
  48 |         attribute maxWindSpeed : Real = 12 [m/s];
  49 |     }
  50 | 
  51 |     part def PowerSystem {
  52 |         port powerStatus : PowerStatusPort;
  53 |         attribute flightEndurance : DurationValue = 40 [min];
  54 |     }
  55 | 
  56 |     part def FlightController {
  57 |         port missionCmd : ~FlightCommandPort;
  58 |         port failsafeCmd : ~FlightCommandPort;
  59 |         port avoidanceCmd : ~FlightCommandPort;
  60 |         port actuatorCmd : ActuatorCommandPort;
  61 |         port navData : NavigationDataPort;
  62 |         attribute maxAltitudeAgl : Real = 120 [m];
  63 |     }
  64 | 
  65 |     part def ThermalPayload {
  66 |         port thermalImages : ThermalImagePort;
  67 |     }
  68 | 
  69 |     part def AnomalyDetector {
  70 |         port thermalImages : ~ThermalImagePort;
  71 |         port gnssFix : ~NavigationDataPort;
  72 |         port anomalyReports : AnomalyReportPort;
  73 |     }
  74 | 
  75 |     part def DatalinkTransceiver {
  76 |         port anomalyIn : ~AnomalyReportPort;
  77 |         port groundLink : GroundLinkPort;
  78 |         port missionCmdOut : MissionCommandPort;
  79 |         port linkStatus : LinkStatusPort;
  80 |         attribute maxLineOfSightRange : Real = 5 [km];
  81 |     }
  82 | 
  83 |     part def FailsafeManager {
  84 |         port powerStatus : ~PowerStatusPort;
  85 |         port linkStatus : ~LinkStatusPort;
  86 |         port failsafeCmd : FlightCommandPort;
  87 |         attribute batteryReturnThreshold : Real = 25 [%];
  88 |         attribute linkLossTimeout : DurationValue = 10 [s];
  89 |     }
  90 | 
  91 |     part def MissionManager {
  92 |         port groundCmd : ~MissionCommandPort;
  93 |         port flightCmd : FlightCommandPort;
  94 |     }
  95 | 
  96 |     part def CollisionAvoidance {
  97 |         port navData : ~NavigationDataPort;
  98 |         port avoidanceCmd : FlightCommandPort;
  99 |         attribute minObstacleSize : Real = 0.5 [m];
 100 |     }
 101 | 
 102 |     part def GroundControlStation {
 103 |         port groundLink : GroundLinkPort;
 104 |     }
 105 | 
 106 |     part def PipelineInspectionDrone {
 107 |         part airframe : Airframe;
 108 |         part powerSystem : PowerSystem;
 109 |         part flightController : FlightController;
 110 |         part thermalPayload : ThermalPayload;
 111 |         part anomalyDetector : AnomalyDetector;
 112 |         part datalinkTransceiver : DatalinkTransceiver;
 113 |         part failsafeManager : FailsafeManager;
 114 |         part missionManager : MissionManager;
 115 |         part collisionAvoidance : CollisionAvoidance;
 116 | 
 117 |         connect thermalPayload.thermalImages to anomalyDetector.thermalImages;
 118 |         connect flightController.navData to anomalyDetector.gnssFix;
 119 |         connect flightController.navData to collisionAvoidance.navData;
 120 |         connect anomalyDetector.anomalyReports to datalinkTransceiver.anomalyIn;
 121 |         connect datalinkTransceiver.linkStatus to failsafeManager.linkStatus;
 122 |         connect powerSystem.powerStatus to failsafeManager.powerStatus;
 123 |         connect failsafeManager.failsafeCmd to flightController.failsafeCmd;
 124 |         connect missionManager.flightCmd to flightController.missionCmd;
 125 |         connect collisionAvoidance.avoidanceCmd to flightController.avoidanceCmd;
 126 |         connect flightController.actuatorCmd to airframe.actuatorCmd;
 127 |         connect datalinkTransceiver.missionCmdOut to missionManager.groundCmd;
 128 |     }
 129 | 
 130 |     part def GroundStationSystem {
 131 |         part groundControlStation : GroundControlStation;
 132 |     }
 133 | 
 134 |     part pipelineInspectionDrone : PipelineInspectionDrone;
 135 | 
 136 |     // ---------------- Requirements ----------------
 137 |     requirement <'DM-1'> autonomousRouteFollowing {
 138 |         doc /* DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. */
 139 |     }
 140 | 
 141 |     requirement <'DM-2'> thermalImageCapture {
 142 |         doc /* DM-2 The drone shall capture thermal images of the pipeline during flight. */
 143 |     }
 144 | 
 145 |     requirement <'DM-3'> temperatureAnomalyDetection {
 146 |         doc /* DM-3 The system shall detect temperature anomalies that indicate possible leaks. */
 147 |     }
 148 | 
 149 |     requirement <'DM-4'> anomalyTransmission {
 150 |         doc /* DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position. */
 151 |     }
 152 | 
 153 |     requirement <'DM-5'> batteryReturnToLaunch {
 154 |         doc /* DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %. */
 155 |         subject failsafeManager : FailsafeManager;
 156 |         attribute batteryThreshold : Real = 25 [%];
 157 |         require constraint { failsafeManager.batteryReturnThreshold == batteryThreshold }
 158 |     }
 159 | 
 160 |     requirement <'DM-6'> linkLossReturnToLaunch {
 161 |         doc /* DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds. */
 162 |         subject failsafeManager : FailsafeManager;
 163 |         attribute linkLossLimit : DurationValue = 10 [s];
 164 |         require constraint { failsafeManager.linkLossTimeout > linkLossLimit }
 165 |     }
 166 | 
 167 |     requirement <'DM-7'> operatorMissionAbort {
 168 |         doc /* DM-7 The operator shall be able to abort the mission from the ground control station at any time. */
 169 |     }
 170 | 
 171 |     requirement <'DM-8'> flightEnduranceRequirement {
 172 |         doc /* DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload. */
 173 |         subject powerSystem : PowerSystem;
 174 |         attribute minEndurance : DurationValue = 40 [min];
 175 |         require constraint { powerSystem.flightEndurance >= minEndurance }
 176 |     }
 177 | 
 178 |     requirement <'DM-9'> datalinkRange {
 179 |         doc /* DM-9 The datalink shall have a range of at least 5 km in line of sight. */
 180 |         subject datalinkTransceiver : DatalinkTransceiver;
 181 |         attribute minRange : Real = 5 [km];
 182 |         require constraint { datalinkTransceiver.maxLineOfSightRange >= minRange }
 183 |     }
 184 | 
 185 |     requirement <'DM-10'> obstacleAvoidance {
 186 |         doc /* DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. */
 187 |         subject collisionAvoidance : CollisionAvoidance;
 188 |         attribute obstacleLimit : Real = 0.5 [m];
 189 |         require constraint { collisionAvoidance.minObstacleSize > obstacleLimit }
 190 |     }
 191 | 
 192 |     requirement <'DM-11'> windOperability {
 193 |         doc /* DM-11 The drone shall be operable in wind speeds up to 12 m/s. */
 194 |         subject airframe : Airframe;
 195 |         attribute maxWind : Real = 12 [m/s];
 196 |         require constraint { airframe.maxWindSpeed <= maxWind }
 197 |     }
 198 | 
 199 |     requirement <'DM-12'> altitudeCeiling {
 200 |         doc /* DM-12 The drone shall not exceed a flight altitude of 120 m above ground level. */
 201 |         subject flightController : FlightController;
 202 |         attribute maxAltitude : Real = 120 [m];
 203 |         require constraint { flightController.maxAltitudeAgl <= maxAltitude }
 204 |     }
 205 | 
 206 |     // ---------------- Satisfaction ----------------
 207 |     satisfy autonomousRouteFollowing by pipelineInspectionDrone.flightController;
 208 |     satisfy thermalImageCapture by pipelineInspectionDrone.thermalPayload;
 209 |     satisfy temperatureAnomalyDetection by pipelineInspectionDrone.anomalyDetector;
 210 |     satisfy anomalyTransmission by pipelineInspectionDrone.datalinkTransceiver;
 211 |     satisfy batteryReturnToLaunch by pipelineInspectionDrone.failsafeManager;
 212 |     satisfy linkLossReturnToLaunch by pipelineInspectionDrone.failsafeManager;
 213 |     satisfy operatorMissionAbort by pipelineInspectionDrone.missionManager;
 214 |     satisfy flightEnduranceRequirement by pipelineInspectionDrone.powerSystem;
 215 |     satisfy datalinkRange by pipelineInspectionDrone.datalinkTransceiver;
 216 |     satisfy obstacleAvoidance by pipelineInspectionDrone.collisionAvoidance;
 217 |     satisfy windOperability by pipelineInspectionDrone.airframe;
 218 |     satisfy altitudeCeiling by pipelineInspectionDrone.flightController;
 219 | 
 220 |     // ---------------- Verification ----------------
 221 |     verification routeFollowingTest {
 222 |         subject testSubject : PipelineInspectionDrone;
 223 |         objective {
 224 |             verify autonomousRouteFollowing;
 225 |         }
 226 |     }
 227 | 
 228 |     verification thermalCaptureTest {
 229 |         subject testSubject : PipelineInspectionDrone;
 230 |         objective {
 231 |             verify thermalImageCapture;
 232 |         }
 233 |     }
 234 | 
 235 |     verification anomalyDetectionTest {
 236 |         subject testSubject : PipelineInspectionDrone;
 237 |         objective {
 238 |             verify temperatureAnomalyDetection;
 239 |         }
 240 |     }
 241 | 
 242 |     verification anomalyTransmissionTest {
 243 |         subject testSubject : PipelineInspectionDrone;
 244 |         objective {
 245 |             verify anomalyTransmission;
 246 |         }
 247 |     }
 248 | 
 249 |     verification batteryReturnTest {
 250 |         subject testSubject : PipelineInspectionDrone;
 251 |         objective {
 252 |             verify batteryReturnToLaunch;
 253 |         }
 254 |     }
 255 | 
 256 |     verification linkLossReturnTest {
 257 |         subject testSubject : PipelineInspectionDrone;
 258 |         objective {
 259 |             verify linkLossReturnToLaunch;
 260 |         }
 261 |     }
 262 | 
 263 |     verification abortCommandTest {
 264 |         subject testSubject : PipelineInspectionDrone;
 265 |         objective {
 266 |             verify operatorMissionAbort;
 267 |         }
 268 |     }
 269 | 
 270 |     verification enduranceTest {
 271 |         subject testSubject : PipelineInspectionDrone;
 272 |         objective {
 273 |             verify flightEnduranceRequirement;
 274 |         }
 275 |     }
 276 | 
 277 |     verification datalinkRangeTest {
 278 |         subject testSubject : PipelineInspectionDrone;
 279 |         objective {
 280 |             verify datalinkRange;
 281 |         }
 282 |     }
 283 | 
 284 |     verification obstacleAvoidanceTest {
 285 |         subject testSubject : PipelineInspectionDrone;
 286 |         objective {
 287 |             verify obstacleAvoidance;
 288 |         }
 289 |     }
 290 | 
 291 |     verification windOperabilityTest {
 292 |         subject testSubject : PipelineInspectionDrone;
 293 |         objective {
 294 |             verify windOperability;
 295 |         }
 296 |     }
 297 | 
 298 |     verification altitudeLimitAnalysis {
 299 |         subject testSubject : PipelineInspectionDrone;
 300 |         objective {
 301 |             verify altitudeCeiling;
 302 |         }
 303 |     }
 304 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

