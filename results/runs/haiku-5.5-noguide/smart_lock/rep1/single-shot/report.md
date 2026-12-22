# Req2SysML run `haiku-5.5-noguide/smart_lock/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1531/16144; cost: $0.0084

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 9 | 9 |
| Other semantic errors | 17 | 17 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:2: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:21: no viable alternative at input '::'
- [ERROR syntax] line 234:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 36:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 37:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 38:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 39:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 40:42: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 41:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 42:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 43:39: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 67:29: Couldn't resolve reference to Type 'Integer'.
- [ERROR semantic] line 36:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 37:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 38:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 39:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 40:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 41:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 42:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 43:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 67:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 96:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 97:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 98:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 99:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 100:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 101:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 102:4: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 103:4: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 8 (8 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 8

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 24 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
