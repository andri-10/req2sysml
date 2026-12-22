# Req2SysML run `sonnet-5.5-noguide/water_treatment/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.txt`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1664/4036; cost: $0.0470

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 5 | 5 |
| Unresolved references | 33 | 33 |
| Other semantic errors | 20 | 20 |
| Warnings | 3 | 3 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 13:32: no viable alternative at input 'flow'
- [ERROR syntax] line 134:21: no viable alternative at input 'flow'
- [ERROR syntax] line 138:9: no viable alternative at input 'flow'
- [ERROR syntax] line 138:32: no viable alternative at input '=='
- [ERROR syntax] line 226:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 7:44: Couldn't resolve reference to Classifier 'ScalarQuantityValue'.
- [ERROR unresolved_reference] line 8:31: Couldn't resolve reference to Classifier 'ScalarQuantityValue'.
- [ERROR unresolved_reference] line 9:33: Couldn't resolve reference to Classifier 'ScalarQuantityValue'.
- [ERROR unresolved_reference] line 141:20: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 141:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 145:23: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 149:20: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 154:18: Couldn't resolve reference to Type 'WaterTreatmentPlant'.
- [ERROR unresolved_reference] line 155:29: Couldn't resolve reference to Type 'ChlorinationControlSystem'.
- [ERROR unresolved_reference] line 156:22: Couldn't resolve reference to Type 'ScadaSystem'.
- [ERROR unresolved_reference] line 157:51: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 157:62: Couldn't resolve reference to Feature 'scadaOut'.
- [ERROR unresolved_reference] line 157:80: Couldn't resolve reference to Feature 'scadaIn'.
- [ERROR unresolved_reference] line 161:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 162:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 163:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 164:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 165:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 166:54: Couldn't resolve reference to Feature 'hmi'.
- [ERROR unresolved_reference] line 167:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 168:54: Couldn't resolve reference to Feature 'analyser'.
- [ERROR unresolved_reference] line 169:54: Couldn't resolve reference to Feature 'controller'.
- [ERROR unresolved_reference] line 170:55: Couldn't resolve reference to Feature 'logger'.
- [ERROR unresolved_reference] line 176:23: Couldn't resolve reference to Type 'ChlorinationControlSystem'.
- [ERROR unresolved_reference] line 180:23: Couldn't resolve reference to Type 'ChlorinationControlSystem'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 30 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
