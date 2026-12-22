# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 12
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| DM-1 | The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints. | functional | PipelineInspectionDrone::flightController; PipelineInspectionDrone::navigation | flightMissionTest | linked | linked | - |
| DM-2 | The drone shall capture thermal images of the pipeline during flight. | functional | PipelineInspectionDrone::thermalCamera | flightMissionTest | linked | linked | - |
| DM-3 | The system shall detect temperature anomalies that indicate possible leaks. | functional | PipelineInspectionDrone::anomalyDetector | flightMissionTest | linked | linked | - |
| DM-4 | Detected anomalies shall be transmitted to the ground control station together with their GNSS position. | functional | PipelineInspectionDrone::anomalyDetector; PipelineInspectionDrone::datalink | flightMissionTest | linked | linked | - |
| DM-5 | The drone shall return to the launch point automatically when the battery charge drops below 25 %. | functional | PipelineInspectionDrone::batteryManager; PipelineInspectionDrone::flightController | linkAndBatteryTest | linked | linked | - |
| DM-6 | The drone shall return to the launch point if the datalink is lost for more than 10 seconds. | functional | PipelineInspectionDrone::datalink; PipelineInspectionDrone::flightController | linkAndBatteryTest | linked | linked | - |
| DM-7 | The operator shall be able to abort the mission from the ground control station at any time. | functional | PipelineInspectionDrone::flightController; PipelineInspectionSystem::groundControlStation | flightMissionTest | linked | linked | - |
| DM-8 | The drone shall have a flight endurance of at least 40 minutes with the thermal payload. | functional | PipelineInspectionSystem::drone | linkAndBatteryTest | linked | linked | - |
| DM-9 | The datalink shall have a range of at least 5 km in line of sight. | functional | PipelineInspectionDrone::datalink | linkAndBatteryTest | linked | linked | - |
| DM-10 | The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. | functional | PipelineInspectionDrone::collisionAvoidance | environmentAndSafetyTest | linked | linked | - |
| DM-11 | The drone shall be operable in wind speeds up to 12 m/s. | functional | PipelineInspectionSystem::drone | environmentAndSafetyTest | linked | linked | - |
| DM-12 | The drone shall not exceed a flight altitude of 120 m above ground level. | functional | PipelineInspectionDrone::flightController | environmentAndSafetyTest | linked | linked | - |
