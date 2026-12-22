# Req2SysML run `haiku-5.5-noguide/greenhouse_climate/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1477/24804; cost: $0.0127

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 8 | 8 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 8 | 8 |
| Warnings | 10 | 10 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 264:5: no viable alternative at input 'case'
- [ERROR syntax] line 270:5: no viable alternative at input 'case'
- [ERROR syntax] line 276:5: no viable alternative at input 'case'
- [ERROR syntax] line 282:5: no viable alternative at input 'case'
- [ERROR syntax] line 288:5: no viable alternative at input 'case'
- [ERROR syntax] line 294:5: no viable alternative at input 'case'
- [ERROR syntax] line 300:5: no viable alternative at input 'case'
- [ERROR syntax] line 306:5: no viable alternative at input 'case'
- [ERROR semantic] line 267:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 273:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 279:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 285:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 291:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 297:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 303:21: A requirement verification must be in the objective of a verification case.
- [ERROR semantic] line 309:21: A requirement verification must be in the objective of a verification case.

## 2. Requirements

- Extracted: 8 (8 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 8

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 16 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
