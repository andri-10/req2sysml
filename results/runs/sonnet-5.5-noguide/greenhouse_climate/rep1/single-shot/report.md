# Req2SysML run `sonnet-5.5-noguide/greenhouse_climate/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1458/4612; cost: $0.0519

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 42 | 42 |
| Other semantic errors | 42 | 42 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 211:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 5:50: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 6:48: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 7:53: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 7:85: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 8:47: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 16:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 17:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 21:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 25:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 34:33: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 35:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 36:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 37:28: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 55:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 56:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 57:38: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 58:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 59:29: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 60:34: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 61:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 96:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 97:36: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 98:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 106:34: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 112:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 113:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 114:31: Couldn't resolve reference to Type 'Boolean'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
