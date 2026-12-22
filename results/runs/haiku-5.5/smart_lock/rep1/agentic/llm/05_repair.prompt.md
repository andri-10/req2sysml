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
[ERROR syntax] line 155:9: no viable alternative at input 'require'
[ERROR syntax] line 155:30: no viable alternative at input '='
[ERROR syntax] line 155:44: no viable alternative at input '.'
[ERROR syntax] line 155:76: no viable alternative at input '}'
[ERROR syntax] line 156:5: missing EOF at '}'
[ERROR unresolved_reference] line 155:59: Couldn't resolve reference to Element 'relockDelayLimit'.

## Requirement IDs that MUST remain in the model
LK-1, LK-2, LK-3, LK-4, LK-5, LK-6, LK-7, LK-8

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartDoorLockModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def Credential;
   8 |     item def UnlockCommand;
   9 |     item def AccessRights;
  10 |     item def CloudUpdate;
  11 |     item def AccessDecision;
  12 |     item def AccessRecord;
  13 |     item def ActuatorCommand;
  14 |     item def Energy;
  15 | 
  16 |     // ---------------- Ports ----------------
  17 |     port def NfcRadioPort {
  18 |         out item credential : Credential;
  19 |     }
  20 |     port def BleRadioPort {
  21 |         out item command : UnlockCommand;
  22 |     }
  23 |     port def CredentialPort {
  24 |         out item credential : Credential;
  25 |     }
  26 |     port def CommandPort {
  27 |         out item command : UnlockCommand;
  28 |     }
  29 |     port def RightsPort {
  30 |         out item rights : AccessRights;
  31 |     }
  32 |     port def AccessDecisionPort {
  33 |         out item decision : AccessDecision;
  34 |     }
  35 |     port def RecordPort {
  36 |         out item record : AccessRecord;
  37 |     }
  38 |     port def ActuatorPort {
  39 |         out item actuatorCommand : ActuatorCommand;
  40 |     }
  41 |     port def PowerPort {
  42 |         out item energy : Energy;
  43 |     }
  44 |     port def GatewayPort {
  45 |         inout item cloudUpdate : CloudUpdate;
  46 |         inout item accessRecord : AccessRecord;
  47 |     }
  48 | 
  49 |     // ---------------- Components ----------------
  50 |     part def NfcReader {
  51 |         port radioIn : NfcRadioPort;
  52 |         port credentialOut : CredentialPort;
  53 |     }
  54 | 
  55 |     part def BleInterface {
  56 |         port radioIn : BleRadioPort;
  57 |         port commandOut : CommandPort;
  58 |     }
  59 | 
  60 |     part def CredentialVerifier {
  61 |         port nfcIn : ~CredentialPort;
  62 |         port bleIn : ~CommandPort;
  63 |         port rightsIn : ~RightsPort;
  64 |         port decisionOut : AccessDecisionPort;
  65 |         port attemptOut : RecordPort;
  66 |     }
  67 | 
  68 |     part def AccessRightsStore {
  69 |         attribute propagationLimit : DurationValue = 1 [min];
  70 |         port updateIn : ~RightsPort;
  71 |         port rightsOut : RightsPort;
  72 |     }
  73 | 
  74 |     part def LockController {
  75 |         attribute relockDelay : DurationValue = 5 [s];
  76 |         port decisionIn : ~AccessDecisionPort;
  77 |         port actuatorOut : ActuatorPort;
  78 |     }
  79 | 
  80 |     part def LockActuator {
  81 |         port commandIn : ~ActuatorPort;
  82 |         port powerIn : ~PowerPort;
  83 |     }
  84 | 
  85 |     part def AccessLogger {
  86 |         port attemptIn : ~RecordPort;
  87 |         port recordOut : RecordPort;
  88 |     }
  89 | 
  90 |     part def GatewayLink {
  91 |         port recordIn : ~RecordPort;
  92 |         port rightsOut : RightsPort;
  93 |         port cloudPort : GatewayPort;
  94 |     }
  95 | 
  96 |     part def BatteryPack {
  97 |         attribute openingCapacity : Real = 40000;
  98 |         port powerOut : PowerPort;
  99 |     }
 100 | 
 101 |     part def NfcBadge {
 102 |         port radioOut : NfcRadioPort;
 103 |     }
 104 | 
 105 |     part def Smartphone {
 106 |         port radioOut : BleRadioPort;
 107 |     }
 108 | 
 109 |     part def CloudService {
 110 |         port link : GatewayPort;
 111 |     }
 112 | 
 113 |     part def SmartDoorLock {
 114 |         part nfcReader : NfcReader;
 115 |         part bleInterface : BleInterface;
 116 |         part credentialVerifier : CredentialVerifier;
 117 |         part accessRightsStore : AccessRightsStore;
 118 |         part lockController : LockController;
 119 |         part lockActuator : LockActuator;
 120 |         part accessLogger : AccessLogger;
 121 |         part gatewayLink : GatewayLink;
 122 |         part batteryPack : BatteryPack;
 123 | 
 124 |         connect nfcReader.credentialOut to credentialVerifier.nfcIn;
 125 |         connect bleInterface.commandOut to credentialVerifier.bleIn;
 126 |         connect accessRightsStore.rightsOut to credentialVerifier.rightsIn;
 127 |         connect gatewayLink.rightsOut to accessRightsStore.updateIn;
 128 |         connect credentialVerifier.decisionOut to lockController.decisionIn;
 129 |         connect lockController.actuatorOut to lockActuator.commandIn;
 130 |         connect credentialVerifier.attemptOut to accessLogger.attemptIn;
 131 |         connect accessLogger.recordOut to gatewayLink.recordIn;
 132 |         connect batteryPack.powerOut to lockActuator.powerIn;
 133 |     }
 134 | 
 135 |     // ---------------- Top-level usages ----------------
 136 |     part smartDoorLock : SmartDoorLock;
 137 | 
 138 |     part nfcBadge : NfcBadge;
 139 |     part smartphone : Smartphone;
 140 |     part cloudService : CloudService;
 141 | 
 142 |     // ---------------- Requirements ----------------
 143 |     requirement <'LK-1'> nfcUnlock {
 144 |         doc /* The lock shall open when an authorised NFC badge is presented. */
 145 |     }
 146 | 
 147 |     requirement <'LK-2'> bleUnlock {
 148 |         doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
 149 |     }
 150 | 
 151 |     requirement <'LK-3'> autoRelock {
 152 |         doc /* The lock shall relock automatically 5 seconds after opening. */
 153 |         subject lockController : LockController;
 154 |         attribute relockDelayLimit : DurationValue = 5 [s];
 155 |         require constraint { lockController.relockDelay = relockDelayLimit }
 156 |     }
 157 | 
 158 |     requirement <'LK-4'> accessLogging {
 159 |         doc /* The lock shall record every access attempt and upload the record via the gateway. */
 160 |     }
 161 | 
 162 |     requirement <'LK-5'> rightsPropagationLatency {
 163 |         doc /* The lock shall apply updated access rights within 1 minute of a change in the cloud service. */
 164 |         subject accessRightsStore : AccessRightsStore;
 165 |         attribute maxPropagationTime : DurationValue = 1 [min];
 166 |         require constraint { accessRightsStore.propagationLimit <= maxPropagationTime }
 167 |     }
 168 | 
 169 |     requirement <'LK-6'> batteryOpenings {
 170 |         doc /* The battery shall support at least 40,000 openings. */
 171 |         subject batteryPack : BatteryPack;
 172 |         attribute minOpenings : Real = 40000;
 173 |         require constraint { batteryPack.openingCapacity >= minOpenings }
 174 |     }
 175 | 
 176 |     requirement <'LK-7'> insideRelease {
 177 |         doc /* The lock shall keep the door openable from the inside without a credential at all times. */
 178 |     }
 179 | 
 180 |     requirement <'LK-8'> credentialProtection {
 181 |         doc /* The lock shall protect credentials against cloning and replay attacks. */
 182 |     }
 183 | 
 184 |     // ---------------- Satisfaction ----------------
 185 |     satisfy nfcUnlock by smartDoorLock.nfcReader;
 186 |     satisfy nfcUnlock by smartDoorLock.credentialVerifier;
 187 |     satisfy nfcUnlock by smartDoorLock.lockController;
 188 | 
 189 |     satisfy bleUnlock by smartDoorLock.bleInterface;
 190 |     satisfy bleUnlock by smartDoorLock.credentialVerifier;
 191 |     satisfy bleUnlock by smartDoorLock.lockController;
 192 | 
 193 |     satisfy autoRelock by smartDoorLock.lockController;
 194 | 
 195 |     satisfy accessLogging by smartDoorLock.accessLogger;
 196 |     satisfy accessLogging by smartDoorLock.gatewayLink;
 197 | 
 198 |     satisfy rightsPropagationLatency by smartDoorLock.accessRightsStore;
 199 |     satisfy rightsPropagationLatency by smartDoorLock.gatewayLink;
 200 | 
 201 |     satisfy batteryOpenings by smartDoorLock.batteryPack;
 202 | 
 203 |     satisfy insideRelease by smartDoorLock.lockActuator;
 204 | 
 205 |     satisfy credentialProtection by smartDoorLock.credentialVerifier;
 206 | 
 207 |     // ---------------- Verification ----------------
 208 |     verification verifyNfcUnlock {
 209 |         subject testSubject : SmartDoorLock;
 210 |         objective {
 211 |             verify nfcUnlock;
 212 |         }
 213 |     }
 214 | 
 215 |     verification verifyBleUnlock {
 216 |         subject testSubject : SmartDoorLock;
 217 |         objective {
 218 |             verify bleUnlock;
 219 |         }
 220 |     }
 221 | 
 222 |     verification verifyRelockDelay {
 223 |         subject testSubject : SmartDoorLock;
 224 |         objective {
 225 |             verify autoRelock;
 226 |         }
 227 |     }
 228 | 
 229 |     verification verifyAccessLogging {
 230 |         subject testSubject : SmartDoorLock;
 231 |         objective {
 232 |             verify accessLogging;
 233 |         }
 234 |     }
 235 | 
 236 |     verification verifyRightsLatency {
 237 |         subject testSubject : SmartDoorLock;
 238 |         objective {
 239 |             verify rightsPropagationLatency;
 240 |         }
 241 |     }
 242 | 
 243 |     verification verifyBatteryCycles {
 244 |         subject testSubject : SmartDoorLock;
 245 |         objective {
 246 |             verify batteryOpenings;
 247 |         }
 248 |     }
 249 | 
 250 |     verification verifyInsideRelease {
 251 |         subject testSubject : SmartDoorLock;
 252 |         objective {
 253 |             verify insideRelease;
 254 |         }
 255 |     }
 256 | 
 257 |     verification verifyCredentialSecurity {
 258 |         subject testSubject : SmartDoorLock;
 259 |         objective {
 260 |             verify credentialProtection;
 261 |         }
 262 |     }
 263 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

