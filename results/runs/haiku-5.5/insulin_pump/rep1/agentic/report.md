# Req2SysML run `haiku-5.5/insulin_pump/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 22518/30263; cost: $0.0190

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | True | True |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `valid`

## 2. Requirements

- Extracted: 11 (5 functional, 6 non-functional)
- With ambiguity indicators: 11
- With inferred (not extracted) content: 4

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- Basal profile segment rates and bolus delivery mechanics are not specified; they are treated as design details of the basal scheduler and delivery mechanism.
- Occlusion detection method (for example pressure sensing or delivery-time monitoring) is not specified; the occlusion detector consumes delivery reports as its sensing input.
- The 1-unit missed-volume limit for occlusion alarms and the 0.5-unit single-fault limit are treated as design targets for the respective monitors.
- The 4-hour depletion warning is assumed to be based on remaining reservoir or battery life at the current delivery rate, computed by the status monitor.
- Battery and reservoir levels are assumed to be sensed internally and not provided by external systems.
- The local pump user interface is routed through the pairing manager so that all command sources are checked against the paired-device rule of IP-10.
- Glucose values are assumed to be expressed in mg/dL as in IP-04; no unit conversion is modelled.
- The requirement does not state when basal delivery resumes after a low-glucose suspension; resumption logic is left to the glucose safety guard and basal scheduler design.
- Bolus accuracy (IP-08) is interpreted as applying to the delivery mechanism; the 1-unit minimum for accuracy is treated as the bolus volume threshold above which the tolerance applies.
- The IEC 62304 class C requirement (IP-11) is allocated to the pump controller as the software-level owner; it is verified by process inspection rather than product test.
- Multiple sources are assumed to be permitted into a single input port (for example deliveryMechanism.doseIn and userInterface.alarmIn), representing shared signal paths.
- Patient, CGM sensor and paired device are modelled as external actors with interaction ports; their internal behaviour is out of scope.
