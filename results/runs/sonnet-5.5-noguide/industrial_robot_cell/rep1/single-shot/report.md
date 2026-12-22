# Req2SysML run `sonnet-5.5-noguide/industrial_robot_cell/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1697/3979; cost: $0.0466

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 7 | 7 |
| Unresolved references | 29 | 29 |
| Other semantic errors | 31 | 31 |
| Warnings | 3 | 3 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 3:15: no viable alternative at input '::'
- [ERROR syntax] line 4:14: no viable alternative at input '::'
- [ERROR syntax] line 27:42: no viable alternative at input 'variant'
- [ERROR syntax] line 27:50: no viable alternative at input ':'
- [ERROR syntax] line 251:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 8:23: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 9:23: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 13:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 14:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 17:26: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 29:52: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 30:63: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 31:54: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 31:90: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 35:43: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 36:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 37:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 38:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 39:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 40:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 54:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 75:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 76:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 77:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 88:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 89:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 90:34: Couldn't resolve reference to Type 'Real'.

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
