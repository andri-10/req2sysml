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
THEMAS - THE ENERGY MANAGEMENT SYSTEM
SOFTWARE REQUIREMENTS SPECIFICATION - EXCERPT

Source: THEMAS Software Requirements Specification (D_THEMAS_SRS_001, 1998-10-14) as included in
the PURE dataset (Ferrari, Spagnolo and Gnesi, 2017; Zenodo record 1414117, CC BY 4.0). Excerpt
prepared for the Req2SysML benchmark: selected paragraphs only, sentences verbatim except for the
repair of broken words caused by text extraction (e.g. "t he" -> "the").

The THEMAS system controls the heating and cooling units of a building with four quadrants on each
floor. Only those conditions expressed with the imperative "shall" are to be interpreted as binding
requirements.

2.5.1 Operating System Assumptions

The THEMAS system shall be designed to run on the Microsoft Windows NT operating system.

3.1.1 Initialization

The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. The definitions of the individual heating and cooling systems reside in an initialization file.

Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.

There shall be a maximum number of heating or cooling units that can be on at any given time.

The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit.

3.1.2 Initialize System

When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on.

3.1.3 Validate Temperature

The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range.

3.1.4 Monitor Temperature

The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values.

When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit.

3.1.5 Determine Utilization

When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. The information in these events will be used for creating statistical reports.

3.1.7 Generate Alarm

There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits.

3.1.9 Change Thermostat Setting

The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system.

3.1.10 Generate Reports

The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month.

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

