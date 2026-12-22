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
  "normalized_text": "The system shall offer only time slots in which both the required clinician and the required examination room are available.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall send an SMS reminder 48 hours before each appointment.",
  "normalized_text": "The system shall send an SMS reminder 48 hours before each appointment.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "reminder lead time",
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
  "normalized_text": "The booking pages should load quickly, including at peak times.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "Patient data shall be processed in accordance with the GDPR.",
  "normalized_text": "The system shall process patient data in accordance with the GDPR.",
  "type": "non-functional",
  "subtype": "privacy",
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
 "system_name": "OnlineAppointmentSystem",
 "description": "The OnlineAppointmentSystem lets patients book, reschedule and cancel clinic appointments online and lets clinic staff block time for holidays and training. It offers only slots in which both the required clinician and examination room are free, sends SMS reminders 48 hours before appointments, and offers cancelled slots to waiting-list patients. Confirmed appointments are transferred to the external hospital information system (HIS). Patient data is handled under GDPR, staff log in with two-factor authentication, and the system is designed for high availability and fast booking-page loading.",
 "boundary": [
  "Inside: BookingPortal, AppointmentService, ResourceScheduler, WaitingListManager, ReminderService, HisGateway, StaffAccessControl, AppointmentDataStore",
  "Outside: Patient, ClinicStaff, HospitalInformationSystem (HIS), SmsGateway",
  "Outside: clinician and examination-room master data sources, which are assumed to be provided to ResourceScheduler",
  "Outside: the SMS delivery network and its provider contract"
 ],
 "components": [
  {
   "name": "BookingPortal",
   "usage_name": "bookingPortal",
   "description": "Patient-facing web pages for booking, rescheduling and cancelling appointments. Responsible for page responsiveness.",
   "ports": [
    {
     "name": "bookingPort",
     "port_type": "BookingPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "Appointment"
     ]
    }
   ],
   "attributes": [
    {
     "name": "targetPageLoadTime",
     "type": "DurationValue",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "AppointmentService",
   "usage_name": "appointmentService",
   "description": "Core booking logic: creates, reschedules and cancels appointments, and coordinates availability checks, HIS transfer, waiting-list release and persistence.",
   "ports": [
    {
     "name": "bookingPort",
     "port_type": "BookingPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "Appointment"
     ]
    },
    {
     "name": "availabilityPort",
     "port_type": "AvailabilityPort",
     "direction": "inout",
     "items": [
      "SlotOffer"
     ]
    },
    {
     "name": "hisPort",
     "port_type": "HisTransferPort",
     "direction": "out",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "waitingPort",
     "port_type": "WaitingListPort",
     "direction": "inout",
     "items": [
      "FreedSlot"
     ]
    },
    {
     "name": "dataPort",
     "port_type": "DataAccessPort",
     "direction": "inout",
     "items": [
      "Appointment",
      "PatientRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ResourceScheduler",
   "usage_name": "resourceScheduler",
   "description": "Maintains clinician and examination-room availability and blocked time. Produces only slots in which both the clinician and the room are free.",
   "ports": [
    {
     "name": "availabilityPort",
     "port_type": "AvailabilityPort",
     "direction": "inout",
     "items": [
      "SlotOffer"
     ]
    },
    {
     "name": "staffSessionPort",
     "port_type": "StaffSessionPort",
     "direction": "in",
     "items": [
      "StaffSession"
     ]
    },
    {
     "name": "staffBlockPort",
     "port_type": "StaffBlockPort",
     "direction": "in",
     "items": [
      "TimeBlock"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WaitingListManager",
   "usage_name": "waitingListManager",
   "description": "Maintains the waiting list and selects patients to offer a freed slot to when an appointment is cancelled.",
   "ports": [
    {
     "name": "waitingPort",
     "port_type": "WaitingListPort",
     "direction": "inout",
     "items": [
      "FreedSlot"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ReminderService",
   "usage_name": "reminderService",
   "description": "Schedules and dispatches SMS reminders for each appointment at the configured lead time.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "DataAccessPort",
     "direction": "inout",
     "items": [
      "Appointment",
      "PatientRecord"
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
   "name": "HisGateway",
   "usage_name": "hisGateway",
   "description": "Adapter that transfers confirmed appointments to the hospital information system.",
   "ports": [
    {
     "name": "hisPort",
     "port_type": "HisTransferPort",
     "direction": "in",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "hisLink",
     "port_type": "HisLinkPort",
     "direction": "out",
     "items": [
      "Appointment"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StaffAccessControl",
   "usage_name": "staffAccessControl",
   "description": "Authenticates staff users with two-factor authentication and issues staff sessions for privileged operations.",
   "ports": [
    {
     "name": "loginPort",
     "port_type": "StaffAuthPort",
     "direction": "in",
     "items": [
      "Credential"
     ]
    },
    {
     "name": "sessionPort",
     "port_type": "StaffSessionPort",
     "direction": "out",
     "items": [
      "StaffSession"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AppointmentDataStore",
   "usage_name": "appointmentDataStore",
   "description": "Persistent storage of appointments, waiting list entries and patient records, with GDPR controls for retention, access and erasure.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "DataAccessPort",
     "direction": "inout",
     "items": [
      "Appointment",
      "PatientRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "External actor: patient who books, reschedules and cancels appointments.",
   "ports": [
    {
     "name": "bookingPort",
     "port_type": "BookingPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "Appointment"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ClinicStaff",
   "usage_name": "clinicStaff",
   "description": "External actor: clinic staff who log in and block time slots.",
   "ports": [
    {
     "name": "loginPort",
     "port_type": "StaffAuthPort",
     "direction": "out",
     "items": [
      "Credential"
     ]
    },
    {
     "name": "blockPort",
     "port_type": "StaffBlockPort",
     "direction": "out",
     "items": [
      "TimeBlock"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "HospitalInformationSystem",
   "usage_name": "hospitalInformationSystem",
   "description": "External actor: hospital information system that receives confirmed appointments.",
   "ports": [
    {
     "name": "hisLink",
     "port_type": "HisLinkPort",
     "direction": "in",
     "items": [
      "Appointment"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "SmsGateway",
   "usage_name": "smsGateway",
   "description": "External actor: SMS delivery provider.",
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
  }
 ],
 "port_types": [
  "BookingPort",
  "AvailabilityPort",
  "HisTransferPort",
  "HisLinkPort",
  "WaitingListPort",
  "DataAccessPort",
  "SmsPort",
  "StaffAuthPort",
  "StaffSessionPort",
  "StaffBlockPort"
 ],
 "interfaces": [
  "HisTransferInterface",
  "SmsDeliveryInterface"
 ],
 "connections": [
  {
   "name": "patientBooking",
   "source": "patient.bookingPort",
   "target": "bookingPortal.bookingPort",
   "description": "Patient books, reschedules or cancels through the web pages."
  },
  {
   "name": "bookingToService",
   "source": "bookingPortal.bookingPort",
   "target": "appointmentService.bookingPort",
   "description": "Booking requests forwarded to the appointment logic."
  },
  {
   "name": "slotAvailability",
   "source": "appointmentService.availabilityPort",
   "target": "resourceScheduler.availabilityPort",
   "description": "Requests for slots that have both clinician and room free."
  },
  {
   "name": "confirmedToHis",
   "source": "appointmentService.hisPort",
   "target": "hisGateway.hisPort",
   "interface": "HisTransferInterface",
   "description": "Confirmed appointments passed to the HIS adapter."
  },
  {
   "name": "hisOutbound",
   "source": "hisGateway.hisLink",
   "target": "hospitalInformationSystem.hisLink",
   "interface": "HisTransferInterface",
   "description": "Appointment records delivered to the hospital information system."
  },
  {
   "name": "cancelledSlotRelease",
   "source": "appointmentService.waitingPort",
   "target": "waitingListManager.waitingPort",
   "description": "A cancelled slot is passed to the waiting list for offering."
  },
  {
   "name": "serviceData",
   "source": "appointmentService.dataPort",
   "target": "appointmentDataStore.dataPort",
   "description": "Appointment and patient data persistence."
  },
  {
   "name": "reminderData",
   "source": "reminderService.dataPort",
   "target": "appointmentDataStore.dataPort",
   "description": "Reminder service reads upcoming appointments."
  },
  {
   "name": "reminderSms",
   "source": "reminderService.smsPort",
   "target": "smsGateway.smsPort",
   "interface": "SmsDeliveryInterface",
   "description": "Reminder SMS messages sent to the SMS provider."
  },
  {
   "name": "staffLogin",
   "source": "clinicStaff.loginPort",
   "target": "staffAccessControl.loginPort",
   "description": "Staff submit credentials and second factor."
  },
  {
   "name": "staffSession",
   "source": "staffAccessControl.sessionPort",
   "target": "resourceScheduler.staffSessionPort",
   "description": "Authenticated staff session authorises block operations."
  },
  {
   "name": "staffBlocks",
   "source": "clinicStaff.blockPort",
   "target": "resourceScheduler.staffBlockPort",
   "description": "Staff submit holiday and training time blocks."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "bookingPortal",
    "appointmentService"
   ],
   "rationale": "The web pages provide online booking, rescheduling and cancellation; the appointment service implements the operations."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "resourceScheduler"
   ],
   "rationale": "Only the resource scheduler knows clinician and room availability, so it filters offered slots to those where both are free."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "reminderService"
   ],
   "rationale": "The reminder service owns the 48-hour lead time and SMS dispatch."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "resourceScheduler"
   ],
   "rationale": "Staff block requests are applied to the slot calendar in the resource scheduler."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "hisGateway"
   ],
   "rationale": "The HIS gateway performs the transfer of confirmed appointments."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "waitingListManager"
   ],
   "rationale": "The waiting list manager selects patients for the freed slot."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "bookingPortal"
   ],
   "rationale": "Page load performance is a property of the patient-facing booking pages."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "appointmentDataStore"
   ],
   "rationale": "GDPR obligations on patient data are enforced where the data is stored and accessed."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "staffAccessControl"
   ],
   "rationale": "Staff authentication with two-factor is the responsibility of the access control component."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "appointmentService",
    "appointmentDataStore"
   ],
   "rationale": "Availability depends on the stateless booking logic being replicable and on the data store being redundant."
  }
 ],
 "verifications": [
  {
   "name": "verifyOnlineBooking",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "End-to-end tests of book, reschedule and cancel through the patient web pages."
  },
  {
   "name": "verifySlotAvailability",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Create conflicting clinician and room bookings and confirm no offered slot violates either resource."
  },
  {
   "name": "verifyReminderTiming",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Create appointments and check the SMS is dispatched at 48 hours before the start time."
  },
  {
   "name": "verifyStaffBlocking",
   "requirement_ids": [
    "R-004"
   ],
   "method": "demonstration",
   "description": "Staff block holiday and training periods and confirm the blocked slots are not offered."
  },
  {
   "name": "verifyHisTransfer",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Confirm each confirmed appointment reaches the HIS interface with the correct data."
  },
  {
   "name": "verifyWaitingListOffer",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Cancel an appointment and confirm the freed slot is offered to waiting-list patients."
  },
  {
   "name": "verifyPageLoadPerformance",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Load test booking pages at simulated peak traffic and measure response times against the agreed target."
  },
  {
   "name": "verifyGdprCompliance",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review data processing records, retention, access controls and erasure procedures against GDPR."
  },
  {
   "name": "verifyStaffTwoFactor",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Attempt staff login with a missing or invalid second factor and confirm access is refused."
  },
  {
   "name": "verifyHighAvailability",
   "requirement_ids": [
    "R-010"
   ],
   "method": "analysis",
   "description": "Analyse the redundancy architecture and compute expected availability against the agreed target."
  }
 ],
 "assumptions": [
  "The SMS provider is an external system; the system only dispatches messages to it.",
  "The HIS interface protocol and message format are not specified and are assumed to be provided by the HIS.",
  "Clinician and examination-room master data are maintained outside the system and provided to ResourceScheduler.",
  "Staff blocking requests are authorised by the staff session issued by StaffAccessControl.",
  "The waiting list is persisted in AppointmentDataStore; ordering policy (e.g. first-come-first-served) is not specified.",
  "Offers of freed slots to waiting-list patients are delivered through the booking channel; delivery channel is not specified.",
  "Two-factor authentication method (e.g. TOTP or SMS code) is not specified.",
  "No numeric page-load target or availability target is given; targets are to be agreed with stakeholders.",
  "The system is assumed to be a single logical deployment; physical deployment, hosting and redundancy mechanisms are out of scope at this level.",
  "Patients provide a mobile number for SMS reminders; consent handling falls under GDPR (R-008) and is assumed to be captured at booking.",
  "Rescheduling is treated as cancel-and-rebook internally, so freed slots from rescheduling are also released to the waiting list."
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

