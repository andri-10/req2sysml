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
[ERROR syntax] line 18:20: no viable alternative at input 'frame'
[ERROR syntax] line 21:20: no viable alternative at input 'frame'

## Requirement IDs that MUST remain in the model
LK-1, LK-2, LK-3, LK-4, LK-5, LK-6, LK-7, LK-8

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartLockSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def NfcFrame;
   8 |     item def BleFrame;
   9 |     item def CredentialPresentation;
  10 |     item def AccessRightsUpdate;
  11 |     item def ActuationCommand;
  12 |     item def AccessLogRecord;
  13 |     item def ElectricalPower;
  14 |     item def MechanicalRelease;
  15 | 
  16 |     // ---------------- Port definitions ----------------
  17 |     port def NfcRfPort {
  18 |         inout item frame : NfcFrame;
  19 |     }
  20 |     port def BlePort {
  21 |         inout item frame : BleFrame;
  22 |     }
  23 |     port def CredentialPort {
  24 |         out item presentation : CredentialPresentation;
  25 |     }
  26 |     port def RightsPort {
  27 |         out item update : AccessRightsUpdate;
  28 |     }
  29 |     port def ActuationPort {
  30 |         out item command : ActuationCommand;
  31 |     }
  32 |     port def LogPort {
  33 |         out item record : AccessLogRecord;
  34 |     }
  35 |     port def PowerPort {
  36 |         out item power : ElectricalPower;
  37 |     }
  38 |     port def MechanicalPort {
  39 |         out item release : MechanicalRelease;
  40 |     }
  41 |     port def BackhaulPort {
  42 |         inout item logRecord : AccessLogRecord;
  43 |         inout item rightsUpdate : AccessRightsUpdate;
  44 |     }
  45 | 
  46 |     // ---------------- Interface definitions ----------------
  47 |     interface def NfcInterface {
  48 |         end badgeEnd : NfcRfPort;
  49 |         end readerEnd : NfcRfPort;
  50 |     }
  51 |     interface def BleInterface {
  52 |         end endA : BlePort;
  53 |         end endB : BlePort;
  54 |     }
  55 |     interface def CredentialInterface {
  56 |         end producerEnd : CredentialPort;
  57 |         end consumerEnd : ~CredentialPort;
  58 |     }
  59 |     interface def RightsInterface {
  60 |         end producerEnd : RightsPort;
  61 |         end consumerEnd : ~RightsPort;
  62 |     }
  63 |     interface def ActuationInterface {
  64 |         end producerEnd : ActuationPort;
  65 |         end consumerEnd : ~ActuationPort;
  66 |     }
  67 |     interface def LogInterface {
  68 |         end producerEnd : LogPort;
  69 |         end consumerEnd : ~LogPort;
  70 |     }
  71 |     interface def PowerInterface {
  72 |         end supplyEnd : PowerPort;
  73 |         end loadEnd : ~PowerPort;
  74 |     }
  75 |     interface def MechanicalInterface {
  76 |         end producerEnd : MechanicalPort;
  77 |         end consumerEnd : ~MechanicalPort;
  78 |     }
  79 |     interface def BackhaulInterface {
  80 |         end gatewayEnd : BackhaulPort;
  81 |         end cloudEnd : BackhaulPort;
  82 |     }
  83 | 
  84 |     // ---------------- Part definitions ----------------
  85 |     part def NfcReader {
  86 |         port rf : NfcRfPort;
  87 |         port credentialOut : CredentialPort;
  88 |         port powerIn : ~PowerPort;
  89 |     }
  90 |     part def BleRadio {
  91 |         port air : BlePort;
  92 |         port commandOut : CredentialPort;
  93 |         port rightsOut : RightsPort;
  94 |         port uploadIn : ~LogPort;
  95 |         port gatewayLink : BlePort;
  96 |         port powerIn : ~PowerPort;
  97 |     }
  98 |     part def AccessController {
  99 |         port nfcIn : ~CredentialPort;
 100 |         port bleIn : ~CredentialPort;
 101 |         port rightsIn : ~RightsPort;
 102 |         port actuationOut : ActuationPort;
 103 |         port logOut : LogPort;
 104 |         port powerIn : ~PowerPort;
 105 |         attribute relockDelay : DurationValue = 5 [s];
 106 |         attribute maxRightsPropagationTime : DurationValue = 60 [s];
 107 |     }
 108 |     part def AccessLogger {
 109 |         port eventIn : ~LogPort;
 110 |         port uploadOut : LogPort;
 111 |     }
 112 |     part def LockActuator {
 113 |         port cmdIn : ~ActuationPort;
 114 |         port mechIn : ~MechanicalPort;
 115 |         port powerIn : ~PowerPort;
 116 |     }
 117 |     part def InsideRelease {
 118 |         port mechOut : MechanicalPort;
 119 |     }
 120 |     part def Battery {
 121 |         port powerOut : PowerPort;
 122 |         attribute minOpeningsPerCharge : Integer = 40000;
 123 |     }
 124 |     part def LockUnit {
 125 |         part nfcReader : NfcReader;
 126 |         part bleRadio : BleRadio;
 127 |         part accessController : AccessController;
 128 |         part accessLogger : AccessLogger;
 129 |         part lockActuator : LockActuator;
 130 |         part insideRelease : InsideRelease;
 131 |         part battery : Battery;
 132 | 
 133 |         interface readerToController : CredentialInterface connect
 134 |             producerEnd ::> nfcReader.credentialOut to consumerEnd ::> accessController.nfcIn;
 135 |         interface radioToController : CredentialInterface connect
 136 |             producerEnd ::> bleRadio.commandOut to consumerEnd ::> accessController.bleIn;
 137 |         interface radioRightsToController : RightsInterface connect
 138 |             producerEnd ::> bleRadio.rightsOut to consumerEnd ::> accessController.rightsIn;
 139 |         interface controllerToActuator : ActuationInterface connect
 140 |             producerEnd ::> accessController.actuationOut to consumerEnd ::> lockActuator.cmdIn;
 141 |         interface controllerToLogger : LogInterface connect
 142 |             producerEnd ::> accessController.logOut to consumerEnd ::> accessLogger.eventIn;
 143 |         interface loggerToRadio : LogInterface connect
 144 |             producerEnd ::> accessLogger.uploadOut to consumerEnd ::> bleRadio.uploadIn;
 145 |         interface insideReleaseToActuator : MechanicalInterface connect
 146 |             producerEnd ::> insideRelease.mechOut to consumerEnd ::> lockActuator.mechIn;
 147 |         interface batteryToReader : PowerInterface connect
 148 |             supplyEnd ::> battery.powerOut to loadEnd ::> nfcReader.powerIn;
 149 |         interface batteryToRadio : PowerInterface connect
 150 |             supplyEnd ::> battery.powerOut to loadEnd ::> bleRadio.powerIn;
 151 |         interface batteryToController : PowerInterface connect
 152 |             supplyEnd ::> battery.powerOut to loadEnd ::> accessController.powerIn;
 153 |         interface batteryToActuator : PowerInterface connect
 154 |             supplyEnd ::> battery.powerOut to loadEnd ::> lockActuator.powerIn;
 155 |     }
 156 |     part def Gateway {
 157 |         port lockLink : BlePort;
 158 |         port cloudLink : BackhaulPort;
 159 |     }
 160 |     part def CloudService {
 161 |         port gatewayLink : BackhaulPort;
 162 |     }
 163 |     part def NfcBadge {
 164 |         port rf : NfcRfPort;
 165 |     }
 166 |     part def Smartphone {
 167 |         port ble : BlePort;
 168 |     }
 169 | 
 170 |     part def SmartLockSystem {
 171 |         part lockUnit : LockUnit;
 172 |         part gateway : Gateway;
 173 |         // External actors
 174 |         part cloudService : CloudService;
 175 |         part nfcBadge : NfcBadge;
 176 |         part smartphone : Smartphone;
 177 | 
 178 |         interface badgeToReader : NfcInterface connect
 179 |             badgeEnd ::> nfcBadge.rf to readerEnd ::> lockUnit.nfcReader.rf;
 180 |         interface phoneToRadio : BleInterface connect
 181 |             endA ::> smartphone.ble to endB ::> lockUnit.bleRadio.air;
 182 |         interface radioToGateway : BleInterface connect
 183 |             endA ::> lockUnit.bleRadio.gatewayLink to endB ::> gateway.lockLink;
 184 |         interface gatewayToCloud : BackhaulInterface connect
 185 |             gatewayEnd ::> gateway.cloudLink to cloudEnd ::> cloudService.gatewayLink;
 186 |     }
 187 | 
 188 |     part smartLockSystem : SmartLockSystem;
 189 | 
 190 |     // ---------------- Requirements ----------------
 191 |     requirement <'LK-1'> nfcBadgeOpen {
 192 |         doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
 193 |     }
 194 | 
 195 |     requirement <'LK-2'> bleSmartphoneOpen {
 196 |         doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
 197 |     }
 198 | 
 199 |     requirement <'LK-3'> automaticRelock {
 200 |         doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
 201 |         subject controller : AccessController;
 202 |         attribute requiredRelockDelay : DurationValue = 5 [s];
 203 |         require constraint { controller.relockDelay == requiredRelockDelay }
 204 |     }
 205 | 
 206 |     requirement <'LK-4'> accessAttemptLogging {
 207 |         doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
 208 |     }
 209 | 
 210 |     requirement <'LK-5'> rightsPropagation {
 211 |         doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
 212 |         subject controller : AccessController;
 213 |         attribute maxPropagationTime : DurationValue = 60 [s];
 214 |         require constraint { controller.maxRightsPropagationTime <= maxPropagationTime }
 215 |     }
 216 | 
 217 |     requirement <'LK-6'> batteryLife {
 218 |         doc /* LK-6: The battery shall last for at least 40,000 openings. */
 219 |         subject lockBattery : Battery;
 220 |         attribute requiredOpenings : Integer = 40000;
 221 |         require constraint { lockBattery.minOpeningsPerCharge >= requiredOpenings }
 222 |     }
 223 | 
 224 |     requirement <'LK-7'> insideOpenAlways {
 225 |         doc /* LK-7: The door shall always be openable from the inside without a credential. */
 226 |     }
 227 | 
 228 |     requirement <'LK-8'> credentialProtection {
 229 |         doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
 230 |     }
 231 | 
 232 |     // ---------------- Satisfaction ----------------
 233 |     satisfy nfcBadgeOpen by smartLockSystem.lockUnit.nfcReader;
 234 |     satisfy nfcBadgeOpen by smartLockSystem.lockUnit.accessController;
 235 | 
 236 |     satisfy bleSmartphoneOpen by smartLockSystem.lockUnit.bleRadio;
 237 |     satisfy bleSmartphoneOpen by smartLockSystem.lockUnit.accessController;
 238 | 
 239 |     satisfy automaticRelock by smartLockSystem.lockUnit.accessController;
 240 | 
 241 |     satisfy accessAttemptLogging by smartLockSystem.lockUnit.accessLogger;
 242 |     satisfy accessAttemptLogging by smartLockSystem.gateway;
 243 | 
 244 |     satisfy rightsPropagation by smartLockSystem.gateway;
 245 |     satisfy rightsPropagation by smartLockSystem.lockUnit.accessController;
 246 | 
 247 |     satisfy batteryLife by smartLockSystem.lockUnit.battery;
 248 | 
 249 |     satisfy insideOpenAlways by smartLockSystem.lockUnit.insideRelease;
 250 | 
 251 |     satisfy credentialProtection by smartLockSystem.lockUnit.accessController;
 252 | 
 253 |     // ---------------- Verification ----------------
 254 |     verification nfcOpenTest {
 255 |         subject testSubject : SmartLockSystem;
 256 |         objective {
 257 |             verify nfcBadgeOpen;
 258 |         }
 259 |     }
 260 | 
 261 |     verification bleOpenTest {
 262 |         subject testSubject : SmartLockSystem;
 263 |         objective {
 264 |             verify bleSmartphoneOpen;
 265 |         }
 266 |     }
 267 | 
 268 |     verification relockTimingTest {
 269 |         subject testSubject : SmartLockSystem;
 270 |         objective {
 271 |             verify automaticRelock;
 272 |         }
 273 |     }
 274 | 
 275 |     verification accessLogUploadTest {
 276 |         subject testSubject : SmartLockSystem;
 277 |         objective {
 278 |             verify accessAttemptLogging;
 279 |         }
 280 |     }
 281 | 
 282 |     verification rightsPropagationTest {
 283 |         subject testSubject : SmartLockSystem;
 284 |         objective {
 285 |             verify rightsPropagation;
 286 |         }
 287 |     }
 288 | 
 289 |     verification batteryLifeAnalysis {
 290 |         subject testSubject : SmartLockSystem;
 291 |         objective {
 292 |             verify batteryLife;
 293 |         }
 294 |     }
 295 | 
 296 |     verification insideReleaseDemonstration {
 297 |         subject testSubject : SmartLockSystem;
 298 |         objective {
 299 |             verify insideOpenAlways;
 300 |         }
 301 |     }
 302 | 
 303 |     verification securityAnalysisAndPenTest {
 304 |         subject testSubject : SmartLockSystem;
 305 |         objective {
 306 |             verify credentialProtection;
 307 |         }
 308 |     }
 309 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

