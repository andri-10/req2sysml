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
[ERROR unresolved_reference] line 85:61: Couldn't resolve reference to Element 'ms'.
[ERROR unresolved_reference] line 153:59: Couldn't resolve reference to Element 'ms'.

## Requirement IDs that MUST remain in the model
BESS-01, BESS-02, BESS-03, BESS-04, BESS-05, BESS-06, BESS-07, BESS-08, BESS-09

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ResidentialBatteryEnergyStorageSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def DcPower;
   8 |     item def AcPower;
   9 |     item def CellTelemetry;
  10 |     item def ContactorCommand;
  11 |     item def InverterCommand;
  12 |     item def MeterReading;
  13 |     item def EnergyFlowData;
  14 |     item def StateOfChargeData;
  15 | 
  16 |     // ---------------- Port definitions ----------------
  17 |     port def DcPowerPort {
  18 |         inout item dcPower : DcPower;
  19 |     }
  20 |     port def AcPowerPort {
  21 |         inout item acPower : AcPower;
  22 |     }
  23 |     port def BatteryTelemetryPort {
  24 |         inout item cellTelemetry : CellTelemetry;
  25 |     }
  26 |     port def ContactorControlPort {
  27 |         in item contactorCommand : ContactorCommand;
  28 |     }
  29 |     port def InverterCommandPort {
  30 |         in item inverterCommand : InverterCommand;
  31 |     }
  32 |     port def MeterReadingPort {
  33 |         out item meterReading : MeterReading;
  34 |     }
  35 |     port def AppLinkPort {
  36 |         inout item energyFlowData : EnergyFlowData;
  37 |         inout item stateOfChargeData : StateOfChargeData;
  38 |     }
  39 | 
  40 |     // ---------------- External part definitions ----------------
  41 |     part def PvArray {
  42 |         port pvPort : DcPowerPort;
  43 |     }
  44 |     part def PublicGrid {
  45 |         port gridPort : AcPowerPort;
  46 |     }
  47 |     part def EssentialLoadsCircuit {
  48 |         port supplyPort : AcPowerPort;
  49 |     }
  50 | 
  51 |     // ---------------- Component part definitions ----------------
  52 |     part def BatteryPack {
  53 |         port dcPort : DcPowerPort;
  54 |         port telemetryPort : BatteryTelemetryPort;
  55 |         port contactorPort : ContactorControlPort;
  56 |         attribute usableCapacity : Real = 10;
  57 |         attribute cycleLifeTarget : Integer = 6000;
  58 |         attribute minCapacityRetention : Real = 70;
  59 |     }
  60 | 
  61 |     part def BatteryManagementSystem {
  62 |         port packPort : BatteryTelemetryPort;
  63 |         port contactorPort : ContactorControlPort;
  64 |         attribute cellTempDisconnectLimit : Real = 60;
  65 |     }
  66 | 
  67 |     part def HybridInverter {
  68 |         port pvPort : DcPowerPort;
  69 |         port dcPort : DcPowerPort;
  70 |         port acGridPort : AcPowerPort;
  71 |         port acLoadPort : AcPowerPort;
  72 |         port commandPort : InverterCommandPort;
  73 |     }
  74 | 
  75 |     part def EnergyManagementController {
  76 |         port meterPort : MeterReadingPort;
  77 |         port inverterCommandPort : InverterCommandPort;
  78 |         port appPort : AppLinkPort;
  79 |     }
  80 | 
  81 |     part def BackupPowerSwitch {
  82 |         port gridPort : AcPowerPort;
  83 |         port inverterPort : AcPowerPort;
  84 |         port essentialLoadsPort : AcPowerPort;
  85 |         attribute switchOverTimeLimit : DurationValue = 20 [ms];
  86 |     }
  87 | 
  88 |     part def GridInterfaceUnit {
  89 |         port publicGridPort : AcPowerPort;
  90 |         port inverterPort : AcPowerPort;
  91 |         port switchPort : AcPowerPort;
  92 |         port meterPort : MeterReadingPort;
  93 |     }
  94 | 
  95 |     part def OwnerMonitoringApp {
  96 |         port appPort : AppLinkPort;
  97 |     }
  98 | 
  99 |     // ---------------- System part definition ----------------
 100 |     part def ResidentialBatteryEnergyStorageSystem {
 101 |         part batteryPack : BatteryPack;
 102 |         part batteryManagementSystem : BatteryManagementSystem;
 103 |         part hybridInverter : HybridInverter;
 104 |         part energyManagementController : EnergyManagementController;
 105 |         part backupPowerSwitch : BackupPowerSwitch;
 106 |         part gridInterfaceUnit : GridInterfaceUnit;
 107 |         part ownerMonitoringApp : OwnerMonitoringApp;
 108 | 
 109 |         connect hybridInverter.dcPort to batteryPack.dcPort;
 110 |         connect batteryManagementSystem.packPort to batteryPack.telemetryPort;
 111 |         connect batteryManagementSystem.contactorPort to batteryPack.contactorPort;
 112 |         connect energyManagementController.inverterCommandPort to hybridInverter.commandPort;
 113 |         connect gridInterfaceUnit.meterPort to energyManagementController.meterPort;
 114 |         connect gridInterfaceUnit.inverterPort to hybridInverter.acGridPort;
 115 |         connect gridInterfaceUnit.switchPort to backupPowerSwitch.gridPort;
 116 |         connect hybridInverter.acLoadPort to backupPowerSwitch.inverterPort;
 117 |         connect energyManagementController.appPort to ownerMonitoringApp.appPort;
 118 |     }
 119 | 
 120 |     // ---------------- Top-level usages ----------------
 121 |     part residentialBatteryEnergyStorageSystem : ResidentialBatteryEnergyStorageSystem;
 122 |     part pvArray : PvArray;
 123 |     part publicGrid : PublicGrid;
 124 |     part essentialLoadsCircuit : EssentialLoadsCircuit;
 125 | 
 126 |     // ---------------- Requirements ----------------
 127 |     requirement <'BESS-01'> pvSurplusCharging {
 128 |         doc /* The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
 129 |     }
 130 | 
 131 |     requirement <'BESS-02'> pvDeficitDischarge {
 132 |         doc /* The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient. */
 133 |     }
 134 | 
 135 |     requirement <'BESS-03'> backupPowerSupply {
 136 |         doc /* During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit. */
 137 |     }
 138 | 
 139 |     requirement <'BESS-04'> ownerEnergyFlowView {
 140 |         doc /* The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app. */
 141 |     }
 142 | 
 143 |     requirement <'BESS-05'> usableBatteryCapacity {
 144 |         doc /* The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh. */
 145 |         subject batteryPack : BatteryPack;
 146 |         attribute minUsableCapacity : Real = 10;
 147 |         require constraint { batteryPack.usableCapacity >= minUsableCapacity }
 148 |     }
 149 | 
 150 |     requirement <'BESS-06'> switchOverTime {
 151 |         doc /* The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms. */
 152 |         subject backupPowerSwitch : BackupPowerSwitch;
 153 |         attribute maxSwitchOverTime : DurationValue = 20 [ms];
 154 |         require constraint { backupPowerSwitch.switchOverTimeLimit < maxSwitchOverTime }
 155 |     }
 156 | 
 157 |     requirement <'BESS-07'> cellOverTemperatureDisconnect {
 158 |         doc /* The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 °C. */
 159 |         subject batteryManagementSystem : BatteryManagementSystem;
 160 |         attribute maxCellTemperature : Real = 60;
 161 |         require constraint { batteryManagementSystem.cellTempDisconnectLimit == maxCellTemperature }
 162 |     }
 163 | 
 164 |     requirement <'BESS-08'> batteryCycleLife {
 165 |         doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
 166 |         subject batteryPack : BatteryPack;
 167 |         attribute minRetention : Real = 70;
 168 |         attribute requiredCycles : Integer = 6000;
 169 |         require constraint { batteryPack.minCapacityRetention >= minRetention }
 170 |         require constraint { batteryPack.cycleLifeTarget == requiredCycles }
 171 |     }
 172 | 
 173 |     requirement <'BESS-09'> vdeArN4105Compliance {
 174 |         doc /* The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105. */
 175 |     }
 176 | 
 177 |     // ---------------- Satisfaction ----------------
 178 |     satisfy pvSurplusCharging by residentialBatteryEnergyStorageSystem.energyManagementController;
 179 |     satisfy pvDeficitDischarge by residentialBatteryEnergyStorageSystem.energyManagementController;
 180 |     satisfy backupPowerSupply by residentialBatteryEnergyStorageSystem.hybridInverter;
 181 |     satisfy ownerEnergyFlowView by residentialBatteryEnergyStorageSystem.ownerMonitoringApp;
 182 |     satisfy usableBatteryCapacity by residentialBatteryEnergyStorageSystem.batteryPack;
 183 |     satisfy switchOverTime by residentialBatteryEnergyStorageSystem.backupPowerSwitch;
 184 |     satisfy cellOverTemperatureDisconnect by residentialBatteryEnergyStorageSystem.batteryManagementSystem;
 185 |     satisfy batteryCycleLife by residentialBatteryEnergyStorageSystem.batteryPack;
 186 |     satisfy vdeArN4105Compliance by residentialBatteryEnergyStorageSystem.gridInterfaceUnit;
 187 | 
 188 |     // ---------------- Verification ----------------
 189 |     verification pvSurplusChargingTest {
 190 |         subject testSubject : ResidentialBatteryEnergyStorageSystem;
 191 |         objective {
 192 |             verify pvSurplusCharging;
 193 |         }
 194 |     }
 195 | 
 196 |     verification pvDeficitDischargeTest {
 197 |         subject testSubject : ResidentialBatteryEnergyStorageSystem;
 198 |         objective {
 199 |             verify pvDeficitDischarge;
 200 |         }
 201 |     }
 202 | 
 203 |     verification backupOperationTest {
 204 |         subject testSubject : ResidentialBatteryEnergyStorageSystem;
 205 |         objective {
 206 |             verify backupPowerSupply;
 207 |         }
 208 |     }
 209 | 
 210 |     verification appDataInspection {
 211 |         subject testSubject : ResidentialBatteryEnergyStorageSystem;
 212 |         objective {
 213 |             verify ownerEnergyFlowView;
 214 |         }
 215 |     }
 216 | 
 217 |     verification usableCapacityTest {
 218 |         subject testSubject : BatteryPack;
 219 |         objective {
 220 |             verify usableBatteryCapacity;
 221 |         }
 222 |     }
 223 | 
 224 |     verification switchOverTimingTest {
 225 |         subject testSubject : BackupPowerSwitch;
 226 |         objective {
 227 |             verify switchOverTime;
 228 |         }
 229 |     }
 230 | 
 231 |     verification overTemperatureDisconnectTest {
 232 |         subject testSubject : BatteryManagementSystem;
 233 |         objective {
 234 |             verify cellOverTemperatureDisconnect;
 235 |         }
 236 |     }
 237 | 
 238 |     verification cycleLifeAnalysis {
 239 |         subject testSubject : BatteryPack;
 240 |         objective {
 241 |             verify batteryCycleLife;
 242 |         }
 243 |     }
 244 | 
 245 |     verification vdeComplianceInspection {
 246 |         subject testSubject : GridInterfaceUnit;
 247 |         objective {
 248 |             verify vdeArN4105Compliance;
 249 |         }
 250 |     }
 251 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

