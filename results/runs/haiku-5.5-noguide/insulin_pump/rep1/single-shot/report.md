# Req2SysML run `haiku-5.5-noguide/insulin_pump/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1750/15146; cost: $0.0079

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 4 | 4 |
| Unresolved references | 48 | 48 |
| Other semantic errors | 50 | 50 |
| Warnings | 12 | 12 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:24: no viable alternative at input '::'
- [ERROR syntax] line 38:18: no viable alternative at input 'flow'
- [ERROR syntax] line 332:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 13:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 14:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 18:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 22:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 26:26: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 58:39: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 59:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 60:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 66:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 67:42: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 68:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 74:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 75:47: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 76:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 81:47: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 82:40: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 91:43: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 92:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 93:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 97:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 98:47: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 102:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 103:47: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 107:37: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 108:34: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 109:37: Couldn't resolve reference to Type 'Boolean'.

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
