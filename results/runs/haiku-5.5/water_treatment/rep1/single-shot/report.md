# Req2SysML run `haiku-5.5/water_treatment/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 4563/4162; cost: $0.0024

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 1 | 1 |
| Unresolved references | 15 | 15 |
| Other semantic errors | 12 | 12 |
| Warnings | 13 | 13 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 16:18: no viable alternative at input 'flow'
- [ERROR unresolved_reference] line 52:41: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 70:46: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 71:38: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 72:39: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 75:46: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 76:38: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 152:30: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 152:56: Couldn't resolve reference to Element 'mg'.
- [ERROR unresolved_reference] line 159:30: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 159:56: Couldn't resolve reference to Element 'mg'.
- [ERROR unresolved_reference] line 160:31: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 160:57: Couldn't resolve reference to Element 'mg'.
- [ERROR unresolved_reference] line 191:38: Couldn't resolve reference to Type 'ConcentrationValue'.
- [ERROR unresolved_reference] line 191:65: Couldn't resolve reference to Element 'mg'.
- [ERROR unresolved_reference] line 205:49: Couldn't resolve reference to Element 'a'.
- [ERROR semantic] line 16:18: Owned usages of a port definition (other than ports) must be referential.
- [ERROR semantic] line 16:18: A flow usage must be typed by flow definitions.
- [ERROR semantic] line 52:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 70:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 71:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 72:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 75:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 76:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 152:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 159:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 160:9: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 191:9: An attribute must be typed by attribute definitions.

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
