```json
{
  "system_name": "AppointmentBookingSystem",
  "description": "A web-based appointment booking system for a clinic. Patients book, reschedule and cancel appointments online; the system offers only slots where both the required clinician and examination room are free, sends an SMS reminder 48 hours before each appointment, lets staff block slots for holidays and training, manages a waiting list that is offered freed slots on cancellation, and transfers confirmed appointments to the hospital information system. Staff access is protected by two-factor authentication, patient data is processed according to GDPR, and the booking front end is designed for fast page loads at peak times and high availability.",
  "boundary": [
    "Inside: patient booking web portal, staff web console, booking service, availability service (clinician and room resources, blocked slots), waiting list service, reminder service, HIS integration adapter, staff authentication service, appointment data store.",
    "Outside (external): Patient (human actor), ClinicStaff (human actor), SMS gateway provider, hospital information system (HIS), external identity/second-factor delivery channel (if the authenticator is not integrated in the system).",
    "Outside: clinician and room master data ownership beyond what is held as availability data; HIS internal processing; patient devices and networks."
  ],
  "components": [
    {
      "name": "Patient",
      "usage_name": "patient",
      "description": "External actor who books, reschedules, cancels appointments and joins the waiting list.",
      "parent": null,
      "ports": [
        {"name": "portalAccess", "port_type": "PatientInteractionPort", "direction": "inout", "items": ["BookingRequest", "BookingResponse", "WaitingListOffer"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ClinicStaff",
      "usage_name": "clinicStaff",
      "description": "External actor who blocks time slots for holidays and training and logs in with two-factor authentication.",
      "parent": null,
      "ports": [
        {"name": "consoleAccess", "port_type": "StaffInteractionPort", "direction": "inout", "items": ["BlockRequest", "Credentials", "SecondFactorCode"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "SmsGateway",
      "usage_name": "smsGateway",
      "description": "External SMS provider used to deliver reminders to patients.",
      "parent": null,
      "ports": [
        {"name": "smsIn", "port_type": "SmsDeliveryPort", "direction": "in", "items": ["SmsMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "HospitalInformationSystem",
      "usage_name": "his",
      "description": "External hospital information system (HIS) receiving confirmed appointments.",
      "parent": null,
      "ports": [
        {"name": "hisIn", "port_type": "HisInterfacePort", "direction": "in", "items": ["AppointmentRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PatientPortal",
      "usage_name": "patientPortal",
      "description": "Web front end for patients to book, reschedule, cancel and join the waiting list. Serves booking pages with caching and scalable delivery to meet peak-time load expectations.",
      "parent": null,
      "ports": [
        {"name": "patientUi", "port_type": "PatientInteractionPort", "direction": "inout", "items": ["BookingRequest", "BookingResponse", "WaitingListOffer"]},
        {"name": "bookingOut", "port_type": "BookingServicePort", "direction": "inout", "items": ["BookingRequest", "BookingResponse", "SlotQuery", "SlotList"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "StaffConsole",
      "usage_name": "staffConsole",
      "description": "Web front end for clinic staff to block and unblock time slots; access only after successful two-factor authentication.",
      "parent": null,
      "ports": [
        {"name": "staffUi", "port_type": "StaffInteractionPort", "direction": "inout", "items": ["BlockRequest", "Credentials", "SecondFactorCode"]},
        {"name": "authOut", "port_type": "AuthenticationPort", "direction": "inout", "items": ["Credentials", "SecondFactorCode", "SessionToken"]},
        {"name": "availabilityOut", "port_type": "AvailabilityPort", "direction": "out", "items": ["BlockRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "StaffAuthenticationService",
      "usage_name": "staffAuth",
      "description": "Authenticates staff users with password plus a second factor and issues sessions.",
      "parent": null,
      "ports": [
        {"name": "authIn", "port_type": "AuthenticationPort", "direction": "inout", "items": ["Credentials", "SecondFactorCode", "SessionToken"]}
      ],
      "attributes": [
        {"name": "requiredFactors", "type": "Integer", "value": "2", "unit": null, "source_requirement": "R-009"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AvailabilityService",
      "usage_name": "availabilityService",
      "description": "Maintains clinician, examination room and blocked-slot data and computes slots where both clinician and room are free.",
      "parent": null,
      "ports": [
        {"name": "availabilityIn", "port_type": "AvailabilityPort", "direction": "inout", "items": ["BlockRequest", "SlotQuery", "SlotList", "SlotReservation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BookingService",
      "usage_name": "bookingService",
      "description": "Core logic for booking, rescheduling and cancelling appointments; reserves slots through the availability service and publishes cancellations and confirmations.",
      "parent": null,
      "ports": [
        {"name": "bookingIn", "port_type": "BookingServicePort", "direction": "inout", "items": ["BookingRequest", "BookingResponse", "SlotQuery", "SlotList"]},
        {"name": "availabilityClient", "port_type": "AvailabilityPort", "direction": "inout", "items": ["SlotQuery", "SlotList", "SlotReservation"]},
        {"name": "waitingListClient", "port_type": "WaitingListPort", "direction": "out", "items": ["CancellationEvent"]},
        {"name": "hisClient", "port_type": "HisAdapterPort", "direction": "out", "items": ["AppointmentRecord"]},
        {"name": "storeClient", "port_type": "DataAccessPort", "direction": "inout", "items": ["AppointmentRecord", "PatientRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "WaitingListService",
      "usage_name": "waitingListService",
      "description": "Maintains the waiting list and, upon cancellation events, offers the freed slot to waiting patients.",
      "parent": null,
      "ports": [
        {"name": "cancellationIn", "port_type": "WaitingListPort", "direction": "in", "items": ["CancellationEvent"]},
        {"name": "offerOut", "port_type": "PatientNotificationPort", "direction": "out", "items": ["WaitingListOffer"]},
        {"name": "storeClient", "port_type": "DataAccessPort", "direction": "inout", "items": ["WaitingListEntry"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ReminderService",
      "usage_name": "reminderService",
      "description": "Schedules and sends SMS reminders 48 hours before each appointment and cancels reminders for cancelled or rescheduled appointments.",
      "parent": null,
      "ports": [
        {"name": "storeClient", "port_type": "DataAccessPort", "direction": "inout", "items": ["AppointmentRecord", "PatientRecord"]},
        {"name": "smsOut", "port_type": "SmsDeliveryPort", "direction": "out", "items": ["SmsMessage"]}
      ],
      "attributes": [
        {"name": "reminderLeadTime", "type": "DurationValue", "value": "48", "unit": "hours", "source_requirement": "R-003"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HisAdapter",
      "usage_name": "hisAdapter",
      "description": "Transfers confirmed appointments to the HIS, with retry on failure.",
      "parent": null,
      "ports": [
        {"name": "adapterIn", "port_type": "HisAdapterPort", "direction": "in", "items": ["AppointmentRecord"]},
        {"name": "hisOut", "port_type": "HisInterfacePort", "direction": "out", "items": ["AppointmentRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AppointmentDataStore",
      "usage_name": "dataStore",
      "description": "Persistent, replicated and access-controlled storage of appointments, patient data and waiting list entries. Applies GDPR measures (encryption, retention, erasure, audit logging).",
      "parent": null,
      "ports": [
        {"name": "dataIn", "port_type": "DataAccessPort", "direction": "inout", "items": ["AppointmentRecord", "PatientRecord", "WaitingListEntry"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": [
    "PatientInteractionPort",
    "StaffInteractionPort",
    "BookingServicePort",
    "AvailabilityPort",
    "AuthenticationPort",
    "WaitingListPort",
    "PatientNotificationPort",
    "HisAdapterPort",
    "HisInterfacePort",
    "SmsDeliveryPort",
    "DataAccessPort"
  ],
  "interfaces": [
    "PatientInteractionInterface",
    "StaffInteractionInterface",
    "BookingInterface",
    "AvailabilityInterface",
    "AuthenticationInterface",
    "WaitingListInterface",
    "HisAdapterInterface",
    "HisInterface",
    "SmsInterface",
    "DataAccessInterface"
  ],
  "connections": [
    {"name": "patientToPortal", "source": "patient.portalAccess", "target": "patientPortal.patientUi", "interface": "PatientInteractionInterface", "description": "Patient uses the web portal."},
    {"name": "staffToConsole", "source": "clinicStaff.consoleAccess", "target": "staffConsole.staffUi", "interface": "StaffInteractionInterface", "description": "Staff uses the console."},
    {"name": "portalToBooking", "source": "patientPortal.bookingOut", "target": "bookingService.bookingIn", "interface": "BookingInterface", "description": "Portal forwards booking, reschedule, cancel and slot queries."},
    {"name": "consoleToAuth", "source": "staffConsole.authOut", "target": "staffAuth.authIn", "interface": "AuthenticationInterface", "description": "Two-factor login of staff."},
    {"name": "consoleToAvailability", "source": "staffConsole.availabilityOut", "target": "availabilityService.availabilityIn", "interface": "AvailabilityInterface", "description": "Staff slot blocking."},
    {"name": "bookingToAvailability", "source": "bookingService.availabilityClient", "target": "availabilityService.availabilityIn", "interface": "AvailabilityInterface", "description": "Slot lookup and reservation."},
    {"name": "bookingToWaitingList", "source": "bookingService.waitingListClient", "target": "waitingListService.cancellationIn", "interface": "WaitingListInterface", "description": "Cancellation events trigger waiting list offers."},
    {"name": "bookingToHisAdapter", "source": "bookingService.hisClient", "target": "hisAdapter.adapterIn", "interface": "HisAdapterInterface", "description": "Confirmed appointments handed to HIS adapter."},
    {"name": "adapterToHis", "source": "hisAdapter.hisOut", "target": "his.hisIn", "interface": "HisInterface", "description": "Transfer to HIS."},
    {"name": "waitingListToPatient", "source": "waitingListService.offerOut", "target": "patientPortal.patientUi", "interface": "PatientInteractionInterface", "description": "Freed slot offer delivered to waiting patient via the portal channel."},
    {"name": "reminderToSms", "source": "reminderService.smsOut", "target": "smsGateway.smsIn", "interface": "SmsInterface", "description": "Reminder SMS delivery."},
    {"name": "bookingToStore", "source": "bookingService.storeClient", "target": "dataStore.dataIn", "interface": "DataAccessInterface", "description": "Persist appointments."},
    {"name": "waitingListToStore", "source": "waitingListService.storeClient", "target": "dataStore.dataIn", "interface": "DataAccessInterface", "description": "Persist waiting list."},
    {"name": "reminderToStore", "source": "reminderService.storeClient", "target": "dataStore.dataIn", "interface": "DataAccessInterface", "description": "Read appointments and patient phone numbers."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["patientPortal", "bookingService"], "rationale": "Portal provides the online UI; booking service implements book, reschedule, cancel logic."},
    {"requirement_id": "R-002", "components": ["availabilityService"], "rationale": "Computes slots from joint clinician and room availability."},
    {"requirement_id": "R-003", "components": ["reminderService"], "rationale": "Schedules and sends SMS 48 hours before appointments."},
    {"requirement_id": "R-004", "components": ["staffConsole", "availabilityService"], "rationale": "Console captures blocks; availability service stores and applies them."},
    {"requirement_id": "R-005", "components": ["hisAdapter"], "rationale": "Dedicated adapter transfers confirmed appointments to the HIS."},
    {"requirement_id": "R-006", "components": ["waitingListService"], "rationale": "Reacts to cancellation events and offers freed slots."},
    {"requirement_id": "R-007", "components": ["patientPortal"], "rationale": "Booking pages are served by the portal, where caching and scaling are applied."},
    {"requirement_id": "R-008", "components": ["dataStore"], "rationale": "Patient data is persisted here; GDPR controls (encryption, retention, erasure, audit) are concentrated in the store."},
    {"requirement_id": "R-009", "components": ["staffAuth"], "rationale": "Enforces password plus second factor for staff."},
    {"requirement_id": "R-010", "components": ["patientPortal", "bookingService", "dataStore"], "rationale": "Core booking path (portal, booking service, store) is deployed redundantly to be highly available."}
  ],
  "verifications": [
    {"name": "bookRescheduleCancelTest", "requirement_ids": ["R-001"], "method": "test", "description": "End-to-end tests of booking, rescheduling and cancelling via the portal."},
    {"name": "slotAvailabilityTest", "requirement_ids": ["R-002"], "method": "test", "description": "Test that offered slots exclude times where clinician or room is unavailable."},
    {"name": "reminderTimingTest", "requirement_ids": ["R-003"], "method": "test", "description": "Test with simulated clock and SMS gateway that reminders are sent 48 hours before the appointment."},
    {"name": "slotBlockingDemo", "requirement_ids": ["R-004"], "method": "demonstration", "description": "Demonstrate staff blocking a slot for holiday and training and that it is no longer offered."},
    {"name": "hisTransferTest", "requirement_ids": ["R-005"], "method": "test", "description": "Test transfer of confirmed appointments to a HIS simulator, including retry."},
    {"name": "waitingListOfferTest", "requirement_ids": ["R-006"], "method": "test", "description": "Cancel an appointment and check that waiting-list patients receive an offer."},
    {"name": "peakLoadTest", "requirement_ids": ["R-007"], "method": "test", "description": "Load test of booking pages at peak volume against the agreed page-load target."},
    {"name": "gdprReview", "requirement_ids": ["R-008"], "method": "inspection", "description": "Review of data processing, retention, erasure, consent and encryption against GDPR."},
    {"name": "twoFactorLoginTest", "requirement_ids": ["R-009"], "method": "test", "description": "Verify staff cannot access the console without a valid second factor."},
    {"name": "availabilityAnalysis", "requirement_ids": ["R-010"], "method": "analysis", "description": "Availability analysis of the redundant deployment and failover test against the agreed availability target."}
  ],
  "assumptions": [
    "R-007 ('quickly') and R-010 ('highly available') are unquantified; targets (e.g. page load time, uptime percentage) must be agreed with stakeholders and are not set as attribute values.",
    "Patients are not required to authenticate with two-factor; only staff are (R-009).",
    "Waiting-list offers are delivered to patients through the patient portal channel; the notification channel (e.g. SMS or email) is not specified.",
    "Patients can join the waiting list via the portal; the requirement only states that a waiting list exists.",
    "A booking is considered confirmed when slot reservation succeeds; confirmed appointments are pushed to the HIS by the booking service via the HIS adapter.",
    "The HIS offers an interface that accepts appointment records; protocol and format are unspecified.",
    "Reminders are not sent for cancelled appointments and are rescheduled when appointments are rescheduled.",
    "Patient phone numbers are collected at booking and stored in the data store.",
    "Clinician and room availability is maintained inside the AvailabilityService; no external resource planning system is assumed.",
    "Staff authentication is performed by an internal service rather than an external identity provider.",
    "GDPR compliance (R-008) is realised mainly in the data store (encryption, retention, erasure, audit) and procedural measures; consent handling in the portal is assumed to be an organisational matter.",
    "High availability is achieved through redundancy of the booking path (portal, booking service, data store); deployment details are physical design and not modelled here.",
    "Patient-facing access control (e.g. patient identification) is by simple identification at booking, not specified in the requirements.",
    "The waitingListToPatient connection reuses the PatientInteractionPort on the portal; PatientNotificationPort on the waiting list service is typed differently, so an adapter in the portal is assumed.",
    "Patient and ClinicStaff external actors are modelled as parts with external true."
  ]
}
```