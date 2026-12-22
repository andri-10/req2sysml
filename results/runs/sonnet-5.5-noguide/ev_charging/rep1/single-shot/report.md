# Req2SysML run `sonnet-5.5-noguide/ev_charging/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1818/4182; cost: $0.0491

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 12 | 12 |
| Other semantic errors | 10 | 10 |
| Warnings | 2 | 2 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 3:15: no viable alternative at input '::'
- [ERROR syntax] line 4:14: no viable alternative at input '::'
- [ERROR syntax] line 192:5: missing EOF at 'import'
- [ERROR unresolved_reference] line 7:30: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 10:31: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 15:34: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 16:32: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 13:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 17:33: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 18:39: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 53:40: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 62:35: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 70:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 82:42: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 125:34: Couldn't resolve reference to Type 'Real'.
- [ERROR semantic] line 10:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 13:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 53:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 62:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 70:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 82:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 125:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 146:13: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 149:42: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 152:45: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 13 (13 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 13

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 13 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
