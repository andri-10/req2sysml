# Req2SysML run `sonnet-5.5-noguide/warehouse_agv/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.docx`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1775/3651; cost: $0.0436

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 4 | 4 |
| Warnings | 26 | 26 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR semantic] line 23:9: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 24:9: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 27:9: An occurrence, item or part must be typed by occurrence definitions.
- [ERROR semantic] line 28:9: An occurrence, item or part must be typed by occurrence definitions.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 100%
- Issues: 22 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
