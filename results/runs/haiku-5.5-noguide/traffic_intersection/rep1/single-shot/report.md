# Req2SysML run `haiku-5.5-noguide/traffic_intersection/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1722/17561; cost: $0.0091

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 56 | 56 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 12 | 12 |
| Warnings | 224 | 224 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 136:32: missing 'to' at '['
- [ERROR syntax] line 136:35: no viable alternative at input '.'
- [ERROR syntax] line 136:36: no viable alternative at input 'reportPort'
- [ERROR syntax] line 136:47: no viable alternative at input 'to'
- [ERROR syntax] line 136:60: no viable alternative at input '.'
- [ERROR syntax] line 137:32: missing 'to' at '['
- [ERROR syntax] line 137:35: no viable alternative at input '.'
- [ERROR syntax] line 137:36: no viable alternative at input 'reportPort'
- [ERROR syntax] line 137:47: no viable alternative at input 'to'
- [ERROR syntax] line 137:60: no viable alternative at input '.'
- [ERROR syntax] line 138:32: missing 'to' at '['
- [ERROR syntax] line 138:35: no viable alternative at input '.'
- [ERROR syntax] line 138:36: no viable alternative at input 'reportPort'
- [ERROR syntax] line 138:47: no viable alternative at input 'to'
- [ERROR syntax] line 138:60: no viable alternative at input '.'
- [ERROR syntax] line 139:32: missing 'to' at '['
- [ERROR syntax] line 139:35: no viable alternative at input '.'
- [ERROR syntax] line 139:36: no viable alternative at input 'reportPort'
- [ERROR syntax] line 139:47: no viable alternative at input 'to'
- [ERROR syntax] line 139:60: no viable alternative at input '.'
- [ERROR syntax] line 142:33: missing 'to' at '['
- [ERROR syntax] line 142:36: no viable alternative at input '.'
- [ERROR syntax] line 142:37: no viable alternative at input 'requestPort'
- [ERROR syntax] line 142:49: no viable alternative at input 'to'
- [ERROR syntax] line 142:62: no viable alternative at input '.'
- [ERROR syntax] line 143:33: missing 'to' at '['
- [ERROR syntax] line 143:36: no viable alternative at input '.'
- [ERROR syntax] line 143:37: no viable alternative at input 'requestPort'
- [ERROR syntax] line 143:49: no viable alternative at input 'to'
- [ERROR syntax] line 143:62: no viable alternative at input '.'

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 30 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
