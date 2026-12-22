# Req2SysML run `sonnet-5.5-noguide/fleet_telematics/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1570/3124; cost: $0.0375

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 13 | 13 |
| Other semantic errors | 30 | 30 |
| Warnings | 7 | 7 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:24: no viable alternative at input '::'
- [ERROR syntax] line 4:15: no viable alternative at input '::'
- [ERROR syntax] line 5:14: no viable alternative at input '::'
- [ERROR syntax] line 194:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 9:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 13:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 14:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 20:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 39:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 40:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 41:41: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 42:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 61:39: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 98:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 103:33: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 123:34: Couldn't resolve reference to Type 'Integer'.
- [ERROR semantic] line 9:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 10:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 13:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 14:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 20:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 25:29: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 26:32: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 27:31: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 28:26: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 30:9: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 31:9: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 34:24: An occurrence, item or part must be typed by occurrence definitions.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 100%
- Issues: 20 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
