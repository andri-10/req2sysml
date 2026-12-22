```json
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
      "parent": null,
      "ports": [
        {"name": "bookingPort", "port_type": "BookingPort", "direction": "inout", "items": ["BookingRequest", "Appointment"]}
      ],
      "attributes": [
        {"name": "targetPageLoadTime", "type": "DurationValue", "value": null, "unit": null, "source_requirement": "R-007"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AppointmentService",
      "usage_name": "appointmentService",
      "description": "Core booking logic: creates, reschedules and cancels appointments, and coordinates availability checks, HIS transfer, waiting-list release and persistence.",
      "parent": null,
      "ports": [
        {"name": "bookingPort", "port_type": "BookingPort", "direction": "inout", "items": ["BookingRequest", "Appointment"]},
        {"name": "availabilityPort", "port_type": "AvailabilityPort", "direction": "inout", "items": ["SlotOffer"]},
        {"name": "hisPort", "port_type": "HisTransferPort", "direction": "out", "items": ["Appointment"]},
        {"name": "waitingPort", "port_type": "WaitingListPort", "direction": "inout", "items": ["FreedSlot"]},
        {"name": "dataPort", "port_type": "DataAccessPort", "direction": "inout", "items": ["Appointment", "PatientRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ResourceScheduler",
      "usage_name": "resourceScheduler",
      "description": "Maintains clinician and examination-room availability and blocked time. Produces only slots in which both the clinician and the room are free.",
      "parent": null,
      "ports": [
        {"name": "availabilityPort", "port_type": "AvailabilityPort", "direction": "inout", "items": ["SlotOffer"]},
        {"name": "staffSessionPort", "port_type": "StaffSessionPort", "direction": "in", "items": ["StaffSession"]},
        {"name": "staffBlockPort", "port_type": "StaffBlockPort", "direction": "in", "items": ["TimeBlock"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "WaitingListManager",
      "usage_name": "waitingListManager",
      "description": "Maintains the waiting list and selects patients to offer a freed slot to when an appointment is cancelled.",
      "parent": null,
      "ports": [
        {"name": "waitingPort", "port_type": "WaitingListPort", "direction": "inout", "items": ["FreedSlot"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ReminderService",
      "usage_name": "reminderService",
      "description": "Schedules and dispatches SMS reminders for each appointment at the configured lead time.",
      "parent": null,
      "ports": [
        {"name": "dataPort", "port_type": "DataAccessPort", "direction": "inout", "items": ["Appointment", "PatientRecord"]},
        {"name": "smsPort", "port_type": "SmsPort", "direction": "out", "items": ["SmsMessage"]}
      ],
      "attributes": [
        {"name": "reminderLeadTime", "type": "DurationValue", "value": 48, "unit": "hours", "source_requirement": "R-003"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HisGateway",
      "usage_name": "hisGateway",
      "description": "Adapter that transfers confirmed appointments to the hospital information system.",
      "parent": null,
      "ports": [
        {"name": "hisPort", "port_type": "HisTransferPort", "direction": "in", "items": ["Appointment"]},
        {"name": "hisLink", "port_type": "HisLinkPort", "direction": "out", "items": ["Appointment"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "StaffAccessControl",
      "usage_name": "staffAccessControl",
      "description": "Authenticates staff users with two-factor authentication and issues staff sessions for privileged operations.",
      "parent": null,
      "ports": [
        {"name": "loginPort", "port_type": "StaffAuthPort", "direction": "in", "items": ["Credential"]},
        {"name": "sessionPort", "port_type": "StaffSessionPort", "direction": "out", "items": ["StaffSession"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AppointmentDataStore",
      "usage_name": "appointmentDataStore",
      "description": "Persistent storage of appointments, waiting list entries and patient records, with GDPR controls for retention, access and erasure.",
      "parent": null,
      "ports": [
        {"name": "dataPort", "port_type": "DataAccessPort", "direction": "inout", "items": ["Appointment", "PatientRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Patient",
      "usage_name": "patient",
      "description": "External actor: patient who books, reschedules and cancels appointments.",
      "parent": null,
      "ports": [
        {"name": "bookingPort", "port_type": "BookingPort", "direction": "inout", "items": ["BookingRequest", "Appointment"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ClinicStaff",
      "usage_name": "clinicStaff",
      "description": "External actor: clinic staff who log in and block time slots.",
      "parent": null,
      "ports": [
        {"name": "loginPort", "port_type": "StaffAuthPort", "direction": "out", "items": ["Credential"]},
        {"name": "blockPort", "port_type": "StaffBlockPort", "direction": "out", "items": ["TimeBlock"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "HospitalInformationSystem",
      "usage_name": "hospitalInformationSystem",
      "description": "External actor: hospital information system that receives confirmed appointments.",
      "parent": null,
      "ports": [
        {"name": "hisLink", "port_type": "HisLinkPort", "direction": "in", "items": ["Appointment"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "SmsGateway",
      "usage_name": "smsGateway",
      "description": "External actor: SMS delivery provider.",
      "parent": null,
      "ports": [
        {"name": "smsPort", "port_type": "SmsPort", "direction": "in", "items": ["SmsMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
    {"name": "patientBooking", "source": "patient.bookingPort", "target": "bookingPortal.bookingPort", "interface": null, "description": "Patient books, reschedules or cancels through the web pages."},
    {"name": "bookingToService", "source": "bookingPortal.bookingPort", "target": "appointmentService.bookingPort", "interface": null, "description": "Booking requests forwarded to the appointment logic."},
    {"name": "slotAvailability", "source": "appointmentService.availabilityPort", "target": "resourceScheduler.availabilityPort", "interface": null, "description": "Requests for slots that have both clinician and room free."},
    {"name": "confirmedToHis", "source": "appointmentService.hisPort", "target": "hisGateway.hisPort", "interface": "HisTransferInterface", "description": "Confirmed appointments passed to the HIS adapter."},
    {"name": "hisOutbound", "source": "hisGateway.hisLink", "target": "hospitalInformationSystem.hisLink", "interface": "HisTransferInterface", "description": "Appointment records delivered to the hospital information system."},
    {"name": "cancelledSlotRelease", "source": "appointmentService.waitingPort", "target": "waitingListManager.waitingPort", "interface": null, "description": "A cancelled slot is passed to the waiting list for offering."},
    {"name": "serviceData", "source": "appointmentService.dataPort", "target": "appointmentDataStore.dataPort", "interface": null, "description": "Appointment and patient data persistence."},
    {"name": "reminderData", "source": "reminderService.dataPort", "target": "appointmentDataStore.dataPort", "interface": null, "description": "Reminder service reads upcoming appointments."},
    {"name": "reminderSms", "source": "reminderService.smsPort", "target": "smsGateway.smsPort", "interface": "SmsDeliveryInterface", "description": "Reminder SMS messages sent to the SMS provider."},
    {"name": "staffLogin", "source": "clinicStaff.loginPort", "target": "staffAccessControl.loginPort", "interface": null, "description": "Staff submit credentials and second factor."},
    {"name": "staffSession", "source": "staffAccessControl.sessionPort", "target": "resourceScheduler.staffSessionPort", "interface": null, "description": "Authenticated staff session authorises block operations."},
    {"name": "staffBlocks", "source": "clinicStaff.blockPort", "target": "resourceScheduler.staffBlockPort", "interface": null, "description": "Staff submit holiday and training time blocks."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["bookingPortal", "appointmentService"], "rationale": "The web pages provide online booking, rescheduling and cancellation; the appointment service implements the operations."},
    {"requirement_id": "R-002", "components": ["resourceScheduler"], "rationale": "Only the resource scheduler knows clinician and room availability, so it filters offered slots to those where both are free."},
    {"requirement_id": "R-003", "components": ["reminderService"], "rationale": "The reminder service owns the 48-hour lead time and SMS dispatch."},
    {"requirement_id": "R-004", "components": ["resourceScheduler"], "rationale": "Staff block requests are applied to the slot calendar in the resource scheduler."},
    {"requirement_id": "R-005", "components": ["hisGateway"], "rationale": "The HIS gateway performs the transfer of confirmed appointments."},
    {"requirement_id": "R-006", "components": ["waitingListManager"], "rationale": "The waiting list manager selects patients for the freed slot."},
    {"requirement_id": "R-007", "components": ["bookingPortal"], "rationale": "Page load performance is a property of the patient-facing booking pages."},
    {"requirement_id": "R-008", "components": ["appointmentDataStore"], "rationale": "GDPR obligations on patient data are enforced where the data is stored and accessed."},
    {"requirement_id": "R-009", "components": ["staffAccessControl"], "rationale": "Staff authentication with two-factor is the responsibility of the access control component."},
    {"requirement_id": "R-010", "components": ["appointmentService", "appointmentDataStore"], "rationale": "Availability depends on the stateless booking logic being replicable and on the data store being redundant."}
  ],
  "verifications": [
    {"name": "verifyOnlineBooking", "requirement_ids": ["R-001"], "method": "test", "description": "End-to-end tests of book, reschedule and cancel through the patient web pages."},
    {"name": "verifySlotAvailability", "requirement_ids": ["R-002"], "method": "test", "description": "Create conflicting clinician and room bookings and confirm no offered slot violates either resource."},
    {"name": "verifyReminderTiming", "requirement_ids": ["R-003"], "method": "test", "description": "Create appointments and check the SMS is dispatched at 48 hours before the start time."},
    {"name": "verifyStaffBlocking", "requirement_ids": ["R-004"], "method": "demonstration", "description": "Staff block holiday and training periods and confirm the blocked slots are not offered."},
    {"name": "verifyHisTransfer", "requirement_ids": ["R-005"], "method": "test", "description": "Confirm each confirmed appointment reaches the HIS interface with the correct data."},
    {"name": "verifyWaitingListOffer", "requirement_ids": ["R-006"], "method": "test", "description": "Cancel an appointment and confirm the freed slot is offered to waiting-list patients."},
    {"name": "verifyPageLoadPerformance", "requirement_ids": ["R-007"], "method": "test", "description": "Load test booking pages at simulated peak traffic and measure response times against the agreed target."},
    {"name": "verifyGdprCompliance", "requirement_ids": ["R-008"], "method": "inspection", "description": "Review data processing records, retention, access controls and erasure procedures against GDPR."},
    {"name": "verifyStaffTwoFactor", "requirement_ids": ["R-009"], "method": "test", "description": "Attempt staff login with a missing or invalid second factor and confirm access is refused."},
    {"name": "verifyHighAvailability", "requirement_ids": ["R-010"], "method": "analysis", "description": "Analyse the redundancy architecture and compute expected availability against the agreed target."}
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
```