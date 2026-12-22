# Req2SysML run `sonnet-5.5-noguide/drone_monitoring/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1696/3958; cost: $0.0464

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 54 | 54 |
| Unresolved references | 36 | 36 |
| Other semantic errors | 39 | 39 |
| Warnings | 56 | 56 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 3:15: no viable alternative at input '::'
- [ERROR syntax] line 4:14: no viable alternative at input '::'
- [ERROR syntax] line 44:18: no viable alternative at input 'frame'
- [ERROR syntax] line 48:17: no viable alternative at input 'frame'
- [ERROR syntax] line 148:65: no viable alternative at input '.'
- [ERROR syntax] line 211:13: no viable alternative at input '<'
- [ERROR syntax] line 211:22: no viable alternative at input 'by'
- [ERROR syntax] line 211:41: no viable alternative at input '.'
- [ERROR syntax] line 211:47: no viable alternative at input '.'
- [ERROR syntax] line 212:13: no viable alternative at input '<'
- [ERROR syntax] line 212:22: no viable alternative at input 'by'
- [ERROR syntax] line 212:41: no viable alternative at input '.'
- [ERROR syntax] line 212:47: no viable alternative at input '.'
- [ERROR syntax] line 213:13: no viable alternative at input '<'
- [ERROR syntax] line 213:22: no viable alternative at input 'by'
- [ERROR syntax] line 213:41: no viable alternative at input '.'
- [ERROR syntax] line 213:47: no viable alternative at input '.'
- [ERROR syntax] line 214:13: no viable alternative at input '<'
- [ERROR syntax] line 214:22: no viable alternative at input 'by'
- [ERROR syntax] line 214:41: no viable alternative at input '.'
- [ERROR syntax] line 214:47: no viable alternative at input '.'
- [ERROR syntax] line 215:13: no viable alternative at input '<'
- [ERROR syntax] line 215:22: no viable alternative at input 'by'
- [ERROR syntax] line 215:41: no viable alternative at input '.'
- [ERROR syntax] line 215:47: no viable alternative at input '.'
- [ERROR syntax] line 216:13: no viable alternative at input '<'
- [ERROR syntax] line 216:22: no viable alternative at input 'by'
- [ERROR syntax] line 216:41: no viable alternative at input '.'

## 2. Requirements

- Extracted: 12 (12 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 12

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 36 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
