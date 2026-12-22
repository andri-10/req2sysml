# Req2SysML run `haiku-5.5/adaptive_cruise_control/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 19710/23153; cost: $0.0149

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

- Extracted: 10 (7 functional, 3 non-functional)
- With ambiguity indicators: 9
- With inferred (not extracted) content: 3

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- Ego vehicle speed and brake pedal status are provided by an external VehicleBus; the system does not measure them directly.
- Deceleration and acceleration are executed by external VehicleBrakeSystem and VehiclePowertrain; the system only issues requests.
- The ForwardRadarSensor provides range, relative speed and lane association for each target, and is the sole source of preceding and cut-in detection.
- The ACC braking limit used for ACC-07 equals the 3.5 m/s^2 deceleration limit of ACC-08; no separate threshold is specified.
- The time gap selection has no default value in the requirements; a default is assumed to be set at activation by the DriverInterface.
- The set speed is interpreted as a vehicle ground speed in km/h.
- ASIL B is flowed down from the function to AccController and SpeedGapController; the ForwardRadarSensor and DriverInterface are assumed to meet the ASIL B integrity requirements via their own safety analyses.
- No redundant sensor or fallback channel is required by the requirements; a single radar is assumed.
- The cut-in reaction time in ACC-10 is measured from the ForwardRadarSensor detection event to the ControlRequest update, excluding sensor processing time.
- No driver override of the acceleration path (accelerator pedal) is specified; this is assumed to be handled by the external powertrain.
