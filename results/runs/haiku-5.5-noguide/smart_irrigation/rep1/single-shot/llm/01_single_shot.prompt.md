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

<document name="requirements.txt">
SMART IRRIGATION CONTROLLER FOR ORCHARDS - REQUIREMENTS

The irrigation controller waters an apple orchard of 12 hectares divided into six zones. Water comes from a well with an electric pump. The regional weather service is an external data source.

1 Description of the required behaviour

The system shall measure the soil moisture in each zone. The orchard owner currently irrigates manually twice a week. The system shall open the valve of a zone when its soil moisture falls below the configured threshold. The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.

The pump shall only run while at least one zone valve is open. Soil in the orchard is mostly sandy loam. The system shall record the water volume used per zone and per day. The farmer shall be able to view moisture levels and water consumption on a web dashboard.

The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. Sensor nodes shall operate for at least two years on one battery set. The dashboard should be simple enough for farmers with little computer experience.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

