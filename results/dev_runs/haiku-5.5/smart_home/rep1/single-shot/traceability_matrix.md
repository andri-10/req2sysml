# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| SH-01 | The resident shall be able to switch any light on or off from the mobile app. | functional | SmartHomeSystem::lighting; SmartHomeSystem::mobileApp | LightingVerificationTest | linked | linked | - |
| SH-02 | The system shall maintain each room at the temperature set point defined in the heating schedule. | functional | SmartHomeSystem::heating | heatingVerificationTest | linked | linked | - |
| SH-03 | The system shall lock all external doors when the resident activates away mode. | functional | SmartHomeSystem::awayMode; SmartHomeSystem::doorLocks | securityVerificationTest | linked | linked | - |
| SH-04 | The system shall send a push notification to the resident when motion is detected while away mode is active. | functional | SmartHomeSystem::awayMode; SmartHomeSystem::notifications | securityVerificationTest | linked | linked | - |
| SH-05 | The system shall record a video clip of at least 30 seconds when a security camera detects motion. | functional | SmartHomeSystem::cameras | securityVerificationTest | linked | linked | - |
| SH-06 | The system shall turn on the hallway lights at sunset and turn them off at 23:00. | functional | SmartHomeSystem::lighting; SmartHomeSystem::scheduler | LightingVerificationTest | linked | linked | - |
| SH-07 | Commands issued from the mobile app shall take effect within 1 second on the local network. | functional | SmartHomeSystem::hub | networkAndPowerVerificationTest | linked | linked | - |
| SH-08 | All communication between the mobile app and the hub shall be encrypted using TLS 1.3. | functional | SmartHomeSystem::hub; SmartHomeSystem::mobileApp | networkAndPowerVerificationTest | linked | linked | - |
| SH-09 | The hub shall continue executing local automations when the internet connection is unavailable. | functional | SmartHomeSystem::hub | networkAndPowerVerificationTest | linked | linked | - |
| SH-10 | The mobile app shall be intuitive for elderly residents. | functional | SmartHomeSystem::mobileApp | usabilityVerificationTest | linked | linked | - |
| SH-11 | The hub shall consume less than 5 W in normal operation. | functional | SmartHomeSystem::hub | networkAndPowerVerificationTest | linked | linked | - |
