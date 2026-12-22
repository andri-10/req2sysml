# Req2SysML run `haiku-5.5-noguide/ev_charging/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1844/4773; cost: $0.0028

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 31 | 31 |
| Unresolved references | 44 | 44 |
| Other semantic errors | 36 | 36 |
| Warnings | 68 | 68 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 3:2: mismatched input 'import' expecting '}'
- [ERROR syntax] line 3:21: no viable alternative at input '::'
- [ERROR syntax] line 4:12: no viable alternative at input '::'
- [ERROR syntax] line 5:11: no viable alternative at input '::'
- [ERROR syntax] line 319:46: no viable alternative at input 'verifies'
- [ERROR syntax] line 319:66: no viable alternative at input 'verifies'
- [ERROR syntax] line 320:39: no viable alternative at input 'verifies'
- [ERROR syntax] line 320:66: no viable alternative at input 'verifies'
- [ERROR syntax] line 321:35: no viable alternative at input 'verifies'
- [ERROR syntax] line 321:55: no viable alternative at input 'verifies'
- [ERROR syntax] line 322:36: no viable alternative at input 'verifies'
- [ERROR syntax] line 322:60: no viable alternative at input 'verifies'
- [ERROR syntax] line 323:37: no viable alternative at input 'verifies'
- [ERROR syntax] line 323:51: no viable alternative at input 'verifies'
- [ERROR syntax] line 324:34: no viable alternative at input 'verifies'
- [ERROR syntax] line 324:54: no viable alternative at input 'verifies'
- [ERROR syntax] line 325:34: no viable alternative at input 'verifies'
- [ERROR syntax] line 325:52: no viable alternative at input 'verifies'
- [ERROR syntax] line 326:40: no viable alternative at input 'verifies'
- [ERROR syntax] line 326:65: no viable alternative at input 'verifies'
- [ERROR syntax] line 327:35: no viable alternative at input 'verifies'
- [ERROR syntax] line 327:57: no viable alternative at input 'verifies'
- [ERROR syntax] line 328:42: no viable alternative at input 'verifies'
- [ERROR syntax] line 328:61: no viable alternative at input 'verifies'
- [ERROR syntax] line 329:41: no viable alternative at input 'verifies'
- [ERROR syntax] line 329:64: no viable alternative at input 'verifies'
- [ERROR syntax] line 330:33: no viable alternative at input 'verifies'
- [ERROR syntax] line 330:56: no viable alternative at input 'verifies'
- [ERROR syntax] line 331:42: no viable alternative at input 'verifies'
- [ERROR syntax] line 331:68: no viable alternative at input 'verifies'

## 2. Requirements

- Extracted: 13 (13 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 13

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 39 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
