# Req2SysML run `haiku-5.5-noguide/hospital_scheduling/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1538/18523; cost: $0.0096

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 29 | 29 |
| Other semantic errors | 29 | 29 |
| Warnings | 22 | 22 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 6:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 6:24: no viable alternative at input '::'
- [ERROR syntax] line 330:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 51:30: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 55:33: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 59:28: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 63:27: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 64:37: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 65:31: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 69:35: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 87:41: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 99:41: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 103:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 107:40: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 151:37: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 181:29: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 182:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 183:31: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 190:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 191:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 192:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 200:43: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 206:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 212:47: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 219:42: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 220:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 227:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 228:42: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 234:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 240:47: Couldn't resolve reference to Type 'Integer'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 30 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
