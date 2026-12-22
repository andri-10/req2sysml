# Req2SysML run `sonnet-5.5-noguide/home_battery_storage/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1647/3642; cost: $0.0430

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | True | True |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `valid`

## 2. Requirements

- Extracted: 9 (9 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 9

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
