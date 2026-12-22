# Req2SysML run `haiku-5.5-noguide/traffic_intersection/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 5 (repair calls: 1); tokens in/out: 26475/48545; cost: $0.0290

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | True |
| Syntax errors | 3 | 0 |
| Unresolved references | 5 | 0 |
| Other semantic errors | 5 | 0 |
| Warnings | 0 | 0 |

Repair attempts: 1; stop reason: `valid`

| Iteration | Valid | Errors | Unchanged | Lost IDs |
|---|---|---|---|---|
| 0 | False | 13 | False | - |
| 1 | True | 0 | False | - |

## 2. Requirements

- Extracted: 10 (7 functional, 3 non-functional)
- With ambiguity indicators: 10
- With inferred (not extracted) content: 2

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- Signal heads (lamps) and their drivers are external to the system; the conflict monitor drives them through a single lamp output.
- Tram detection is performed by an external tram detector; the detection technology is not specified.
- Pedestrian push buttons are external; button debounce and hardware are not modelled.
- The fixed-time plan content is predefined and stored in the control mode manager; the plan data structure is not specified.
- Total vehicle detector failure is detected by the vehicle detector interface; partial detector failure handling is not specified and is assumed to remain adaptive.
- Conflicting green detection is performed by the conflict monitor on the outgoing signal states; the detection algorithm is not specified.
- Flashing amber is forced through the same lamp output path as normal signal states, and the conflict monitor is independent of the phase sequencer.
- The TMC link is a single bidirectional communication channel; protocol, security, and redundancy are not specified.
- Status and detector counts are reported as periodic snapshots every minute.
- The 300 ms response time is measured from conflict detection to the flashing-amber output at the lamp drivers.
- The crossing distance used for pedestrian green computation is provided by the site configuration and is not specified in the requirements.
- The 'next signal cycle' is interpreted as the first cycle that begins after the pedestrian call is latched.
- EN 12675 compliance is modelled as a logical allocation to the conflict monitor; the required safety integrity level, redundancy architecture, and hardware design are not defined.
- The temperature range applies to the complete controller equipment including the cabinet.
- No persistent data storage, clock synchronisation, or user interface is required by the requirements and is therefore not modelled.
