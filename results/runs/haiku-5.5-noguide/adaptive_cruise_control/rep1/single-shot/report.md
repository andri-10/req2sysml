# Req2SysML run `haiku-5.5-noguide/adaptive_cruise_control/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1744/14261; cost: $0.0075

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 24 | 24 |
| Other semantic errors | 24 | 24 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:2: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:21: no viable alternative at input '::'
- [ERROR syntax] line 339:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 28:24: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 29:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 34:31: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 35:29: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 36:25: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 40:22: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 41:24: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 42:21: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 46:24: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 50:25: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 54:23: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 120:22: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 121:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 122:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 124:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 125:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 128:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 129:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 130:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 133:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 134:33: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 135:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 136:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 137:29: Couldn't resolve reference to Type 'Boolean'.
- [ERROR semantic] line 28:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 29:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 34:3: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 10 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
