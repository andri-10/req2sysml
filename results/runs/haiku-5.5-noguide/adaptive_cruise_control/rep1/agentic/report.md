# Req2SysML run `haiku-5.5-noguide/adaptive_cruise_control/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 15902/31166; cost: $0.0182

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | True | True |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 5 | 5 |

Repair attempts: 0; stop reason: `valid`

## 2. Requirements

- Extracted: 10 (7 functional, 3 non-functional)
- With ambiguity indicators: 7
- With inferred (not extracted) content: 3

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- Ego vehicle speed is provided by the VehicleBus; the ACC does not measure wheel speed itself.
- Brake pedal state is provided by an existing sensor; the ACC does not own the pedal sensing hardware.
- The VehicleBrakeSystem accepts a deceleration request and executes it; the ACC does not model brake hydraulics.
- The ACC does not command acceleration above the driver set speed, and acceleration limits are not specified in the requirements.
- Forward target detection is a single sensor-fusion element; the sensor technology (radar, camera or both) is not specified.
- Cut-in detection is derived from the same target data stream used for preceding vehicle tracking.
- The ACC braking limit used for the ACC-07 warning equals the 3.5 m/s² bound from ACC-08.
- Set speed and time gap selections are retained by the HMI or controller across ignition cycles only if the implementation chooses to do so; this is not specified.
- Driver override by accelerator pedal or steering is not specified and is not modelled.
- The ISO 26262 ASIL B decomposition across components is not specified; the controller is assumed to be the primary safety element.
- Multiple simultaneous targets are handled by the detector and controller; the requirement set does not state a target selection policy.
- Sensor and controller timing budgets are assumed to be allocated so the 300 ms cut-in reaction includes detection-to-command latency.
