# Req2SysML run `haiku-5.5/elevator_control/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.pdf`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 19436/34586; cost: $0.0206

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

- Extracted: 11 (6 functional, 5 non-functional)
- With ambiguity indicators: 11
- With inferred (not extracted) content: 0

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- The group controller estimates arrival time from car position, direction, and the committed stop list. The exact ETA algorithm is not specified.
- Hall calls originate from landing devices. Those devices are outside the modelled boundary and no hall-call interface port is modelled.
- The fire signal is a discrete recall command from an external fire-alarm system. Its signal protocol and whether it is fail-safe are not specified.
- Car load is measured by a weighing or load-sensing device inside the car. Rated load is not given, so the 110 % threshold is applied to rated load as a ratio.
- Rated speed is not given. The 115 % overspeed threshold is applied to rated speed, and the safety gear monitors speed independently of the drive.
- Obstruction detection is a function of the door system and is not modelled as a separate sensor component.
- Each car has its own car controller, drive, door system, load monitor, safety gear, and intercom. The group controller is the only shared component.
- The emergency intercom is powered from a backup source so it works during a building power failure. This is not stated in the requirements.
- Peak traffic is treated as a defined traffic profile for the EL-2.1 analysis. The profile itself is not given.
- Acceleration limit EL-2.3 is applied to measured car acceleration in normal operation, not to emergency stops.
- EN 81-20 is treated as an installation-wide obligation allocated to the top-level installation. No component-level clause mapping is specified.
