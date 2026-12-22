# Req2SysML run `haiku-5.5-noguide/elevator_control/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.pdf`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1694/16263; cost: $0.0085

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 0 | 0 |
| Unresolved references | 26 | 26 |
| Other semantic errors | 26 | 26 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR unresolved_reference] line 17:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 25:28: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 30:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 31:23: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 32:25: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 36:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 40:26: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 41:38: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 46:27: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 47:25: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 48:29: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 49:24: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 50:31: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 51:34: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 52:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 53:33: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 60:25: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 61:42: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 67:34: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 68:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 69:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 70:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 71:28: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 72:27: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 73:30: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 81:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR semantic] line 17:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 25:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 30:3: An attribute must be typed by attribute definitions.
- [ERROR semantic] line 31:3: An attribute must be typed by attribute definitions.

## 2. Requirements

- Extracted: 11 (11 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 11

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 0%
- Issues: 11 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
