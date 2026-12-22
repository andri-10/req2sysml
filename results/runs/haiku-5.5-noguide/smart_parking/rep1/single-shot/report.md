# Req2SysML run `haiku-5.5-noguide/smart_parking/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1649/21081; cost: $0.0109

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 43 | 43 |
| Other semantic errors | 56 | 56 |
| Warnings | 12 | 12 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 20:9: no viable alternative at input 'enum'
- [ERROR syntax] line 20:22: mismatched input ';' expecting 'library'
- [ERROR syntax] line 383:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 25:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 26:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 30:34: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 31:37: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 35:34: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 36:31: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 37:30: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 38:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 46:35: Couldn't resolve reference to Type 'OccupancyState'.
- [ERROR unresolved_reference] line 58:35: Couldn't resolve reference to Type 'BarrierState'.
- [ERROR unresolved_reference] line 70:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 71:39: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 80:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 85:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 94:45: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 99:34: Couldn't resolve reference to Type 'BarrierState'.
- [ERROR unresolved_reference] line 104:45: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 113:35: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 114:36: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 125:33: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 126:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 167:34: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 168:32: Couldn't resolve reference to Type 'TicketType'.
- [ERROR unresolved_reference] line 169:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 174:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 175:37: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 176:46: Couldn't resolve reference to Type 'Boolean'.

## 2. Requirements

- Extracted: 12 (12 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 12

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 12 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
