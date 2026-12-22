# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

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

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "R-001",
  "original_text": "Patients shall be able to book, reschedule and cancel appointments online.",
  "normalized_text": "The system shall allow patients to book, reschedule and cancel appointments online.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall only offer time slots in which the required clinician and examination room are both available.",
  "normalized_text": "The system shall only offer time slots in which the required clinician and the required examination room are both available.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall send an SMS reminder 48 hours before each appointment.",
  "normalized_text": "The system shall send an SMS reminder to the patient 48 hours before each appointment.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reminder lead time before appointment",
    "operator": "=",
    "value": "48",
    "unit": "hours",
    "source_quote": "48 hours before each appointment",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-004",
  "original_text": "Clinic staff shall be able to block time slots for holidays and training.",
  "normalized_text": "The system shall allow clinic staff to block time slots for holidays and training.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "Confirmed appointments shall be transferred to the hospital information system.",
  "normalized_text": "The system shall transfer confirmed appointments to the hospital information system (HIS).",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "original_text": "When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.",
  "normalized_text": "When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The booking pages should load quickly even at peak times.",
  "normalized_text": "The system should load the booking pages quickly, including at peak times.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "Patient data shall be processed in accordance with the GDPR.",
  "normalized_text": "The system shall process patient data in accordance with the GDPR.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "R-009",
  "original_text": "Staff users shall log in with two-factor authentication.",
  "normalized_text": "The system shall require staff users to log in using two-factor authentication.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "R-010",
  "original_text": "The system should be highly available.",
  "normalized_text": "The system should be highly available.",
  "type": "non-functional",
  "subtype": "availability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ClinicAppointmentSystem",
 "description": "A web-based appointment management system for a clinic. Patients book, reschedule and cancel appointments through a patient portal. An availability service offers only slots where both the required clinician and the required examination room are free, and it honours staff-defined blocks for holidays and training. Cancelled slots are offered to waiting-list patients. A notification service sends SMS reminders 48 hours before each appointment and the waiting-list offers. Confirmed appointments are transferred to the hospital information system (HIS) through a dedicated connector. Staff access to the console is protected by two-factor authentication. All patient data is held in a single repository designed for GDPR compliance.",
 "boundary": [
  "Inside: patient portal, staff console, authentication service, booking service, availability service, waiting-list service, notification service, HIS connector, appointment repository",
  "Outside (external actors): patients, clinic staff, the hospital information system (HIS), and the SMS gateway provider",
  "Outside: clinical records and billing, which stay in the HIS"
 ],
 "components": [
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "External actor who books, reschedules and cancels appointments and receives SMS messages.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "SlotList"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ClinicStaff",
   "usage_name": "clinicStaff",
   "description": "External actor who logs in with two-factor authentication and blocks slots for holidays and training.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "SlotBlock",
      "Credentials"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "HospitalInformationSystem",
   "usage_name": "his",
   "description": "External hospital information system that receives confirmed appointments.",
   "ports": [
    {
     "name": "hisPort",
     "port_type": "HisExchangePort",
     "direction": "inout",
     "items": [
      "AppointmentRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SmsGateway",
   "usage_name": "smsGateway",
   "description": "External SMS provider that delivers messages to patients.",
   "ports": [
    {
     "name": "smsPort",
     "port_type": "SmsPort",
     "direction": "in",
     "items": [
      "SmsMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PatientPortal",
   "usage_name": "patientPortal",
   "description": "Web front end through which patients browse offered slots and book, reschedule and cancel appointments. It serves booking pages and must stay responsive at peak load.",
   "ports": [
    {
     "name": "userPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "SlotList"
     ]
    },
    {
     "name": "bookingPort",
     "port_type": "BookingPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "BookingResult",
      "SlotList"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StaffConsole",
   "usage_name": "staffConsole",
   "description": "Web front end for clinic staff to define and remove slot blocks for holidays and training. Access is gated by the authentication service.",
   "ports": [
    {
     "name": "userPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "SlotBlock",
      "Credentials"
     ]
    },
    {
     "name": "authPort",
     "port_type": "AuthPort",
     "direction": "inout",
     "items": [
      "Credentials",
      "AuthToken"
     ]
    },
    {
     "name": "blockPort",
     "port_type": "BlockPort",
     "direction": "inout",
     "items": [
      "SlotBlock"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AuthenticationService",
   "usage_name": "authenticationService",
   "description": "Authenticates staff users with a password plus a second factor and issues session tokens.",
   "ports": [
    {
     "name": "authPort",
     "port_type": "AuthPort",
     "direction": "inout",
     "items": [
      "Credentials",
      "AuthToken"
     ]
    }
   ],
   "attributes": [
    {
     "name": "requiredFactors",
     "type": "Integer",
     "value": "2",
     "source_requirement": "R-009"
    }
   ],
   "external": false
  },
  {
   "name": "BookingService",
   "usage_name": "bookingService",
   "description": "Orchestrates booking, rescheduling and cancellation. It queries the availability service for slots, persists appointments, notifies the waiting-list service on cancellation, and passes confirmed appointments to the HIS connector.",
   "ports": [
    {
     "name": "portalPort",
     "port_type": "BookingPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "BookingResult",
      "SlotList"
     ]
    },
    {
     "name": "availabilityPort",
     "port_type": "SlotQueryPort",
     "direction": "inout",
     "items": [
      "SlotQuery",
      "SlotList"
     ]
    },
    {
     "name": "dataPort",
     "port_type": "AppointmentDataPort",
     "direction": "inout",
     "items": [
      "AppointmentRecord"
     ]
    },
    {
     "name": "waitlistPort",
     "port_type": "WaitlistPort",
     "direction": "inout",
     "items": [
      "FreedSlot",
      "BookingRequest"
     ]
    },
    {
     "name": "hisPort",
     "port_type": "HisTransferPort",
     "direction": "out",
     "items": [
      "AppointmentRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AvailabilityService",
   "usage_name": "availabilityService",
   "description": "Computes bookable slots as the intersection of clinician availability and examination room availability, excluding staff-defined blocks. It also stores slot blocks.",
   "ports": [
    {
     "name": "queryPort",
     "port_type": "SlotQueryPort",
     "direction": "inout",
     "items": [
      "SlotQuery",
      "SlotList"
     ]
    },
    {
     "name": "blockPort",
     "port_type": "BlockPort",
     "direction": "inout",
     "items": [
      "SlotBlock"
     ]
    },
    {
     "name": "dataPort",
     "port_type": "AppointmentDataPort",
     "direction": "inout",
     "items": [
      "AppointmentRecord",
      "SlotBlock"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WaitlistService",
   "usage_name": "waitlistService",
   "description": "Maintains the waiting list. When a slot is freed by a cancellation, it offers the slot to waiting patients through the notification service.",
   "ports": [
    {
     "name": "bookingPort",
     "port_type": "WaitlistPort",
     "direction": "inout",
     "items": [
      "FreedSlot",
      "BookingRequest"
     ]
    },
    {
     "name": "dataPort",
     "port_type": "AppointmentDataPort",
     "direction": "inout",
     "items": [
      "WaitlistEntry"
     ]
    },
    {
     "name": "notifyPort",
     "port_type": "NotificationPort",
     "direction": "out",
     "items": [
      "SlotOffer"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "NotificationService",
   "usage_name": "notificationService",
   "description": "Sends SMS messages: the reminder 48 hours before each appointment, and waiting-list slot offers.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "AppointmentDataPort",
     "direction": "inout",
     "items": [
      "AppointmentRecord"
     ]
    },
    {
     "name": "offerPort",
     "port_type": "NotificationPort",
     "direction": "in",
     "items": [
      "SlotOffer"
     ]
    },
    {
     "name": "smsPort",
     "port_type": "SmsPort",
     "direction": "out",
     "items": [
      "SmsMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "reminderLeadTime",
     "type": "DurationValue",
     "value": "48",
     "unit": "hours",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "HisConnector",
   "usage_name": "hisConnector",
   "description": "Transfers confirmed appointments to the HIS and retries on failure.",
   "ports": [
    {
     "name": "bookingPort",
     "port_type": "HisTransferPort",
     "direction": "in",
     "items": [
      "AppointmentRecord"
     ]
    },
    {
     "name": "hisPort",
     "port_type": "HisExchangePort",
     "direction": "inout",
     "items": [
      "AppointmentRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PatientDataStore",
   "usage_name": "patientDataStore",
   "description": "Persistent store for appointments, slot blocks, waiting-list entries and patient contact data. It applies GDPR measures such as encryption at rest, retention and deletion, and access logging.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "AppointmentDataPort",
     "direction": "inout",
     "items": [
      "AppointmentRecord",
      "SlotBlock",
      "WaitlistEntry"
     ]
    }
   ],
   "attributes": [],
   "external": false
  }
 ],
 "port_types": [
  "UserInteractionPort",
  "BookingPort",
  "SlotQueryPort",
  "BlockPort",
  "AuthPort",
  "AppointmentDataPort",
  "WaitlistPort",
  "NotificationPort",
  "SmsPort",
  "HisTransferPort",
  "HisExchangePort"
 ],
 "interfaces": [
  "UserInteractionInterface",
  "BookingInterface",
  "SlotQueryInterface",
  "BlockInterface",
  "AuthInterface",
  "DataAccessInterface",
  "WaitlistInterface",
  "NotificationInterface",
  "SmsInterface",
  "HisTransferInterface",
  "HisExchangeInterface"
 ],
 "connections": [
  {
   "name": "patientToPortal",
   "source": "patient.uiPort",
   "target": "patientPortal.userPort",
   "interface": "UserInteractionInterface",
   "description": "Patient uses the web portal."
  },
  {
   "name": "staffToConsole",
   "source": "clinicStaff.uiPort",
   "target": "staffConsole.userPort",
   "interface": "UserInteractionInterface",
   "description": "Staff use the console."
  },
  {
   "name": "portalToBooking",
   "source": "patientPortal.bookingPort",
   "target": "bookingService.portalPort",
   "interface": "BookingInterface",
   "description": "Booking, rescheduling and cancellation requests and results."
  },
  {
   "name": "consoleToAuth",
   "source": "staffConsole.authPort",
   "target": "authenticationService.authPort",
   "interface": "AuthInterface",
   "description": "Two-factor login of staff."
  },
  {
   "name": "consoleToAvailability",
   "source": "staffConsole.blockPort",
   "target": "availabilityService.blockPort",
   "interface": "BlockInterface",
   "description": "Staff create slot blocks."
  },
  {
   "name": "bookingToAvailability",
   "source": "bookingService.availabilityPort",
   "target": "availabilityService.queryPort",
   "interface": "SlotQueryInterface",
   "description": "Query of bookable slots."
  },
  {
   "name": "bookingToStore",
   "source": "bookingService.dataPort",
   "target": "patientDataStore.dataPort",
   "interface": "DataAccessInterface",
   "description": "Persist appointments."
  },
  {
   "name": "availabilityToStore",
   "source": "availabilityService.dataPort",
   "target": "patientDataStore.dataPort",
   "interface": "DataAccessInterface",
   "description": "Read appointments and read and write slot blocks."
  },
  {
   "name": "bookingToWaitlist",
   "source": "bookingService.waitlistPort",
   "target": "waitlistService.bookingPort",
   "interface": "WaitlistInterface",
   "description": "Freed slots and waiting-list bookings."
  },
  {
   "name": "waitlistToStore",
   "source": "waitlistService.dataPort",
   "target": "patientDataStore.dataPort",
   "interface": "DataAccessInterface",
   "description": "Persist waiting-list entries."
  },
  {
   "name": "waitlistToNotification",
   "source": "waitlistService.notifyPort",
   "target": "notificationService.offerPort",
   "interface": "NotificationInterface",
   "description": "Slot offers to be sent by SMS."
  },
  {
   "name": "notificationToStore",
   "source": "notificationService.dataPort",
   "target": "patientDataStore.dataPort",
   "interface": "DataAccessInterface",
   "description": "Read upcoming appointments for reminders."
  },
  {
   "name": "notificationToSms",
   "source": "notificationService.smsPort",
   "target": "smsGateway.smsPort",
   "interface": "SmsInterface",
   "description": "SMS delivery."
  },
  {
   "name": "bookingToHisConnector",
   "source": "bookingService.hisPort",
   "target": "hisConnector.bookingPort",
   "interface": "HisTransferInterface",
   "description": "Confirmed appointments to transfer."
  },
  {
   "name": "hisConnectorToHis",
   "source": "hisConnector.hisPort",
   "target": "his.hisPort",
   "interface": "HisExchangeInterface",
   "description": "Appointment transfer to the HIS."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "bookingService",
    "patientPortal"
   ],
   "rationale": "The portal is the patient-facing channel; the booking service implements the book, reschedule and cancel logic."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "availabilityService"
   ],
   "rationale": "It intersects clinician and examination room availability to produce offered slots."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "notificationService"
   ],
   "rationale": "It schedules and sends the SMS reminder 48 hours before each appointment."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "staffConsole",
    "availabilityService"
   ],
   "rationale": "Staff define blocks in the console; the availability service applies them when computing slots."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "hisConnector"
   ],
   "rationale": "It transfers confirmed appointments to the HIS."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "waitlistService"
   ],
   "rationale": "It offers freed slots to waiting-list patients."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "patientPortal"
   ],
   "rationale": "The portal serves the booking pages, so page load performance is allocated to it."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "patientDataStore"
   ],
   "rationale": "All patient data is persisted here, so GDPR controls such as encryption, retention, deletion and access logging are concentrated here."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "authenticationService"
   ],
   "rationale": "It enforces two-factor login for staff users."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "bookingService",
    "patientDataStore"
   ],
   "rationale": "These are the critical path for booking, so redundancy and failover are applied to them."
  }
 ],
 "verifications": [
  {
   "name": "verifyOnlineBookingLifecycle",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "End-to-end tests of booking, rescheduling and cancelling an appointment through the portal."
  },
  {
   "name": "verifySlotAvailabilityIntersection",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Test with combinations of clinician and room availability, and check that only slots where both are free are offered."
  },
  {
   "name": "verifyReminderLeadTime",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Create appointments and check that the SMS is sent 48 hours before the start time."
  },
  {
   "name": "verifySlotBlocking",
   "requirement_ids": [
    "R-004"
   ],
   "method": "demonstration",
   "description": "Staff block a slot for a holiday and for training, and the slot is no longer offered to patients."
  },
  {
   "name": "verifyHisTransfer",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Confirm an appointment and check that the HIS test instance receives it."
  },
  {
   "name": "verifyWaitlistOffer",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Cancel an appointment and check that waiting-list patients receive an offer for the freed slot."
  },
  {
   "name": "verifyPagePerformance",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Load test at simulated peak concurrency, with the page load threshold agreed with the stakeholder (see assumptions)."
  },
  {
   "name": "verifyGdprCompliance",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review data processing records, the consent, retention and deletion mechanisms, encryption and access logs against the GDPR."
  },
  {
   "name": "verifyTwoFactorLogin",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Check that staff login is refused without a valid second factor."
  },
  {
   "name": "verifyAvailability",
   "requirement_ids": [
    "R-010"
   ],
   "method": "analysis",
   "description": "Availability analysis of the redundant deployment against the agreed target, plus a failover demonstration."
  }
 ],
 "assumptions": [
  "R-007 ('quickly', 'peak times') and R-010 ('highly available') give no numbers, so no quantitative attributes are modelled. Thresholds (for example page load time, peak concurrent users, availability percentage) must be agreed with the stakeholder before verification.",
  "R-008 only names the GDPR. It is assumed to translate into encryption at rest and in transit, retention and deletion, consent handling and access logging. These are concentrated in PatientDataStore, but all components that touch patient data must also comply.",
  "R-009 does not name the second factor. It is assumed to be a password plus a one-time code. Patients are assumed not to need two-factor authentication.",
  "Patients are assumed to book without a login, or with a simple login outside the scope of R-009. No patient account component is modelled.",
  "Slot blocks are applied to the clinician and/or examination room and are stored in the PatientDataStore by the AvailabilityService.",
  "Waiting-list offers are sent by SMS through the NotificationService, and the first patient to accept gets the slot. The offer policy is not specified.",
  "The HIS transfer is triggered when an appointment is confirmed, is one-way, and is retried on failure. The HIS interface format is unknown.",
  "The SMS reminder is sent to the patient's mobile number stored at booking. An SMS gateway provider is an external system.",
  "A single logical data store holds appointments, blocks, waiting-list entries and patient contact data. Deployment-level redundancy for R-010 is a physical-architecture decision outside this logical model.",
  "Clinician and examination room master data (calendars, working hours) is assumed to be held in the PatientDataStore and maintained by clinic staff. No separate resource management component is modelled.",
  "Rescheduling is treated as a cancellation of the old slot (which triggers the waiting-list offer) and a new booking."
 ]
}

Model requirements:
- One `requirement <'ID'> name { doc /* original text */ ... }` usage per requirement listed above, using
  exactly these IDs (no additions, no omissions).
- Part definitions, part usages, ports, items, connections/interfaces and attributes from the architecture.
- One `satisfy <requirement> by <system>.<part>;` statement for every allocation in the architecture.
- Verification cases (`verification ... { subject ...; objective { verify <requirement>; } }`) covering
  every requirement according to the architecture's verification entries.
- Measurable constraints from the requirements as attributes / `require constraint` where the subject
  attribute exists. Do not invent values that are not in the requirements.

Return ONLY the SysML v2 model in a single ```sysml code block.

