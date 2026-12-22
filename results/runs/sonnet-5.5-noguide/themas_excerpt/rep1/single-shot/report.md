# Req2SysML run `sonnet-5.5-noguide/themas_excerpt/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 2251/6733; cost: $0.0763

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 44 | 44 |
| Other semantic errors | 43 | 43 |
| Warnings | 3 | 3 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 232:9: mismatched input 'import' expecting '}'
- [ERROR syntax] line 232:28: no viable alternative at input '::'
- [ERROR syntax] line 300:5: missing EOF at '}'
- [ERROR unresolved_reference] line 5:35: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 23:28: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 24:31: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 32:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 33:32: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 40:31: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 48:24: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 56:28: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 58:26: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 63:37: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 77:37: Couldn't resolve reference to Type 'String'.
- [ERROR unresolved_reference] line 79:32: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 80:29: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 85:35: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 104:28: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 105:39: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 129:22: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 130:25: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 216:13: Couldn't resolve reference to Feature 'Requirements::operatingSystemReq'.
- [ERROR unresolved_reference] line 217:13: Couldn't resolve reference to Feature 'Requirements::controlUnitsReq'.
- [ERROR unresolved_reference] line 218:13: Couldn't resolve reference to Feature 'Requirements::thermostatUniqueIdReq'.
- [ERROR unresolved_reference] line 219:13: Couldn't resolve reference to Feature 'Requirements::maxUnitsOnReq'.
- [ERROR unresolved_reference] line 220:13: Couldn't resolve reference to Feature 'Requirements::maxDeviationReq'.
- [ERROR unresolved_reference] line 221:13: Couldn't resolve reference to Feature 'Requirements::initializeSystemReq'.
- [ERROR unresolved_reference] line 222:13: Couldn't resolve reference to Feature 'Requirements::validateTemperatureReq'.

## 2. Requirements

- Extracted: 13 (13 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 13

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 52 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
