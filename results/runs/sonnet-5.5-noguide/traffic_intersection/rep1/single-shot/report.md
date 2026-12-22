# Req2SysML run `sonnet-5.5-noguide/traffic_intersection/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1707/3986; cost: $0.0467

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 38 | 38 |
| Other semantic errors | 37 | 37 |
| Warnings | 25 | 25 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 4:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 4:24: no viable alternative at input '::'
- [ERROR syntax] line 5:15: no viable alternative at input '::'
- [ERROR syntax] line 6:14: no viable alternative at input '::'
- [ERROR syntax] line 259:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 9:28: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 13:32: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 14:27: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 43:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 56:36: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 57:34: Couldn't resolve reference to Type 'SpeedValue'.
- [ERROR unresolved_reference] line 57:52: Couldn't resolve reference to Element 'm'.
- [ERROR unresolved_reference] line 57:54: Couldn't resolve reference to Element 's'.
- [ERROR unresolved_reference] line 58:41: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 68:40: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 68:60: Couldn't resolve reference to Element 's'.
- [ERROR unresolved_reference] line 69:42: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 70:45: Couldn't resolve reference to Type 'TemperatureValue'.
- [ERROR unresolved_reference] line 70:69: Couldn't resolve reference to Element 'degC'.
- [ERROR unresolved_reference] line 71:45: Couldn't resolve reference to Type 'TemperatureValue'.
- [ERROR unresolved_reference] line 71:68: Couldn't resolve reference to Element 'degC'.
- [ERROR unresolved_reference] line 72:40: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 98:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 119:23: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 120:26: Couldn't resolve reference to Element 'ms'.
- [ERROR unresolved_reference] line 123:24: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 124:21: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 125:20: Couldn't resolve reference to Type 'SpeedValue'.
- [ERROR unresolved_reference] line 129:19: Couldn't resolve reference to Type 'TemperatureValue'.
- [ERROR unresolved_reference] line 130:19: Couldn't resolve reference to Type 'TemperatureValue'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 1 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
