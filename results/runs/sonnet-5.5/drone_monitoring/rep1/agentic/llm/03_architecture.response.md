```json
{
  "system_name": "PipelineInspectionSystem",
  "description": "A UAV-based system that autonomously flies a pre-planned GNSS waypoint route along a pipeline, captures thermal images, detects temperature anomalies indicating possible leaks, and reports them with GNSS position to a ground control station. Safety behaviours (return-to-launch on low battery or datalink loss, operator abort, obstacle avoidance, altitude limit) are handled by the flight side. The architecture is split into an airborne segment (Drone) and a ground segment (GroundControlStation) connected by a datalink.",
  "boundary": [
    "Inside: Drone (flight controller, navigation, power, propulsion, obstacle sensing, thermal payload, anomaly detector, onboard datalink terminal) and GroundControlStation (ground datalink terminal, operator interface).",
    "Outside: Operator (human), GNSS satellite constellation, pipeline and its surrounding environment (obstacles, wind), launch point."
  ],
  "components": [
    {
      "name": "Drone",
      "usage_name": "drone",
      "description": "Airborne segment; contains all onboard subsystems.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "flightEndurance", "type": "DurationValue", "value": "40", "unit": "min", "source_requirement": "DM-8"},
        {"name": "maxOperationalWindSpeed", "type": "Real", "value": "12", "unit": "m/s", "source_requirement": "DM-11"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FlightController",
      "usage_name": "flightController",
      "description": "Executes the autonomous mission along the waypoints, supervises return-to-launch triggers (battery, datalink loss), handles abort commands, enforces the altitude ceiling and commands obstacle avoidance manoeuvres.",
      "parent": "drone",
      "ports": [
        {"name": "positionIn", "port_type": "PositionPort", "direction": "in", "items": ["GnssPosition"]},
        {"name": "batteryStatusIn", "port_type": "BatteryStatusPort", "direction": "in", "items": ["BatteryStatus"]},
        {"name": "obstacleIn", "port_type": "ObstaclePort", "direction": "in", "items": ["ObstacleReport"]},
        {"name": "linkStatusIn", "port_type": "LinkStatusPort", "direction": "in", "items": ["LinkStatus"]},
        {"name": "missionCommandIn", "port_type": "CommandPort", "direction": "in", "items": ["MissionCommand"]},
        {"name": "propulsionCmdOut", "port_type": "PropulsionCommandPort", "direction": "out", "items": ["PropulsionCommand"]}
      ],
      "attributes": [
        {"name": "batteryReturnThreshold", "type": "Real", "value": "25", "unit": "%", "source_requirement": "DM-5"},
        {"name": "linkLossTimeout", "type": "DurationValue", "value": "10", "unit": "s", "source_requirement": "DM-6"},
        {"name": "maxAltitudeAgl", "type": "Real", "value": "120", "unit": "m", "source_requirement": "DM-12"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NavigationUnit",
      "usage_name": "navigationUnit",
      "description": "GNSS receiver and state estimator providing position and altitude above ground level; holds the waypoint route and the launch point.",
      "parent": "drone",
      "ports": [
        {"name": "positionOut", "port_type": "PositionPort", "direction": "out", "items": ["GnssPosition"]},
        {"name": "gnssIn", "port_type": "GnssSignalPort", "direction": "in", "items": ["GnssSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerSystem",
      "usage_name": "powerSystem",
      "description": "Battery and power management; reports state of charge.",
      "parent": "drone",
      "ports": [
        {"name": "batteryStatusOut", "port_type": "BatteryStatusPort", "direction": "out", "items": ["BatteryStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PropulsionSystem",
      "usage_name": "propulsionSystem",
      "description": "Motors, propellers and speed controllers executing flight commands, sized to hold position and track the route in wind up to 12 m/s.",
      "parent": "drone",
      "ports": [
        {"name": "propulsionCmdIn", "port_type": "PropulsionCommandPort", "direction": "in", "items": ["PropulsionCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ObstacleSensor",
      "usage_name": "obstacleSensor",
      "description": "Detects obstacles larger than 0.5 m in the flight path and reports them to the flight controller.",
      "parent": "drone",
      "ports": [
        {"name": "obstacleOut", "port_type": "ObstaclePort", "direction": "out", "items": ["ObstacleReport"]}
      ],
      "attributes": [
        {"name": "minDetectableObstacleSize", "type": "Real", "value": "0.5", "unit": "m", "source_requirement": "DM-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ThermalCamera",
      "usage_name": "thermalCamera",
      "description": "Thermal imaging payload capturing images of the pipeline during flight.",
      "parent": "drone",
      "ports": [
        {"name": "imageOut", "port_type": "ThermalImagePort", "direction": "out", "items": ["ThermalImage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AnomalyDetector",
      "usage_name": "anomalyDetector",
      "description": "Onboard processing that analyses thermal images for temperature anomalies indicating possible leaks and tags each detection with the current GNSS position.",
      "parent": "drone",
      "ports": [
        {"name": "imageIn", "port_type": "ThermalImagePort", "direction": "in", "items": ["ThermalImage"]},
        {"name": "positionIn", "port_type": "PositionPort", "direction": "in", "items": ["GnssPosition"]},
        {"name": "anomalyOut", "port_type": "AnomalyPort", "direction": "out", "items": ["AnomalyReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DroneDatalinkTerminal",
      "usage_name": "droneDatalink",
      "description": "Airborne radio terminal: sends anomaly reports downlink, receives commands uplink, and reports link status. Range at least 5 km line of sight.",
      "parent": "drone",
      "ports": [
        {"name": "anomalyIn", "port_type": "AnomalyPort", "direction": "in", "items": ["AnomalyReport"]},
        {"name": "commandOut", "port_type": "CommandPort", "direction": "out", "items": ["MissionCommand"]},
        {"name": "linkStatusOut", "port_type": "LinkStatusPort", "direction": "out", "items": ["LinkStatus"]},
        {"name": "radioLink", "port_type": "RadioPort", "direction": "inout", "items": ["RadioFrame"]}
      ],
      "attributes": [
        {"name": "minRange", "type": "Real", "value": "5", "unit": "km", "source_requirement": "DM-9"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GroundControlStation",
      "usage_name": "groundControlStation",
      "description": "Ground segment: ground datalink terminal and operator interface for displaying anomalies and issuing the abort command.",
      "parent": null,
      "ports": [
        {"name": "operatorPort", "port_type": "OperatorPort", "direction": "inout", "items": ["OperatorInteraction"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GroundDatalinkTerminal",
      "usage_name": "groundDatalink",
      "description": "Ground radio terminal: receives anomaly reports and sends operator commands.",
      "parent": "groundControlStation",
      "ports": [
        {"name": "radioLink", "port_type": "RadioPort", "direction": "inout", "items": ["RadioFrame"]},
        {"name": "anomalyOut", "port_type": "AnomalyPort", "direction": "out", "items": ["AnomalyReport"]},
        {"name": "commandIn", "port_type": "CommandPort", "direction": "in", "items": ["MissionCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OperatorInterface",
      "usage_name": "operatorInterface",
      "description": "Displays received anomalies with GNSS position to the operator and provides the abort control that is available at any time.",
      "parent": "groundControlStation",
      "ports": [
        {"name": "anomalyIn", "port_type": "AnomalyPort", "direction": "in", "items": ["AnomalyReport"]},
        {"name": "commandOut", "port_type": "CommandPort", "direction": "out", "items": ["MissionCommand"]},
        {"name": "operatorPort", "port_type": "OperatorPort", "direction": "inout", "items": ["OperatorInteraction"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Operator",
      "usage_name": "operator",
      "description": "Human operator supervising the mission (external actor).",
      "parent": null,
      "ports": [
        {"name": "operatorPort", "port_type": "OperatorPort", "direction": "inout", "items": ["OperatorInteraction"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "PositionPort", "BatteryStatusPort", "ObstaclePort", "LinkStatusPort", "CommandPort",
    "PropulsionCommandPort", "GnssSignalPort", "ThermalImagePort", "AnomalyPort", "RadioPort", "OperatorPort"
  ],
  "interfaces": [
    "PositionInterface", "BatteryStatusInterface", "ObstacleInterface", "LinkStatusInterface",
    "CommandInterface", "PropulsionCommandInterface", "ThermalImageInterface", "AnomalyInterface",
    "RadioInterface", "OperatorInterface_"
  ],
  "connections": [
    {"name": "navToFlight", "source": "navigationUnit.positionOut", "target": "flightController.positionIn", "interface": "PositionInterface", "description": "Position and altitude to flight controller."},
    {"name": "navToDetector", "source": "navigationUnit.positionOut", "target": "anomalyDetector.positionIn", "interface": "PositionInterface", "description": "Position for tagging anomalies."},
    {"name": "powerToFlight", "source": "powerSystem.batteryStatusOut", "target": "flightController.batteryStatusIn", "interface": "BatteryStatusInterface", "description": "Battery state of charge."},
    {"name": "obstacleToFlight", "source": "obstacleSensor.obstacleOut", "target": "flightController.obstacleIn", "interface": "ObstacleInterface", "description": "Obstacle reports."},
    {"name": "linkToFlight", "source": "droneDatalink.linkStatusOut", "target": "flightController.linkStatusIn", "interface": "LinkStatusInterface", "description": "Datalink status for loss timeout."},
    {"name": "commandToFlight", "source": "droneDatalink.commandOut", "target": "flightController.missionCommandIn", "interface": "CommandInterface", "description": "Abort and other commands."},
    {"name": "flightToPropulsion", "source": "flightController.propulsionCmdOut", "target": "propulsionSystem.propulsionCmdIn", "interface": "PropulsionCommandInterface", "description": "Motor commands."},
    {"name": "cameraToDetector", "source": "thermalCamera.imageOut", "target": "anomalyDetector.imageIn", "interface": "ThermalImageInterface", "description": "Thermal images."},
    {"name": "detectorToLink", "source": "anomalyDetector.anomalyOut", "target": "droneDatalink.anomalyIn", "interface": "AnomalyInterface", "description": "Anomalies for downlink."},
    {"name": "radioConnection", "source": "droneDatalink.radioLink", "target": "groundDatalink.radioLink", "interface": "RadioInterface", "description": "Wireless datalink."},
    {"name": "groundToOperatorInterface", "source": "groundDatalink.anomalyOut", "target": "operatorInterface.anomalyIn", "interface": "AnomalyInterface", "description": "Anomalies to operator display."},
    {"name": "operatorInterfaceToGround", "source": "operatorInterface.commandOut", "target": "groundDatalink.commandIn", "interface": "CommandInterface", "description": "Abort command to uplink."},
    {"name": "operatorToStation", "source": "operator.operatorPort", "target": "operatorInterface.operatorPort", "interface": "OperatorInterface_", "description": "Operator interaction."}
  ],
  "allocations": [
    {"requirement_id": "DM-1", "components": ["flightController", "navigationUnit"], "rationale": "Navigation provides GNSS position; flight controller follows the waypoint route."},
    {"requirement_id": "DM-2", "components": ["thermalCamera"], "rationale": "Camera captures thermal images."},
    {"requirement_id": "DM-3", "components": ["anomalyDetector"], "rationale": "Detector analyses images for temperature anomalies."},
    {"requirement_id": "DM-4", "components": ["droneDatalink", "groundDatalink"], "rationale": "Datalink terminals transmit anomaly reports (tagged with position by the detector) to the GCS."},
    {"requirement_id": "DM-5", "components": ["flightController"], "rationale": "Flight controller monitors battery status and triggers return-to-launch."},
    {"requirement_id": "DM-6", "components": ["flightController"], "rationale": "Flight controller applies the 10 s link-loss timeout."},
    {"requirement_id": "DM-7", "components": ["operatorInterface"], "rationale": "Operator interface provides the abort control; abort is relayed via the datalink and executed by the flight controller."},
    {"requirement_id": "DM-8", "components": ["powerSystem"], "rationale": "Endurance is dominated by battery capacity versus propulsion and payload load."},
    {"requirement_id": "DM-9", "components": ["droneDatalink"], "rationale": "Radio terminal range sizing (ground terminal assumed matched)."},
    {"requirement_id": "DM-10", "components": ["obstacleSensor"], "rationale": "Sensor detects obstacles larger than 0.5 m; flight controller performs avoidance."},
    {"requirement_id": "DM-11", "components": ["propulsionSystem"], "rationale": "Thrust margin and control authority determine wind tolerance."},
    {"requirement_id": "DM-12", "components": ["flightController"], "rationale": "Flight controller limits commanded altitude to 120 m AGL."}
  ],
  "verifications": [
    {"name": "waypointFlightTest", "requirement_ids": ["DM-1"], "method": "test", "description": "Fly a pre-planned GNSS route along a test pipeline autonomously and compare track to waypoints."},
    {"name": "thermalCaptureTest", "requirement_ids": ["DM-2"], "method": "test", "description": "Verify thermal images are captured during flight over a test pipeline."},
    {"name": "anomalyDetectionTest", "requirement_ids": ["DM-3"], "method": "test", "description": "Present known heat/cold anomalies and verify detection."},
    {"name": "anomalyDownlinkTest", "requirement_ids": ["DM-4"], "method": "test", "description": "Verify anomaly reports with GNSS position arrive at the GCS."},
    {"name": "lowBatteryRtlTest", "requirement_ids": ["DM-5"], "method": "test", "description": "Simulate battery state below 25 % and verify automatic return to launch."},
    {"name": "linkLossRtlTest", "requirement_ids": ["DM-6"], "method": "test", "description": "Interrupt the datalink for more than 10 s and verify return to launch."},
    {"name": "abortDemonstration", "requirement_ids": ["DM-7"], "method": "demonstration", "description": "Command abort from the GCS at different mission phases and observe the drone response."},
    {"name": "enduranceTest", "requirement_ids": ["DM-8"], "method": "test", "description": "Fly with the thermal payload and confirm at least 40 minutes endurance."},
    {"name": "datalinkRangeTest", "requirement_ids": ["DM-9"], "method": "test", "description": "Measure link quality at 5 km line of sight."},
    {"name": "obstacleAvoidanceTest", "requirement_ids": ["DM-10"], "method": "test", "description": "Place obstacles larger than 0.5 m in the path and verify avoidance."},
    {"name": "windOperationTest", "requirement_ids": ["DM-11"], "method": "test", "description": "Fly in wind up to 12 m/s (or analyse with wind-tunnel/flight data) and verify mission capability."},
    {"name": "altitudeLimitTest", "requirement_ids": ["DM-12"], "method": "test", "description": "Command higher altitude and verify the 120 m AGL ceiling is not exceeded."}
  ],
  "assumptions": [
    "A single drone and a single ground control station are in scope.",
    "Anomaly detection runs onboard the drone, since only anomalies (not raw images) are transmitted per DM-4.",
    "The anomaly report carries the GNSS position, tagged by the AnomalyDetector from NavigationUnit data.",
    "The flight controller also executes obstacle avoidance and abort handling; abort is uplinked via the datalink and results in a return to launch (abort behaviour is not specified).",
    "Altitude above ground level is derived by NavigationUnit (e.g. GNSS plus terrain data or altimeter); no separate altimeter component is modelled.",
    "The route and launch point are loaded into the drone before launch; mission planning tools are outside the boundary.",
    "The ground datalink terminal is matched to the drone terminal so that the 5 km range is met end-to-end.",
    "A trigger of 25 % is evaluated against state of charge reported by PowerSystem.",
    "Datalink loss is detected by the DroneDatalinkTerminal as missing frames and reported to the FlightController, which applies the 10 s timeout.",
    "Wind tolerance and endurance are achieved by sizing PropulsionSystem and PowerSystem; no wind sensor is modelled.",
    "The interface def for operator interaction is named OperatorInterface_ to avoid a clash with the OperatorInterface part def.",
    "Obstacle sensor technology (lidar, camera, radar) is not selected at the logical level."
  ]
}
```