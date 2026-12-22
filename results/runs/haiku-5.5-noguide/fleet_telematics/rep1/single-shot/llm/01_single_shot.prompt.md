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
# Truck Fleet Telematics System - Requirements

The telematics system tracks a fleet of 200 refrigerated trucks and supports dispatchers and drivers. The customer's transport management system (TMS) is external.

## 1. Description of the required behaviour

Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). Trucks operate across the EU. The system shall log the cargo temperature every 2 minutes (FT-02). The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).

Dispatchers shall see all trucks on a live map (FT-04). Drivers shall receive new transport orders on the in-cab tablet (FT-05). The system shall download driving and rest times from the digital tachograph (FT-06).

Delivery confirmations shall be forwarded to the customer TMS (FT-07). The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). Driver location data outside working hours shall not be visible to dispatchers (FT-09).

The backend shall provide a REST API for integration with third-party TMS products (FT-10).

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

