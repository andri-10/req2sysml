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
[ERROR syntax] line 44:43: no viable alternative at input 'message'
[ERROR syntax] line 47:43: no viable alternative at input 'message'

## Requirement IDs that MUST remain in the model
EVC-001, EVC-002, EVC-003, EVC-004, EVC-005, EVC-006, EVC-007, EVC-008, EVC-009, EVC-010, EVC-011, EVC-012, EVC-013

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package DcChargingStationModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def RfidCardId;
   8 |     item def AuthorisationRequest;
   9 |     item def RemoteStartCommand;
  10 |     item def SessionEvent;
  11 |     item def MeterValues;
  12 |     item def ChargingParameters;
  13 |     item def VehicleStatus;
  14 |     item def PowerSetpoint;
  15 |     item def ContactorCommand;
  16 |     item def InsulationFaultSignal;
  17 |     item def SessionDisplayData;
  18 |     item def StopRequest;
  19 |     item def Iso15118Message;
  20 |     item def AcPower;
  21 |     item def DcPower;
  22 |     item def OcppMessage;
  23 |     item def UserInformation;
  24 |     item def ButtonPress;
  25 | 
  26 |     // ---------------- Port definitions ----------------
  27 |     port def AuthPort { inout item request : AuthorisationRequest; }
  28 |     port def BackendCtrlPort {
  29 |         inout item remoteStart : RemoteStartCommand;
  30 |         inout item sessionEvent : SessionEvent;
  31 |         inout item meterValues : MeterValues;
  32 |     }
  33 |     port def VehicleCtrlPort {
  34 |         inout item parameters : ChargingParameters;
  35 |         inout item status : VehicleStatus;
  36 |     }
  37 |     port def PowerCtrlPort { inout item setpoint : PowerSetpoint; }
  38 |     port def SwitchCtrlPort { inout item command : ContactorCommand; }
  39 |     port def MeterDataPort { inout item values : MeterValues; }
  40 |     port def FaultPort { inout item fault : InsulationFaultSignal; }
  41 |     port def DisplayPort { inout item displayData : SessionDisplayData; }
  42 |     port def StopPort { inout item stopRequest : StopRequest; }
  43 |     port def CardPort { inout item cardId : RfidCardId; }
  44 |     port def VehicleLinkPort { inout item message : Iso15118Message; }
  45 |     port def AcPowerPort { inout item power : AcPower; }
  46 |     port def DcPowerPort { inout item power : DcPower; }
  47 |     port def BackendLinkPort { inout item message : OcppMessage; }
  48 |     port def UserIoPort {
  49 |         inout item information : UserInformation;
  50 |         inout item button : ButtonPress;
  51 |     }
  52 | 
  53 |     // ---------------- Interface definitions ----------------
  54 |     interface def AuthInterface { end sourceEnd : AuthPort; end targetEnd : AuthPort; }
  55 |     interface def BackendCtrlInterface { end sourceEnd : BackendCtrlPort; end targetEnd : BackendCtrlPort; }
  56 |     interface def VehicleCtrlInterface { end sourceEnd : VehicleCtrlPort; end targetEnd : VehicleCtrlPort; }
  57 |     interface def PowerCtrlInterface { end sourceEnd : PowerCtrlPort; end targetEnd : PowerCtrlPort; }
  58 |     interface def SwitchCtrlInterface { end sourceEnd : SwitchCtrlPort; end targetEnd : SwitchCtrlPort; }
  59 |     interface def MeterDataInterface { end sourceEnd : MeterDataPort; end targetEnd : MeterDataPort; }
  60 |     interface def FaultInterface { end sourceEnd : FaultPort; end targetEnd : FaultPort; }
  61 |     interface def DisplayInterface { end sourceEnd : DisplayPort; end targetEnd : DisplayPort; }
  62 |     interface def StopInterface { end sourceEnd : StopPort; end targetEnd : StopPort; }
  63 |     interface def CardInterface { end sourceEnd : CardPort; end targetEnd : CardPort; }
  64 |     interface def VehicleLinkInterface { end sourceEnd : VehicleLinkPort; end targetEnd : VehicleLinkPort; }
  65 |     interface def AcPowerInterface { end sourceEnd : AcPowerPort; end targetEnd : AcPowerPort; }
  66 |     interface def DcPowerInterface { end sourceEnd : DcPowerPort; end targetEnd : DcPowerPort; }
  67 |     interface def BackendLinkInterface { end sourceEnd : BackendLinkPort; end targetEnd : BackendLinkPort; }
  68 |     interface def UserIoInterface { end sourceEnd : UserIoPort; end targetEnd : UserIoPort; }
  69 | 
  70 |     // ---------------- Component definitions ----------------
  71 |     part def StationController {
  72 |         port authIn : AuthPort;
  73 |         port remoteCmdIn : BackendCtrlPort;
  74 |         port sessionEventOut : BackendCtrlPort;
  75 |         port vehicleCtrl : VehicleCtrlPort;
  76 |         port powerCtrl : PowerCtrlPort;
  77 |         port contactorCtrl : SwitchCtrlPort;
  78 |         port meterIn : MeterDataPort;
  79 |         port faultIn : FaultPort;
  80 |         port uiOut : DisplayPort;
  81 |         port stopIn : StopPort;
  82 |     }
  83 | 
  84 |     part def RfidReader {
  85 |         port cardIn : CardPort;
  86 |         port authOut : AuthPort;
  87 |     }
  88 | 
  89 |     part def VehicleCommunicationController {
  90 |         port ctrlPort : VehicleCtrlPort;
  91 |         port evLink : VehicleLinkPort;
  92 |         attribute protocolStandard : String = "ISO 15118-2";
  93 |     }
  94 | 
  95 |     part def PowerConverter {
  96 |         port gridIn : AcPowerPort;
  97 |         port ctrlIn : PowerCtrlPort;
  98 |         port dcOut : DcPowerPort;
  99 |         attribute maxDcPower : PowerValue = 150 [kW];
 100 |     }
 101 | 
 102 |     part def EnergyMeter {
 103 |         port dcIn : DcPowerPort;
 104 |         port dcOut : DcPowerPort;
 105 |         port dataOut : MeterDataPort;
 106 |         attribute accuracyClass : String = "MID class B";
 107 |     }
 108 | 
 109 |     part def InsulationMonitor {
 110 |         port dcSense : DcPowerPort;
 111 |         port faultToContactor : FaultPort;
 112 |         port faultToController : FaultPort;
 113 |         attribute maxInterruptionTime : DurationValue = 0.1 [s];
 114 |     }
 115 | 
 116 |     part def ContactorUnit {
 117 |         port dcIn : DcPowerPort;
 118 |         port dcOut : DcPowerPort;
 119 |         port cmdIn : SwitchCtrlPort;
 120 |         port faultIn : FaultPort;
 121 |     }
 122 | 
 123 |     part def BackendCommunicationUnit {
 124 |         port ctrlPort : BackendCtrlPort;
 125 |         port cpoLink : BackendLinkPort;
 126 |         attribute protocolStandard : String = "OCPP 2.0.1";
 127 |         attribute transportSecurity : String = "TLS with client certificates";
 128 |     }
 129 | 
 130 |     part def UserInterface {
 131 |         port displayIn : DisplayPort;
 132 |         port stopOut : StopPort;
 133 |         port userIo : UserIoPort;
 134 |         attribute supportedLanguages : String = "English, German";
 135 |     }
 136 | 
 137 |     // External parts
 138 |     part def Driver {
 139 |         port cardOut : CardPort;
 140 |         port userIo : UserIoPort;
 141 |     }
 142 |     part def ElectricVehicle {
 143 |         port commLink : VehicleLinkPort;
 144 |         port dcIn : DcPowerPort;
 145 |     }
 146 |     part def CpoBackend {
 147 |         port stationLink : BackendLinkPort;
 148 |     }
 149 |     part def GridSupply {
 150 |         port acOut : AcPowerPort;
 151 |     }
 152 | 
 153 |     // ---------------- System ----------------
 154 |     part def DcChargingStation {
 155 |         // Ambient range in degrees Celsius (plain Real, no predefined unit)
 156 |         attribute minAmbientTemperature : Real = -25;
 157 |         attribute maxAmbientTemperature : Real = 45;
 158 |         // Availability in percent (plain Real)
 159 |         attribute minAnnualAvailability : Real = 97;
 160 |         attribute annualAvailability : Real;
 161 | 
 162 |         part stationController : StationController;
 163 |         part rfidReader : RfidReader;
 164 |         part vehicleComm : VehicleCommunicationController;
 165 |         part powerConverter : PowerConverter;
 166 |         part energyMeter : EnergyMeter;
 167 |         part insulationMonitor : InsulationMonitor;
 168 |         part contactorUnit : ContactorUnit;
 169 |         part backendComm : BackendCommunicationUnit;
 170 |         part userInterface : UserInterface;
 171 | 
 172 |         interface readerToController : AuthInterface connect
 173 |             sourceEnd ::> rfidReader.authOut to targetEnd ::> stationController.authIn;
 174 |         connect backendComm.ctrlPort to stationController.remoteCmdIn;
 175 |         connect stationController.sessionEventOut to backendComm.ctrlPort;
 176 |         connect stationController.vehicleCtrl to vehicleComm.ctrlPort;
 177 |         connect stationController.powerCtrl to powerConverter.ctrlIn;
 178 |         connect powerConverter.dcOut to energyMeter.dcIn;
 179 |         connect energyMeter.dcOut to contactorUnit.dcIn;
 180 |         connect energyMeter.dataOut to stationController.meterIn;
 181 |         connect stationController.contactorCtrl to contactorUnit.cmdIn;
 182 |         connect insulationMonitor.faultToContactor to contactorUnit.faultIn;
 183 |         connect insulationMonitor.faultToController to stationController.faultIn;
 184 |         connect stationController.uiOut to userInterface.displayIn;
 185 |         connect userInterface.stopOut to stationController.stopIn;
 186 |     }
 187 | 
 188 |     part dcChargingStation : DcChargingStation;
 189 | 
 190 |     part driver : Driver;
 191 |     part electricVehicle : ElectricVehicle;
 192 |     part cpoBackend : CpoBackend;
 193 |     part gridSupply : GridSupply;
 194 | 
 195 |     // External connections
 196 |     connect driver.cardOut to dcChargingStation.rfidReader.cardIn;
 197 |     connect dcChargingStation.backendComm.cpoLink to cpoBackend.stationLink;
 198 |     connect dcChargingStation.vehicleComm.evLink to electricVehicle.commLink;
 199 |     connect gridSupply.acOut to dcChargingStation.powerConverter.gridIn;
 200 |     connect dcChargingStation.contactorUnit.dcOut to electricVehicle.dcIn;
 201 |     connect driver.userIo to dcChargingStation.userInterface.userIo;
 202 | 
 203 |     // ---------------- Requirements ----------------
 204 |     requirement <'EVC-001'> authorisationMethods {
 205 |         doc /* The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end. */
 206 |     }
 207 | 
 208 |     requirement <'EVC-002'> vehicleParameterNegotiation {
 209 |         doc /* The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts. */
 210 |     }
 211 | 
 212 |     requirement <'EVC-003'> dcChargingPower {
 213 |         doc /* The station shall deliver DC charging power of up to 150 kW. */
 214 |         subject converter : PowerConverter;
 215 |         attribute maxPowerLimit : PowerValue = 150 [kW];
 216 |         require constraint { converter.maxDcPower <= maxPowerLimit }
 217 |     }
 218 | 
 219 |     requirement <'EVC-004'> energyMeasurement {
 220 |         doc /* The station shall measure the energy delivered in each session. */
 221 |     }
 222 | 
 223 |     requirement <'EVC-005'> sessionDisplay {
 224 |         doc /* The display shall show the state of charge, the delivered energy and the elapsed time during charging. */
 225 |     }
 226 | 
 227 |     requirement <'EVC-006'> backendReporting {
 228 |         doc /* The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1. */
 229 |     }
 230 | 
 231 |     requirement <'EVC-007'> sessionStop {
 232 |         doc /* The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button. */
 233 |     }
 234 | 
 235 |     requirement <'EVC-008'> insulationFaultInterruption {
 236 |         doc /* The station shall interrupt charging within 100 ms when an insulation fault is detected. */
 237 |         subject monitor : InsulationMonitor;
 238 |         attribute interruptionLimit : DurationValue = 0.1 [s];
 239 |         require constraint { monitor.maxInterruptionTime <= interruptionLimit }
 240 |     }
 241 | 
 242 |     requirement <'EVC-009'> meterCompliance {
 243 |         doc /* The energy meter shall be calibration-law compliant (MID class B). */
 244 |     }
 245 | 
 246 |     requirement <'EVC-010'> stationAvailability {
 247 |         doc /* The station shall achieve an availability of at least 97 % per calendar year. */
 248 |         subject station : DcChargingStation;
 249 |         attribute requiredAvailability : Real = 97;
 250 |         require constraint { station.annualAvailability >= requiredAvailability }
 251 |     }
 252 | 
 253 |     requirement <'EVC-011'> ambientTemperatureRange {
 254 |         doc /* The station shall operate at ambient temperatures from -25 °C to 45 °C. */
 255 |         subject station : DcChargingStation;
 256 |         attribute requiredMinTemperature : Real = -25;
 257 |         attribute requiredMaxTemperature : Real = 45;
 258 |         require constraint { station.minAmbientTemperature <= requiredMinTemperature }
 259 |         require constraint { station.maxAmbientTemperature >= requiredMaxTemperature }
 260 |     }
 261 | 
 262 |     requirement <'EVC-012'> backendSecurity {
 263 |         doc /* Communication with the CPO back-end shall use TLS with client certificates. */
 264 |     }
 265 | 
 266 |     requirement <'EVC-013'> displayLanguages {
 267 |         doc /* User instructions on the display shall be available in at least English and German. */
 268 |     }
 269 | 
 270 |     // ---------------- Satisfaction ----------------
 271 |     satisfy authorisationMethods by dcChargingStation.stationController;
 272 |     satisfy authorisationMethods by dcChargingStation.rfidReader;
 273 |     satisfy vehicleParameterNegotiation by dcChargingStation.vehicleComm;
 274 |     satisfy dcChargingPower by dcChargingStation.powerConverter;
 275 |     satisfy energyMeasurement by dcChargingStation.energyMeter;
 276 |     satisfy sessionDisplay by dcChargingStation.userInterface;
 277 |     satisfy backendReporting by dcChargingStation.backendComm;
 278 |     satisfy sessionStop by dcChargingStation.stationController;
 279 |     satisfy insulationFaultInterruption by dcChargingStation.insulationMonitor;
 280 |     satisfy insulationFaultInterruption by dcChargingStation.contactorUnit;
 281 |     satisfy meterCompliance by dcChargingStation.energyMeter;
 282 |     satisfy stationAvailability by dcChargingStation;
 283 |     satisfy ambientTemperatureRange by dcChargingStation;
 284 |     satisfy backendSecurity by dcChargingStation.backendComm;
 285 |     satisfy displayLanguages by dcChargingStation.userInterface;
 286 | 
 287 |     // ---------------- Verification ----------------
 288 |     verification verifyAuthorisation {
 289 |         doc /* Test: start sessions with a valid RFID card and with a remote start command from a CPO simulator; verify invalid cards are rejected. */
 290 |         subject testSubject : DcChargingStation;
 291 |         objective { verify authorisationMethods; }
 292 |     }
 293 | 
 294 |     verification verifyIso15118Negotiation {
 295 |         doc /* Test: conformance test against an ISO 15118-2 vehicle simulator; verify no energy transfer before negotiation completes. */
 296 |         subject testSubject : DcChargingStation;
 297 |         objective { verify vehicleParameterNegotiation; }
 298 |     }
 299 | 
 300 |     verification verifyMaxPower {
 301 |         doc /* Test: load-bank test delivering 150 kW DC and checking output does not exceed the limit. */
 302 |         subject testSubject : DcChargingStation;
 303 |         objective { verify dcChargingPower; }
 304 |     }
 305 | 
 306 |     verification verifyEnergyMeasurement {
 307 |         doc /* Test and inspection: compare metered energy with a reference meter; check MID class B conformity certificate. */
 308 |         subject testSubject : DcChargingStation;
 309 |         objective {
 310 |             verify energyMeasurement;
 311 |             verify meterCompliance;
 312 |         }
 313 |     }
 314 | 
 315 |     verification verifyDisplayContent {
 316 |         doc /* Demonstration: run a session and check displayed SoC, energy, elapsed time and instructions in English and German. */
 317 |         subject testSubject : DcChargingStation;
 318 |         objective {
 319 |             verify sessionDisplay;
 320 |             verify displayLanguages;
 321 |         }
 322 |     }
 323 | 
 324 |     verification verifyOcppReporting {
 325 |         doc /* Test: check session start, stop and meter value messages against an OCPP 2.0.1 test server. */
 326 |         subject testSubject : DcChargingStation;
 327 |         objective { verify backendReporting; }
 328 |     }
 329 | 
 330 |     verification verifyStopTriggers {
 331 |         doc /* Test: stop the session by re-presenting the card and by the stop button; verify energy transfer ceases. */
 332 |         subject testSubject : DcChargingStation;
 333 |         objective { verify sessionStop; }
 334 |     }
 335 | 
 336 |     verification verifyInsulationFaultResponse {
 337 |         doc /* Test: inject an insulation fault and measure time from detection to current interruption (<= 100 ms). */
 338 |         subject testSubject : DcChargingStation;
 339 |         objective { verify insulationFaultInterruption; }
 340 |     }
 341 | 
 342 |     verification verifyAvailability {
 343 |         doc /* Analysis: reliability and availability analysis (FMEA, MTBF/MTTR) showing >= 97 % per year; confirmed with field data. */
 344 |         subject testSubject : DcChargingStation;
 345 |         objective { verify stationAvailability; }
 346 |     }
 347 | 
 348 |     verification verifyTemperatureRange {
 349 |         doc /* Test: climatic chamber test at -25 °C and 45 °C with functional charging checks. */
 350 |         subject testSubject : DcChargingStation;
 351 |         objective { verify ambientTemperatureRange; }
 352 |     }
 353 | 
 354 |     verification verifyTlsSecurity {
 355 |         doc /* Test: verify the connection is refused without a valid client certificate and that TLS is established with one. */
 356 |         subject testSubject : DcChargingStation;
 357 |         objective { verify backendSecurity; }
 358 |     }
 359 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

