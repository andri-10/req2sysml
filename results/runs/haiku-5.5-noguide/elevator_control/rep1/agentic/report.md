# Req2SysML run `haiku-5.5-noguide/elevator_control/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.pdf`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 5 (repair calls: 1); tokens in/out: 25665/48362; cost: $0.0288

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | True |
| Syntax errors | 3 | 0 |
| Unresolved references | 10 | 0 |
| Other semantic errors | 20 | 0 |
| Warnings | 0 | 0 |

Repair attempts: 1; stop reason: `valid`

| Iteration | Valid | Errors | Unchanged | Lost IDs |
|---|---|---|---|---|
| 0 | False | 33 | False | - |
| 1 | True | 0 | False | - |

## 2. Requirements

- Extracted: 11 (6 functional, 5 non-functional)
- With ambiguity indicators: 11
- With inferred (not extracted) content: 7

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- The model represents one car's control chain under a shared group controller. Replication per car in a multi-car group is implied but not modelled explicitly.
- Hall call and car call registration are performed by the passenger; the physical button hardware is not modelled.
- The estimated-arrival-time algorithm is not specified and is treated as an internal behaviour of the group controller.
- Peak traffic is not defined quantitatively. The waiting-time verification assumes a representative peak traffic profile.
- Rated load and rated speed values are not given, so overload and overspeed are expressed as percentages only.
- Overload indication is a local signal in the car (for example a display or buzzer). It is not modelled as a separate component.
- The obstruction sensor is part of the door controller's sensing function and is not modelled as a separate component.
- The safety gear is a mechanical overspeed governor and safety gear assembly that signals the drive to stop. The electrical trip is modelled as a SafetyTrip signal.
- The fire signal is supplied by an external FireAlarmSystem. Building fire-control logic is outside the boundary.
- The 24-hour service centre is an external staffed service. Its availability is not verified by this installation.
- EN 81-20 compliance is treated as an installation-wide property verified by inspection and documentation review, not by a single component's behaviour.
- Car and landing hardware, hoistway, and machine room equipment are outside the logical boundary and are not decomposed.
