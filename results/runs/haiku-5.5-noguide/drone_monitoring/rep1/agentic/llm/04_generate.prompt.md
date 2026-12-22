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
  "normalized_text": "The drone shall autonomously fly a pre-planned route along the pipeline using GNSS waypoints.",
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
  "normalized_text": "The drone shall automatically return to the launch point when the battery charge drops below 25 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery charge",
    "operator": "<",
    "value": "25",
    "unit": "%",
    "source_quote": "when the battery charge drops below 25 %",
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
    "parameter": "datalink loss duration",
    "operator": ">",
    "value": "10",
    "unit": "seconds",
    "source_quote": "if the datalink is lost for more than 10 seconds",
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
  "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload installed.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "flight endurance",
    "operator": ">=",
    "value": "40",
    "unit": "minutes",
    "source_quote": "a flight endurance of at least 40 minutes with the thermal payload",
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
    "parameter": "datalink range",
    "operator": ">=",
    "value": "5",
    "unit": "km",
    "source_quote": "a range of at least 5 km in line of sight",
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
    "source_quote": "obstacles larger than 0.5 m in its flight path",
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
    "parameter": "wind speed",
    "operator": "<=",
    "value": "12",
    "unit": "m/s",
    "source_quote": "operable in wind speeds up to 12 m/s",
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
    "parameter": "flight altitude above ground level",
    "operator": "<=",
    "value": "120",
    "unit": "m",
    "source_quote": "not exceed a flight altitude of 120 m above ground level",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "PipelineLeakMonitoringDrone",
 "description": "The PipelineLeakMonitoringDrone is an unmanned aerial system that autonomously flies a pre-planned GNSS route along a pipeline, captures thermal images, detects temperature anomalies that may indicate leaks, and transmits each anomaly with its GNSS position to the ground control station. The flight controller also governs safety behaviour: it returns the drone to its launch point when battery charge falls below 25 % or when the datalink is lost for more than 10 seconds, executes operator abort commands at any time, and enforces the 120 m AGL altitude ceiling. An obstacle-avoidance function protects against collisions with obstacles larger than 0.5 m in the flight path. The airframe and power system must support wind operation up to 12 m/s and a flight endurance of at least 40 minutes with the thermal payload installed, and the datalink must provide at least 5 km line-of-sight range.",
 "boundary": [
  "Inside: airframe and propulsion, power system, flight controller (including GNSS navigation and return-to-launch logic), obstacle avoidance (including its ranging sensing), thermal imager, anomaly detector, and the airborne datalink transceiver.",
  "Outside: the ground control station and operator, the pipeline itself, GNSS satellites, the radio propagation environment, the launch site, and wind and weather conditions.",
  "The ground control station is modelled as an external actor that exchanges messages with the airborne datalink over the radio link. Its internal design is not decomposed."
 ],
 "components": [
  {
   "name": "Airframe",
   "usage_name": "airframe",
   "description": "Multirotor or fixed-wing airframe with propulsion that carries the payload, responds to flight commands, and remains controllable in wind up to 12 m/s.",
   "ports": [
    {
     "name": "flightCommand",
     "port_type": "FlightCommandPort",
     "direction": "in",
     "items": [
      "FlightCommand"
     ]
    },
    {
     "name": "airframeState",
     "port_type": "AirframeStatePort",
     "direction": "out",
     "items": [
      "AirframeState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxWindSpeed",
     "type": "Real",
     "value": "12",
     "unit": "m/s",
     "source_requirement": "DM-11"
    }
   ],
   "external": false
  },
  {
   "name": "PowerSystem",
   "usage_name": "powerSystem",
   "description": "Battery and power distribution that supplies the airframe, flight controller, and payloads, measures battery charge, and provides the energy needed for at least 40 minutes of flight with the thermal payload installed.",
   "ports": [
    {
     "name": "powerStatus",
     "port_type": "PowerStatusPort",
     "direction": "out",
     "items": [
      "PowerStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minFlightEndurance",
     "type": "Real",
     "value": "40",
     "unit": "minutes",
     "source_requirement": "DM-8"
    },
    {
     "name": "batteryChargePercent",
     "type": "Real",
     "unit": "%",
     "source_requirement": "DM-5"
    }
   ],
   "external": false
  },
  {
   "name": "FlightController",
   "usage_name": "flightController",
   "description": "Flight management function that includes GNSS navigation, follows waypoints of the pre-planned route, stores the launch point, enforces the altitude ceiling, triggers return-to-launch on low battery or datalink loss, and executes operator abort commands.",
   "ports": [
    {
     "name": "airframeCommand",
     "port_type": "FlightCommandPort",
     "direction": "out",
     "items": [
      "FlightCommand"
     ]
    },
    {
     "name": "airframeState",
     "port_type": "AirframeStatePort",
     "direction": "in",
     "items": [
      "AirframeState"
     ]
    },
    {
     "name": "powerStatus",
     "port_type": "PowerStatusPort",
     "direction": "in",
     "items": [
      "PowerStatus"
     ]
    },
    {
     "name": "avoidanceCommand",
     "port_type": "AvoidancePort",
     "direction": "in",
     "items": [
      "AvoidanceCommand"
     ]
    },
    {
     "name": "missionCommand",
     "port_type": "MissionCommandPort",
     "direction": "in",
     "items": [
      "MissionCommand"
     ]
    },
    {
     "name": "linkStatus",
     "port_type": "LinkStatusPort",
     "direction": "in",
     "items": [
      "LinkStatus"
     ]
    },
    {
     "name": "telemetry",
     "port_type": "TelemetryPort",
     "direction": "out",
     "items": [
      "Telemetry"
     ]
    },
    {
     "name": "position",
     "port_type": "GeoPositionPort",
     "direction": "out",
     "items": [
      "GeoPosition"
     ]
    }
   ],
   "attributes": [
    {
     "name": "returnBatteryThreshold",
     "type": "Real",
     "value": "25",
     "unit": "%",
     "source_requirement": "DM-5"
    },
    {
     "name": "linkLossTimeout",
     "type": "Real",
     "value": "10",
     "unit": "s",
     "source_requirement": "DM-6"
    },
    {
     "name": "maxAltitudeAgl",
     "type": "Real",
     "value": "120",
     "unit": "m",
     "source_requirement": "DM-12"
    }
   ],
   "external": false
  },
  {
   "name": "ObstacleAvoidance",
   "usage_name": "obstacleAvoidance",
   "description": "Obstacle sensing and avoidance function that detects obstacles in the flight path and issues avoidance commands to the flight controller for obstacles larger than 0.5 m.",
   "ports": [
    {
     "name": "avoidanceCommand",
     "port_type": "AvoidancePort",
     "direction": "out",
     "items": [
      "AvoidanceCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minObstacleSize",
     "type": "Real",
     "value": "0.5",
     "unit": "m",
     "source_requirement": "DM-10"
    }
   ],
   "external": false
  },
  {
   "name": "ThermalImager",
   "usage_name": "thermalImager",
   "description": "Thermal camera payload that captures thermal image frames of the pipeline during flight.",
   "ports": [
    {
     "name": "thermalFrames",
     "port_type": "ThermalFramePort",
     "direction": "out",
     "items": [
      "ThermalFrame"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AnomalyDetector",
   "usage_name": "anomalyDetector",
   "description": "Onboard image processing function that analyses thermal frames for temperature anomalies that may indicate leaks and tags each anomaly with the GNSS position at detection time.",
   "ports": [
    {
     "name": "thermalFrames",
     "port_type": "ThermalFramePort",
     "direction": "in",
     "items": [
      "ThermalFrame"
     ]
    },
    {
     "name": "geoPosition",
     "port_type": "GeoPositionPort",
     "direction": "in",
     "items": [
      "GeoPosition"
     ]
    },
    {
     "name": "anomalyReport",
     "port_type": "AnomalyReportPort",
     "direction": "out",
     "items": [
      "AnomalyReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "temperatureAnomalyThreshold",
     "type": "Real",
     "unit": "K",
     "source_requirement": "DM-3"
    }
   ],
   "external": false
  },
  {
   "name": "Datalink",
   "usage_name": "datalink",
   "description": "Bidirectional airborne radio transceiver that carries telemetry and anomaly reports to the ground control station, receives mission and abort commands, reports link status, and provides line-of-sight range of at least 5 km.",
   "ports": [
    {
     "name": "airLink",
     "port_type": "DatalinkPort",
     "direction": "inout",
     "items": [
      "Telemetry",
      "AnomalyReport",
      "MissionCommand",
      "LinkStatus"
     ]
    },
    {
     "name": "anomalyReport",
     "port_type": "AnomalyReportPort",
     "direction": "in",
     "items": [
      "AnomalyReport"
     ]
    },
    {
     "name": "telemetry",
     "port_type": "TelemetryPort",
     "direction": "in",
     "items": [
      "Telemetry"
     ]
    },
    {
     "name": "missionCommand",
     "port_type": "MissionCommandPort",
     "direction": "out",
     "items": [
      "MissionCommand"
     ]
    },
    {
     "name": "linkStatus",
     "port_type": "LinkStatusPort",
     "direction": "out",
     "items": [
      "LinkStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxLineOfSightRange",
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
   "description": "External ground station operated by the operator that receives anomaly reports and telemetry and issues mission and abort commands over the radio link.",
   "ports": [
    {
     "name": "groundLink",
     "port_type": "DatalinkPort",
     "direction": "inout",
     "items": [
      "Telemetry",
      "AnomalyReport",
      "MissionCommand",
      "LinkStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "FlightCommandPort",
  "AirframeStatePort",
  "PowerStatusPort",
  "AvoidancePort",
  "ThermalFramePort",
  "GeoPositionPort",
  "AnomalyReportPort",
  "DatalinkPort",
  "TelemetryPort",
  "MissionCommandPort",
  "LinkStatusPort"
 ],
 "interfaces": [
  "RadioLink"
 ],
 "connections": [
  {
   "name": "flightCommandLink",
   "source": "flightController.airframeCommand",
   "target": "airframe.flightCommand",
   "description": "Flight commands (motor and attitude setpoints) sent from the flight controller to the airframe."
  },
  {
   "name": "airframeStateLink",
   "source": "airframe.airframeState",
   "target": "flightController.airframeState",
   "description": "Airframe state feedback (attitude, speed, wind estimate) to the flight controller."
  },
  {
   "name": "powerStatusLink",
   "source": "powerSystem.powerStatus",
   "target": "flightController.powerStatus",
   "description": "Battery charge and power status used for the 25 % return-to-launch trigger."
  },
  {
   "name": "avoidanceLink",
   "source": "obstacleAvoidance.avoidanceCommand",
   "target": "flightController.avoidanceCommand",
   "description": "Avoidance manoeuvres issued when an obstacle larger than 0.5 m is in the flight path."
  },
  {
   "name": "thermalFrameLink",
   "source": "thermalImager.thermalFrames",
   "target": "anomalyDetector.thermalFrames",
   "description": "Thermal image frames passed to the anomaly detector."
  },
  {
   "name": "positionTagLink",
   "source": "flightController.position",
   "target": "anomalyDetector.geoPosition",
   "description": "GNSS position used to tag detected anomalies."
  },
  {
   "name": "anomalyReportLink",
   "source": "anomalyDetector.anomalyReport",
   "target": "datalink.anomalyReport",
   "description": "Anomaly reports (with GNSS position) passed to the datalink for transmission."
  },
  {
   "name": "telemetryLink",
   "source": "flightController.telemetry",
   "target": "datalink.telemetry",
   "description": "Flight telemetry passed to the datalink for transmission."
  },
  {
   "name": "missionCommandLink",
   "source": "datalink.missionCommand",
   "target": "flightController.missionCommand",
   "description": "Mission, abort, and command messages received from the ground station."
  },
  {
   "name": "linkStatusLink",
   "source": "datalink.linkStatus",
   "target": "flightController.linkStatus",
   "description": "Datalink health used to detect link loss longer than 10 seconds."
  },
  {
   "name": "radioLink",
   "source": "datalink.airLink",
   "target": "groundControlStation.groundLink",
   "interface": "RadioLink",
   "description": "Bidirectional line-of-sight radio link between the airborne datalink and the ground control station."
  }
 ],
 "allocations": [
  {
   "requirement_id": "DM-1",
   "components": [
    "flightController"
   ],
   "rationale": "GNSS navigation and waypoint following are performed by the flight controller."
  },
  {
   "requirement_id": "DM-2",
   "components": [
    "thermalImager"
   ],
   "rationale": "The thermal payload captures the thermal images."
  },
  {
   "requirement_id": "DM-3",
   "components": [
    "anomalyDetector"
   ],
   "rationale": "Temperature anomaly detection is performed on thermal frames by the anomaly detector."
  },
  {
   "requirement_id": "DM-4",
   "components": [
    "anomalyDetector",
    "datalink"
   ],
   "rationale": "The anomaly detector attaches the GNSS position to each anomaly and the datalink transmits it to the ground station."
  },
  {
   "requirement_id": "DM-5",
   "components": [
    "flightController",
    "powerSystem"
   ],
   "rationale": "The power system measures battery charge and the flight controller triggers and executes the return-to-launch at 25 %."
  },
  {
   "requirement_id": "DM-6",
   "components": [
    "flightController",
    "datalink"
   ],
   "rationale": "The datalink reports link health and the flight controller initiates return-to-launch after more than 10 s of loss."
  },
  {
   "requirement_id": "DM-7",
   "components": [
    "flightController",
    "datalink"
   ],
   "rationale": "The datalink receives the abort command and the flight controller executes the abort at any time."
  },
  {
   "requirement_id": "DM-8",
   "components": [
    "powerSystem",
    "airframe"
   ],
   "rationale": "Battery capacity and the airframe's power consumption together determine flight endurance with the thermal payload."
  },
  {
   "requirement_id": "DM-9",
   "components": [
    "datalink"
   ],
   "rationale": "The airborne radio transceiver provides the line-of-sight link range."
  },
  {
   "requirement_id": "DM-10",
   "components": [
    "obstacleAvoidance"
   ],
   "rationale": "Obstacle sensing and avoidance is performed by the obstacle avoidance function."
  },
  {
   "requirement_id": "DM-11",
   "components": [
    "airframe"
   ],
   "rationale": "The airframe's aerodynamic and propulsion design determines wind tolerance."
  },
  {
   "requirement_id": "DM-12",
   "components": [
    "flightController"
   ],
   "rationale": "The flight controller enforces the altitude ceiling in its flight-control law."
  }
 ],
 "verifications": [
  {
   "name": "verifyRouteFollowing",
   "requirement_ids": [
    "DM-1"
   ],
   "method": "demonstration",
   "description": "Fly a pre-planned pipeline route with GNSS waypoints and confirm autonomous tracking within the planned corridor."
  },
  {
   "name": "verifyThermalCapture",
   "requirement_ids": [
    "DM-2"
   ],
   "method": "test",
   "description": "Confirm that thermal frames of the pipeline are recorded throughout the flight."
  },
  {
   "name": "verifyAnomalyDetection",
   "requirement_ids": [
    "DM-3"
   ],
   "method": "test",
   "description": "Use thermal reference targets with known temperature differences and confirm detection of the anomalies."
  },
  {
   "name": "verifyAnomalyTransmission",
   "requirement_ids": [
    "DM-4"
   ],
   "method": "demonstration",
   "description": "Confirm that detected anomalies arrive at the ground station with the correct GNSS position."
  },
  {
   "name": "verifyBatteryReturn",
   "requirement_ids": [
    "DM-5"
   ],
   "method": "test",
   "description": "Use hardware-in-the-loop battery simulation to confirm the return-to-launch is triggered when charge drops below 25 %."
  },
  {
   "name": "verifyLinkLossReturn",
   "requirement_ids": [
    "DM-6"
   ],
   "method": "test",
   "description": "Interrupt the datalink for longer than 10 s and confirm the return-to-launch is triggered."
  },
  {
   "name": "verifyAbortCommand",
   "requirement_ids": [
    "DM-7"
   ],
   "method": "demonstration",
   "description": "Issue an abort command from the ground station at several points in the mission and confirm the drone aborts."
  },
  {
   "name": "verifyEndurance",
   "requirement_ids": [
    "DM-8"
   ],
   "method": "test",
   "description": "Measure flight time to a safe battery reserve with the thermal payload installed and confirm at least 40 minutes."
  },
  {
   "name": "verifyDatalinkRange",
   "requirement_ids": [
    "DM-9"
   ],
   "method": "test",
   "description": "Conduct a line-of-sight range trial and confirm reliable communication at 5 km."
  },
  {
   "name": "verifyObstacleAvoidance",
   "requirement_ids": [
    "DM-10"
   ],
   "method": "test",
   "description": "Place obstacles of 0.5 m and larger in the flight path and confirm collision-free flight."
  },
  {
   "name": "verifyWindOperation",
   "requirement_ids": [
    "DM-11"
   ],
   "method": "test",
   "description": "Conduct flight tests at wind speeds up to 12 m/s and confirm controlled operation."
  },
  {
   "name": "verifyAltitudeLimit",
   "requirement_ids": [
    "DM-12"
   ],
   "method": "test",
   "description": "Command flight profiles above 120 m AGL and confirm the drone does not exceed the ceiling."
  }
 ],
 "assumptions": [
  "GNSS receiver, navigation filter, and flight control law are included in the flight controller; no separate navigation component is defined.",
  "The obstacle-sensing sensor type (e.g. lidar, radar, or vision) is not specified; sensing is assumed to be internal to the obstacleAvoidance component.",
  "The temperature anomaly threshold and the detection algorithm are not specified; the threshold value is left null.",
  "The GNSS position used for anomaly tagging is the position at the time the thermal frame was captured; time synchronisation between thermal and GNSS data is assumed.",
  "The launch point is stored onboard the flight controller before flight.",
  "Battery chemistry, capacity, and the reserve level needed for a safe landing are not specified; the 25 % return threshold is taken as given.",
  "The datalink is a single bidirectional radio used for telemetry, anomaly reports, and commands; the 5 km range applies to the air link in line-of-sight conditions.",
  "The datalink loss timer is assumed to start at the last valid link message.",
  "The return-to-launch function is assumed to be autonomous and does not require operator confirmation.",
  "The altitude ceiling is enforced in the flight controller as a software limit; any barometric or GNSS altitude source used for this limit is not specified.",
  "Wind tolerance of 12 m/s is treated as an operating envelope; gust behaviour and wind estimation methods are not specified.",
  "The ground control station is an external actor and is not decomposed; its user interface is outside the scope of these requirements.",
  "The thermal imager is assumed to deliver calibrated temperature data suitable for anomaly detection."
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

