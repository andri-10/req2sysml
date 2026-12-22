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
[ERROR syntax] line 206:9: no viable alternative at input 'require'
[ERROR syntax] line 206:30: no viable alternative at input '='
[ERROR syntax] line 206:52: no viable alternative at input '.'
[ERROR syntax] line 206:97: no viable alternative at input '}'
[ERROR syntax] line 207:5: missing EOF at '}'
[ERROR unresolved_reference] line 206:78: Couldn't resolve reference to Element 'designWalkingSpeed'.

## Requirement IDs that MUST remain in the model
TS-01, TS-02, TS-03, TS-04, TS-05, TS-06, TS-07, TS-08, TS-09, TS-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package AdaptiveSignalControllerModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def DetectorCount;
   8 |     item def DetectorStatus;
   9 |     item def VehicleCount;
  10 |     item def TramRequest;
  11 |     item def PedestrianCall;
  12 |     item def SignalPlan;
  13 |     item def LampState;
  14 |     item def ConflictAlarm;
  15 |     item def StatusReport;
  16 |     item def RemoteCommand;
  17 |     item def OperatingMode;
  18 | 
  19 |     // ---------------- Ports ----------------
  20 |     port def DetectorInputPort {
  21 |         out item detectorCount : DetectorCount;
  22 |         out item detectorStatus : DetectorStatus;
  23 |     }
  24 |     port def VehicleCountPort {
  25 |         out item vehicleCount : VehicleCount;
  26 |     }
  27 |     port def DetectorHealthPort {
  28 |         out item detectorStatus : DetectorStatus;
  29 |     }
  30 |     port def TramPriorityPort {
  31 |         out item tramRequest : TramRequest;
  32 |     }
  33 |     port def PedestrianCallPort {
  34 |         out item pedestrianCall : PedestrianCall;
  35 |     }
  36 |     port def SignalPlanPort {
  37 |         out item signalPlan : SignalPlan;
  38 |     }
  39 |     port def LampCommandPort {
  40 |         out item lampState : LampState;
  41 |     }
  42 |     port def ConflictAlarmPort {
  43 |         out item conflictAlarm : ConflictAlarm;
  44 |     }
  45 |     port def TmcLinkPort {
  46 |         out item statusReport : StatusReport;
  47 |         out item remoteCommand : RemoteCommand;
  48 |     }
  49 |     port def ModeCommandPort {
  50 |         out item operatingMode : OperatingMode;
  51 |     }
  52 | 
  53 |     // ---------------- Interface definitions ----------------
  54 |     interface def DetectorFeedLink {
  55 |         end source : DetectorInputPort;
  56 |         end target : ~DetectorInputPort;
  57 |     }
  58 | 
  59 |     // ---------------- Structure: component types ----------------
  60 |     part def AdaptiveSignalController {
  61 |         attribute complianceStandard : String = "EN 12675";
  62 |     }
  63 | 
  64 |     part def ControllerCabinet {
  65 |         attribute minOperatingTemperature : Real = -25;
  66 |         attribute maxOperatingTemperature : Real = 60;
  67 |     }
  68 | 
  69 |     part def DetectorInterface {
  70 |         port detectorIn : ~DetectorInputPort;
  71 |         port vehicleCounts : VehicleCountPort;
  72 |         port detectorHealth : DetectorHealthPort;
  73 |         port tramRequest : TramPriorityPort;
  74 |     }
  75 | 
  76 |     part def AdaptivePlanner {
  77 |         port vehicleCounts : ~VehicleCountPort;
  78 |         port pedestrianRequest : ~PedestrianCallPort;
  79 |         port tramPriority : ~TramPriorityPort;
  80 |         port signalPlan : SignalPlanPort;
  81 |     }
  82 | 
  83 |     part def PedestrianPhaseManager {
  84 |         attribute pedestrianWalkingSpeed : Real = 1.2;
  85 |         port callIn : ~PedestrianCallPort;
  86 |         port pedestrianRequest : PedestrianCallPort;
  87 |     }
  88 | 
  89 |     part def TramPriorityManager {
  90 |         port tramIn : ~TramPriorityPort;
  91 |         port tramPriority : TramPriorityPort;
  92 |     }
  93 | 
  94 |     part def OperatingModeSupervisor {
  95 |         port detectorHealth : ~DetectorHealthPort;
  96 |         port modeCommandIn : ~ModeCommandPort;
  97 |         port adaptivePlanIn : ~SignalPlanPort;
  98 |         port activePlan : SignalPlanPort;
  99 |     }
 100 | 
 101 |     part def ConflictMonitor {
 102 |         port lampFeedbackIn : ~LampCommandPort;
 103 |         port alarmOut : ConflictAlarmPort;
 104 |     }
 105 | 
 106 |     part def SignalOutputDriver {
 107 |         attribute flashingAmberSwitchTime : Real = 300;
 108 |         port planIn : ~SignalPlanPort;
 109 |         port alarmIn : ~ConflictAlarmPort;
 110 |         port lampOut : LampCommandPort;
 111 |     }
 112 | 
 113 |     part def TmcGateway {
 114 |         attribute reportingInterval : Real = 1;
 115 |         port tmcLink : TmcLinkPort;
 116 |         port vehicleCounts : ~VehicleCountPort;
 117 |         port modeCommand : ModeCommandPort;
 118 |     }
 119 | 
 120 |     part def VehicleDetectors {
 121 |         port detectorOut : DetectorInputPort;
 122 |     }
 123 | 
 124 |     part def PedestrianPushButton {
 125 |         port callOut : PedestrianCallPort;
 126 |     }
 127 | 
 128 |     part def SignalHeads {
 129 |         port lampIn : ~LampCommandPort;
 130 |         port lampFeedback : LampCommandPort;
 131 |     }
 132 | 
 133 |     part def TrafficManagementCentre {
 134 |         port tmcLink : TmcLinkPort;
 135 |     }
 136 | 
 137 |     // ---------------- System definition ----------------
 138 |     part def AdaptiveSignalControllerSystem {
 139 |         part adaptiveSignalController : AdaptiveSignalController;
 140 |         part controllerCabinet : ControllerCabinet;
 141 |         part detectorInterface : DetectorInterface;
 142 |         part adaptivePlanner : AdaptivePlanner;
 143 |         part pedestrianPhaseManager : PedestrianPhaseManager;
 144 |         part tramPriorityManager : TramPriorityManager;
 145 |         part operatingModeSupervisor : OperatingModeSupervisor;
 146 |         part conflictMonitor : ConflictMonitor;
 147 |         part signalOutputDriver : SignalOutputDriver;
 148 |         part tmcGateway : TmcGateway;
 149 | 
 150 |         part vehicleDetectors : VehicleDetectors;
 151 |         part pedestrianPushButton : PedestrianPushButton;
 152 |         part signalHeads : SignalHeads;
 153 |         part trafficManagementCentre : TrafficManagementCentre;
 154 | 
 155 |         connect vehicleDetectors.detectorOut to detectorInterface.detectorIn;
 156 |         connect detectorInterface.vehicleCounts to adaptivePlanner.vehicleCounts;
 157 |         connect detectorInterface.vehicleCounts to tmcGateway.vehicleCounts;
 158 |         connect detectorInterface.detectorHealth to operatingModeSupervisor.detectorHealth;
 159 |         connect detectorInterface.tramRequest to tramPriorityManager.tramIn;
 160 |         connect tramPriorityManager.tramPriority to adaptivePlanner.tramPriority;
 161 |         connect pedestrianPushButton.callOut to pedestrianPhaseManager.callIn;
 162 |         connect pedestrianPhaseManager.pedestrianRequest to adaptivePlanner.pedestrianRequest;
 163 |         connect adaptivePlanner.signalPlan to operatingModeSupervisor.adaptivePlanIn;
 164 |         connect operatingModeSupervisor.activePlan to signalOutputDriver.planIn;
 165 |         connect signalOutputDriver.lampOut to signalHeads.lampIn;
 166 |         connect signalHeads.lampFeedback to conflictMonitor.lampFeedbackIn;
 167 |         connect conflictMonitor.alarmOut to signalOutputDriver.alarmIn;
 168 |         connect tmcGateway.tmcLink to trafficManagementCentre.tmcLink;
 169 |         connect tmcGateway.modeCommand to operatingModeSupervisor.modeCommandIn;
 170 |     }
 171 | 
 172 |     part adaptiveSignalControllerSystem : AdaptiveSignalControllerSystem;
 173 | 
 174 |     // ---------------- Requirements ----------------
 175 |     requirement <'TS-01'> adaptiveGreenAdaptation {
 176 |         doc /* The adaptive signal controller shall adapt green times to the traffic volumes measured by the vehicle detectors. */
 177 |     }
 178 | 
 179 |     requirement <'TS-02'> pedestrianNextCycleService {
 180 |         doc /* The adaptive signal controller shall serve a pedestrian request in the next signal cycle after the pedestrian push button is pressed. */
 181 |     }
 182 | 
 183 |     requirement <'TS-03'> tramPriority {
 184 |         doc /* The adaptive signal controller shall give priority to approaching trams by extending or advancing their green phase. */
 185 |     }
 186 | 
 187 |     requirement <'TS-04'> tmcStatusReporting {
 188 |         doc /* The adaptive signal controller shall send its signal plan status and detector counts to the traffic management centre (TMC) every minute. */
 189 |     }
 190 | 
 191 |     requirement <'TS-05'> remoteFixedTimeSwitch {
 192 |         doc /* The adaptive signal controller shall allow the external TMC to switch the controller to a predefined fixed-time plan remotely. */
 193 |     }
 194 | 
 195 |     requirement <'TS-06'> flashingAmberSwitch {
 196 |         doc /* The system shall switch all signals to flashing amber within 300 ms when conflicting green signals are detected. */
 197 |         subject signalOutputDriver : SignalOutputDriver;
 198 |         attribute maxSwitchTime : Real = 300;
 199 |         require constraint { signalOutputDriver.flashingAmberSwitchTime <= maxSwitchTime }
 200 |     }
 201 | 
 202 |     requirement <'TS-07'> pedestrianGreenTimeBasis {
 203 |         doc /* The adaptive signal controller shall set pedestrian green times long enough for pedestrians to cross at a walking speed of 1.2 m/s. */
 204 |         subject pedestrianPhaseManager : PedestrianPhaseManager;
 205 |         attribute designWalkingSpeed : Real = 1.2;
 206 |         require constraint { pedestrianPhaseManager.pedestrianWalkingSpeed = designWalkingSpeed }
 207 |     }
 208 | 
 209 |     requirement <'TS-08'> detectorFailureFallback {
 210 |         doc /* If all vehicle detectors fail, the adaptive signal controller shall fall back to the fixed-time plan. */
 211 |     }
 212 | 
 213 |     requirement <'TS-09'> environmentalOperatingRange {
 214 |         doc /* The equipment shall operate at ambient temperatures between -25 °C and 60 °C. */
 215 |         subject controllerCabinet : ControllerCabinet;
 216 |         attribute minTemperature : Real = -25;
 217 |         attribute maxTemperature : Real = 60;
 218 |         require constraint { controllerCabinet.minOperatingTemperature >= minTemperature }
 219 |         require constraint { controllerCabinet.maxOperatingTemperature <= maxTemperature }
 220 |     }
 221 | 
 222 |     requirement <'TS-10'> en12675Compliance {
 223 |         doc /* The adaptive signal controller shall comply with EN 12675 for functional safety of traffic signal controllers. */
 224 |     }
 225 | 
 226 |     // ---------------- Satisfaction ----------------
 227 |     satisfy adaptiveGreenAdaptation by adaptiveSignalControllerSystem.adaptivePlanner;
 228 |     satisfy pedestrianNextCycleService by adaptiveSignalControllerSystem.pedestrianPhaseManager;
 229 |     satisfy tramPriority by adaptiveSignalControllerSystem.tramPriorityManager;
 230 |     satisfy tmcStatusReporting by adaptiveSignalControllerSystem.tmcGateway;
 231 |     satisfy remoteFixedTimeSwitch by adaptiveSignalControllerSystem.tmcGateway;
 232 |     satisfy remoteFixedTimeSwitch by adaptiveSignalControllerSystem.operatingModeSupervisor;
 233 |     satisfy flashingAmberSwitch by adaptiveSignalControllerSystem.conflictMonitor;
 234 |     satisfy flashingAmberSwitch by adaptiveSignalControllerSystem.signalOutputDriver;
 235 |     satisfy pedestrianGreenTimeBasis by adaptiveSignalControllerSystem.pedestrianPhaseManager;
 236 |     satisfy detectorFailureFallback by adaptiveSignalControllerSystem.operatingModeSupervisor;
 237 |     satisfy environmentalOperatingRange by adaptiveSignalControllerSystem.controllerCabinet;
 238 |     satisfy en12675Compliance by adaptiveSignalControllerSystem.adaptiveSignalController;
 239 | 
 240 |     // ---------------- Verification ----------------
 241 |     verification verifyAdaptiveGreenAdaptation {
 242 |         subject testSubject : AdaptiveSignalControllerSystem;
 243 |         objective {
 244 |             verify adaptiveGreenAdaptation;
 245 |         }
 246 |     }
 247 | 
 248 |     verification verifyPedestrianNextCycleService {
 249 |         subject testSubject : AdaptiveSignalControllerSystem;
 250 |         objective {
 251 |             verify pedestrianNextCycleService;
 252 |         }
 253 |     }
 254 | 
 255 |     verification verifyTramPriorityResponse {
 256 |         subject testSubject : AdaptiveSignalControllerSystem;
 257 |         objective {
 258 |             verify tramPriority;
 259 |         }
 260 |     }
 261 | 
 262 |     verification verifyTmcOneMinuteReporting {
 263 |         subject testSubject : AdaptiveSignalControllerSystem;
 264 |         objective {
 265 |             verify tmcStatusReporting;
 266 |         }
 267 |     }
 268 | 
 269 |     verification verifyRemoteFixedTimeSwitch {
 270 |         subject testSubject : AdaptiveSignalControllerSystem;
 271 |         objective {
 272 |             verify remoteFixedTimeSwitch;
 273 |         }
 274 |     }
 275 | 
 276 |     verification verifyFlashingAmberSwitchTime {
 277 |         subject testSubject : AdaptiveSignalControllerSystem;
 278 |         objective {
 279 |             verify flashingAmberSwitch;
 280 |         }
 281 |     }
 282 | 
 283 |     verification verifyPedestrianGreenTimeBasis {
 284 |         subject testSubject : AdaptiveSignalControllerSystem;
 285 |         objective {
 286 |             verify pedestrianGreenTimeBasis;
 287 |         }
 288 |     }
 289 | 
 290 |     verification verifyDetectorFailureFallback {
 291 |         subject testSubject : AdaptiveSignalControllerSystem;
 292 |         objective {
 293 |             verify detectorFailureFallback;
 294 |         }
 295 |     }
 296 | 
 297 |     verification verifyEnvironmentalOperatingRange {
 298 |         subject testSubject : AdaptiveSignalControllerSystem;
 299 |         objective {
 300 |             verify environmentalOperatingRange;
 301 |         }
 302 |     }
 303 | 
 304 |     verification verifyEn12675Compliance {
 305 |         subject testSubject : AdaptiveSignalControllerSystem;
 306 |         objective {
 307 |             verify en12675Compliance;
 308 |         }
 309 |     }
 310 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

