# Req2SysML run `sonnet-5.5-noguide/smart_parking/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1627/5735; cost: $0.0639

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 45 | 45 |
| Other semantic errors | 45 | 45 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 224:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 12:55: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 13:54: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 14:48: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 14:76: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 15:52: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 16:47: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 16:83: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 17:52: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 20:42: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 20:83: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 23:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 24:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 29:30: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 36:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 51:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 52:37: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 53:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 63:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 64:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 65:40: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 87:38: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 88:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 94:39: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 95:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 101:34: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 102:35: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 108:33: Couldn't resolve reference to Type 'Boolean'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
