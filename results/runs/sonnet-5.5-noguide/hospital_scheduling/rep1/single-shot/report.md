# Req2SysML run `sonnet-5.5-noguide/hospital_scheduling/rep1/single-shot`

- Strategy: **single-shot**
- LLM: `claude-cli` / `claude-sonnet-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 1 (repair calls: 0); tokens in/out: 1514/5482; cost: $0.0609

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | False | False |
| Syntax errors | 3 | 3 |
| Unresolved references | 32 | 32 |
| Other semantic errors | 32 | 32 |
| Warnings | 0 | 0 |

Repair attempts: 0; stop reason: `not_attempted`

### Unresolved parser errors

- [ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
- [ERROR syntax] line 2:24: no viable alternative at input '::'
- [ERROR syntax] line 215:1: extraneous input '}' expecting EOF
- [ERROR unresolved_reference] line 52:43: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 53:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 54:42: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 55:46: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 56:43: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 57:42: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 58:45: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 59:50: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 60:44: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 61:35: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 62:44: Couldn't resolve reference to Type 'Boolean'.
- [ERROR unresolved_reference] line 63:41: Couldn't resolve reference to Type 'Real'.
- [ERROR unresolved_reference] line 147:17: Couldn't resolve reference to Feature 'Requirements::onlineBookingManagement'.
- [ERROR unresolved_reference] line 148:17: Couldn't resolve reference to Feature 'Requirements::offerOnlyAvailableSlots'.
- [ERROR unresolved_reference] line 149:17: Couldn't resolve reference to Feature 'Requirements::smsReminder'.
- [ERROR unresolved_reference] line 150:17: Couldn't resolve reference to Feature 'Requirements::blockTimeSlots'.
- [ERROR unresolved_reference] line 151:17: Couldn't resolve reference to Feature 'Requirements::transferToHis'.
- [ERROR unresolved_reference] line 152:17: Couldn't resolve reference to Feature 'Requirements::offerFreedSlot'.
- [ERROR unresolved_reference] line 153:17: Couldn't resolve reference to Feature 'Requirements::fastBookingPages'.
- [ERROR unresolved_reference] line 154:17: Couldn't resolve reference to Feature 'Requirements::gdprCompliance'.
- [ERROR unresolved_reference] line 155:17: Couldn't resolve reference to Feature 'Requirements::staffTwoFactor'.
- [ERROR unresolved_reference] line 156:17: Couldn't resolve reference to Feature 'Requirements::highAvailability'.
- [ERROR unresolved_reference] line 167:32: Couldn't resolve reference to Feature 'Requirements::onlineBookingManagement'.
- [ERROR unresolved_reference] line 172:32: Couldn't resolve reference to Feature 'Requirements::offerOnlyAvailableSlots'.
- [ERROR unresolved_reference] line 177:32: Couldn't resolve reference to Feature 'Requirements::smsReminder'.
- [ERROR unresolved_reference] line 182:32: Couldn't resolve reference to Feature 'Requirements::blockTimeSlots'.
- [ERROR unresolved_reference] line 187:32: Couldn't resolve reference to Feature 'Requirements::transferToHis'.

## 2. Requirements

- Extracted: 10 (10 functional, 0 non-functional)
- With ambiguity indicators: 0
- With inferred (not extracted) content: 10

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%
- Issues: 40 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.
