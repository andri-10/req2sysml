# SYSTEM

[stage:single_shot] You are an expert SysML v2 modeler and requirements engineer. You write
syntactically valid SysML v2 textual notation accepted by the OMG SysML v2 Pilot Implementation. You
never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Read the requirements document below and produce, in one step, a complete SysML v2 model of the system:
requirements (one requirement usage per source requirement, with the original requirement ID as the
short name, e.g. `requirement <'REQ-001'> name`, or `<'R-001'>`, `<'R-002'>` ... in document order when
the source has no IDs), part definitions and usages, ports, connections, attributes and constraints,
satisfaction relationships for every requirement and verification cases for every requirement.

<document name="requirements.md">
# Outpatient Appointment Scheduling System - Requirements

The scheduling system manages outpatient appointments for a regional hospital with 14 clinics. The hospital information system (HIS) holds patient records and is external.

## 1. Description of the required behaviour

Patients shall be able to book, reschedule and cancel appointments online. Some clinics currently book appointments by telephone only. The system shall only offer time slots in which the required clinician and examination room are both available. The system shall send an SMS reminder 48 hours before each appointment.

Clinic staff shall be able to block time slots for holidays and training. The hospital wants to reduce no-shows. Confirmed appointments shall be transferred to the hospital information system. When an appointment is cancelled, the system shall offer the freed slot to patients on the waiting list.

The booking pages should load quickly even at peak times. Patient data shall be processed in accordance with the GDPR. Staff users shall log in with two-factor authentication.

The system should be highly available.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

