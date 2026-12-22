# Req2SysML run `sonnet-5.5-noguide/cubesat_eps/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1692/5580; cost: $0.0626

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 47 | 47 |
| Other semantic errors | 47 | 47 |
| Warnings | 2 | 2 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 194:9: mismatched input 'import' expecting '}'
- [ERROR syntax] line 194:28: no viable alternative at input '::'
- [ERROR syntax] line 245:5: missing EOF at '}'
- [ERROR unresolved_reference] line 6:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 7:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 10:33: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 19:37: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 25:31: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 26:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 27:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 28:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 33:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 38:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 39:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 44:34: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 48:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 49:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 50:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 51:28: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 64:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 65:43: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 66:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 67:44: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 68:51: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 69:53: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 70:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 71:41: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 105:37: Couldn't resolve reference to Type 'Real'.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 44 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
