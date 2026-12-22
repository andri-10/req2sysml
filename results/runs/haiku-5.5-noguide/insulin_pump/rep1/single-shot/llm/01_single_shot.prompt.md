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
# Ambulatory Insulin Pump - Requirements

The ambulatory insulin pump delivers basal and bolus insulin to patients with type 1 diabetes. A continuous glucose monitor (CGM) and the patient's smartphone are external devices.

## 1. Background

This specification covers the pump only, not the infusion set.

## 2. Functional requirements

- **IP-01**: The pump shall deliver basal insulin according to a programmable 24-hour profile.
- **IP-02**: The patient shall be able to request a bolus dose between 0.05 and 25 units.
- **IP-03**: The pump shall receive glucose readings from the CGM every 5 minutes.
- **IP-04**: The pump shall suspend basal delivery when the CGM glucose value falls below 70 mg/dL.
- **IP-05**: The pump shall display the remaining insulin, the battery status and the last bolus.

## 3. Non-functional requirements

- **IP-06**: The pump shall detect an occlusion and alarm before more than 1 unit of insulin is missed.
- **IP-07**: A single fault shall not result in delivery of more than 0.5 units of insulin above the programmed amount.
- **IP-08**: Delivery accuracy shall be within ±5 % for bolus volumes of 1 unit or more.
- **IP-09**: The pump shall warn the patient at least 4 hours before the battery or the reservoir is depleted.
- **IP-10**: Only paired devices shall be able to send commands to the pump.
- **IP-11**: The pump software shall be developed according to IEC 62304 class C.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

