# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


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
  "normalized_text": "The system shall only offer time slots in which the required clinician and examination room are both available.",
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
    "source_quote": "send an SMS reminder 48 hours before each appointment",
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
  "normalized_text": "The system shall require staff users to log in with two-factor authentication.",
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
 "system_name": "ClinicAppointmentBookingSystem",
 "description": "The ClinicAppointmentBookingSystem lets patients book, reschedule and cancel appointments online. It offers only time slots where the required clinician and examination room are both free, and it lets clinic staff block slots for holidays and training. The system sends an SMS reminder 48 hours before each appointment, offers cancelled slots to patients on a waiting list, and transfers confirmed appointments to the hospital information system (HIS). Staff access is protected by two-factor authentication, patient data is processed under the GDPR, booking pages must load quickly at peak times, and the platform must be highly available.",
 "boundary": [
  "Inside: patient-facing booking portal, appointment lifecycle management, slot availability and blocking, staff console, staff authentication, reminder scheduling, waiting-list handling, HIS integration gateway, patient data store, platform runtime",
  "Outside: patients (users of the booking portal), clinic staff (users of the staff console), hospital information system (receives confirmed appointments), SMS provider (delivers reminders and waiting-list offers)"
 ],
 "components": [
  {
   "name": "PatientBookingPortal",
   "usage_name": "patientBookingPortal",
   "description": "Web front end through which patients view offered slots and book, reschedule or cancel appointments. Serves the booking pages that must load quickly.",
   "ports": [
    {
     "name": "patientInteraction",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "TimeSlot",
      "Appointment"
     ]
    },
    {
     "name": "appointmentCommand",
     "port_type": "AppointmentCommandPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "TimeSlot",
      "Appointment"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AppointmentManager",
   "usage_name": "appointmentManager",
   "description": "Core service that manages the appointment lifecycle: booking, rescheduling and cancelling. It coordinates slot queries, HIS transfer, reminder scheduling, waiting-list handling and patient data access.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "AppointmentCommandPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "TimeSlot",
      "Appointment"
     ]
    },
    {
     "name": "slotRequest",
     "port_type": "SlotQueryPort",
     "direction": "inout",
     "items": [
      "TimeSlot"
     ]
    },
    {
     "name": "hisTransfer",
     "port_type": "HisPort",
     "direction": "out",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "waitlistRequest",
     "port_type": "WaitlistPort",
     "direction": "out",
     "items": [
      "WaitlistEntry"
     ]
    },
    {
     "name": "reminderSchedule",
     "port_type": "ReminderPort",
     "direction": "out",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "patientData",
     "port_type": "PatientDataPort",
     "direction": "inout",
     "items": [
      "PatientRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SlotAvailabilityService",
   "usage_name": "slotAvailabilityService",
   "description": "Computes bookable time slots as the intersection of clinician and examination room availability, and stores staff-defined blocks for holidays and training.",
   "ports": [
    {
     "name": "slotService",
     "port_type": "SlotQueryPort",
     "direction": "inout",
     "items": [
      "TimeSlot"
     ]
    },
    {
     "name": "blockInput",
     "port_type": "SlotBlockPort",
     "direction": "in",
     "items": [
      "SlotBlock"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StaffConsole",
   "usage_name": "staffConsole",
   "description": "Web interface for clinic staff to log in and block time slots for holidays and training.",
   "ports": [
    {
     "name": "staffInteraction",
     "port_type": "StaffInteractionPort",
     "direction": "inout",
     "items": [
      "SlotBlock",
      "Credentials"
     ]
    },
    {
     "name": "blockCommand",
     "port_type": "SlotBlockPort",
     "direction": "out",
     "items": [
      "SlotBlock"
     ]
    },
    {
     "name": "authRequest",
     "port_type": "AuthPort",
     "direction": "out",
     "items": [
      "Credentials"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StaffAuthenticationService",
   "usage_name": "staffAuthenticationService",
   "description": "Verifies staff credentials and enforces a second authentication factor before granting access to the staff console.",
   "ports": [
    {
     "name": "authService",
     "port_type": "AuthPort",
     "direction": "in",
     "items": [
      "Credentials"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ReminderService",
   "usage_name": "reminderService",
   "description": "Schedules and dispatches SMS reminders 48 hours before each confirmed appointment.",
   "ports": [
    {
     "name": "reminderIn",
     "port_type": "ReminderPort",
     "direction": "in",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "smsOut",
     "port_type": "SmsPort",
     "direction": "out",
     "items": [
      "Message"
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
   "name": "WaitingListService",
   "usage_name": "waitingListService",
   "description": "Maintains the waiting list and, when an appointment is cancelled, offers the freed slot to waiting patients.",
   "ports": [
    {
     "name": "waitlistIn",
     "port_type": "WaitlistPort",
     "direction": "in",
     "items": [
      "WaitlistEntry"
     ]
    },
    {
     "name": "offerSms",
     "port_type": "SmsPort",
     "direction": "out",
     "items": [
      "Message"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HisIntegrationGateway",
   "usage_name": "hisIntegrationGateway",
   "description": "Adapter that transfers confirmed appointments to the hospital information system.",
   "ports": [
    {
     "name": "hisTransfer",
     "port_type": "HisPort",
     "direction": "in",
     "items": [
      "Appointment"
     ]
    },
    {
     "name": "hisOut",
     "port_type": "HisPort",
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
   "name": "PatientDataStore",
   "usage_name": "patientDataStore",
   "description": "Persistent store for patient records and appointment data, applying GDPR-compliant handling such as minimisation, access control and retention.",
   "ports": [
    {
     "name": "dataAccess",
     "port_type": "PatientDataPort",
     "direction": "inout",
     "items": [
      "PatientRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PlatformRuntime",
   "usage_name": "platformRuntime",
   "description": "Deployment and runtime environment providing redundancy, failover and load distribution so the system remains highly available.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "Patient",
   "usage_name": "patient",
   "description": "External actor who books, reschedules and cancels appointments through the online portal.",
   "ports": [
    {
     "name": "patientUi",
     "port_type": "PatientInteractionPort",
     "direction": "inout",
     "items": [
      "BookingRequest",
      "TimeSlot",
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
   "description": "External actor who uses the staff console to block time slots.",
   "ports": [
    {
     "name": "staffUi",
     "port_type": "StaffInteractionPort",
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
   "usage_name": "hospitalInformationSystem",
   "description": "External hospital information system that receives confirmed appointments.",
   "ports": [
    {
     "name": "hisIn",
     "port_type": "HisPort",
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
   "name": "SmsProvider",
   "usage_name": "smsProvider",
   "description": "External SMS delivery service used for reminders and waiting-list offers.",
   "ports": [
    {
     "name": "smsIn",
     "port_type": "SmsPort",
     "direction": "in",
     "items": [
      "Message"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "PatientInteractionPort",
  "AppointmentCommandPort",
  "SlotQueryPort",
  "SlotBlockPort",
  "StaffInteractionPort",
  "AuthPort",
  "ReminderPort",
  "SmsPort",
  "WaitlistPort",
  "HisPort",
  "PatientDataPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "patientToPortal",
   "source": "patient.patientUi",
   "target": "patientBookingPortal.patientInteraction",
   "description": "Patient interacts with the booking portal."
  },
  {
   "name": "portalToManager",
   "source": "patientBookingPortal.appointmentCommand",
   "target": "appointmentManager.commandIn",
   "description": "Booking, rescheduling and cancellation requests, with slot exchange."
  },
  {
   "name": "managerToSlots",
   "source": "appointmentManager.slotRequest",
   "target": "slotAvailabilityService.slotService",
   "description": "Request for bookable slots that are free for both clinician and room."
  },
  {
   "name": "staffToAuth",
   "source": "staffConsole.authRequest",
   "target": "staffAuthenticationService.authService",
   "description": "Staff login with two-factor verification."
  },
  {
   "name": "staffToBlocks",
   "source": "staffConsole.blockCommand",
   "target": "slotAvailabilityService.blockInput",
   "description": "Staff submit holiday and training slot blocks."
  },
  {
   "name": "managerToReminders",
   "source": "appointmentManager.reminderSchedule",
   "target": "reminderService.reminderIn",
   "description": "Confirmed appointments are scheduled for reminder dispatch."
  },
  {
   "name": "managerToWaitlist",
   "source": "appointmentManager.waitlistRequest",
   "target": "waitingListService.waitlistIn",
   "description": "Waiting-list entries and freed slots after cancellation."
  },
  {
   "name": "managerToHis",
   "source": "appointmentManager.hisTransfer",
   "target": "hisIntegrationGateway.hisTransfer",
   "description": "Confirmed appointments forwarded to the gateway."
  },
  {
   "name": "gatewayToHis",
   "source": "hisIntegrationGateway.hisOut",
   "target": "hospitalInformationSystem.hisIn",
   "description": "Gateway transfers confirmed appointments to the HIS."
  },
  {
   "name": "managerToData",
   "source": "appointmentManager.patientData",
   "target": "patientDataStore.dataAccess",
   "description": "Read and write of patient and appointment records."
  },
  {
   "name": "reminderToSms",
   "source": "reminderService.smsOut",
   "target": "smsProvider.smsIn",
   "description": "Reminder SMS dispatched to the SMS provider."
  },
  {
   "name": "waitlistToSms",
   "source": "waitingListService.offerSms",
   "target": "smsProvider.smsIn",
   "description": "Freed-slot offers sent to waiting patients by SMS."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "appointmentManager",
    "patientBookingPortal"
   ],
   "rationale": "The appointment manager implements booking, rescheduling and cancellation logic; the portal provides the patient-facing entry point. Shared because both are required for online self-service."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "slotAvailabilityService"
   ],
   "rationale": "Only this component intersects clinician and room availability to determine bookable slots."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "reminderService"
   ],
   "rationale": "Only this component schedules and sends reminders at the 48-hour lead time."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "staffConsole",
    "slotAvailabilityService"
   ],
   "rationale": "Staff enter blocks through the console; the availability service stores them and excludes blocked time from offered slots. Shared between input and effect."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "hisIntegrationGateway"
   ],
   "rationale": "Only the gateway adapts and transfers confirmed appointments to the HIS."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "waitingListService"
   ],
   "rationale": "Only the waiting-list service maintains the queue and offers freed slots on cancellation."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "patientBookingPortal"
   ],
   "rationale": "Booking page responsiveness, including at peak load, is determined by the portal's delivery of booking pages."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "patientDataStore"
   ],
   "rationale": "Patient data storage and handling is where GDPR obligations on processing are realised."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "staffAuthenticationService"
   ],
   "rationale": "Only the authentication service enforces two-factor login for staff."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "platformRuntime"
   ],
   "rationale": "Redundancy, failover and load distribution are provided by the runtime platform."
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
   "name": "verifySlotIntersection",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Test cases where clinician or room is busy, confirming no slot is offered unless both are free."
  },
  {
   "name": "verifyReminderLeadTime",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Schedule appointments and confirm SMS dispatch occurs 48 hours before each appointment."
  },
  {
   "name": "verifyStaffSlotBlocking",
   "requirement_ids": [
    "R-004"
   ],
   "method": "demonstration",
   "description": "Staff block holiday and training periods and confirm the blocked slots are not offered to patients."
  },
  {
   "name": "verifyHisTransfer",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Confirm every confirmed appointment reaches the HIS interface with correct content."
  },
  {
   "name": "verifyWaitingListOffer",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Cancel an appointment with waiting patients and confirm the freed slot is offered to them."
  },
  {
   "name": "verifyBookingPageLoadTime",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Load testing at projected peak concurrency, measuring booking page load time against the agreed target."
  },
  {
   "name": "verifyGdprCompliance",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review of data processing records, lawful basis, retention, access control and data subject rights handling."
  },
  {
   "name": "verifyTwoFactorStaffLogin",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Confirm staff login fails without the second factor and succeeds with both factors."
  },
  {
   "name": "verifyHighAvailability",
   "requirement_ids": [
    "R-010"
   ],
   "method": "analysis",
   "description": "Availability modelling of the redundant deployment and failover, checked against an agreed availability target."
  }
 ],
 "assumptions": [
  "A single clinic or site is in scope; multi-site resource scheduling is not considered.",
  "Patients authenticate or are identified before booking; the identification method is not specified in the requirements.",
  "Staff two-factor authentication uses a password plus a one-time code; the specific second factor is not specified.",
  "SMS is delivered through an external SMS provider; the provider and delivery protocol are not specified.",
  "Reminder timing is relative to the appointment start time in the clinic's local time zone.",
  "The waiting list is served first-come, first-served, and a freed slot is offered to the next eligible patient(s).",
  "Confirmed appointments are transferred to the HIS in near real time; the transfer protocol and message format are determined by the HIS interface, which is not specified.",
  "Rescheduling and cancellation are treated as cancel-then-book, so a cancellation during rescheduling can trigger a waiting-list offer.",
  "Patients may cancel or reschedule until a clinic-defined cut-off; the cut-off is not specified.",
  "Quantitative targets for booking page load time and availability (for example, a percentile response time and an uptime percentage) are not specified and must be agreed with stakeholders.",
  "Patient data is stored within the EU or an adequate jurisdiction, and the lawful basis for processing is health-care provision; these are assumed to satisfy GDPR.",
  "The system does not handle payments, insurance or clinical records beyond appointment data.",
  "Audit logging of staff actions and patient data access is required for GDPR accountability; it is assumed but not stated in the requirements.",
  "The platform runtime provides redundant instances and failover; the specific cloud or hosting topology is not decided at the logical level."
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

