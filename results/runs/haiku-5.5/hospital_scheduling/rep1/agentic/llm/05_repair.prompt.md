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
[ERROR syntax] line 157:9: no viable alternative at input 'require'
[ERROR syntax] line 157:30: no viable alternative at input '='
[ERROR syntax] line 157:45: no viable alternative at input '.'
[ERROR syntax] line 157:79: no viable alternative at input '}'
[ERROR syntax] line 158:5: missing EOF at '}'
[ERROR unresolved_reference] line 157:65: Couldn't resolve reference to Element 'leadTimeLimit'.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package OnlineAppointmentSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def BookingRequest;
   8 |     item def Appointment;
   9 |     item def SlotOffer;
  10 |     item def FreedSlot;
  11 |     item def PatientRecord;
  12 |     item def StaffSession;
  13 |     item def TimeBlock;
  14 |     item def Credential;
  15 |     item def SmsMessage;
  16 | 
  17 |     // ---------------- Ports ----------------
  18 |     port def BookingPort {
  19 |         inout item bookingRequest : BookingRequest;
  20 |         inout item appointment : Appointment;
  21 |     }
  22 |     port def AvailabilityPort {
  23 |         inout item slotOffer : SlotOffer;
  24 |     }
  25 |     port def HisTransferPort {
  26 |         out item appointment : Appointment;
  27 |     }
  28 |     port def HisLinkPort {
  29 |         out item appointment : Appointment;
  30 |     }
  31 |     port def WaitingListPort {
  32 |         inout item freedSlot : FreedSlot;
  33 |     }
  34 |     port def DataAccessPort {
  35 |         inout item appointment : Appointment;
  36 |         inout item patientRecord : PatientRecord;
  37 |     }
  38 |     port def SmsPort {
  39 |         out item smsMessage : SmsMessage;
  40 |     }
  41 |     port def StaffAuthPort {
  42 |         in item credential : Credential;
  43 |     }
  44 |     port def StaffSessionPort {
  45 |         out item staffSession : StaffSession;
  46 |     }
  47 |     port def StaffBlockPort {
  48 |         in item timeBlock : TimeBlock;
  49 |     }
  50 | 
  51 |     // ---------------- Interfaces ----------------
  52 |     interface def HisTransferInterface {
  53 |         end sourceEnd : HisTransferPort;
  54 |         end targetEnd : ~HisLinkPort;
  55 |     }
  56 |     interface def SmsDeliveryInterface {
  57 |         end sourceEnd : SmsPort;
  58 |         end targetEnd : ~SmsPort;
  59 |     }
  60 | 
  61 |     // ---------------- External actors ----------------
  62 |     part def Patient {
  63 |         port bookingPort : BookingPort;
  64 |     }
  65 |     part def ClinicStaff {
  66 |         port loginPort : StaffAuthPort;
  67 |         port blockPort : StaffBlockPort;
  68 |     }
  69 |     part def HospitalInformationSystem {
  70 |         port hisLink : ~HisLinkPort;
  71 |     }
  72 |     part def SmsGateway {
  73 |         port smsPort : ~SmsPort;
  74 |     }
  75 | 
  76 |     // ---------------- Components ----------------
  77 |     part def BookingPortal {
  78 |         port bookingPort : BookingPort;
  79 |         attribute targetPageLoadTime : DurationValue;
  80 |     }
  81 |     part def AppointmentService {
  82 |         port bookingPort : BookingPort;
  83 |         port availabilityPort : AvailabilityPort;
  84 |         port hisPort : HisTransferPort;
  85 |         port waitingPort : WaitingListPort;
  86 |         port dataPort : DataAccessPort;
  87 |     }
  88 |     part def ResourceScheduler {
  89 |         port availabilityPort : ~AvailabilityPort;
  90 |         port staffSessionPort : ~StaffSessionPort;
  91 |         port staffBlockPort : ~StaffBlockPort;
  92 |     }
  93 |     part def WaitingListManager {
  94 |         port waitingPort : ~WaitingListPort;
  95 |     }
  96 |     part def ReminderService {
  97 |         port dataPort : DataAccessPort;
  98 |         port smsPort : SmsPort;
  99 |         attribute reminderLeadTime : DurationValue = 48 [h];
 100 |     }
 101 |     part def HisGateway {
 102 |         port hisPort : ~HisTransferPort;
 103 |         port hisLink : HisLinkPort;
 104 |     }
 105 |     part def StaffAccessControl {
 106 |         port loginPort : ~StaffAuthPort;
 107 |         port sessionPort : StaffSessionPort;
 108 |     }
 109 |     part def AppointmentDataStore {
 110 |         port dataPort : ~DataAccessPort;
 111 |     }
 112 | 
 113 |     // ---------------- System ----------------
 114 |     part def OnlineAppointmentSystem {
 115 |         part bookingPortal : BookingPortal;
 116 |         part appointmentService : AppointmentService;
 117 |         part resourceScheduler : ResourceScheduler;
 118 |         part waitingListManager : WaitingListManager;
 119 |         part reminderService : ReminderService;
 120 |         part hisGateway : HisGateway;
 121 |         part staffAccessControl : StaffAccessControl;
 122 |         part appointmentDataStore : AppointmentDataStore;
 123 | 
 124 |         connect bookingPortal.bookingPort to appointmentService.bookingPort;
 125 |         connect appointmentService.waitingPort to waitingListManager.waitingPort;
 126 |         connect reminderService.dataPort to appointmentDataStore.dataPort;
 127 |         connect staffAccessControl.sessionPort to resourceScheduler.staffSessionPort;
 128 | 
 129 |         interface confirmedToHis : HisTransferInterface connect
 130 |             sourceEnd ::> appointmentService.hisPort to targetEnd ::> hisGateway.hisPort;
 131 |         interface slotAvailability connect
 132 |             appointmentService.availabilityPort to resourceScheduler.availabilityPort;
 133 |         interface serviceData connect
 134 |             appointmentService.dataPort to appointmentDataStore.dataPort;
 135 |     }
 136 | 
 137 |     // ---------------- Top-level usages ----------------
 138 |     part onlineAppointmentSystem : OnlineAppointmentSystem;
 139 |     part patient : Patient;
 140 |     part clinicStaff : ClinicStaff;
 141 |     part hospitalInformationSystem : HospitalInformationSystem;
 142 |     part smsGateway : SmsGateway;
 143 | 
 144 |     // ---------------- Requirements ----------------
 145 |     requirement <'R-001'> onlineBooking {
 146 |         doc /* Patients shall be able to book, reschedule and cancel appointments online. */
 147 |     }
 148 | 
 149 |     requirement <'R-002'> slotAvailabilityFilter {
 150 |         doc /* The system shall only offer time slots in which the required clinician and examination room are both available. */
 151 |     }
 152 | 
 153 |     requirement <'R-003'> smsReminderLeadTime {
 154 |         doc /* The system shall send an SMS reminder 48 hours before each appointment. */
 155 |         subject reminderService : ReminderService;
 156 |         attribute leadTimeLimit : DurationValue = 48 [h];
 157 |         require constraint { reminderService.reminderLeadTime = leadTimeLimit }
 158 |     }
 159 | 
 160 |     requirement <'R-004'> staffTimeBlocking {
 161 |         doc /* Clinic staff shall be able to block time slots for holidays and training. */
 162 |     }
 163 | 
 164 |     requirement <'R-005'> hisTransfer {
 165 |         doc /* Confirmed appointments shall be transferred to the hospital information system. */
 166 |     }
 167 | 
 168 |     requirement <'R-006'> waitingListRelease {
 169 |         doc /* When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list. */
 170 |     }
 171 | 
 172 |     requirement <'R-007'> bookingPageLoadPerformance {
 173 |         doc /* The booking pages should load quickly even at peak times. */
 174 |         subject bookingPortal : BookingPortal;
 175 |         attribute targetLoadTime : DurationValue;
 176 |     }
 177 | 
 178 |     requirement <'R-008'> gdprPatientDataProcessing {
 179 |         doc /* Patient data shall be processed in accordance with the GDPR. */
 180 |     }
 181 | 
 182 |     requirement <'R-009'> staffTwoFactorAuthentication {
 183 |         doc /* Staff users shall log in with two-factor authentication. */
 184 |     }
 185 | 
 186 |     requirement <'R-010'> highAvailability {
 187 |         doc /* The system should be highly available. */
 188 |     }
 189 | 
 190 |     // ---------------- Satisfaction ----------------
 191 |     satisfy onlineBooking by onlineAppointmentSystem.bookingPortal;
 192 |     satisfy onlineBooking by onlineAppointmentSystem.appointmentService;
 193 | 
 194 |     satisfy slotAvailabilityFilter by onlineAppointmentSystem.resourceScheduler;
 195 | 
 196 |     satisfy smsReminderLeadTime by onlineAppointmentSystem.reminderService;
 197 | 
 198 |     satisfy staffTimeBlocking by onlineAppointmentSystem.resourceScheduler;
 199 | 
 200 |     satisfy hisTransfer by onlineAppointmentSystem.hisGateway;
 201 | 
 202 |     satisfy waitingListRelease by onlineAppointmentSystem.waitingListManager;
 203 | 
 204 |     satisfy bookingPageLoadPerformance by onlineAppointmentSystem.bookingPortal;
 205 | 
 206 |     satisfy gdprPatientDataProcessing by onlineAppointmentSystem.appointmentDataStore;
 207 | 
 208 |     satisfy staffTwoFactorAuthentication by onlineAppointmentSystem.staffAccessControl;
 209 | 
 210 |     satisfy highAvailability by onlineAppointmentSystem.appointmentService;
 211 |     satisfy highAvailability by onlineAppointmentSystem.appointmentDataStore;
 212 | 
 213 |     // ---------------- Verification ----------------
 214 |     verification verifyOnlineBooking {
 215 |         subject testSubject : OnlineAppointmentSystem;
 216 |         objective {
 217 |             verify onlineBooking;
 218 |         }
 219 |     }
 220 | 
 221 |     verification verifySlotAvailability {
 222 |         subject testSubject : OnlineAppointmentSystem;
 223 |         objective {
 224 |             verify slotAvailabilityFilter;
 225 |         }
 226 |     }
 227 | 
 228 |     verification verifyReminderTiming {
 229 |         subject testSubject : OnlineAppointmentSystem;
 230 |         objective {
 231 |             verify smsReminderLeadTime;
 232 |         }
 233 |     }
 234 | 
 235 |     verification verifyStaffBlocking {
 236 |         subject testSubject : OnlineAppointmentSystem;
 237 |         objective {
 238 |             verify staffTimeBlocking;
 239 |         }
 240 |     }
 241 | 
 242 |     verification verifyHisTransfer {
 243 |         subject testSubject : OnlineAppointmentSystem;
 244 |         objective {
 245 |             verify hisTransfer;
 246 |         }
 247 |     }
 248 | 
 249 |     verification verifyWaitingListOffer {
 250 |         subject testSubject : OnlineAppointmentSystem;
 251 |         objective {
 252 |             verify waitingListRelease;
 253 |         }
 254 |     }
 255 | 
 256 |     verification verifyPageLoadPerformance {
 257 |         subject testSubject : OnlineAppointmentSystem;
 258 |         objective {
 259 |             verify bookingPageLoadPerformance;
 260 |         }
 261 |     }
 262 | 
 263 |     verification verifyGdprCompliance {
 264 |         subject testSubject : OnlineAppointmentSystem;
 265 |         objective {
 266 |             verify gdprPatientDataProcessing;
 267 |         }
 268 |     }
 269 | 
 270 |     verification verifyStaffTwoFactor {
 271 |         subject testSubject : OnlineAppointmentSystem;
 272 |         objective {
 273 |             verify staffTwoFactorAuthentication;
 274 |         }
 275 |     }
 276 | 
 277 |     verification verifyHighAvailability {
 278 |         subject testSubject : OnlineAppointmentSystem;
 279 |         objective {
 280 |             verify highAvailability;
 281 |         }
 282 |     }
 283 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

