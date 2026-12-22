# Req2SysML run `haiku-5.5-noguide/warehouse_agv/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.docx`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1795/15428; cost: $0.0081

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 16 | 16 |
| Other semantic errors | 16 | 16 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:2: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:21: no viable alternative at input '::'
- [ERROR syntax] line 231:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 8:23: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 9:30: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 10:31: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 14:23: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 18:21: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 19:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 39:30: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 40:25: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 41:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 42:33: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 43:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 44:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 45:40: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 46:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 55:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 77:27: Couldn't resolve reference to Type 'Real'.
- [ERROR semantic] line 8:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 9:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 10:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 14:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 18:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 19:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 39:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 40:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 41:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 42:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 43:3: An attribute must be typed by attribute definitions.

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
