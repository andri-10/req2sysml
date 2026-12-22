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
[ERROR syntax] line 37:18: no viable alternative at input 'event'
[ERROR syntax] line 182:9: no viable alternative at input 'require'
[ERROR syntax] line 182:30: no viable alternative at input '='
[ERROR syntax] line 182:41: no viable alternative at input '.'
[ERROR syntax] line 182:71: no viable alternative at input '}'
[ERROR syntax] line 183:5: missing EOF at '}'
[ERROR unresolved_reference] line 182:58: Couldn't resolve reference to Element 'reportPeriod'.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ThemasSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Interfaces ----------------
   7 |     item def TemperatureReading;
   8 |     item def ValidatedReading;
   9 |     item def TemperatureSetpoint;
  10 |     item def ThermostatRecord;
  11 |     item def UnitCommand;
  12 |     item def CommandResponse;
  13 |     item def SystemEvent;
  14 |     item def AlarmCondition;
  15 |     item def SetpointChangeRequest;
  16 |     item def ReportRequest;
  17 |     item def OperationalHistory;
  18 |     item def StatisticalSummary;
  19 | 
  20 |     port def SensorFeedPort {
  21 |         out item reading : TemperatureReading;
  22 |     }
  23 |     port def ValidReadingPort {
  24 |         out item reading : TemperatureReading;
  25 |     }
  26 |     port def SetpointPort {
  27 |         out item setpoint : TemperatureSetpoint;
  28 |     }
  29 |     port def RegistryPort {
  30 |         out item record : ThermostatRecord;
  31 |     }
  32 |     port def ActuatorCommandPort {
  33 |         inout item command : UnitCommand;
  34 |         inout item response : CommandResponse;
  35 |     }
  36 |     port def EventPort {
  37 |         out item event : SystemEvent;
  38 |         out item alarm : AlarmCondition;
  39 |     }
  40 |     port def ReportPort {
  41 |         inout item request : ReportRequest;
  42 |         inout item history : OperationalHistory;
  43 |         inout item summary : StatisticalSummary;
  44 |     }
  45 |     port def SupervisorCommandPort {
  46 |         inout item setpointChange : SetpointChangeRequest;
  47 |         inout item reportRequest : ReportRequest;
  48 |     }
  49 | 
  50 |     // ---------------- Structure ----------------
  51 |     part def ThermostatRegistry {
  52 |         attribute thermostatId : String;
  53 |         port setpointIn : SetpointPort;
  54 |         port registryPort : RegistryPort;
  55 |     }
  56 | 
  57 |     part def TemperatureMonitor {
  58 |         attribute maxDeviation : Real = 3;
  59 |         attribute validRangeLimit : Real;
  60 |         attribute overtemperatureLimit : Real;
  61 |         port sensorIn : ~SensorFeedPort;
  62 |         port validatedOut : ValidReadingPort;
  63 |         port alarmOut : EventPort;
  64 |     }
  65 | 
  66 |     part def HvacController {
  67 |         attribute maxUnitsOn : Integer;
  68 |         attribute activationDelta : Real;
  69 |         port validatedIn : ~ValidReadingPort;
  70 |         port registryIn : ~RegistryPort;
  71 |         port unitLink : ActuatorCommandPort;
  72 |         port eventOut : EventPort;
  73 |     }
  74 | 
  75 |     part def HeatingCoolingUnit {
  76 |         port controlLink : ~ActuatorCommandPort;
  77 |     }
  78 | 
  79 |     part def EventLogger {
  80 |         attribute historyPeriod : Integer = 12;
  81 |         port eventIn : ~EventPort;
  82 |         port reportPort : ReportPort;
  83 |     }
  84 | 
  85 |     part def SupervisorConsole {
  86 |         attribute reportTypeCount : Integer = 2;
  87 |         port supervisorLink : SupervisorCommandPort;
  88 |         port setpointOut : SetpointPort;
  89 |         port reportLink : ReportPort;
  90 |     }
  91 | 
  92 |     part def ThermostatDevice {
  93 |         port reportOut : SensorFeedPort;
  94 |     }
  95 | 
  96 |     part def Supervisor {
  97 |         port interaction : SupervisorCommandPort;
  98 |     }
  99 | 
 100 |     part def ThemasSystem {
 101 |         attribute operatingSystem : String = "Microsoft Windows NT";
 102 |         part thermostatRegistry : ThermostatRegistry;
 103 |         part temperatureMonitor : TemperatureMonitor;
 104 |         part hvacController : HvacController;
 105 |         part heatingCoolingUnit : HeatingCoolingUnit [0..*];
 106 |         part eventLogger : EventLogger;
 107 |         part supervisorConsole : SupervisorConsole;
 108 | 
 109 |         connect temperatureMonitor.validatedOut to hvacController.validatedIn;
 110 |         connect thermostatRegistry.registryPort to hvacController.registryIn;
 111 |         connect hvacController.unitLink to heatingCoolingUnit.controlLink;
 112 |         connect temperatureMonitor.alarmOut to eventLogger.eventIn;
 113 |         connect hvacController.eventOut to eventLogger.eventIn;
 114 |         connect supervisorConsole.setpointOut to thermostatRegistry.setpointIn;
 115 |         connect supervisorConsole.reportLink to eventLogger.reportPort;
 116 |     }
 117 | 
 118 |     part themas : ThemasSystem;
 119 |     part thermostat : ThermostatDevice [0..*];
 120 |     part supervisor : Supervisor;
 121 | 
 122 |     // ---------------- Requirements ----------------
 123 |     requirement <'R-001'> windowsNtPortability {
 124 |         doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
 125 |     }
 126 | 
 127 |     requirement <'R-002'> unitControl {
 128 |         doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
 129 |     }
 130 | 
 131 |     requirement <'R-003'> uniqueThermostatIdentifier {
 132 |         doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
 133 |     }
 134 | 
 135 |     requirement <'R-004'> maxActiveUnits {
 136 |         doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
 137 |     }
 138 | 
 139 |     requirement <'R-005'> temperatureDeviationLimit {
 140 |         doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
 141 |         subject temperatureMonitor : TemperatureMonitor;
 142 |         attribute maxDeviationLimit : Real = 3;
 143 |         require constraint { temperatureMonitor.maxDeviation <= maxDeviationLimit }
 144 |     }
 145 | 
 146 |     requirement <'R-006'> initializationSequence {
 147 |         doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
 148 |     }
 149 | 
 150 |     requirement <'R-007'> validRangeResponse {
 151 |         doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
 152 |     }
 153 | 
 154 |     requirement <'R-008'> overtemperatureDetection {
 155 |         doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
 156 |     }
 157 | 
 158 |     requirement <'R-009'> activationThreshold {
 159 |         doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
 160 |     }
 161 | 
 162 |     requirement <'R-010'> deniedRequestEvent {
 163 |         doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
 164 |     }
 165 | 
 166 |     requirement <'R-011'> invalidReadingAlarm {
 167 |         doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
 168 |     }
 169 | 
 170 |     requirement <'R-012'> outOfLimitAlarm {
 171 |         doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
 172 |     }
 173 | 
 174 |     requirement <'R-013'> supervisorSetpointChange {
 175 |         doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
 176 |     }
 177 | 
 178 |     requirement <'R-014'> supervisorReportSelection {
 179 |         doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
 180 |         subject eventLogger : EventLogger;
 181 |         attribute reportPeriod : Integer = 12;
 182 |         require constraint { eventLogger.historyPeriod = reportPeriod }
 183 |     }
 184 | 
 185 |     // ---------------- Satisfaction ----------------
 186 |     satisfy windowsNtPortability by themas;
 187 |     satisfy unitControl by themas.hvacController;
 188 |     satisfy uniqueThermostatIdentifier by themas.thermostatRegistry;
 189 |     satisfy maxActiveUnits by themas.hvacController;
 190 |     satisfy temperatureDeviationLimit by themas.temperatureMonitor;
 191 |     satisfy initializationSequence by themas.hvacController;
 192 |     satisfy validRangeResponse by themas.temperatureMonitor;
 193 |     satisfy overtemperatureDetection by themas.temperatureMonitor;
 194 |     satisfy activationThreshold by themas.hvacController;
 195 |     satisfy deniedRequestEvent by themas.hvacController;
 196 |     satisfy deniedRequestEvent by themas.eventLogger;
 197 |     satisfy invalidReadingAlarm by themas.temperatureMonitor;
 198 |     satisfy outOfLimitAlarm by themas.temperatureMonitor;
 199 |     satisfy supervisorSetpointChange by themas.supervisorConsole;
 200 |     satisfy supervisorSetpointChange by themas.thermostatRegistry;
 201 |     satisfy supervisorReportSelection by themas.eventLogger;
 202 |     satisfy supervisorReportSelection by themas.supervisorConsole;
 203 | 
 204 |     // ---------------- Verification ----------------
 205 |     verification verifyWindowsNtDeployment {
 206 |         subject testSubject : ThemasSystem;
 207 |         objective {
 208 |             verify windowsNtPortability;
 209 |         }
 210 |     }
 211 | 
 212 |     verification verifyUnitControl {
 213 |         subject testSubject : HvacController;
 214 |         objective {
 215 |             verify unitControl;
 216 |         }
 217 |     }
 218 | 
 219 |     verification verifyUniqueThermostatIds {
 220 |         subject testSubject : ThermostatRegistry;
 221 |         objective {
 222 |             verify uniqueThermostatIdentifier;
 223 |         }
 224 |     }
 225 | 
 226 |     verification verifyMaxActiveUnits {
 227 |         subject testSubject : HvacController;
 228 |         objective {
 229 |             verify maxActiveUnits;
 230 |         }
 231 |     }
 232 | 
 233 |     verification verifyTemperatureDeviation {
 234 |         subject testSubject : TemperatureMonitor;
 235 |         objective {
 236 |             verify temperatureDeviationLimit;
 237 |         }
 238 |     }
 239 | 
 240 |     verification verifyInitializationSequence {
 241 |         subject testSubject : ThemasSystem;
 242 |         objective {
 243 |             verify initializationSequence;
 244 |         }
 245 |     }
 246 | 
 247 |     verification verifyValidRangeFilter {
 248 |         subject testSubject : TemperatureMonitor;
 249 |         objective {
 250 |             verify validRangeResponse;
 251 |         }
 252 |     }
 253 | 
 254 |     verification verifyOvertemperatureDetection {
 255 |         subject testSubject : TemperatureMonitor;
 256 |         objective {
 257 |             verify overtemperatureDetection;
 258 |         }
 259 |     }
 260 | 
 261 |     verification verifyActivationThreshold {
 262 |         subject testSubject : HvacController;
 263 |         objective {
 264 |             verify activationThreshold;
 265 |         }
 266 |     }
 267 | 
 268 |     verification verifyDeniedRequestEvent {
 269 |         subject testSubject : ThemasSystem;
 270 |         objective {
 271 |             verify deniedRequestEvent;
 272 |         }
 273 |     }
 274 | 
 275 |     verification verifyInvalidReadingAlarm {
 276 |         subject testSubject : TemperatureMonitor;
 277 |         objective {
 278 |             verify invalidReadingAlarm;
 279 |         }
 280 |     }
 281 | 
 282 |     verification verifyOutOfLimitAlarm {
 283 |         subject testSubject : TemperatureMonitor;
 284 |         objective {
 285 |             verify outOfLimitAlarm;
 286 |         }
 287 |     }
 288 | 
 289 |     verification verifySetpointChange {
 290 |         subject testSubject : SupervisorConsole;
 291 |         objective {
 292 |             verify supervisorSetpointChange;
 293 |         }
 294 |     }
 295 | 
 296 |     verification verifyReportSelection {
 297 |         subject testSubject : SupervisorConsole;
 298 |         objective {
 299 |             verify supervisorReportSelection;
 300 |         }
 301 |     }
 302 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

