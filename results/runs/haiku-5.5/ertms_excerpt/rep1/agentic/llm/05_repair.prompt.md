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
[ERROR syntax] line 27:20: no viable alternative at input 'message'

## Requirement IDs that MUST remain in the model
4.9.5.1, 4.9.5.4, 4.9.9.1, 4.9.10.1, 4.9.10.2, 4.9.10.3, 4.9.10.4, 4.9.12.1, 4.9.12.2, 4.9.12.3, 5.2.1.1, 5.2.1.2a, 5.2.1.2c

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package EtcsOnboardModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def IntegrityStatus;
   8 |     item def DriverCommand;
   9 |     item def TracksideMessage;
  10 |     item def TrainData;
  11 |     item def RbcAreaEvent;
  12 |     item def RadioMessage;
  13 |     item def BrakeCommand;
  14 |     item def FailureIndication;
  15 | 
  16 |     // ---------------- Port definitions ----------------
  17 |     port def TrainIntegrityPort {
  18 |         out item integrity : IntegrityStatus;
  19 |     }
  20 |     port def DriverInputPort {
  21 |         out item command : DriverCommand;
  22 |     }
  23 |     port def DisplayPort {
  24 |         out item indication : FailureIndication;
  25 |     }
  26 |     port def TracksideLinkPort {
  27 |         inout item message : TracksideMessage;
  28 |     }
  29 |     port def RadioLinkPort {
  30 |         inout item radioMsg : RadioMessage;
  31 |     }
  32 |     port def RbcAreaPort {
  33 |         out item areaEvent : RbcAreaEvent;
  34 |     }
  35 |     port def BrakeCommandPort {
  36 |         out item brake : BrakeCommand;
  37 |     }
  38 | 
  39 |     // ---------------- Component part definitions ----------------
  40 |     part def TrainIntegrityManager {
  41 |         port integrityIn : TrainIntegrityPort;
  42 |         port driverConfirm : DriverInputPort;
  43 |         port integrityStatusOut : TrainIntegrityPort;
  44 |         port trackside : TracksideLinkPort;
  45 | 
  46 |         attribute trainSpeed : SpeedValue = 0 [km/h];
  47 |         attribute integrityConfirmed : Boolean;
  48 |     }
  49 | 
  50 |     part def TrainDataReporter {
  51 |         port confirmIn : TrainIntegrityPort;
  52 |         port rbcAreaIn : RbcAreaPort;
  53 |         port trackside : TracksideLinkPort;
  54 |     }
  55 | 
  56 |     part def MovementAuthorityManager {
  57 |         port trackside : TracksideLinkPort;
  58 |     }
  59 | 
  60 |     part def RbcTransitionManager {
  61 |         port areaOut : RbcAreaPort;
  62 |         port radioLink : RadioLinkPort;
  63 |     }
  64 | 
  65 |     part def RadioManager {
  66 |         attribute radioCount : Integer;
  67 |         port onboardBus : TracksideLinkPort;
  68 |         port rbcLink : TracksideLinkPort;
  69 |         port rbcTransitionCtl : RadioLinkPort;
  70 |     }
  71 | 
  72 |     part def FailureSupervisor {
  73 |         port trackside : TracksideLinkPort;
  74 |         port brakeCmd : BrakeCommandPort;
  75 |         port dmiOut : DisplayPort;
  76 |     }
  77 | 
  78 |     part def DriverInterface {
  79 |         port driverIn : DriverInputPort;
  80 |         port confirmOut : DriverInputPort;
  81 |         port failureIn : DisplayPort;
  82 |     }
  83 | 
  84 |     // ---------------- External part definitions ----------------
  85 |     part def ExternalTrainIntegritySystem {
  86 |         port integrityOut : TrainIntegrityPort;
  87 |     }
  88 | 
  89 |     part def Driver {
  90 |         port driverCmd : DriverInputPort;
  91 |     }
  92 | 
  93 |     part def Rbc {
  94 |         port tracksideLink : TracksideLinkPort;
  95 |     }
  96 | 
  97 |     part def BrakeSystem {
  98 |         port brakeIn : BrakeCommandPort;
  99 |     }
 100 | 
 101 |     // ---------------- System ----------------
 102 |     part def EtcsOnboard {
 103 |         part trainIntegrityManager : TrainIntegrityManager;
 104 |         part trainDataReporter : TrainDataReporter;
 105 |         part movementAuthorityManager : MovementAuthorityManager;
 106 |         part rbcTransitionManager : RbcTransitionManager;
 107 |         part radioManager : RadioManager;
 108 |         part failureSupervisor : FailureSupervisor;
 109 |         part driverInterface : DriverInterface;
 110 | 
 111 |         connect externalTrainIntegritySystem.integrityOut to trainIntegrityManager.integrityIn;
 112 |         connect driverInterface.confirmOut to trainIntegrityManager.driverConfirm;
 113 |         connect trainIntegrityManager.integrityStatusOut to trainDataReporter.confirmIn;
 114 |         connect rbcTransitionManager.areaOut to trainDataReporter.rbcAreaIn;
 115 |         connect trainIntegrityManager.trackside to radioManager.onboardBus;
 116 |         connect trainDataReporter.trackside to radioManager.onboardBus;
 117 |         connect movementAuthorityManager.trackside to radioManager.onboardBus;
 118 |         connect failureSupervisor.trackside to radioManager.onboardBus;
 119 |         connect rbcTransitionManager.radioLink to radioManager.rbcTransitionCtl;
 120 |         connect radioManager.rbcLink to rbc.tracksideLink;
 121 |         connect failureSupervisor.brakeCmd to brakeSystem.brakeIn;
 122 |         connect failureSupervisor.dmiOut to driverInterface.failureIn;
 123 |     }
 124 | 
 125 |     // ---------------- Top-level usages ----------------
 126 |     part etcsOnboard : EtcsOnboard;
 127 |     part driver : Driver;
 128 |     part rbc : Rbc;
 129 |     part brakeSystem : BrakeSystem;
 130 |     part externalTrainIntegritySystem : ExternalTrainIntegritySystem;
 131 | 
 132 |     // ---------------- Requirements ----------------
 133 |     requirement <'4.9.5.1'> integrityReporting {
 134 |         doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
 135 |     }
 136 | 
 137 |     requirement <'4.9.5.4'> driverIntegrityConfirmation {
 138 |         doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
 139 |         subject trainIntegrityManager : TrainIntegrityManager;
 140 |         attribute maxConfirmSpeed : SpeedValue = 0 [km/h];
 141 |         require constraint { trainIntegrityManager.trainSpeed <= maxConfirmSpeed }
 142 |     }
 143 | 
 144 |     requirement <'4.9.9.1'> trainDataReporting {
 145 |         doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
 146 |     }
 147 | 
 148 |     requirement <'4.9.10.1'> maRevocationCooperative {
 149 |         doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
 150 |     }
 151 | 
 152 |     requirement <'4.9.10.2'> maRevocationNewTarget {
 153 |         doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
 154 |     }
 155 | 
 156 |     requirement <'4.9.10.3'> newTargetAcceptanceCheck {
 157 |         doc /* The new target location shall be checked for acceptance by the on board. */
 158 |     }
 159 | 
 160 |     requirement <'4.9.10.4'> maRevocationRejection {
 161 |         doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
 162 |     }
 163 | 
 164 |     requirement <'4.9.12.1'> automaticRbcTransition {
 165 |         doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
 166 |     }
 167 | 
 168 |     requirement <'4.9.12.2'> dualRadioNoPenalty {
 169 |         doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
 170 |     }
 171 | 
 172 |     requirement <'4.9.12.3'> singleRadioTransition {
 173 |         doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
 174 |     }
 175 | 
 176 |     requirement <'5.2.1.1'> failureImmediateBrake {
 177 |         doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
 178 |     }
 179 | 
 180 |     requirement <'5.2.1.2a'> failureDisplay {
 181 |         doc /* The occurrence of a failure shall be displayed on the DMI. */
 182 |     }
 183 | 
 184 |     requirement <'5.2.1.2c'> restrictionReporting {
 185 |         doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
 186 |     }
 187 | 
 188 |     // ---------------- Satisfaction ----------------
 189 |     satisfy integrityReporting by etcsOnboard.trainIntegrityManager;
 190 |     satisfy driverIntegrityConfirmation by etcsOnboard.trainIntegrityManager;
 191 |     satisfy trainDataReporting by etcsOnboard.trainDataReporter;
 192 |     satisfy maRevocationCooperative by etcsOnboard.movementAuthorityManager;
 193 |     satisfy maRevocationNewTarget by etcsOnboard.movementAuthorityManager;
 194 |     satisfy newTargetAcceptanceCheck by etcsOnboard.movementAuthorityManager;
 195 |     satisfy maRevocationRejection by etcsOnboard.movementAuthorityManager;
 196 |     satisfy automaticRbcTransition by etcsOnboard.rbcTransitionManager;
 197 |     satisfy dualRadioNoPenalty by etcsOnboard.radioManager;
 198 |     satisfy singleRadioTransition by etcsOnboard.rbcTransitionManager;
 199 |     satisfy failureImmediateBrake by etcsOnboard.failureSupervisor;
 200 |     satisfy failureDisplay by etcsOnboard.driverInterface;
 201 |     satisfy restrictionReporting by etcsOnboard.failureSupervisor;
 202 | 
 203 |     // ---------------- Verification ----------------
 204 |     verification integrityReportingTest {
 205 |         subject testSubject : EtcsOnboard;
 206 |         objective {
 207 |             verify integrityReporting;
 208 |         }
 209 |     }
 210 | 
 211 |     verification driverConfirmationStationaryTest {
 212 |         subject testSubject : EtcsOnboard;
 213 |         objective {
 214 |             verify driverIntegrityConfirmation;
 215 |         }
 216 |     }
 217 | 
 218 |     verification trainDataTriggerTest {
 219 |         subject testSubject : EtcsOnboard;
 220 |         objective {
 221 |             verify trainDataReporting;
 222 |         }
 223 |     }
 224 | 
 225 |     verification maRevocationCooperativeTest {
 226 |         subject testSubject : EtcsOnboard;
 227 |         objective {
 228 |             verify maRevocationCooperative;
 229 |             verify maRevocationNewTarget;
 230 |         }
 231 |     }
 232 | 
 233 |     verification maRevocationAcceptanceTest {
 234 |         subject testSubject : EtcsOnboard;
 235 |         objective {
 236 |             verify newTargetAcceptanceCheck;
 237 |             verify maRevocationRejection;
 238 |         }
 239 |     }
 240 | 
 241 |     verification rbcTransitionTest {
 242 |         subject testSubject : EtcsOnboard;
 243 |         objective {
 244 |             verify automaticRbcTransition;
 245 |             verify singleRadioTransition;
 246 |         }
 247 |     }
 248 | 
 249 |     verification dualRadioTransitionAnalysis {
 250 |         subject testSubject : EtcsOnboard;
 251 |         objective {
 252 |             verify dualRadioNoPenalty;
 253 |         }
 254 |     }
 255 | 
 256 |     verification failureBrakeTest {
 257 |         subject testSubject : EtcsOnboard;
 258 |         objective {
 259 |             verify failureImmediateBrake;
 260 |         }
 261 |     }
 262 | 
 263 |     verification failureDisplayInspection {
 264 |         subject testSubject : EtcsOnboard;
 265 |         objective {
 266 |             verify failureDisplay;
 267 |         }
 268 |     }
 269 | 
 270 |     verification restrictionReportingTest {
 271 |         subject testSubject : EtcsOnboard;
 272 |         objective {
 273 |             verify restrictionReporting;
 274 |         }
 275 |     }
 276 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

