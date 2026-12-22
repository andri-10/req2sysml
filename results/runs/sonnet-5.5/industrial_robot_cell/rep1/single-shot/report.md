# Req2SysML run `sonnet-5.5/industrial_robot_cell/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 4585/4264; cost: $0.0490

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 2 | 2 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 1 | 1 |
| Warnings | 2 | 2 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 19:18: no viable alternative at input 'variant'
- [ERROR syntax] line 19:26: no viable alternative at input ':'
- [ERROR semantic] line 19:18: A variant must be an owned member of a variation.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
