# Req2SysML run `haiku-5.5-noguide/ertms_excerpt/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 2228/18188; cost: $0.0095

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 1 | 1 |
| Warnings | 2 | 2 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR semantic] line 65:9: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 13 (13 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 13

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
