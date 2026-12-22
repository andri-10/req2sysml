# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 12
- Requirement elements present: 100%
- Satisfaction coverage: 100%
- Verification coverage: 100%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| DM-1 | The drone shall autonomously fly a pre-planned route along the pipeline using GNSS waypoints. | functional | PipelineLeakMonitoringDrone::flightController | verifyRouteFollowing | linked | linked | - |
| DM-2 | The drone shall capture thermal images of the pipeline during flight. | functional | PipelineLeakMonitoringDrone::thermalImager | verifyThermalCapture | linked | linked | - |
| DM-3 | The system shall detect temperature anomalies that indicate possible leaks. | functional | PipelineLeakMonitoringDrone::anomalyDetector | verifyAnomalyDetection | linked | linked | - |
| DM-4 | The system shall transmit detected anomalies to the ground control station together with their GNSS position. | functional | PipelineLeakMonitoringDrone::anomalyDetector; PipelineLeakMonitoringDrone::datalink | verifyAnomalyTransmission | linked | linked | - |
| DM-5 | The drone shall automatically return to the launch point when the battery charge drops below 25 %. | functional | PipelineLeakMonitoringDrone::flightController; PipelineLeakMonitoringDrone::powerSystem | verifyBatteryReturn | linked | linked | - |
| DM-6 | The drone shall return to the launch point if the datalink is lost for more than 10 seconds. | functional | PipelineLeakMonitoringDrone::datalink; PipelineLeakMonitoringDrone::flightController | verifyLinkLossReturn | linked | linked | - |
| DM-7 | The system shall allow the operator to abort the mission from the ground control station at any time. | functional | PipelineLeakMonitoringDrone::datalink; PipelineLeakMonitoringDrone::flightController | verifyAbortCommand | linked | linked | - |
| DM-8 | The drone shall have a flight endurance of at least 40 minutes with the thermal payload installed. | non-functional (performance) | PipelineLeakMonitoringDrone::airframe; PipelineLeakMonitoringDrone::powerSystem | verifyEndurance | linked | linked | - |
| DM-9 | The datalink shall have a range of at least 5 km in line of sight. | non-functional (performance) | PipelineLeakMonitoringDrone::datalink | verifyDatalinkRange | linked | linked | - |
| DM-10 | The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path. | functional | PipelineLeakMonitoringDrone::obstacleAvoidance | verifyObstacleAvoidance | linked | linked | - |
| DM-11 | The drone shall be operable in wind speeds up to 12 m/s. | non-functional (environmental) | PipelineLeakMonitoringDrone::airframe | verifyWindOperation | linked | linked | - |
| DM-12 | The drone shall not exceed a flight altitude of 120 m above ground level. | non-functional (safety) | PipelineLeakMonitoringDrone::flightController | verifyAltitudeLimit | linked | linked | - |
