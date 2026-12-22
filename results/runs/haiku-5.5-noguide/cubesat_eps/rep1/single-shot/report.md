# Req2SysML run `haiku-5.5-noguide/cubesat_eps/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1713/15567; cost: $0.0081

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 4 | 4 |
| Unresolved references | 15 | 15 |
| Other semantic errors | 19 | 19 |
| Warnings | 29 | 29 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 5:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 5:24: no viable alternative at input '::'
- [ERROR syntax] line 13:20: no viable alternative at input 'flow'
- [ERROR syntax] line 332:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 31:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 37:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 38:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 39:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 45:37: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 46:30: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 59:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 66:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 67:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 73:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 79:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 84:34: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 97:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 98:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 99:35: Couldn't resolve reference to Type 'Real'.
- [ERROR semantic] line 13:20: Owned usages of a port definition (other than ports) must be referential.
- [ERROR semantic] line 13:20: A flow usage must be typed by flow definitions.
- [ERROR semantic] line 31:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 37:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 38:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 39:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 45:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 46:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 59:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 66:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 67:9: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 37 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
