# Req2SysML run `haiku-5.5-noguide/drone_monitoring/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1717/16857; cost: $0.0088

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 6 | 6 |
| Unresolved references | 34 | 34 |
| Other semantic errors | 31 | 31 |
| Warnings | 138 | 138 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:2: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:21: no viable alternative at input '::'
- [ERROR syntax] line 3:12: no viable alternative at input '::'
- [ERROR syntax] line 4:11: no viable alternative at input '::'
- [ERROR syntax] line 48:14: no viable alternative at input 'message'
- [ERROR syntax] line 294:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 8:24: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 9:25: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:24: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 19:33: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 23:23: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 27:30: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 53:24: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 54:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 55:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 56:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 57:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 58:31: Couldn't resolve reference to Type 'TimeValue'.
- [ERROR unresolved_reference] line 59:27: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 60:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 65:25: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 71:39: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 72:31: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 87:32: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 88:28: Couldn't resolve reference to Type 'TimeValue'.
- [ERROR unresolved_reference] line 89:41: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 95:30: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 99:42: Couldn't resolve reference to Type 'LengthValue'.
- [ERROR unresolved_reference] line 166:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 175:35: Couldn't resolve reference to Type 'TimeValue'.

## 2. Requirements

- Extracted: 12 (12 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 12

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 39 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
