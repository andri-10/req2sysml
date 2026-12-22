# Req2SysML run `haiku-5.5-noguide/themas_excerpt/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 2266/25014; cost: $0.0130

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 4 | 4 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 29 | 29 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 97:18: no viable alternative at input 'event'
- [ERROR syntax] line 101:17: no viable alternative at input 'event'
- [ERROR syntax] line 105:18: no viable alternative at input 'event'
- [ERROR syntax] line 109:17: no viable alternative at input 'event'

## 2. Requirements

- Extracted: 14 (14 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 14

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 43 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
