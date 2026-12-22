# Req2SysML run `sonnet-5.5-noguide/ertms_excerpt/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 2205/7075; cost: $0.0796

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 4 | 4 |
| Unresolved references | 45 | 45 |
| Other semantic errors | 52 | 52 |
| Warnings | 1 | 1 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 86:9: no viable alternative at input 'state'
- [ERROR syntax] line 287:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 5:31: Couldn't resolve reference to Classifier 'Real'.
- [ERROR unresolved_reference] line 19:31: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 20:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 27:30: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 61:35: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 62:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 66:43: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 72:42: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 73:39: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 77:42: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 78:43: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 90:32: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 91:43: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 92:39: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 93:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 94:39: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 95:36: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 96:40: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 127:28: Couldn't resolve reference to Type 'Integer'.
- [ERROR unresolved_reference] line 218:13: Couldn't resolve reference to Feature 'Requirements::integrityInfoToTrackside'.
- [ERROR unresolved_reference] line 219:13: Couldn't resolve reference to Feature 'Requirements::manualIntegrityConfirmation'.
- [ERROR unresolved_reference] line 220:13: Couldn't resolve reference to Feature 'Requirements::sendTrainData'.
- [ERROR unresolved_reference] line 221:13: Couldn't resolve reference to Feature 'Requirements::cooperativeRevocation'.
- [ERROR unresolved_reference] line 222:13: Couldn't resolve reference to Feature 'Requirements::revocationToNewTarget'.
- [ERROR unresolved_reference] line 223:13: Couldn't resolve reference to Feature 'Requirements::newTargetAcceptanceCheck'.
- [ERROR unresolved_reference] line 224:13: Couldn't resolve reference to Feature 'Requirements::rejectKeepOldTarget'.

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
