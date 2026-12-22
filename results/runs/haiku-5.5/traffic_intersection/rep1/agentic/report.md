# Req2SysML run `haiku-5.5/traffic_intersection/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 5 (repair calls: 1); tokens in/out: 32020/37132; cost: $0.0238

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | True |
| Syntax errors | 5 | 0 |
| Unresolved references | 1 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 1 | 1 |

Repair attempts: 1; stop reason: `valid`

| Iteration | Valid | Errors | Unchanged | Lost IDs |
|---|---|---|---|---|
| 0 | False | 6 | False | - |
| 1 | True | 0 | False | - |

## 2. Requirements

- Extracted: 10 (6 functional, 4 non-functional)
- With ambiguity indicators: 10
- With inferred (not extracted) content: 5

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- The controller is a single roadside unit; all logical components are co-located in one controller cabinet, and external actors (detectors, push buttons, signal heads, TMC) are outside the boundary.
- Tram approach detection is provided by the vehicle detector array and is interpreted by the detector interface; no separate tram detector or radio link is assumed.
- The adaptive planner is the single generator of the adaptive plan; pedestrian and tram requests are inputs to it rather than separate plan sources.
- The operating mode supervisor is the single selector of the active plan, and the predefined fixed-time plan is stored within its configuration.
- All-detector failure is interpreted as no valid detector data over a configurable timeout, which is not specified in the requirements.
- Pedestrian crossing lengths and any clearance times are site configuration inputs not given in the requirements.
- Pedestrian calls are latched when pressed and cleared when served, so that service occurs in the next cycle.
- The conflict monitor is assumed to be independent of the adaptive planner so that a planner fault cannot suppress the flashing amber response.
- The 300 ms flashing amber switch time is assumed to be measured from detection of the conflict at the monitor to the lamp output change at the signal heads.
- The 1-minute reporting interval is assumed to be a nominal period and not a hard real-time deadline on each individual report.
- The remote switch to the fixed-time plan is assumed to take effect at the next cycle boundary, which the requirements do not specify.
- The -25 °C to 60 °C operating range is assumed to apply to the controller cabinet and its internal electronics.
- EN 12675 compliance is treated as a system-level property allocated to the root component rather than to any single sub-component.
- The root component carries no ports; all external interactions occur at the sub-component level through the external actor components.
- [consistency] component detectorInterface satisfies no requirement (possibly unnecessary)
