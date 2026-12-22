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
[ERROR syntax] line 44:20: no viable alternative at input 'view'
[ERROR unresolved_reference] line 66:56: Couldn't resolve reference to Element 'a'.
[ERROR unresolved_reference] line 167:55: Couldn't resolve reference to Element 'a'.
[ERROR semantic] line 44:20: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 44:20: A view must be typed by one view definition.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package IrrigationSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def MoistureReading;
   8 |     item def FlowReading;
   9 |     item def RainForecast;
  10 |     item def ValveCommand;
  11 |     item def PumpCommand;
  12 |     item def WaterVolumeRecord;
  13 |     item def AlarmSignal;
  14 |     item def DashboardView;
  15 | 
  16 |     // ---------------- Ports ----------------
  17 |     port def MoistureReadingPort {
  18 |         out item reading : MoistureReading;
  19 |     }
  20 |     port def FlowReadingPort {
  21 |         out item reading : FlowReading;
  22 |     }
  23 |     port def ForecastPort {
  24 |         out item forecast : RainForecast;
  25 |     }
  26 |     port def ValveCommandPort {
  27 |         out item command : ValveCommand;
  28 |     }
  29 |     port def PumpCommandPort {
  30 |         out item command : PumpCommand;
  31 |     }
  32 |     port def VolumeRecordPort {
  33 |         out item record : WaterVolumeRecord;
  34 |     }
  35 |     port def AlarmPort {
  36 |         out item alarm : AlarmSignal;
  37 |     }
  38 |     port def DashboardDataPort {
  39 |         out item data : MoistureReading;
  40 |         out item alarmData : AlarmSignal;
  41 |         out item volumeData : WaterVolumeRecord;
  42 |     }
  43 |     port def FarmerInteractionPort {
  44 |         inout item view : DashboardView;
  45 |     }
  46 | 
  47 |     // ---------------- Part definitions ----------------
  48 |     part def IrrigationController {
  49 |         port moistureIn : ~MoistureReadingPort;
  50 |         port flowIn : ~FlowReadingPort;
  51 |         port forecastIn : ~ForecastPort;
  52 |         port valveOut : ValveCommandPort;
  53 |         port pumpOut : PumpCommandPort;
  54 |         port volumeOut : VolumeRecordPort;
  55 |         port alarmOut : AlarmPort;
  56 |         port dashboardOut : DashboardDataPort;
  57 | 
  58 |         attribute moistureThreshold : Real;
  59 |         attribute rainForecastLimit : Real = 5;
  60 |         attribute forecastLookAhead : DurationValue = 24 [h];
  61 |     }
  62 | 
  63 |     part def SoilMoistureSensorNode {
  64 |         port moistureOut : MoistureReadingPort;
  65 | 
  66 |         attribute batteryLifetime : DurationValue = 2 [a];
  67 |     }
  68 | 
  69 |     part def ZoneValve {
  70 |         port valveIn : ~ValveCommandPort;
  71 |     }
  72 | 
  73 |     part def PumpUnit {
  74 |         port pumpIn : ~PumpCommandPort;
  75 |     }
  76 | 
  77 |     part def FlowMeter {
  78 |         port flowOut : FlowReadingPort;
  79 |     }
  80 | 
  81 |     part def WaterUsageLogger {
  82 |         port volumeIn : ~VolumeRecordPort;
  83 |         port dashboardOut : DashboardDataPort;
  84 |     }
  85 | 
  86 |     part def AlarmIndicator {
  87 |         port alarmIn : ~AlarmPort;
  88 |     }
  89 | 
  90 |     part def FarmerDashboard {
  91 |         port controllerDataIn : ~DashboardDataPort;
  92 |         port loggerDataIn : ~DashboardDataPort;
  93 |         port farmerPort : FarmerInteractionPort;
  94 |     }
  95 | 
  96 |     part def Farmer {
  97 |         port dashboardPort : FarmerInteractionPort;
  98 |     }
  99 | 
 100 |     part def WeatherForecastProvider {
 101 |         port forecastOut : ForecastPort;
 102 |     }
 103 | 
 104 |     // ---------------- System ----------------
 105 |     part def IrrigationSystem {
 106 |         part irrigationController : IrrigationController;
 107 |         part soilMoistureSensorNode : SoilMoistureSensorNode [1..*];
 108 |         part zoneValve : ZoneValve [1..*];
 109 |         part pumpUnit : PumpUnit;
 110 |         part flowMeter : FlowMeter;
 111 |         part waterUsageLogger : WaterUsageLogger;
 112 |         part alarmIndicator : AlarmIndicator;
 113 |         part farmerDashboard : FarmerDashboard;
 114 | 
 115 |         connect soilMoistureSensorNode.moistureOut to irrigationController.moistureIn;
 116 |         connect weatherForecastProvider.forecastOut to irrigationController.forecastIn;
 117 |         connect flowMeter.flowOut to irrigationController.flowIn;
 118 |         connect irrigationController.valveOut to zoneValve.valveIn;
 119 |         connect irrigationController.pumpOut to pumpUnit.pumpIn;
 120 |         connect irrigationController.volumeOut to waterUsageLogger.volumeIn;
 121 |         connect irrigationController.alarmOut to alarmIndicator.alarmIn;
 122 |         connect irrigationController.dashboardOut to farmerDashboard.controllerDataIn;
 123 |         connect waterUsageLogger.dashboardOut to farmerDashboard.loggerDataIn;
 124 |     }
 125 | 
 126 |     part irrigationSystem : IrrigationSystem;
 127 |     part farmer : Farmer;
 128 |     part weatherForecastProvider : WeatherForecastProvider;
 129 | 
 130 |     // ---------------- Requirements ----------------
 131 |     requirement <'R-001'> measureSoilMoisture {
 132 |         doc /* The system shall measure the soil moisture in each zone. */
 133 |     }
 134 | 
 135 |     requirement <'R-002'> openZoneValveOnDryZone {
 136 |         doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
 137 |     }
 138 | 
 139 |     requirement <'R-003'> skipIrrigationOnForecastRain {
 140 |         doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
 141 |         subject controller : IrrigationController;
 142 |         attribute forecastRainfall : Real = 5;
 143 |         attribute lookAhead : DurationValue = 24 [h];
 144 |         require constraint { controller.rainForecastLimit >= forecastRainfall }
 145 |         require constraint { controller.forecastLookAhead == lookAhead }
 146 |     }
 147 | 
 148 |     requirement <'R-004'> runPumpOnlyWhenValveOpen {
 149 |         doc /* The pump shall only run while at least one zone valve is open. */
 150 |     }
 151 | 
 152 |     requirement <'R-005'> recordWaterVolumePerZonePerDay {
 153 |         doc /* The system shall record the water volume used per zone and per day. */
 154 |     }
 155 | 
 156 |     requirement <'R-006'> farmerViewsDashboard {
 157 |         doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
 158 |     }
 159 | 
 160 |     requirement <'R-007'> stopPumpOnBurstPipe {
 161 |         doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
 162 |     }
 163 | 
 164 |     requirement <'R-008'> sensorNodeBatteryLife {
 165 |         doc /* Sensor nodes shall operate for at least two years on one battery set. */
 166 |         subject sensorNode : SoilMoistureSensorNode;
 167 |         attribute minBatteryLife : DurationValue = 2 [a];
 168 |         require constraint { sensorNode.batteryLifetime >= minBatteryLife }
 169 |     }
 170 | 
 171 |     requirement <'R-009'> dashboardSimplicity {
 172 |         doc /* The dashboard should be simple enough for farmers with little computer experience. */
 173 |     }
 174 | 
 175 |     // ---------------- Satisfaction ----------------
 176 |     satisfy measureSoilMoisture by irrigationSystem.soilMoistureSensorNode;
 177 | 
 178 |     satisfy openZoneValveOnDryZone by irrigationSystem.irrigationController;
 179 |     satisfy openZoneValveOnDryZone by irrigationSystem.zoneValve;
 180 | 
 181 |     satisfy skipIrrigationOnForecastRain by irrigationSystem.irrigationController;
 182 | 
 183 |     satisfy runPumpOnlyWhenValveOpen by irrigationSystem.irrigationController;
 184 |     satisfy runPumpOnlyWhenValveOpen by irrigationSystem.pumpUnit;
 185 | 
 186 |     satisfy recordWaterVolumePerZonePerDay by irrigationSystem.waterUsageLogger;
 187 |     satisfy recordWaterVolumePerZonePerDay by irrigationSystem.flowMeter;
 188 | 
 189 |     satisfy farmerViewsDashboard by irrigationSystem.farmerDashboard;
 190 | 
 191 |     satisfy stopPumpOnBurstPipe by irrigationSystem.irrigationController;
 192 |     satisfy stopPumpOnBurstPipe by irrigationSystem.flowMeter;
 193 |     satisfy stopPumpOnBurstPipe by irrigationSystem.pumpUnit;
 194 |     satisfy stopPumpOnBurstPipe by irrigationSystem.alarmIndicator;
 195 | 
 196 |     satisfy sensorNodeBatteryLife by irrigationSystem.soilMoistureSensorNode;
 197 | 
 198 |     satisfy dashboardSimplicity by irrigationSystem.farmerDashboard;
 199 | 
 200 |     // ---------------- Verification ----------------
 201 |     verification moistureMeasurementTest {
 202 |         subject testSubject : IrrigationSystem;
 203 |         objective {
 204 |             verify measureSoilMoisture;
 205 |         }
 206 |     }
 207 | 
 208 |     verification valveOpenThresholdTest {
 209 |         subject testSubject : IrrigationSystem;
 210 |         objective {
 211 |             verify openZoneValveOnDryZone;
 212 |         }
 213 |     }
 214 | 
 215 |     verification forecastSkipTest {
 216 |         subject testSubject : IrrigationSystem;
 217 |         objective {
 218 |             verify skipIrrigationOnForecastRain;
 219 |         }
 220 |     }
 221 | 
 222 |     verification pumpInterlockTest {
 223 |         subject testSubject : IrrigationSystem;
 224 |         objective {
 225 |             verify runPumpOnlyWhenValveOpen;
 226 |         }
 227 |     }
 228 | 
 229 |     verification waterVolumeLoggingTest {
 230 |         subject testSubject : IrrigationSystem;
 231 |         objective {
 232 |             verify recordWaterVolumePerZonePerDay;
 233 |         }
 234 |     }
 235 | 
 236 |     verification dashboardViewDemo {
 237 |         subject testSubject : IrrigationSystem;
 238 |         objective {
 239 |             verify farmerViewsDashboard;
 240 |         }
 241 |     }
 242 | 
 243 |     verification burstPipeResponseTest {
 244 |         subject testSubject : IrrigationSystem;
 245 |         objective {
 246 |             verify stopPumpOnBurstPipe;
 247 |         }
 248 |     }
 249 | 
 250 |     verification batteryLifeAnalysis {
 251 |         subject testSubject : SoilMoistureSensorNode;
 252 |         objective {
 253 |             verify sensorNodeBatteryLife;
 254 |         }
 255 |     }
 256 | 
 257 |     verification dashboardUsabilityDemo {
 258 |         subject testSubject : IrrigationSystem;
 259 |         objective {
 260 |             verify dashboardSimplicity;
 261 |         }
 262 |     }
 263 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

