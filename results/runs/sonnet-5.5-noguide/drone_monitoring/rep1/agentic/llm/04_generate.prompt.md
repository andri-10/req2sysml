# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "DM-1",
  "original_text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
  "normalized_text": "The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-2",
  "original_text": "The drone shall capture thermal images of the pipeline during flight.",
  "normalized_text": "The drone shall capture thermal images of the pipeline during flight.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-3",
  "original_text": "The system shall detect temperature anomalies that indicate possible leaks.",
  "normalized_text": "The system shall detect temperature anomalies that indicate possible leaks.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-4",
  "original_text": "Detected anomalies shall be transmitted to the ground control station together with their GNSS position.",
  "normalized_text": "The system shall transmit detected anomalies to the ground control station together with their GNSS position.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-5",
  "original_text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
  "normalized_text": "The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery charge (return-to-launch trigger)",
    "operator": "<",
    "value": "25",
    "unit": "%",
    "source_quote": "battery charge drops below 25 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-6",
  "original_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
  "normalized_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "datalink loss duration (return-to-launch trigger)",
    "operator": ">",
    "value": "10",
    "unit": "seconds",
    "source_quote": "datalink is lost for more than 10 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-7",
  "original_text": "The operator shall be able to abort the mission from the ground control station at any time.",
  "normalized_text": "The system shall allow the operator to abort the mission from the ground control station at any time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-8",
  "original_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
  "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "flight endurance",
    "operator": ">=",
    "value": "40",
    "unit": "minutes",
    "source_quote": "flight endurance of at least 40 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-9",
  "original_text": "The datalink shall have a range of at least 5 km in line of sight.",
  "normalized_text": "The datalink shall have a range of at least 5 km in line of sight.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "datalink range (line of sight)",
    "operator": ">=",
    "value": "5",
    "unit": "km",
    "source_quote": "range of at least 5 km in line of sight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-10",
  "original_text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
  "normalized_text": "The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "obstacle size",
    "operator": ">",
    "value": "0.5",
    "unit": "m",
    "source_quote": "obstacles larger than 0.5 m",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-11",
  "original_text": "The drone shall be operable in wind speeds up to 12 m/s.",
  "normalized_text": "The drone shall be operable in wind speeds up to 12 m/s.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "wind speed (operating)",
    "operator": "<=",
    "value": "12",
    "unit": "m/s",
    "source_quote": "wind speeds up to 12 m/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-12",
  "original_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
  "normalized_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "flight altitude",
    "operator": "<=",
    "value": "120",
    "unit": "m above ground level",
    "source_quote": "flight altitude of 120 m above ground level",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "PipelineInspectionSystem",
 "description": "A UAV-based pipeline leak inspection system. The drone follows a pre-planned GNSS waypoint route along the pipeline, captures thermal images, detects temperature anomalies onboard, and transmits anomalies with GNSS position to a ground control station over a datalink. Onboard safety logic triggers return-to-launch on low battery or datalink loss, enforces the altitude ceiling, and avoids obstacles. The operator can abort the mission from the ground control station at any time.",
 "boundary": [
  "Inside: Drone (airframe, propulsion, battery, flight controller, GNSS receiver, thermal camera, anomaly detector, obstacle sensor, datalink airborne terminal, safety supervisor) and GroundControlStation (datalink ground terminal, mission operations function).",
  "Outside: Operator, Pipeline (observed object), Environment (wind, obstacles, GNSS satellites), and the mission planning tool that supplies the pre-planned route."
 ],
 "components": [
  {
   "name": "Drone",
   "usage_name": "drone",
   "description": "Airborne segment of the system.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "FlightController",
   "usage_name": "flightController",
   "description": "Executes the waypoint route autonomously, using GNSS position and obstacle information, and commands the propulsion. Applies the altitude ceiling and avoidance maneuvers, and executes return-to-launch and abort commands.",
   "parent": "drone",
   "ports": [
    {
     "name": "positionIn",
     "port_type": "PositionPort",
     "direction": "in",
     "items": [
      "GnssPosition"
     ]
    },
    {
     "name": "obstacleIn",
     "port_type": "ObstaclePort",
     "direction": "in",
     "items": [
      "ObstacleReport"
     ]
    },
    {
     "name": "supervisorIn",
     "port_type": "SupervisorCommandPort",
     "direction": "in",
     "items": [
      "FlightModeCommand"
     ]
    },
    {
     "name": "missionIn",
     "port_type": "MissionPort",
     "direction": "in",
     "items": [
      "RoutePlan"
     ]
    },
    {
     "name": "thrustOut",
     "port_type": "ThrustCommandPort",
     "direction": "out",
     "items": [
      "ThrustCommand"
     ]
    },
    {
     "name": "positionOut",
     "port_type": "PositionPort",
     "direction": "out",
     "items": [
      "GnssPosition"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxAltitudeAgl",
     "type": "Real",
     "value": "120",
     "unit": "m",
     "source_requirement": "DM-12"
    },
    {
     "name": "minAvoidanceObstacleSize",
     "type": "Real",
     "value": "0.5",
     "unit": "m",
     "source_requirement": "DM-10"
    }
   ],
   "external": false
  },
  {
   "name": "GnssReceiver",
   "usage_name": "gnssReceiver",
   "description": "Provides GNSS position to the flight controller and anomaly geotagging.",
   "parent": "drone",
   "ports": [
    {
     "name": "positionOut",
     "port_type": "PositionPort",
     "direction": "out",
     "items": [
      "GnssPosition"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ThermalCamera",
   "usage_name": "thermalCamera",
   "description": "Captures thermal images of the pipeline in flight.",
   "parent": "drone",
   "ports": [
    {
     "name": "imageOut",
     "port_type": "ThermalImagePort",
     "direction": "out",
     "items": [
      "ThermalImage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AnomalyDetector",
   "usage_name": "anomalyDetector",
   "description": "Analyses thermal images onboard to detect temperature anomalies indicating possible leaks and geotags them with the current GNSS position.",
   "parent": "drone",
   "ports": [
    {
     "name": "imageIn",
     "port_type": "ThermalImagePort",
     "direction": "in",
     "items": [
      "ThermalImage"
     ]
    },
    {
     "name": "positionIn",
     "port_type": "PositionPort",
     "direction": "in",
     "items": [
      "GnssPosition"
     ]
    },
    {
     "name": "anomalyOut",
     "port_type": "AnomalyPort",
     "direction": "out",
     "items": [
      "AnomalyReport"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ObstacleSensor",
   "usage_name": "obstacleSensor",
   "description": "Senses obstacles in the flight path and reports those larger than 0.5 m.",
   "parent": "drone",
   "ports": [
    {
     "name": "obstacleOut",
     "port_type": "ObstaclePort",
     "direction": "out",
     "items": [
      "ObstacleReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minDetectableObstacleSize",
     "type": "Real",
     "value": "0.5",
     "unit": "m",
     "source_requirement": "DM-10"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Energy storage for the drone; reports state of charge. Sized for endurance with payload.",
   "parent": "drone",
   "ports": [
    {
     "name": "chargeOut",
     "port_type": "BatteryStatusPort",
     "direction": "out",
     "items": [
      "BatteryStatus"
     ]
    },
    {
     "name": "powerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minEndurance",
     "type": "DurationValue",
     "value": "40",
     "unit": "min",
     "source_requirement": "DM-8"
    }
   ],
   "external": false
  },
  {
   "name": "PropulsionUnit",
   "usage_name": "propulsionUnit",
   "description": "Rotors, motors and airframe producing lift and thrust. Designed to operate in wind up to 12 m/s.",
   "parent": "drone",
   "ports": [
    {
     "name": "thrustIn",
     "port_type": "ThrustCommandPort",
     "direction": "in",
     "items": [
      "ThrustCommand"
     ]
    },
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxOperatingWind",
     "type": "Real",
     "value": "12",
     "unit": "m/s",
     "source_requirement": "DM-11"
    }
   ],
   "external": false
  },
  {
   "name": "SafetySupervisor",
   "usage_name": "safetySupervisor",
   "description": "Monitors battery charge and datalink health and commands return-to-launch; also relays operator abort to the flight controller.",
   "parent": "drone",
   "ports": [
    {
     "name": "batteryIn",
     "port_type": "BatteryStatusPort",
     "direction": "in",
     "items": [
      "BatteryStatus"
     ]
    },
    {
     "name": "linkStatusIn",
     "port_type": "LinkStatusPort",
     "direction": "in",
     "items": [
      "LinkStatus"
     ]
    },
    {
     "name": "commandIn",
     "port_type": "OperatorCommandPort",
     "direction": "in",
     "items": [
      "OperatorCommand"
     ]
    },
    {
     "name": "modeOut",
     "port_type": "SupervisorCommandPort",
     "direction": "out",
     "items": [
      "FlightModeCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "rtlBatteryThreshold",
     "type": "Real",
     "value": "25",
     "unit": "%",
     "source_requirement": "DM-5"
    },
    {
     "name": "rtlLinkLossTimeout",
     "type": "DurationValue",
     "value": "10",
     "unit": "s",
     "source_requirement": "DM-6"
    }
   ],
   "external": false
  },
  {
   "name": "AirborneDatalinkTerminal",
   "usage_name": "airborneLink",
   "description": "Drone-side radio terminal; sends anomaly reports, receives operator commands, and reports link status.",
   "parent": "drone",
   "ports": [
    {
     "name": "anomalyIn",
     "port_type": "AnomalyPort",
     "direction": "in",
     "items": [
      "AnomalyReport"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "OperatorCommandPort",
     "direction": "out",
     "items": [
      "OperatorCommand"
     ]
    },
    {
     "name": "linkStatusOut",
     "port_type": "LinkStatusPort",
     "direction": "out",
     "items": [
      "LinkStatus"
     ]
    },
    {
     "name": "radioPort",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "RadioFrame"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minRangeLos",
     "type": "Real",
     "value": "5",
     "unit": "km",
     "source_requirement": "DM-9"
    }
   ],
   "external": false
  },
  {
   "name": "GroundControlStation",
   "usage_name": "groundControlStation",
   "description": "Ground segment: ground datalink terminal and operator interface that displays received anomalies and sends abort commands.",
   "ports": [
    {
     "name": "radioPort",
     "port_type": "RadioLinkPort",
     "direction": "inout",
     "items": [
      "RadioFrame"
     ]
    },
    {
     "name": "operatorPort",
     "port_type": "OperatorInterfacePort",
     "direction": "inout",
     "items": [
      "OperatorCommand",
      "AnomalyReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minRangeLos",
     "type": "Real",
     "value": "5",
     "unit": "km",
     "source_requirement": "DM-9"
    }
   ],
   "external": false
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Human operator who monitors anomalies and may abort the mission.",
   "ports": [
    {
     "name": "stationPort",
     "port_type": "OperatorInterfacePort",
     "direction": "inout",
     "items": [
      "OperatorCommand",
      "AnomalyReport"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "PositionPort",
  "ObstaclePort",
  "SupervisorCommandPort",
  "MissionPort",
  "ThrustCommandPort",
  "ThermalImagePort",
  "AnomalyPort",
  "BatteryStatusPort",
  "PowerPort",
  "LinkStatusPort",
  "OperatorCommandPort",
  "RadioLinkPort",
  "OperatorInterfacePort"
 ],
 "interfaces": [
  "PositionInterface",
  "ObstacleInterface",
  "SupervisorCommandInterface",
  "ThrustInterface",
  "ThermalImageInterface",
  "AnomalyInterface",
  "BatteryStatusInterface",
  "PowerInterface",
  "LinkStatusInterface",
  "OperatorCommandInterface",
  "RadioLinkInterface",
  "OperatorStationInterface"
 ],
 "connections": [
  {
   "name": "gnssToFlightController",
   "source": "gnssReceiver.positionOut",
   "target": "flightController.positionIn",
   "interface": "PositionInterface",
   "description": "GNSS position for waypoint navigation."
  },
  {
   "name": "gnssToDetector",
   "source": "gnssReceiver.positionOut",
   "target": "anomalyDetector.positionIn",
   "interface": "PositionInterface",
   "description": "GNSS position for geotagging anomalies."
  },
  {
   "name": "cameraToDetector",
   "source": "thermalCamera.imageOut",
   "target": "anomalyDetector.imageIn",
   "interface": "ThermalImageInterface",
   "description": "Thermal images for analysis."
  },
  {
   "name": "detectorToLink",
   "source": "anomalyDetector.anomalyOut",
   "target": "airborneLink.anomalyIn",
   "interface": "AnomalyInterface",
   "description": "Geotagged anomalies for downlink."
  },
  {
   "name": "obstacleToFlightController",
   "source": "obstacleSensor.obstacleOut",
   "target": "flightController.obstacleIn",
   "interface": "ObstacleInterface",
   "description": "Obstacle reports for avoidance."
  },
  {
   "name": "batteryToSupervisor",
   "source": "batteryPack.chargeOut",
   "target": "safetySupervisor.batteryIn",
   "interface": "BatteryStatusInterface",
   "description": "State of charge for RTL trigger."
  },
  {
   "name": "linkStatusToSupervisor",
   "source": "airborneLink.linkStatusOut",
   "target": "safetySupervisor.linkStatusIn",
   "interface": "LinkStatusInterface",
   "description": "Link health for loss-of-link RTL."
  },
  {
   "name": "commandToSupervisor",
   "source": "airborneLink.commandOut",
   "target": "safetySupervisor.commandIn",
   "interface": "OperatorCommandInterface",
   "description": "Operator abort command."
  },
  {
   "name": "supervisorToFlightController",
   "source": "safetySupervisor.modeOut",
   "target": "flightController.supervisorIn",
   "interface": "SupervisorCommandInterface",
   "description": "RTL/abort mode commands."
  },
  {
   "name": "flightControllerToPropulsion",
   "source": "flightController.thrustOut",
   "target": "propulsionUnit.thrustIn",
   "interface": "ThrustInterface",
   "description": "Thrust/attitude commands."
  },
  {
   "name": "batteryToPropulsion",
   "source": "batteryPack.powerOut",
   "target": "propulsionUnit.powerIn",
   "interface": "PowerInterface",
   "description": "Electrical power supply."
  },
  {
   "name": "radioLink",
   "source": "airborneLink.radioPort",
   "target": "groundControlStation.radioPort",
   "interface": "RadioLinkInterface",
   "description": "Datalink between drone and ground station (>= 5 km LOS)."
  },
  {
   "name": "operatorToStation",
   "source": "operator.stationPort",
   "target": "groundControlStation.operatorPort",
   "interface": "OperatorStationInterface",
   "description": "Operator views anomalies and issues abort."
  }
 ],
 "allocations": [
  {
   "requirement_id": "DM-1",
   "components": [
    "flightController",
    "gnssReceiver"
   ],
   "rationale": "Flight controller executes the waypoint route using GNSS position."
  },
  {
   "requirement_id": "DM-2",
   "components": [
    "thermalCamera"
   ],
   "rationale": "Thermal camera captures images."
  },
  {
   "requirement_id": "DM-3",
   "components": [
    "anomalyDetector"
   ],
   "rationale": "Detector analyses images for temperature anomalies."
  },
  {
   "requirement_id": "DM-4",
   "components": [
    "airborneLink",
    "groundControlStation"
   ],
   "rationale": "Datalink terminals carry geotagged anomalies to the GCS."
  },
  {
   "requirement_id": "DM-5",
   "components": [
    "safetySupervisor"
   ],
   "rationale": "Supervisor monitors battery charge and triggers RTL below 25 %."
  },
  {
   "requirement_id": "DM-6",
   "components": [
    "safetySupervisor"
   ],
   "rationale": "Supervisor monitors link status and triggers RTL after 10 s loss."
  },
  {
   "requirement_id": "DM-7",
   "components": [
    "groundControlStation"
   ],
   "rationale": "GCS provides the operator abort function; onboard execution is via the supervisor and flight controller."
  },
  {
   "requirement_id": "DM-8",
   "components": [
    "batteryPack"
   ],
   "rationale": "Endurance is dominated by energy storage sizing with payload."
  },
  {
   "requirement_id": "DM-9",
   "components": [
    "airborneLink"
   ],
   "rationale": "Datalink range is a radio terminal performance; the GCS terminal is matched."
  },
  {
   "requirement_id": "DM-10",
   "components": [
    "obstacleSensor",
    "flightController"
   ],
   "rationale": "Sensor detects obstacles; flight controller performs avoidance."
  },
  {
   "requirement_id": "DM-11",
   "components": [
    "propulsionUnit"
   ],
   "rationale": "Propulsion and airframe must provide control authority in 12 m/s wind."
  },
  {
   "requirement_id": "DM-12",
   "components": [
    "flightController"
   ],
   "rationale": "Flight controller enforces the 120 m AGL ceiling."
  }
 ],
 "verifications": [
  {
   "name": "waypointFlightTest",
   "requirement_ids": [
    "DM-1"
   ],
   "method": "test",
   "description": "Fly a pre-planned GNSS waypoint route along a test pipeline and check that it is followed autonomously."
  },
  {
   "name": "thermalCaptureTest",
   "requirement_ids": [
    "DM-2"
   ],
   "method": "test",
   "description": "Verify that thermal images of the pipeline are captured during flight."
  },
  {
   "name": "anomalyDetectionTest",
   "requirement_ids": [
    "DM-3"
   ],
   "method": "test",
   "description": "Present known hot/cold spots and check that they are detected."
  },
  {
   "name": "anomalyDownlinkTest",
   "requirement_ids": [
    "DM-4"
   ],
   "method": "test",
   "description": "Check that the GCS receives detected anomalies with correct GNSS position."
  },
  {
   "name": "lowBatteryRtlTest",
   "requirement_ids": [
    "DM-5"
   ],
   "method": "test",
   "description": "Simulate battery charge falling below 25 % and verify automatic return to launch."
  },
  {
   "name": "linkLossRtlTest",
   "requirement_ids": [
    "DM-6"
   ],
   "method": "test",
   "description": "Interrupt the datalink for more than 10 s and verify return to launch."
  },
  {
   "name": "operatorAbortDemo",
   "requirement_ids": [
    "DM-7"
   ],
   "method": "demonstration",
   "description": "Issue abort from the GCS at several mission phases and observe the drone's response."
  },
  {
   "name": "enduranceTest",
   "requirement_ids": [
    "DM-8"
   ],
   "method": "test",
   "description": "Fly with the thermal payload until the battery is depleted and confirm at least 40 minutes."
  },
  {
   "name": "datalinkRangeTest",
   "requirement_ids": [
    "DM-9"
   ],
   "method": "test",
   "description": "Measure datalink performance at 5 km line of sight."
  },
  {
   "name": "obstacleAvoidanceTest",
   "requirement_ids": [
    "DM-10"
   ],
   "method": "test",
   "description": "Fly toward obstacles slightly larger than 0.5 m and verify avoidance."
  },
  {
   "name": "windOperationTest",
   "requirement_ids": [
    "DM-11"
   ],
   "method": "analysis",
   "description": "Analyse control authority and power margin in 12 m/s wind, supported by flight tests when conditions permit."
  },
  {
   "name": "altitudeCeilingTest",
   "requirement_ids": [
    "DM-12"
   ],
   "method": "test",
   "description": "Command waypoints above 120 m AGL and verify the ceiling is not exceeded."
  }
 ],
 "assumptions": [
  "The drone is a multirotor UAV, a single drone per mission with one ground control station.",
  "Anomaly detection runs onboard the drone, so only anomaly reports (not raw imagery) are sent over the datalink.",
  "The pre-planned route is loaded into the flight controller before launch by an external mission planning tool; mission upload is outside the architecture.",
  "The abort command is received over the datalink and relayed by the safety supervisor; the resulting abort behaviour (e.g. return to launch or land) is not specified and is assumed to be return to launch.",
  "Altitude is enforced by the flight controller using a height estimate relative to ground level (e.g. terrain data or the GNSS/barometer height); the source is not specified.",
  "Datalink loss is detected by the airborne terminal and reported as link status; the safety supervisor applies the 10 s timeout.",
  "DM-7 is allocated to the GroundControlStation as the operator-facing function; the onboard abort execution is covered by the safetySupervisor and flightController through the connections.",
  "Sensing technology for obstacles (e.g. lidar, stereo camera) is not specified and is left to detailed design.",
  "The GCS ground terminal is modelled as part of GroundControlStation rather than as a separate component; its range attribute matches the airborne terminal.",
  "Return-to-launch behaviour takes precedence over the waypoint route, and the 25 % threshold is assumed to be sufficient reserve for the return flight.",
  "DM-8 is allocated to the battery as the main sizing driver, but endurance also depends on propulsion efficiency and mass; this is handled in detailed design.",
  "The Drone part has no ports of its own; its internal parts communicate through the connections listed, and the Drone and GroundControlStation are modelled as top-level parts of the system."
 ]
}

Model requirements:
- One `requirement <'ID'> name { doc /* original text */ ... }` usage per requirement listed above, using
  exactly these IDs (no additions, no omissions).
- Part definitions, part usages, ports, items, connections/interfaces and attributes from the architecture.
- One `satisfy <requirement> by <system>.<part>;` statement for every allocation in the architecture.
- Verification cases (`verification ... { subject ...; objective { verify <requirement>; } }`) covering
  every requirement according to the architecture's verification entries.
- Measurable constraints from the requirements as attributes / `require constraint` where the subject
  attribute exists. Do not invent values that are not in the requirements.

Return ONLY the SysML v2 model in a single ```sysml code block.

