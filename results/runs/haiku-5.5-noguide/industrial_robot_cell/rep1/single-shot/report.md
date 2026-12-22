# Req2SysML run `haiku-5.5-noguide/industrial_robot_cell/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1723/12782; cost: $0.0067

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 12 | 12 |
| Other semantic errors | 12 | 12 |
| Warnings | 11 | 11 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:24: no viable alternative at input '::'
- [ERROR syntax] line 246:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 9:26: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:26: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 11:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 16:36: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 19:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 20:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 47:37: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 48:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 49:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 50:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 51:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 52:31: Couldn't resolve reference to Type 'Real'.
- [ERROR semantic] line 9:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 10:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 11:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 16:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 19:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 20:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 47:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 48:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 49:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 50:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 51:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 52:9: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 11 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
