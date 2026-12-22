```json
{
  "system_name": "PipelineInspectionDrone",
  "description": "An autonomous multirotor UAV that flies a pre-planned GNSS route along a pipeline, captures thermal images, detects temperature anomalies indicating possible leaks onboard, and transmits each anomaly with its GNSS position to a ground control station over a line-of-sight datalink. The drone returns to its launch point on low battery or datalink loss, can be aborted by the operator at any time, avoids obstacles larger than 0.5 m in its flight path, and is constrained by wind, altitude, endurance and datalink range limits.",
  "boundary": [
    "INSIDE: airframe, power system, flight controller (GNSS navigation, route following, altitude limit), thermal payload, anomaly detector, datalink transceiver (onboard end), failsafe manager, mission manager, collision avoidance",
    "OUTSIDE: ground control station, human operator, GNSS satellites, pipeline, obstacles, wind environment, launch point, datalink ground-side radio"
  ],
  "components": [
    {
      "name": "Airframe",
      "usage_name": "airframe",
      "description": "Multirotor airframe and propulsion that executes actuator commands and must remain controllable in the specified wind envelope.",
      "parent": null,
      "ports": [
        {"name": "actuatorCmd", "port_type": "ActuatorCommandPort", "direction": "in", "items": ["ActuatorCommand"]}
      ],
      "attributes": [
        {"name": "maxWindSpeed", "type": "Real", "value": 12, "unit": "m/s", "source_requirement": "DM-11"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerSystem",
      "usage_name": "powerSystem",
      "description": "Battery pack and power monitoring that provides the energy budget for the mission and reports battery charge.",
      "parent": null,
      "ports": [
        {"name": "powerStatus", "port_type": "PowerStatusPort", "direction": "out", "items": ["PowerStatus"]}
      ],
      "attributes": [
        {"name": "flightEndurance", "type": "DurationValue", "value": 40, "unit": "min", "source_requirement": "DM-8"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FlightController",
      "usage_name": "flightController",
      "description": "Flight control computer with GNSS navigation that follows the mission route, merges mission, failsafe and avoidance commands, enforces the altitude ceiling, and drives the airframe actuators.",
      "parent": null,
      "ports": [
        {"name": "missionCmd", "port_type": "FlightCommandPort", "direction": "in", "items": ["FlightCommand"]},
        {"name": "failsafeCmd", "port_type": "FlightCommandPort", "direction": "in", "items": ["FlightCommand"]},
        {"name": "avoidanceCmd", "port_type": "FlightCommandPort", "direction": "in", "items": ["FlightCommand"]},
        {"name": "actuatorCmd", "port_type": "ActuatorCommandPort", "direction": "out", "items": ["ActuatorCommand"]},
        {"name": "navData", "port_type": "NavigationDataPort", "direction": "out", "items": ["GnssFix"]}
      ],
      "attributes": [
        {"name": "maxAltitudeAgl", "type": "Real", "value": 120, "unit": "m", "source_requirement": "DM-12"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ThermalPayload",
      "usage_name": "thermalPayload",
      "description": "Thermal camera payload that captures thermal images of the pipeline during flight.",
      "parent": null,
      "ports": [
        {"name": "thermalImages", "port_type": "ThermalImagePort", "direction": "out", "items": ["ThermalImage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AnomalyDetector",
      "usage_name": "anomalyDetector",
      "description": "Onboard processing that analyses thermal images, detects temperature anomalies indicating possible leaks, and tags each anomaly with the GNSS position at capture.",
      "parent": null,
      "ports": [
        {"name": "thermalImages", "port_type": "ThermalImagePort", "direction": "in", "items": ["ThermalImage"]},
        {"name": "gnssFix", "port_type": "NavigationDataPort", "direction": "in", "items": ["GnssFix"]},
        {"name": "anomalyReports", "port_type": "AnomalyReportPort", "direction": "out", "items": ["AnomalyReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DatalinkTransceiver",
      "usage_name": "datalinkTransceiver",
      "description": "Onboard radio that transmits anomaly reports with GNSS position to the ground station, receives mission and abort commands, and reports link status.",
      "parent": null,
      "ports": [
        {"name": "anomalyIn", "port_type": "AnomalyReportPort", "direction": "in", "items": ["AnomalyReport"]},
        {"name": "groundLink", "port_type": "GroundLinkPort", "direction": "inout", "items": ["GroundLinkFrame"]},
        {"name": "missionCmdOut", "port_type": "MissionCommandPort", "direction": "out", "items": ["MissionCommand"]},
        {"name": "linkStatus", "port_type": "LinkStatusPort", "direction": "out", "items": ["LinkStatus"]}
      ],
      "attributes": [
        {"name": "maxLineOfSightRange", "type": "Real", "value": 5, "unit": "km", "source_requirement": "DM-9"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FailsafeManager",
      "usage_name": "failsafeManager",
      "description": "Monitors battery charge and datalink heartbeat and commands return to launch when either limit is violated.",
      "parent": null,
      "ports": [
        {"name": "powerStatus", "port_type": "PowerStatusPort", "direction": "in", "items": ["PowerStatus"]},
        {"name": "linkStatus", "port_type": "LinkStatusPort", "direction": "in", "items": ["LinkStatus"]},
        {"name": "failsafeCmd", "port_type": "FlightCommandPort", "direction": "out", "items": ["FlightCommand"]}
      ],
      "attributes": [
        {"name": "batteryReturnThreshold", "type": "Real", "value": 25, "unit": "%", "source_requirement": "DM-5"},
        {"name": "linkLossTimeout", "type": "DurationValue", "value": 10, "unit": "s", "source_requirement": "DM-6"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "MissionManager",
      "usage_name": "missionManager",
      "description": "Holds the pre-planned pipeline route, sequences the mission, and executes operator abort commands received from the ground station.",
      "parent": null,
      "ports": [
        {"name": "groundCmd", "port_type": "MissionCommandPort", "direction": "in", "items": ["MissionCommand"]},
        {"name": "flightCmd", "port_type": "FlightCommandPort", "direction": "out", "items": ["FlightCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CollisionAvoidance",
      "usage_name": "collisionAvoidance",
      "description": "Obstacle sensing and avoidance logic that detects obstacles larger than 0.5 m in the flight path and issues avoidance manoeuvres.",
      "parent": null,
      "ports": [
        {"name": "navData", "port_type": "NavigationDataPort", "direction": "in", "items": ["GnssFix"]},
        {"name": "avoidanceCmd", "port_type": "FlightCommandPort", "direction": "out", "items": ["FlightCommand"]}
      ],
      "attributes": [
        {"name": "minObstacleSize", "type": "Real", "value": 0.5, "unit": "m", "source_requirement": "DM-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GroundControlStation",
      "usage_name": "groundControlStation",
      "description": "External ground station through which the operator monitors anomalies and issues mission commands and aborts.",
      "parent": null,
      "ports": [
        {"name": "groundLink", "port_type": "GroundLinkPort", "direction": "inout", "items": ["GroundLinkFrame"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "ActuatorCommandPort",
    "NavigationDataPort",
    "FlightCommandPort",
    "PowerStatusPort",
    "ThermalImagePort",
    "AnomalyReportPort",
    "GroundLinkPort",
    "LinkStatusPort",
    "MissionCommandPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "thermalStream", "source": "thermalPayload.thermalImages", "target": "anomalyDetector.thermalImages", "interface": null, "description": "Thermal images passed to onboard anomaly detection."},
    {"name": "gnssToDetector", "source": "flightController.navData", "target": "anomalyDetector.gnssFix", "interface": null, "description": "GNSS fix used to tag anomalies with position."},
    {"name": "gnssToAvoidance", "source": "flightController.navData", "target": "collisionAvoidance.navData", "interface": null, "description": "Position and track used to evaluate the flight path for obstacles."},
    {"name": "anomalyReportLink", "source": "anomalyDetector.anomalyReports", "target": "datalinkTransceiver.anomalyIn", "interface": null, "description": "Anomaly reports (with GNSS position) queued for transmission."},
    {"name": "groundRadioLink", "source": "datalinkTransceiver.groundLink", "target": "groundControlStation.groundLink", "interface": null, "description": "Bidirectional line-of-sight datalink between drone and ground station."},
    {"name": "missionCommandLink", "source": "datalinkTransceiver.missionCmdOut", "target": "missionManager.groundCmd", "interface": null, "description": "Operator mission and abort commands delivered to mission manager."},
    {"name": "linkStatusLink", "source": "datalinkTransceiver.linkStatus", "target": "failsafeManager.linkStatus", "interface": null, "description": "Datalink heartbeat status monitored for loss."},
    {"name": "powerStatusLink", "source": "powerSystem.powerStatus", "target": "failsafeManager.powerStatus", "interface": null, "description": "Battery charge monitored for return threshold."},
    {"name": "failsafeCommandLink", "source": "failsafeManager.failsafeCmd", "target": "flightController.failsafeCmd", "interface": null, "description": "Return-to-launch command from failsafe manager."},
    {"name": "missionFlightCommandLink", "source": "missionManager.flightCmd", "target": "flightController.missionCmd", "interface": null, "description": "Route-following and abort commands from mission manager."},
    {"name": "avoidanceCommandLink", "source": "collisionAvoidance.avoidanceCmd", "target": "flightController.avoidanceCmd", "interface": null, "description": "Avoidance manoeuvre commands to flight controller."},
    {"name": "actuatorCommandLink", "source": "flightController.actuatorCmd", "target": "airframe.actuatorCmd", "interface": null, "description": "Actuator commands from flight controller to airframe."}
  ],
  "allocations": [
    {"requirement_id": "DM-1", "components": ["flightController"], "rationale": "Autonomous GNSS route following is performed by the flight controller using its navigation function and the preloaded route."},
    {"requirement_id": "DM-2", "components": ["thermalPayload"], "rationale": "Thermal image capture is performed solely by the thermal camera payload."},
    {"requirement_id": "DM-3", "components": ["anomalyDetector"], "rationale": "Temperature anomaly detection is the function of the anomaly detector."},
    {"requirement_id": "DM-4", "components": ["datalinkTransceiver"], "rationale": "The datalink transmits anomaly reports to the ground station; the GNSS position is supplied to the report by the anomaly detector from the flight controller navigation data."},
    {"requirement_id": "DM-5", "components": ["failsafeManager"], "rationale": "Battery-threshold return-to-launch is a failsafe function monitoring power status."},
    {"requirement_id": "DM-6", "components": ["failsafeManager"], "rationale": "Datalink-loss return-to-launch is a failsafe function monitoring link heartbeat."},
    {"requirement_id": "DM-7", "components": ["missionManager"], "rationale": "Operator abort commands are received via the datalink and executed by the mission manager."},
    {"requirement_id": "DM-8", "components": ["powerSystem"], "rationale": "Flight endurance is determined by the battery and power system with the thermal payload load."},
    {"requirement_id": "DM-9", "components": ["datalinkTransceiver"], "rationale": "Line-of-sight datalink range is a property of the datalink transceiver."},
    {"requirement_id": "DM-10", "components": ["collisionAvoidance"], "rationale": "Obstacle detection and avoidance for obstacles larger than 0.5 m is the collision avoidance function."},
    {"requirement_id": "DM-11", "components": ["airframe"], "rationale": "Wind tolerance up to 12 m/s is a property of the airframe and propulsion."},
    {"requirement_id": "DM-12", "components": ["flightController"], "rationale": "The altitude ceiling of 120 m AGL is enforced by the flight controller."}
  ],
  "verifications": [
    {"name": "routeFollowingTest", "requirement_ids": ["DM-1"], "method": "demonstration", "description": "Fly a pre-planned pipeline route in a flight test and confirm GNSS waypoint tracking without operator input."},
    {"name": "thermalCaptureTest", "requirement_ids": ["DM-2"], "method": "demonstration", "description": "Confirm thermal images of the pipeline are captured throughout a flight test."},
    {"name": "anomalyDetectionTest", "requirement_ids": ["DM-3"], "method": "test", "description": "Feed recorded thermal datasets with seeded temperature anomalies into the detector and measure detection of anomalies indicating leaks."},
    {"name": "anomalyTransmissionTest", "requirement_ids": ["DM-4"], "method": "test", "description": "Verify each detected anomaly reaches the ground station with its GNSS position attached."},
    {"name": "batteryReturnTest", "requirement_ids": ["DM-5"], "method": "test", "description": "In hardware-in-the-loop, drain the simulated battery and verify return to launch when charge falls below 25 %."},
    {"name": "linkLossReturnTest", "requirement_ids": ["DM-6"], "method": "test", "description": "Inject datalink loss and verify return to launch once loss exceeds 10 s, and no return for shorter losses."},
    {"name": "abortCommandTest", "requirement_ids": ["DM-7"], "method": "demonstration", "description": "Issue abort from the ground station at multiple mission phases and verify the drone aborts the mission."},
    {"name": "enduranceTest", "requirement_ids": ["DM-8"], "method": "test", "description": "Hover-and-fly endurance test with the thermal payload installed; verify at least 40 minutes of flight."},
    {"name": "datalinkRangeTest", "requirement_ids": ["DM-9"], "method": "test", "description": "Line-of-sight link test at distances up to 5 km confirming maintained communication."},
    {"name": "obstacleAvoidanceTest", "requirement_ids": ["DM-10"], "method": "test", "description": "Place obstacles larger than 0.5 m in the flight path and verify collision-free avoidance in simulation and flight test."},
    {"name": "windOperabilityTest", "requirement_ids": ["DM-11"], "method": "test", "description": "Conduct flight tests in sustained wind up to 12 m/s and verify stable, controllable operation."},
    {"name": "altitudeLimitAnalysis", "requirement_ids": ["DM-12"], "method": "analysis", "description": "Analyse the flight controller altitude limiting logic and verify through flight test that altitude never exceeds 120 m AGL."}
  ],
  "assumptions": [
    "The GNSS receiver and navigation function are integral to the flight controller; no separate navigation component is required by the requirements.",
    "Anomaly detection runs onboard the drone; only anomaly reports, not raw thermal imagery, are transmitted.",
    "The temperature threshold or algorithm for leak detection is not specified and is left to detailed design.",
    "The obstacle sensing hardware is contained within the collision avoidance component.",
    "The pre-planned route and launch point are loaded onboard before flight.",
    "The launch point position is stored onboard and used as the return destination.",
    "Operator abort results in the drone returning to launch or landing safely; the exact abort behaviour is not specified.",
    "Failsafe return-to-launch commands take priority over mission commands in the flight controller.",
    "The datalink is a single bidirectional line-of-sight radio that carries anomaly reports, mission commands, and heartbeat status.",
    "Battery charge is measured by the power system and reported as a percentage.",
    "Wind tolerance (DM-11) is treated as an airframe and propulsion capability rather than a software function.",
    "The operator and ground control station are outside the system boundary; the operator is not modelled as a separate component.",
    "No redundancy (dual flight controllers, dual datalinks, or dual batteries) is required by the requirements and none is modelled.",
    "Thermal payload power and mass are included within the 40-minute endurance budget handled by the power system."
  ]
}
```