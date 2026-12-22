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
[ERROR syntax] line 25:18: no viable alternative at input 'state'
[ERROR syntax] line 147:43: no viable alternative at character '​'
[ERROR syntax] line 147:44: no viable alternative at input 'Screens'
[ERROR syntax] line 160:13: no viable alternative at input 'Screens'
[ERROR syntax] line 160:29: no viable alternative at character '​'
[ERROR syntax] line 160:38: no viable alternative at input 'by'
[ERROR syntax] line 160:64: no viable alternative at input '.'
[ERROR syntax] line 214:9: no viable alternative at input 'objective'
[ERROR syntax] line 215:36: no viable alternative at character '​'
[ERROR syntax] line 215:37: no viable alternative at input 'Screens'
[ERROR syntax] line 217:5: missing EOF at '}'
[ERROR semantic] line 25:18: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 25:18: A state must be typed by state definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, CO2, CO2-2, CO2-3, R-007, R-008

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package GreenhouseClimateSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def EnvironmentReading;
   8 |     item def Setpoint;
   9 |     item def ControlDemand;
  10 |     item def VentState;
  11 |     item def ActuatorCommand;
  12 |     item def Heartbeat;
  13 | 
  14 |     // ---------------- Port definitions ----------------
  15 |     port def EnvironmentDataPort {
  16 |         out item reading : EnvironmentReading;
  17 |     }
  18 |     port def SetpointPort {
  19 |         out item setpoint : Setpoint;
  20 |     }
  21 |     port def DemandPort {
  22 |         out item demand : ControlDemand;
  23 |     }
  24 |     port def VentStatePort {
  25 |         out item state : VentState;
  26 |     }
  27 |     port def ActuatorCommandPort {
  28 |         out item command : ActuatorCommand;
  29 |     }
  30 |     port def HeartbeatPort {
  31 |         out item beat : Heartbeat;
  32 |     }
  33 | 
  34 |     // ---------------- External part definitions ----------------
  35 |     part def GreenhouseEnvironment {
  36 |         port environmentOut : EnvironmentDataPort;
  37 |     }
  38 |     part def GreenhouseActuators {
  39 |         port ventCommandIn : ~ActuatorCommandPort;
  40 |         port screenCommandIn : ~ActuatorCommandPort;
  41 |         port co2CommandIn : ~ActuatorCommandPort;
  42 |     }
  43 |     part def Grower;
  44 | 
  45 |     // ---------------- Climate computer components ----------------
  46 |     part def ClimateComputer {
  47 |         port heartbeatOut : HeartbeatPort;
  48 |         attribute heartbeatPeriod : DurationValue;
  49 |     }
  50 |     part def SetpointStore {
  51 |         port setpointIn : ~SetpointPort;
  52 |         port setpointOut : SetpointPort;
  53 |         attribute dayTemperatureSetpoint : Real;
  54 |         attribute nightTemperatureSetpoint : Real;
  55 |     }
  56 |     part def TemperatureController {
  57 |         port environmentIn : ~EnvironmentDataPort;
  58 |         port setpointIn : ~SetpointPort;
  59 |         port ventDemandOut : DemandPort;
  60 |     }
  61 |     part def VentController {
  62 |         port environmentIn : ~EnvironmentDataPort;
  63 |         port temperatureDemandIn : ~DemandPort;
  64 |         port ventStateOut : VentStatePort;
  65 |         port ventCommandOut : ActuatorCommandPort;
  66 |         attribute humidityLimit : Real;
  67 |     }
  68 |     part def EnergyScreenController {
  69 |         port environmentIn : ~EnvironmentDataPort;
  70 |         port setpointIn : ~SetpointPort;
  71 |         port screenCommandOut : ActuatorCommandPort;
  72 |     }
  73 |     part def Co2DosingController {
  74 |         port environmentIn : ~EnvironmentDataPort;
  75 |         port ventStateIn : ~VentStatePort;
  76 |         port co2CommandOut : ActuatorCommandPort;
  77 |     }
  78 | 
  79 |     // ---------------- Fail-safe watchdog and office interface ----------------
  80 |     part def FailSafeWatchdog {
  81 |         port heartbeatIn : ~HeartbeatPort;
  82 |         port safeCommandOut : ActuatorCommandPort;
  83 |         attribute safeVentPosition : Real;
  84 |     }
  85 |     part def OfficeInterface {
  86 |         port setpointOut : SetpointPort;
  87 |         port statusIn : ~EnvironmentDataPort;
  88 |     }
  89 | 
  90 |     // ---------------- System ----------------
  91 |     part def GreenhouseClimateSystem {
  92 |         part climateComputer : ClimateComputer {
  93 |             part setpointStore : SetpointStore;
  94 |             part temperatureController : TemperatureController;
  95 |             part ventController : VentController;
  96 |             part energyScreenController : EnergyScreenController;
  97 |             part co2DosingController : Co2DosingController;
  98 |         }
  99 |         part failSafeWatchdog : FailSafeWatchdog;
 100 |         part officeInterface : OfficeInterface;
 101 | 
 102 |         // Connections (internal to the system)
 103 |         connect climateComputer.setpointStore.setpointOut to climateComputer.temperatureController.setpointIn;
 104 |         connect climateComputer.setpointStore.setpointOut to climateComputer.energyScreenController.setpointIn;
 105 |         connect climateComputer.temperatureController.ventDemandOut to climateComputer.ventController.temperatureDemandIn;
 106 |         connect climateComputer.ventController.ventStateOut to climateComputer.co2DosingController.ventStateIn;
 107 |         connect climateComputer.heartbeatOut to failSafeWatchdog.heartbeatIn;
 108 |         connect officeInterface.setpointOut to climateComputer.setpointStore.setpointIn;
 109 |         connect officeInterface.statusIn to climateComputer.setpointStore.setpointIn;
 110 |     }
 111 | 
 112 |     part greenhouseEnvironment : GreenhouseEnvironment;
 113 |     part greenhouseActuators : GreenhouseActuators;
 114 |     part grower : Grower;
 115 |     part greenhouseClimateSystem : GreenhouseClimateSystem;
 116 | 
 117 |     // ---------------- Requirements ----------------
 118 |     requirement <'R-001'> dayNightTemperatureSetpoint {
 119 |         doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
 120 |         subject setpointStoreSubject : SetpointStore;
 121 |     }
 122 | 
 123 |     requirement <'R-002'> roofVentHumidityOpening {
 124 |         doc /* The roof vents shall open when the humidity is too high. */
 125 |     }
 126 | 
 127 |     requirement <'R-003'> energyScreenNightClosure {
 128 |         doc /* The energy screen shall close at night to reduce heat loss. */
 129 |     }
 130 | 
 131 |     requirement <'CO2'> daylightCo2Dosing {
 132 |         doc /* CO2 shall be dosed during daylight when the vents are closed. */
 133 |     }
 134 | 
 135 |     requirement <'CO2-2'> growerSetpointChange {
 136 |         doc /* The grower shall be able to change setpoints from the office PC. */
 137 |     }
 138 | 
 139 |     requirement <'CO2-3'> minimiseEnergyUse {
 140 |         doc /* The system should use as little energy as possible. */
 141 |     }
 142 | 
 143 |     requirement <'R-007'> failSafeVentPosition {
 144 |         doc /* If the climate computer fails, the vents shall move to a safe position. */
 145 |     }
 146 | 
 147 |     requirement <'R-008'> clearUncluttered​Screens {
 148 |         doc /* The screens of the software should be clear and not overloaded. */
 149 |     }
 150 | 
 151 |     // ---------------- Satisfaction ----------------
 152 |     satisfy dayNightTemperatureSetpoint by greenhouseClimateSystem.climateComputer.temperatureController;
 153 |     satisfy dayNightTemperatureSetpoint by greenhouseClimateSystem.climateComputer.setpointStore;
 154 |     satisfy roofVentHumidityOpening by greenhouseClimateSystem.climateComputer.ventController;
 155 |     satisfy energyScreenNightClosure by greenhouseClimateSystem.climateComputer.energyScreenController;
 156 |     satisfy daylightCo2Dosing by greenhouseClimateSystem.climateComputer.co2DosingController;
 157 |     satisfy growerSetpointChange by greenhouseClimateSystem.officeInterface;
 158 |     satisfy minimiseEnergyUse by greenhouseClimateSystem.climateComputer;
 159 |     satisfy failSafeVentPosition by greenhouseClimateSystem.failSafeWatchdog;
 160 |     satisfy clearUncluttered​Screens by greenhouseClimateSystem.officeInterface;
 161 | 
 162 |     // ---------------- Verification ----------------
 163 |     verification setpointTrackingTest {
 164 |         subject testSubject : GreenhouseClimateSystem;
 165 |         objective {
 166 |             verify dayNightTemperatureSetpoint;
 167 |         }
 168 |     }
 169 | 
 170 |     verification humidityVentOpeningTest {
 171 |         subject testSubject : GreenhouseClimateSystem;
 172 |         objective {
 173 |             verify roofVentHumidityOpening;
 174 |         }
 175 |     }
 176 | 
 177 |     verification nightScreenClosureTest {
 178 |         subject testSubject : GreenhouseClimateSystem;
 179 |         objective {
 180 |             verify energyScreenNightClosure;
 181 |         }
 182 |     }
 183 | 
 184 |     verification daylightCo2DosingTest {
 185 |         subject testSubject : GreenhouseClimateSystem;
 186 |         objective {
 187 |             verify daylightCo2Dosing;
 188 |         }
 189 |     }
 190 | 
 191 |     verification officeSetpointDemonstration {
 192 |         subject testSubject : GreenhouseClimateSystem;
 193 |         objective {
 194 |             verify growerSetpointChange;
 195 |         }
 196 |     }
 197 | 
 198 |     verification energyUseAnalysis {
 199 |         subject testSubject : GreenhouseClimateSystem;
 200 |         objective {
 201 |             verify minimiseEnergyUse;
 202 |         }
 203 |     }
 204 | 
 205 |     verification computerFailureFaultInjectionTest {
 206 |         subject testSubject : GreenhouseClimateSystem;
 207 |         objective {
 208 |             verify failSafeVentPosition;
 209 |         }
 210 |     }
 211 | 
 212 |     verification screenUsabilityInspection {
 213 |         subject testSubject : GreenhouseClimateSystem;
 214 |         objective {
 215 |             verify clearUncluttered​Screens;
 216 |         }
 217 |     }
 218 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

