# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- WT-1: The system shall dose hypochlorite proportionally to the measured water flow.
- WT-2: The system shall correct the dose to keep the residual free chlorine at the outlet at 0.3 mg/L.
- WT-3: The system shall raise an alarm when the residual chlorine is below 0.1 mg/L or above 0.6 mg/L for more than 5 minutes.
- WT-4: The system shall warn the operator when the hypochlorite tank level falls below 15 %.
- WT-5: The system shall transmit measured values and alarms to the utility SCADA system.
- WT-6: Operators shall be able to switch between automatic and manual dosing on the local HMI.
- WT-7: Dosing shall stop automatically when the water flow is zero.
- WT-8: The chlorine analyser shall have a measurement accuracy of ±0.02 mg/L.
- WT-9: Remote access to the controller shall be protected according to IEC 62443 security level 2.
- WT-10: Records of chlorine values shall be retained for at least 3 years to meet drinking water regulations.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

