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
[ERROR syntax] line 31:20: no viable alternative at input 'message'

## Requirement IDs that MUST remain in the model
WT-1, WT-2, WT-3, WT-4, WT-5, WT-6, WT-7, WT-8, WT-9, WT-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ChlorineDosingControlSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def Measurement;
   8 |     item def FlowMeasurement :> Measurement;
   9 |     item def ChlorineMeasurement :> Measurement;
  10 |     item def AlarmEvent;
  11 |     item def DoseCommand;
  12 |     item def ModeCommand;
  13 |     item def RemoteSession;
  14 |     item def OperatorInput;
  15 |     item def ScadaMessage;
  16 | 
  17 |     // ---------------- Port definitions ----------------
  18 |     port def MeasurementPort {
  19 |         out item measurement : Measurement;
  20 |     }
  21 |     port def AlarmPort {
  22 |         out item alarm : AlarmEvent;
  23 |     }
  24 |     port def DoseCommandPort {
  25 |         out item doseCommand : DoseCommand;
  26 |     }
  27 |     port def ModeCommandPort {
  28 |         out item modeCommand : ModeCommand;
  29 |     }
  30 |     port def ScadaPort {
  31 |         inout item message : ScadaMessage;
  32 |     }
  33 |     port def RemoteAccessPort {
  34 |         inout item session : RemoteSession;
  35 |     }
  36 |     port def OperatorPort {
  37 |         inout item input : OperatorInput;
  38 |     }
  39 | 
  40 |     // ---------------- Component part definitions ----------------
  41 |     part def FlowMeter {
  42 |         port flowOut : MeasurementPort;
  43 |     }
  44 | 
  45 |     part def ChlorineAnalyser {
  46 |         port residualOut : MeasurementPort;
  47 |         attribute measurementAccuracy : Real = 0.02; // mg/L
  48 |     }
  49 | 
  50 |     part def HypochloriteTankMonitor {
  51 |         port warningOut : AlarmPort;
  52 |         attribute levelWarningThreshold : Real = 15; // %
  53 |     }
  54 | 
  55 |     part def DosingController {
  56 |         port flowIn : ~MeasurementPort;
  57 |         port residualIn : ~MeasurementPort;
  58 |         port modeIn : ~ModeCommandPort;
  59 |         port doseCmdOut : DoseCommandPort;
  60 |         port remoteIn : ~RemoteAccessPort;
  61 |         attribute setpointResidualChlorine : Real = 0.3; // mg/L
  62 |         attribute zeroFlowThreshold : Real = 0;
  63 |     }
  64 | 
  65 |     part def DosingPump {
  66 |         port doseCmdIn : ~DoseCommandPort;
  67 |     }
  68 | 
  69 |     part def AlarmManager {
  70 |         port residualIn : ~MeasurementPort;
  71 |         port alarmOut : AlarmPort;
  72 |         attribute lowerAlarmLimit : Real = 0.1; // mg/L
  73 |         attribute upperAlarmLimit : Real = 0.6; // mg/L
  74 |         attribute alarmDelay : DurationValue = 5 [min];
  75 |     }
  76 | 
  77 |     part def LocalHmi {
  78 |         port modeOut : ModeCommandPort;
  79 |         port alarmIn : ~AlarmPort;
  80 |         port operatorPort : OperatorPort;
  81 |     }
  82 | 
  83 |     part def ScadaGateway {
  84 |         port dataIn : ~MeasurementPort;
  85 |         port alarmIn : ~AlarmPort;
  86 |         port utilityPort : ScadaPort;
  87 |     }
  88 | 
  89 |     part def RemoteAccessGateway {
  90 |         port remotePort : ~RemoteAccessPort;
  91 |         port controllerPort : RemoteAccessPort;
  92 |         attribute securityLevel : Integer = 2; // IEC 62443 SL
  93 |     }
  94 | 
  95 |     part def DataHistorian {
  96 |         port recordIn : ~MeasurementPort;
  97 |         attribute retentionPeriod : Real = 3; // years
  98 |     }
  99 | 
 100 |     // ---------------- External part definitions ----------------
 101 |     part def UtilitySystem {
 102 |         port scadaPort : ~ScadaPort;
 103 |     }
 104 | 
 105 |     part def PlantOperator {
 106 |         port operatorPort : ~OperatorPort;
 107 |     }
 108 | 
 109 |     part def RemoteEngineer {
 110 |         port remotePort : RemoteAccessPort;
 111 |     }
 112 | 
 113 |     // ---------------- System part definition ----------------
 114 |     part def ChlorineDosingControlSystem {
 115 |         part flowMeter : FlowMeter;
 116 |         part chlorineAnalyser : ChlorineAnalyser;
 117 |         part hypochloriteTankMonitor : HypochloriteTankMonitor;
 118 |         part dosingController : DosingController;
 119 |         part dosingPump : DosingPump;
 120 |         part alarmManager : AlarmManager;
 121 |         part localHmi : LocalHmi;
 122 |         part scadaGateway : ScadaGateway;
 123 |         part remoteAccessGateway : RemoteAccessGateway;
 124 |         part dataHistorian : DataHistorian;
 125 | 
 126 |         connect flowMeter.flowOut to dosingController.flowIn;
 127 |         connect chlorineAnalyser.residualOut to dosingController.residualIn;
 128 |         connect chlorineAnalyser.residualOut to alarmManager.residualIn;
 129 |         connect chlorineAnalyser.residualOut to dataHistorian.recordIn;
 130 |         connect flowMeter.flowOut to scadaGateway.dataIn;
 131 |         connect chlorineAnalyser.residualOut to scadaGateway.dataIn;
 132 |         connect dosingController.doseCmdOut to dosingPump.doseCmdIn;
 133 |         connect localHmi.modeOut to dosingController.modeIn;
 134 |         connect alarmManager.alarmOut to localHmi.alarmIn;
 135 |         connect alarmManager.alarmOut to scadaGateway.alarmIn;
 136 |         connect hypochloriteTankMonitor.warningOut to localHmi.alarmIn;
 137 |         connect hypochloriteTankMonitor.warningOut to scadaGateway.alarmIn;
 138 |         connect remoteAccessGateway.controllerPort to dosingController.remoteIn;
 139 |     }
 140 | 
 141 |     // ---------------- Top-level usages ----------------
 142 |     part chlorineDosingControlSystem : ChlorineDosingControlSystem;
 143 |     part utilityScada : UtilitySystem;
 144 |     part operator : PlantOperator;
 145 |     part remoteEngineer : RemoteEngineer;
 146 | 
 147 |     // External connections
 148 |     connect chlorineDosingControlSystem.scadaGateway.utilityPort to utilityScada.scadaPort;
 149 |     connect chlorineDosingControlSystem.localHmi.operatorPort to operator.operatorPort;
 150 |     connect remoteEngineer.remotePort to chlorineDosingControlSystem.remoteAccessGateway.remotePort;
 151 | 
 152 |     // ---------------- Requirements ----------------
 153 |     requirement <'WT-1'> proportionalDosing {
 154 |         doc /* The system shall dose hypochlorite proportionally to the measured water flow. */
 155 |     }
 156 | 
 157 |     requirement <'WT-2'> residualSetpointControl {
 158 |         doc /* The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L. */
 159 |         subject dosingController : DosingController;
 160 |         attribute setpoint : Real = 0.3; // mg/L
 161 |         require constraint { dosingController.setpointResidualChlorine == setpoint }
 162 |     }
 163 | 
 164 |     requirement <'WT-3'> residualAlarm {
 165 |         doc /* The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes. */
 166 |         subject alarmManager : AlarmManager;
 167 |         attribute lowerLimit : Real = 0.1; // mg/L
 168 |         attribute upperLimit : Real = 0.6; // mg/L
 169 |         attribute delayLimit : DurationValue = 5 [min];
 170 |         require constraint {
 171 |             alarmManager.lowerAlarmLimit == lowerLimit and
 172 |             alarmManager.upperAlarmLimit == upperLimit and
 173 |             alarmManager.alarmDelay == delayLimit
 174 |         }
 175 |     }
 176 | 
 177 |     requirement <'WT-4'> tankLevelWarning {
 178 |         doc /* The system shall warn the operator when the hypochlorite tank level falls below 15 %. */
 179 |         subject hypochloriteTankMonitor : HypochloriteTankMonitor;
 180 |         attribute levelThreshold : Real = 15; // %
 181 |         require constraint { hypochloriteTankMonitor.levelWarningThreshold == levelThreshold }
 182 |     }
 183 | 
 184 |     requirement <'WT-5'> scadaReporting {
 185 |         doc /* The system shall transmit measured values and alarms to the utility SCADA system. */
 186 |     }
 187 | 
 188 |     requirement <'WT-6'> localModeSelection {
 189 |         doc /* Operators shall be able to switch between automatic and manual dosing on the local HMI. */
 190 |     }
 191 | 
 192 |     requirement <'WT-7'> zeroFlowStop {
 193 |         doc /* Dosing shall stop automatically when the water flow is zero. */
 194 |     }
 195 | 
 196 |     requirement <'WT-8'> analyserAccuracy {
 197 |         doc /* The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L. */
 198 |         subject chlorineAnalyser : ChlorineAnalyser;
 199 |         attribute accuracyLimit : Real = 0.02; // mg/L
 200 |         require constraint { chlorineAnalyser.measurementAccuracy == accuracyLimit }
 201 |     }
 202 | 
 203 |     requirement <'WT-9'> remoteAccessSecurity {
 204 |         doc /* Remote access to the controller shall be protected according to IEC 62443 security level 2. */
 205 |         subject remoteAccessGateway : RemoteAccessGateway;
 206 |         attribute requiredSecurityLevel : Integer = 2;
 207 |         require constraint { remoteAccessGateway.securityLevel == requiredSecurityLevel }
 208 |     }
 209 | 
 210 |     requirement <'WT-10'> recordRetention {
 211 |         doc /* Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations. */
 212 |         subject dataHistorian : DataHistorian;
 213 |         attribute minRetentionYears : Real = 3; // years
 214 |         require constraint { dataHistorian.retentionPeriod >= minRetentionYears }
 215 |     }
 216 | 
 217 |     // ---------------- Satisfaction ----------------
 218 |     satisfy proportionalDosing by chlorineDosingControlSystem.dosingPump;
 219 |     satisfy residualSetpointControl by chlorineDosingControlSystem.dosingController;
 220 |     satisfy residualAlarm by chlorineDosingControlSystem.alarmManager;
 221 |     satisfy tankLevelWarning by chlorineDosingControlSystem.hypochloriteTankMonitor;
 222 |     satisfy scadaReporting by chlorineDosingControlSystem.scadaGateway;
 223 |     satisfy localModeSelection by chlorineDosingControlSystem.localHmi;
 224 |     satisfy zeroFlowStop by chlorineDosingControlSystem.dosingController;
 225 |     satisfy analyserAccuracy by chlorineDosingControlSystem.chlorineAnalyser;
 226 |     satisfy remoteAccessSecurity by chlorineDosingControlSystem.remoteAccessGateway;
 227 |     satisfy recordRetention by chlorineDosingControlSystem.dataHistorian;
 228 | 
 229 |     // ---------------- Verification ----------------
 230 |     verification verifyProportionalDosing {
 231 |         doc /* Method: test. Step the simulated flow through a range and confirm the pump dose rate is proportional to flow. */
 232 |         subject testSubject : ChlorineDosingControlSystem;
 233 |         objective {
 234 |             verify proportionalDosing;
 235 |         }
 236 |     }
 237 | 
 238 |     verification verifyResidualSetpointControl {
 239 |         doc /* Method: test. Closed-loop simulation confirms the outlet residual converges to 0.3 mg/L under disturbances. */
 240 |         subject testSubject : ChlorineDosingControlSystem;
 241 |         objective {
 242 |             verify residualSetpointControl;
 243 |         }
 244 |     }
 245 | 
 246 |     verification verifyResidualAlarm {
 247 |         doc /* Method: test. Inject residuals below 0.1 and above 0.6 mg/L for durations shorter and longer than 5 minutes; confirm alarm only after more than 5 minutes. */
 248 |         subject testSubject : ChlorineDosingControlSystem;
 249 |         objective {
 250 |             verify residualAlarm;
 251 |         }
 252 |     }
 253 | 
 254 |     verification verifyTankLevelWarning {
 255 |         doc /* Method: test. Lower simulated tank level through 15 % and confirm the warning is raised. */
 256 |         subject testSubject : ChlorineDosingControlSystem;
 257 |         objective {
 258 |             verify tankLevelWarning;
 259 |         }
 260 |     }
 261 | 
 262 |     verification verifyScadaTransmission {
 263 |         doc /* Method: demonstration. Demonstrate values and alarms received at the utility SCADA test instance. */
 264 |         subject testSubject : ChlorineDosingControlSystem;
 265 |         objective {
 266 |             verify scadaReporting;
 267 |         }
 268 |     }
 269 | 
 270 |     verification verifyLocalModeSwitch {
 271 |         doc /* Method: test. Switch between automatic and manual on the local HMI and confirm the controller mode changes. */
 272 |         subject testSubject : ChlorineDosingControlSystem;
 273 |         objective {
 274 |             verify localModeSelection;
 275 |         }
 276 |     }
 277 | 
 278 |     verification verifyZeroFlowStop {
 279 |         doc /* Method: test. Set flow to zero during automatic dosing and confirm dosing stops. */
 280 |         subject testSubject : ChlorineDosingControlSystem;
 281 |         objective {
 282 |             verify zeroFlowStop;
 283 |         }
 284 |     }
 285 | 
 286 |     verification verifyAnalyserAccuracy {
 287 |         doc /* Method: analysis. Calibrate against reference standards and confirm the error is within ±0.02 mg/L. */
 288 |         subject testSubject : ChlorineDosingControlSystem;
 289 |         objective {
 290 |             verify analyserAccuracy;
 291 |         }
 292 |     }
 293 | 
 294 |     verification verifyRemoteAccessSecurity {
 295 |         doc /* Method: inspection. Assess remote access controls against IEC 62443 security level 2 requirements. */
 296 |         subject testSubject : ChlorineDosingControlSystem;
 297 |         objective {
 298 |             verify remoteAccessSecurity;
 299 |         }
 300 |     }
 301 | 
 302 |     verification verifyRecordRetention {
 303 |         doc /* Method: inspection. Confirm the historian configuration retains chlorine records for at least 3 years. */
 304 |         subject testSubject : ChlorineDosingControlSystem;
 305 |         objective {
 306 |             verify recordRetention;
 307 |         }
 308 |     }
 309 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

