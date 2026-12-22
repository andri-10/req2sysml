# Req2SysML run `sonnet-5.5-noguide/smart_lock/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1506/2751; cost: $0.0335

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 32 | 32 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 2 | 2 |
| Warnings | 35 | 35 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 124:13: no viable alternative at input '<'
- [ERROR syntax] line 124:22: no viable alternative at input 'by'
- [ERROR syntax] line 124:46: no viable alternative at input '.'
- [ERROR syntax] line 124:51: no viable alternative at input '.'
- [ERROR syntax] line 125:13: no viable alternative at input '<'
- [ERROR syntax] line 125:22: no viable alternative at input 'by'
- [ERROR syntax] line 125:46: no viable alternative at input '.'
- [ERROR syntax] line 125:51: no viable alternative at input '.'
- [ERROR syntax] line 126:13: no viable alternative at input '<'
- [ERROR syntax] line 126:22: no viable alternative at input 'by'
- [ERROR syntax] line 126:46: no viable alternative at input '.'
- [ERROR syntax] line 126:51: no viable alternative at input '.'
- [ERROR syntax] line 127:13: no viable alternative at input '<'
- [ERROR syntax] line 127:22: no viable alternative at input 'by'
- [ERROR syntax] line 127:46: no viable alternative at input '.'
- [ERROR syntax] line 127:51: no viable alternative at input '.'
- [ERROR syntax] line 128:13: no viable alternative at input '<'
- [ERROR syntax] line 128:22: no viable alternative at input 'by'
- [ERROR syntax] line 128:46: no viable alternative at input '.'
- [ERROR syntax] line 129:13: no viable alternative at input '<'
- [ERROR syntax] line 129:22: no viable alternative at input 'by'
- [ERROR syntax] line 129:46: no viable alternative at input '.'
- [ERROR syntax] line 129:51: no viable alternative at input '.'
- [ERROR syntax] line 130:13: no viable alternative at input '<'
- [ERROR syntax] line 130:22: no viable alternative at input 'by'
- [ERROR syntax] line 130:46: no viable alternative at input '.'
- [ERROR syntax] line 130:51: no viable alternative at input '.'
- [ERROR syntax] line 131:13: no viable alternative at input '<'
- [ERROR syntax] line 131:22: no viable alternative at input 'by'
- [ERROR syntax] line 131:46: no viable alternative at input '.'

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
