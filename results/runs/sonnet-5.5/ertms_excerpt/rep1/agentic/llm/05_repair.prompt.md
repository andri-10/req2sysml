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
[ERROR syntax] line 57:18: no viable alternative at input 'message'

## Requirement IDs that MUST remain in the model
4.9.5.1, 4.9.5.4, 4.9.9.1, 4.9.10.1, 4.9.10.2, 4.9.10.3, 4.9.10.4, 4.9.12.1, 4.9.12.2, 4.9.12.3, 5.2.1.1, 5.2.1.2a, 5.2.1.2c

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package EtcsOnboardTracksideModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def BrakeCommand;
   8 |     item def FailureIndication;
   9 |     item def TrainStatus;
  10 |     item def PerformanceRestriction;
  11 |     item def TargetCheckRequest;
  12 |     item def TargetCheckResult;
  13 |     item def TrainMotionData;
  14 |     item def ExternalIntegrityInfo;
  15 |     item def IntegrityConfirmation;
  16 |     item def TrainDataConfirmation;
  17 |     item def RbcAreaEntryEvent;
  18 |     item def RadioSessionCommand;
  19 |     item def RadioMessage;
  20 |     item def DriverInput;
  21 |     item def DriverDisplay;
  22 |     item def TrackMessage;
  23 |     item def TrainIntegrityReport :> TrackMessage;
  24 |     item def TrainData :> TrackMessage;
  25 |     item def MaRevocationProposal :> TrackMessage;
  26 |     item def MaRevocationResponse :> TrackMessage;
  27 |     item def HandoverMessage :> TrackMessage;
  28 | 
  29 |     // ---------------- Ports ----------------
  30 |     port def BrakeCommandPort {
  31 |         out item brakeCommand : BrakeCommand;
  32 |     }
  33 |     port def DisplayPort {
  34 |         out item failureIndication : FailureIndication;
  35 |     }
  36 |     port def TrainStatusPort {
  37 |         out item trainStatus : TrainStatus;
  38 |     }
  39 |     port def RestrictionReportPort {
  40 |         out item performanceRestriction : PerformanceRestriction;
  41 |     }
  42 |     port def TargetCheckPort {
  43 |         out item targetCheckRequest : TargetCheckRequest;
  44 |         in item targetCheckResult : TargetCheckResult;
  45 |     }
  46 |     port def TrainMotionPort {
  47 |         out item trainMotionData : TrainMotionData;
  48 |     }
  49 |     port def IntegrityInputPort {
  50 |         out item externalIntegrityInfo : ExternalIntegrityInfo;
  51 |     }
  52 |     port def DriverConfirmationPort {
  53 |         out item integrityConfirmation : IntegrityConfirmation;
  54 |         out item trainDataConfirmation : TrainDataConfirmation;
  55 |     }
  56 |     port def TrackMessagePort {
  57 |         out item message : TrackMessage;
  58 |     }
  59 |     port def AreaEntryPort {
  60 |         out item areaEntryEvent : RbcAreaEntryEvent;
  61 |     }
  62 |     port def RadioControlPort {
  63 |         out item sessionCommand : RadioSessionCommand;
  64 |     }
  65 |     port def RadioLinkPort {
  66 |         inout item radioMessage : RadioMessage;
  67 |     }
  68 |     port def DriverInterfacePort {
  69 |         out item driverInput : DriverInput;
  70 |         in item driverDisplay : DriverDisplay;
  71 |     }
  72 | 
  73 |     // ---------------- Interface definitions ----------------
  74 |     interface def BrakeCommandInterface {
  75 |         end provider : BrakeCommandPort;
  76 |         end consumer : ~BrakeCommandPort;
  77 |     }
  78 |     interface def DisplayInterface {
  79 |         end provider : DisplayPort;
  80 |         end consumer : ~DisplayPort;
  81 |     }
  82 |     interface def TrainStatusInterface {
  83 |         end provider : TrainStatusPort;
  84 |         end consumer : ~TrainStatusPort;
  85 |     }
  86 |     interface def RestrictionReportInterface {
  87 |         end provider : RestrictionReportPort;
  88 |         end consumer : ~RestrictionReportPort;
  89 |     }
  90 |     interface def TargetCheckInterface {
  91 |         end provider : TargetCheckPort;
  92 |         end consumer : ~TargetCheckPort;
  93 |     }
  94 |     interface def IntegrityInputInterface {
  95 |         end provider : IntegrityInputPort;
  96 |         end consumer : ~IntegrityInputPort;
  97 |     }
  98 |     interface def DriverConfirmationInterface {
  99 |         end provider : DriverConfirmationPort;
 100 |         end consumer : ~DriverConfirmationPort;
 101 |     }
 102 |     interface def TrackMessageInterface {
 103 |         end provider : TrackMessagePort;
 104 |         end consumer : ~TrackMessagePort;
 105 |     }
 106 |     interface def AreaEntryInterface {
 107 |         end provider : AreaEntryPort;
 108 |         end consumer : ~AreaEntryPort;
 109 |     }
 110 |     interface def RadioControlInterface {
 111 |         end provider : RadioControlPort;
 112 |         end consumer : ~RadioControlPort;
 113 |     }
 114 |     interface def RadioLinkInterface {
 115 |         end provider : RadioLinkPort;
 116 |         end consumer : ~RadioLinkPort;
 117 |     }
 118 |     interface def DriverInterface {
 119 |         end provider : DriverInterfacePort;
 120 |         end consumer : ~DriverInterfacePort;
 121 |     }
 122 | 
 123 |     // ---------------- Part definitions ----------------
 124 |     part def OnboardSupervisor {
 125 |         port brakeCmdPort : BrakeCommandPort;
 126 |         port displayPort : DisplayPort;
 127 |         port statusPort : TrainStatusPort;
 128 |         port restrictionPort : RestrictionReportPort;
 129 |         port targetCheckPort : ~TargetCheckPort;
 130 |         port speedPort : ~TrainMotionPort;
 131 |         attribute safetyCompromised : Boolean;
 132 |         attribute standstill : Boolean;
 133 |     }
 134 | 
 135 |     part def TrainIntegrityHandler {
 136 |         port externalIntegrityPort : ~IntegrityInputPort;
 137 |         port driverConfirmPort : ~DriverConfirmationPort;
 138 |         port statusPort : ~TrainStatusPort;
 139 |         port integrityOutPort : TrackMessagePort;
 140 |     }
 141 | 
 142 |     part def TrainDataHandler {
 143 |         port driverConfirmPort : ~DriverConfirmationPort;
 144 |         port areaEntryPort : ~AreaEntryPort;
 145 |         port trainDataOutPort : TrackMessagePort;
 146 |     }
 147 | 
 148 |     part def MaRevocationHandler {
 149 |         port revocationInPort : ~TrackMessagePort;
 150 |         port revocationOutPort : TrackMessagePort;
 151 |         port targetCheckPort : TargetCheckPort;
 152 |         attribute currentTargetLocation : LengthValue;
 153 |     }
 154 | 
 155 |     part def RbcTransitionManager {
 156 |         port handoverPort : TrackMessagePort;
 157 |         port areaEntryPort : AreaEntryPort;
 158 |         port radioControlPort : RadioControlPort;
 159 |         attribute operationalRadioCount : Integer;
 160 |     }
 161 | 
 162 |     part def RadioCommunicationUnit {
 163 |         port integrityIn : ~TrackMessagePort;
 164 |         port trainDataIn : ~TrackMessagePort;
 165 |         port restrictionIn : ~RestrictionReportPort;
 166 |         port revocationToOnboard : TrackMessagePort;
 167 |         port revocationFromOnboard : ~TrackMessagePort;
 168 |         port handoverPort : ~TrackMessagePort;
 169 |         port radioControlPort : ~RadioControlPort;
 170 |         port rbcLink : RadioLinkPort;
 171 |     }
 172 | 
 173 |     part def Dmi {
 174 |         port displayPort : ~DisplayPort;
 175 |         port integrityConfirmOut : DriverConfirmationPort;
 176 |         port trainDataConfirmOut : DriverConfirmationPort;
 177 |         port driverPort : ~DriverInterfacePort;
 178 |     }
 179 | 
 180 |     part def Driver {
 181 |         port driverPort : DriverInterfacePort;
 182 |     }
 183 | 
 184 |     part def Rbc {
 185 |         port rbcLink : ~RadioLinkPort;
 186 |     }
 187 | 
 188 |     part def ExternalIntegritySystem {
 189 |         port integrityOut : IntegrityInputPort;
 190 |     }
 191 | 
 192 |     part def TrainBrake {
 193 |         port brakeCmdPort : ~BrakeCommandPort;
 194 |     }
 195 | 
 196 |     // ---------------- System ----------------
 197 |     part def EtcsOnboardTrackside {
 198 |         part onboardSupervisor : OnboardSupervisor;
 199 |         part trainIntegrityHandler : TrainIntegrityHandler;
 200 |         part trainDataHandler : TrainDataHandler;
 201 |         part maRevocationHandler : MaRevocationHandler;
 202 |         part rbcTransitionManager : RbcTransitionManager;
 203 |         part radioCommunicationUnit : RadioCommunicationUnit;
 204 |         part dmi : Dmi;
 205 |         part driver : Driver;
 206 |         part rbc : Rbc;
 207 |         part externalIntegritySystem : ExternalIntegritySystem;
 208 |         part trainBrake : TrainBrake;
 209 | 
 210 |         interface supervisorToBrake : BrakeCommandInterface connect
 211 |             provider ::> onboardSupervisor.brakeCmdPort to consumer ::> trainBrake.brakeCmdPort;
 212 |         interface supervisorToDmi : DisplayInterface connect
 213 |             provider ::> onboardSupervisor.displayPort to consumer ::> dmi.displayPort;
 214 |         interface supervisorStatusToIntegrity : TrainStatusInterface connect
 215 |             provider ::> onboardSupervisor.statusPort to consumer ::> trainIntegrityHandler.statusPort;
 216 |         interface supervisorRestrictionToRadio : RestrictionReportInterface connect
 217 |             provider ::> onboardSupervisor.restrictionPort to consumer ::> radioCommunicationUnit.restrictionIn;
 218 |         interface revocationTargetCheck : TargetCheckInterface connect
 219 |             provider ::> maRevocationHandler.targetCheckPort to consumer ::> onboardSupervisor.targetCheckPort;
 220 |         interface externalIntegrityToHandler : IntegrityInputInterface connect
 221 |             provider ::> externalIntegritySystem.integrityOut to consumer ::> trainIntegrityHandler.externalIntegrityPort;
 222 |         interface dmiIntegrityConfirm : DriverConfirmationInterface connect
 223 |             provider ::> dmi.integrityConfirmOut to consumer ::> trainIntegrityHandler.driverConfirmPort;
 224 |         interface dmiTrainDataConfirm : DriverConfirmationInterface connect
 225 |             provider ::> dmi.trainDataConfirmOut to consumer ::> trainDataHandler.driverConfirmPort;
 226 |         interface driverToDmi : DriverInterface connect
 227 |             provider ::> driver.driverPort to consumer ::> dmi.driverPort;
 228 |         interface integrityToRadio : TrackMessageInterface connect
 229 |             provider ::> trainIntegrityHandler.integrityOutPort to consumer ::> radioCommunicationUnit.integrityIn;
 230 |         interface trainDataToRadio : TrackMessageInterface connect
 231 |             provider ::> trainDataHandler.trainDataOutPort to consumer ::> radioCommunicationUnit.trainDataIn;
 232 |         interface radioToRevocation : TrackMessageInterface connect
 233 |             provider ::> radioCommunicationUnit.revocationToOnboard to consumer ::> maRevocationHandler.revocationInPort;
 234 |         interface revocationToRadio : TrackMessageInterface connect
 235 |             provider ::> maRevocationHandler.revocationOutPort to consumer ::> radioCommunicationUnit.revocationFromOnboard;
 236 |         interface handoverToRadio : TrackMessageInterface connect
 237 |             provider ::> rbcTransitionManager.handoverPort to consumer ::> radioCommunicationUnit.handoverPort;
 238 |         interface radioControl : RadioControlInterface connect
 239 |             provider ::> rbcTransitionManager.radioControlPort to consumer ::> radioCommunicationUnit.radioControlPort;
 240 |         interface areaEntryToTrainData : AreaEntryInterface connect
 241 |             provider ::> rbcTransitionManager.areaEntryPort to consumer ::> trainDataHandler.areaEntryPort;
 242 |         interface radioToRbc : RadioLinkInterface connect
 243 |             provider ::> radioCommunicationUnit.rbcLink to consumer ::> rbc.rbcLink;
 244 |     }
 245 | 
 246 |     part etcsOnboardTrackside : EtcsOnboardTrackside;
 247 | 
 248 |     // ---------------- Requirements ----------------
 249 |     requirement <'4.9.5.1'> externalIntegritySending {
 250 |         doc /* The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS */
 251 |     }
 252 |     requirement <'4.9.5.4'> manualIntegrityConfirmation {
 253 |         doc /* The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. */
 254 |     }
 255 |     requirement <'4.9.9.1'> trainDataSending {
 256 |         doc /* The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area */
 257 |     }
 258 |     requirement <'4.9.10.1'> cooperativeMaRevocation {
 259 |         doc /* It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. */
 260 |     }
 261 |     requirement <'4.9.10.2'> revocationToNewTarget {
 262 |         doc /* The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. */
 263 |     }
 264 |     requirement <'4.9.10.3'> newTargetAcceptanceCheck {
 265 |         doc /* The new target location shall be checked for acceptance by the on board. */
 266 |     }
 267 |     requirement <'4.9.10.4'> rejectUnreachableTarget {
 268 |         doc /* If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. */
 269 |     }
 270 |     requirement <'4.9.12.1'> automaticRbcTransition {
 271 |         doc /* The train shall be able to automatically pass from one RBC area to another without driver intervention. */
 272 |     }
 273 |     requirement <'4.9.12.2'> twoRadioNoPenalty {
 274 |         doc /* If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). */
 275 |     }
 276 |     requirement <'4.9.12.3'> singleRadioTransition {
 277 |         doc /* If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. */
 278 |     }
 279 |     requirement <'5.2.1.1'> failureBrakeCommand {
 280 |         doc /* If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. */
 281 |     }
 282 |     requirement <'5.2.1.2a'> failureDisplay {
 283 |         doc /* The occurrence of a failure shall be displayed on the DMI. */
 284 |     }
 285 |     requirement <'5.2.1.2c'> restrictionToRbc {
 286 |         doc /* In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. */
 287 |     }
 288 | 
 289 |     // ---------------- Satisfaction ----------------
 290 |     satisfy externalIntegritySending by etcsOnboardTrackside.trainIntegrityHandler;
 291 |     satisfy manualIntegrityConfirmation by etcsOnboardTrackside.trainIntegrityHandler;
 292 |     satisfy trainDataSending by etcsOnboardTrackside.trainDataHandler;
 293 |     satisfy cooperativeMaRevocation by etcsOnboardTrackside.maRevocationHandler;
 294 |     satisfy revocationToNewTarget by etcsOnboardTrackside.maRevocationHandler;
 295 |     satisfy newTargetAcceptanceCheck by etcsOnboardTrackside.maRevocationHandler;
 296 |     satisfy rejectUnreachableTarget by etcsOnboardTrackside.maRevocationHandler;
 297 |     satisfy automaticRbcTransition by etcsOnboardTrackside.rbcTransitionManager;
 298 |     satisfy twoRadioNoPenalty by etcsOnboardTrackside.rbcTransitionManager;
 299 |     satisfy twoRadioNoPenalty by etcsOnboardTrackside.radioCommunicationUnit;
 300 |     satisfy singleRadioTransition by etcsOnboardTrackside.rbcTransitionManager;
 301 |     satisfy failureBrakeCommand by etcsOnboardTrackside.onboardSupervisor;
 302 |     satisfy failureDisplay by etcsOnboardTrackside.dmi;
 303 |     satisfy restrictionToRbc by etcsOnboardTrackside.onboardSupervisor;
 304 | 
 305 |     // ---------------- Verification ----------------
 306 |     verification externalIntegrityForwardingTest {
 307 |         doc /* Inject external integrity info and verify the report reaches the RBC. */
 308 |         subject testSubject : EtcsOnboardTrackside;
 309 |         objective {
 310 |             verify externalIntegritySending;
 311 |         }
 312 |     }
 313 |     verification manualIntegrityConfirmationTest {
 314 |         doc /* Driver confirmation is accepted at standstill and refused when moving. */
 315 |         subject testSubject : EtcsOnboardTrackside;
 316 |         objective {
 317 |             verify manualIntegrityConfirmation;
 318 |         }
 319 |     }
 320 |     verification trainDataTriggerTest {
 321 |         doc /* Train data sent after driver confirmation and on RBC area entry. */
 322 |         subject testSubject : EtcsOnboardTrackside;
 323 |         objective {
 324 |             verify trainDataSending;
 325 |         }
 326 |     }
 327 |     verification maRevocationTest {
 328 |         doc /* RBC proposes new targets: reachable one accepted; unreachable one rejected with old target retained. */
 329 |         subject testSubject : EtcsOnboardTrackside;
 330 |         objective {
 331 |             verify cooperativeMaRevocation;
 332 |             verify revocationToNewTarget;
 333 |             verify newTargetAcceptanceCheck;
 334 |             verify rejectUnreachableTarget;
 335 |         }
 336 |     }
 337 |     verification automaticHandoverTest {
 338 |         doc /* Run across an RBC boundary and observe no driver action. */
 339 |         subject testSubject : EtcsOnboardTrackside;
 340 |         objective {
 341 |             verify automaticRbcTransition;
 342 |         }
 343 |     }
 344 |     verification twoRadioHandoverPerformanceTest {
 345 |         doc /* Measure spacing and speed impact with two radios. */
 346 |         subject testSubject : EtcsOnboardTrackside;
 347 |         objective {
 348 |             verify twoRadioNoPenalty;
 349 |         }
 350 |     }
 351 |     verification singleRadioHandoverTest {
 352 |         doc /* Handover with a single radio completes, penalty measured. */
 353 |         subject testSubject : EtcsOnboardTrackside;
 354 |         objective {
 355 |             verify singleRadioTransition;
 356 |         }
 357 |     }
 358 |     verification failureBrakeTest {
 359 |         doc /* Inject safety-compromising failures and verify brake command and stop. */
 360 |         subject testSubject : EtcsOnboardTrackside;
 361 |         objective {
 362 |             verify failureBrakeCommand;
 363 |         }
 364 |     }
 365 |     verification failureDisplayTest {
 366 |         doc /* Inject failure and verify DMI indication. */
 367 |         subject testSubject : EtcsOnboardTrackside;
 368 |         objective {
 369 |             verify failureDisplay;
 370 |         }
 371 |     }
 372 |     verification restrictionReportTest {
 373 |         doc /* Inject performance-limiting failure and verify the restriction is sent to the RBC when radio is available. */
 374 |         subject testSubject : EtcsOnboardTrackside;
 375 |         objective {
 376 |             verify restrictionToRbc;
 377 |         }
 378 |     }
 379 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

