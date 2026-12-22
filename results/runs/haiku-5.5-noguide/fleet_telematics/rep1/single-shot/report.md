# Req2SysML run `haiku-5.5-noguide/fleet_telematics/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1597/14661; cost: $0.0076

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 4 | 4 |
| Unresolved references | 29 | 29 |
| Other semantic errors | 32 | 32 |
| Warnings | 16 | 16 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 5:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 5:24: no viable alternative at input '::'
- [ERROR syntax] line 25:9: no viable alternative at input 'message'
- [ERROR syntax] line 294:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 9:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 11:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 15:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 16:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 20:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 21:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 25:29: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 29:29: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 33:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 34:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 38:29: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 67:30: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 72:40: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 73:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 74:35: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 97:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 135:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 159:40: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 166:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 175:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 184:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 185:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 192:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 206:44: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 213:35: Couldn't resolve reference to Type 'Integer'.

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
