# Req2SysML run `haiku-5.5-noguide/home_battery_storage/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1665/3746; cost: $0.0022

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 12 | 12 |
| Unresolved references | 21 | 21 |
| Other semantic errors | 22 | 22 |
| Warnings | 30 | 30 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 3:15: no viable alternative at input '::'
- [ERROR syntax] line 4:14: no viable alternative at input '::'
- [ERROR syntax] line 30:63: no viable alternative at character '°'
- [ERROR syntax] line 64:9: no viable alternative at input 'connection'
- [ERROR syntax] line 85:63: no viable alternative at character '°'
- [ERROR syntax] line 124:43: required (...)+ loop did not match anything at input '.'
- [ERROR syntax] line 124:44: extraneous input 'connection' expecting 'to'
- [ERROR syntax] line 127:42: required (...)+ loop did not match anything at input '.'
- [ERROR syntax] line 127:43: extraneous input 'connection' expecting 'to'
- [ERROR syntax] line 210:5: missing EOF at 'verify'
- [ERROR unresolved_reference] line 22:39: Couldn't resolve reference to Type 'EnergyValue'.
- [ERROR unresolved_reference] line 22:57: Couldn't resolve reference to Element 'kWh'.
- [ERROR unresolved_reference] line 26:39: Couldn't resolve reference to Type 'DurationValue'.
- [ERROR unresolved_reference] line 26:59: Couldn't resolve reference to Element 'ms'.
- [ERROR unresolved_reference] line 30:40: Couldn't resolve reference to Type 'TemperatureValue'.
- [ERROR unresolved_reference] line 30:64: Couldn't resolve reference to Element 'C'.
- [ERROR unresolved_reference] line 34:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 35:42: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 44:31: Couldn't resolve reference to Type 'PowerValue'.
- [ERROR unresolved_reference] line 47:33: Couldn't resolve reference to Type 'PowerValue'.
- [ERROR unresolved_reference] line 50:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 51:37: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 54:31: Couldn't resolve reference to Type 'PowerValue'.
- [ERROR unresolved_reference] line 74:33: Couldn't resolve reference to Type 'TemperatureValue'.
- [ERROR unresolved_reference] line 77:36: Couldn't resolve reference to Type 'EnergyValue'.
- [ERROR unresolved_reference] line 78:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 79:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 80:39: Couldn't resolve reference to Type 'Real'.

## 2. Requirements

- Extracted: 9 (9 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 9

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 27 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
