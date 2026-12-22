# Req2SysML run `sonnet-5.5-noguide/elevator_control/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.pdf`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1679/5547; cost: $0.0622

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 21 | 21 |
| Unresolved references | 34 | 34 |
| Other semantic errors | 38 | 38 |
| Warnings | 76 | 76 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 81:67: missing 'to' at '['
- [ERROR syntax] line 81:71: no viable alternative at input 'to'
- [ERROR syntax] line 81:74: no viable alternative at input 'elevators'
- [ERROR syntax] line 81:83: no viable alternative at input '.'
- [ERROR syntax] line 82:67: missing 'to' at '['
- [ERROR syntax] line 82:71: no viable alternative at input 'to'
- [ERROR syntax] line 82:74: no viable alternative at input 'elevators'
- [ERROR syntax] line 82:83: no viable alternative at input '.'
- [ERROR syntax] line 83:67: missing 'to' at '['
- [ERROR syntax] line 83:71: no viable alternative at input 'to'
- [ERROR syntax] line 83:74: no viable alternative at input 'elevators'
- [ERROR syntax] line 83:83: no viable alternative at input '.'
- [ERROR syntax] line 84:51: missing 'to' at '['
- [ERROR syntax] line 84:54: no viable alternative at input '.'
- [ERROR syntax] line 84:55: no viable alternative at input 'intercom'
- [ERROR syntax] line 84:63: no viable alternative at input '.'
- [ERROR syntax] line 84:69: no viable alternative at input 'to'
- [ERROR syntax] line 84:85: no viable alternative at input '.'
- [ERROR syntax] line 207:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 6:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 7:35: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 10:47: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 11:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 12:46: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 13:37: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 16:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 19:37: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 27:36: Couldn't resolve reference to Type 'Integer'.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
