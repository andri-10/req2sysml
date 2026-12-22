# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 11
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| SH-01 | The system shall enable the resident to switch any light on or off from the mobile app. | functional | SmartHomeSystem::lightingController; SmartHomeSystem::mobileApp | verifyLightSwitching | linked | linked | - |
| SH-02 | The system shall maintain each room at the temperature set point defined in the heating schedule. | functional | SmartHomeSystem::heatingController | verifyHeatingSetPoint | linked | linked | - |
| SH-03 | The system shall lock all external doors when the resident activates away mode. | functional | SmartHomeSystem::doorLock; SmartHomeSystem::hub | verifyAwayModeLocking | linked | linked | - |
| SH-04 | The system shall send a push notification to the resident when motion is detected while away mode is active. | functional | SmartHomeSystem::hub; SmartHomeSystem::motionSensor | verifyMotionAlertInAwayMode | linked | linked | - |
| SH-05 | The system shall record a video clip of at least 30 seconds when a security camera detects motion. | functional | SmartHomeSystem::securityCamera | verifyClipRecording | linked | linked | - |
| SH-06 | The system shall turn on the hallway lights at sunset and turn them off at 23:00. | functional | SmartHomeSystem::hub; SmartHomeSystem::lightingController | verifyHallwayLightSchedule | linked | linked | - |
| SH-07 | The system shall cause commands issued from the mobile app to take effect within 1 second on the local network. | non-functional (performance) | SmartHomeSystem::hub; SmartHomeSystem::mobileApp | verifyCommandLatency | linked | linked | - |
| SH-08 | The system shall encrypt all communication between the mobile app and the hub using TLS 1.3. | non-functional (security) | SmartHomeSystem::hub; SmartHomeSystem::mobileApp | verifyTls13Encryption | linked | linked | - |
| SH-09 | The hub shall continue executing local automations when the internet connection is unavailable. | non-functional (reliability) | SmartHomeSystem::hub | verifyOfflineAutomation | linked | linked | - |
| SH-10 | The mobile app shall be intuitive for elderly residents. | non-functional (usability) | SmartHomeSystem::mobileApp | verifyElderlyUsability | linked | linked | - |
| SH-11 | The hub shall consume less than 5 W in normal operation. | non-functional (environmental) | SmartHomeSystem::hub | verifyHubPowerDraw | linked | linked | - |
