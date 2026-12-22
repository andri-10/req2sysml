# Req2SysML run `sonnet-5.5/insulin_pump/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 4615/3642; cost: $0.0429

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 1 | 1 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 2 | 2 |
| Warnings | 9 | 9 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 21:18: no viable alternative at input 'flow'
- [ERROR semantic] line 21:18: Owned usages of a port definition (other than ports) must be referential.
- [ERROR semantic] line 21:18: A flow usage must be typed by flow definitions.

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
