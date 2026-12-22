# Req2SysML run `haiku-5.5-noguide/insulin_pump/rep1/agentic`

- Strategy: **agentic**
- LLM: `claude-cli` / `claude-haiku-5-5`
- Document: `requirements.md`
- Final stage: `report`; elapsed 0.0 s
- LLM calls: 4 (repair calls: 0); tokens in/out: 19688/49778; cost: $0.0283

## 1. Syntactic and semantic validation (OMG SysML v2 Pilot Implementation)

| | Initial model | Final model |
|---|---|---|
| Valid (no errors) | True | True |
| Syntax errors | 0 | 0 |
| Unresolved references | 0 | 0 |
| Other semantic errors | 0 | 0 |
| Warnings | 8 | 8 |

Repair attempts: 0; stop reason: `valid`

## 2. Requirements

- Extracted: 11 (5 functional, 6 non-functional)
- With ambiguity indicators: 11
- With inferred (not extracted) content: 8

## 3. Traceability (parsed semantic model)

- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%
- Issues: 0 (see traceability_matrix.md)

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

## 4. Assumptions and inferred design decisions

- Battery level and reservoir level are measured within InsulinDeliveryDriver, which reports them through resourceOut. No separate power or reservoir sensing component is modelled.
- Occlusion pressure is sensed by the driver and reported in DeliveryStatus. The sensor is not modelled as a separate component.
- Basal suspension is implemented by BasalDeliveryController withholding basal dose commands. The driver is not required to know why delivery stopped.
- The SafetyMonitor is assumed to be independent of the controllers, in software or hardware, so that a single fault in a controller cannot disable it. Its independence mechanism is not specified in the requirements.
- The SafetyMonitor compares delivered against programmed insulin using the DeliveryStatus reported by the driver. Interlock stops further driver delivery.
- Basal profile programming is assumed to be entered through PumpUserInterface or a paired device. The programming path is not specified in the requirements.
- The pairing protocol (how a device becomes paired) is out of scope. CommandGateway enforces only that commands come from paired devices.
- The CGM link and the paired-device link are assumed to be wireless. Their technology and latency are not specified.
- The occlusion alarm latency bound is assumed to be derived by analysis from the maximum basal and bolus delivery rates, which are not specified.
- Last-bolus history is assumed to be stored by BolusController and provided to the UI on request.
- IEC 62304 class C is interpreted as applying to the software components of InsulinPump. Its process obligations are allocated to the root component.
- Glucose units are mg/dL and insulin units are 'unit' as stated in the requirements. Unit conversion is not required.
