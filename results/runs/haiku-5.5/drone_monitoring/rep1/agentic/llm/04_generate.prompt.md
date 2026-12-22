# SYSTEM

[stage:generate] You are an expert SysML v2 modeler. You write syntactically valid SysML v2 textual
notation accepted by the OMG SysML v2 Pilot Implementation. You preserve requirement identifiers
exactly and never use SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

Generate a complete SysML v2 model for the system below.

## Extracted requirements (JSON)
[
 {
  "id": "DM-1",
  "original_text": "DM-1 The drone shall fly a pre-planned route along the pipeline autonomously using GNSS waypoints.",
  "normalized_text": "The drone shall autonomously fly a pre-planned route along the pipeline using GNSS waypoints.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-2",
  "original_text": "DM-2 The drone shall capture thermal images of the pipeline during flight.",
  "normalized_text": "The drone shall capture thermal images of the pipeline during flight.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-3",
  "original_text": "DM-3 The system shall detect temperature anomalies that indicate possible leaks.",
  "normalized_text": "The system shall detect temperature anomalies that indicate possible leaks.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-4",
  "original_text": "DM-4 Detected anomalies shall be transmitted to the ground control station together with their GNSS position.",
  "normalized_text": "The system shall transmit detected anomalies to the ground control station together with their GNSS position.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-5",
  "original_text": "DM-5 The drone shall return to the launch point automatically when the battery charge drops below 25 %.",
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
  "original_text": "DM-6 The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
  "normalized_text": "The drone shall return to the launch point if the datalink is lost for more than 10 seconds.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "datalink loss duration",
    "operator": ">",
    "value": "10",
    "unit": "seconds",
    "source_quote": "the datalink is lost for more than 10 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "DM-7",
  "original_text": "DM-7 The operator shall be able to abort the mission from the ground control station at any time.",
  "normalized_text": "The system shall allow the operator to abort the mission from the ground control station at any time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "DM-8",
  "original_text": "DM-8 The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
  "normalized_text": "The drone shall have a flight endurance of at least 40 minutes with the thermal payload.",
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
  "original_text": "DM-9 The datalink shall have a range of at least 5 km in line of sight.",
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
  "original_text": "DM-10 The drone shall avoid collisions with obstacles larger than 0.5 m in its flight path.",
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
  "original_text": "DM-11 The drone shall be operable in wind speeds up to 12 m/s.",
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
  "original_text": "DM-12 The drone shall not exceed a flight altitude of 120 m above ground level.",
  "normalized_text": "The drone shall not exceed a flight altitude of 120 m above ground level.",
  "type": "non-functional",
  "subtype": "compliance",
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
   "ports": [
    {
     "name": "actuatorCmd",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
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
   "description": "Battery pack and power monitoring that provides the energy budget for the mission and reports battery charge.",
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
     "name": "flightEndurance",
     "type": "DurationValue",
     "value": "40",
     "unit": "min",
     "source_requirement": "DM-8"
    }
   ],
   "external": false
  },
  {
   "name": "FlightController",
   "usage_name": "flightController",
   "description": "Flight control computer with GNSS navigation that follows the mission route, merges mission, failsafe and avoidance commands, enforces the altitude ceiling, and drives the airframe actuators.",
   "ports": [
    {
     "name": "missionCmd",
     "port_type": "FlightCommandPort",
     "direction": "in",
     "items": [
      "FlightCommand"
     ]
    },
    {
     "name": "failsafeCmd",
     "port_type": "FlightCommandPort",
     "direction": "in",
     "items": [
      "FlightCommand"
     ]
    },
    {
     "name": "avoidanceCmd",
     "port_type": "FlightCommandPort",
     "direction": "in",
     "items": [
      "FlightCommand"
     ]
    },
    {
     "name": "actuatorCmd",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "navData",
     "port_type": "NavigationDataPort",
     "direction": "out",
     "items": [
      "GnssFix"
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
    }
   ],
   "external": false
  },
  {
   "name": "ThermalPayload",
   "usage_name": "thermalPayload",
   "description": "Thermal camera payload that captures thermal images of the pipeline during flight.",
   "ports": [
    {
     "name": "thermalImages",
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
   "description": "Onboard processing that analyses thermal images, detects temperature anomalies indicating possible leaks, and tags each anomaly with the GNSS position at capture.",
   "ports": [
    {
     "name": "thermalImages",
     "port_type": "ThermalImagePort",
     "direction": "in",
     "items": [
      "ThermalImage"
     ]
    },
    {
     "name": "gnssFix",
     "port_type": "NavigationDataPort",
     "direction": "in",
     "items": [
      "GnssFix"
     ]
    },
    {
     "name": "anomalyReports",
     "port_type": "AnomalyReportPort",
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
   "name": "DatalinkTransceiver",
   "usage_name": "datalinkTransceiver",
   "description": "Onboard radio that transmits anomaly reports with GNSS position to the ground station, receives mission and abort commands, and reports link status.",
   "ports": [
    {
     "name": "anomalyIn",
     "port_type": "AnomalyReportPort",
     "direction": "in",
     "items": [
      "AnomalyReport"
     ]
    },
    {
     "name": "groundLink",
     "port_type": "GroundLinkPort",
     "direction": "inout",
     "items": [
      "GroundLinkFrame"
     ]
    },
    {
     "name": "missionCmdOut",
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
   "name": "FailsafeManager",
   "usage_name": "failsafeManager",
   "description": "Monitors battery charge and datalink heartbeat and commands return to launch when either limit is violated.",
   "ports": [
    {
     "name": "powerStatus",
     "port_type": "PowerStatusPort",
     "direction": "in",
     "items": [
      "PowerStatus"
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
     "name": "failsafeCmd",
     "port_type": "FlightCommandPort",
     "direction": "out",
     "items": [
      "FlightCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "batteryReturnThreshold",
     "type": "Real",
     "value": "25",
     "unit": "%",
     "source_requirement": "DM-5"
    },
    {
     "name": "linkLossTimeout",
     "type": "DurationValue",
     "value": "10",
     "unit": "s",
     "source_requirement": "DM-6"
    }
   ],
   "external": false
  },
  {
   "name": "MissionManager",
   "usage_name": "missionManager",
   "description": "Holds the pre-planned pipeline route, sequences the mission, and executes operator abort commands received from the ground station.",
   "ports": [
    {
     "name": "groundCmd",
     "port_type": "MissionCommandPort",
     "direction": "in",
     "items": [
      "MissionCommand"
     ]
    },
    {
     "name": "flightCmd",
     "port_type": "FlightCommandPort",
     "direction": "out",
     "items": [
      "FlightCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CollisionAvoidance",
   "usage_name": "collisionAvoidance",
   "description": "Obstacle sensing and avoidance logic that detects obstacles larger than 0.5 m in the flight path and issues avoidance manoeuvres.",
   "ports": [
    {
     "name": "navData",
     "port_type": "NavigationDataPort",
     "direction": "in",
     "items": [
      "GnssFix"
     ]
    },
    {
     "name": "avoidanceCmd",
     "port_type": "FlightCommandPort",
     "direction": "out",
     "items": [
      "FlightCommand"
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
   "name": "GroundControlStation",
   "usage_name": "groundControlStation",
   "description": "External ground station through which the operator monitors anomalies and issues mission commands and aborts.",
   "ports": [
    {
     "name": "groundLink",
     "port_type": "GroundLinkPort",
     "direction": "inout",
     "items": [
      "GroundLinkFrame"
     ]
    }
   ],
   "attributes": [],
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
  {
   "name": "thermalStream",
   "source": "thermalPayload.thermalImages",
   "target": "anomalyDetector.thermalImages",
   "description": "Thermal images passed to onboard anomaly detection."
  },
  {
   "name": "gnssToDetector",
   "source": "flightController.navData",
   "target": "anomalyDetector.gnssFix",
   "description": "GNSS fix used to tag anomalies with position."
  },
  {
   "name": "gnssToAvoidance",
   "source": "flightController.navData",
   "target": "collisionAvoidance.navData",
   "description": "Position and track used to evaluate the flight path for obstacles."
  },
  {
   "name": "anomalyReportLink",
   "source": "anomalyDetector.anomalyReports",
   "target": "datalinkTransceiver.anomalyIn",
   "description": "Anomaly reports (with GNSS position) queued for transmission."
  },
  {
   "name": "groundRadioLink",
   "source": "datalinkTransceiver.groundLink",
   "target": "groundControlStation.groundLink",
   "description": "Bidirectional line-of-sight datalink between drone and ground station."
  },
  {
   "name": "missionCommandLink",
   "source": "datalinkTransceiver.missionCmdOut",
   "target": "missionManager.groundCmd",
   "description": "Operator mission and abort commands delivered to mission manager."
  },
  {
   "name": "linkStatusLink",
   "source": "datalinkTransceiver.linkStatus",
   "target": "failsafeManager.linkStatus",
   "description": "Datalink heartbeat status monitored for loss."
  },
  {
   "name": "powerStatusLink",
   "source": "powerSystem.powerStatus",
   "target": "failsafeManager.powerStatus",
   "description": "Battery charge monitored for return threshold."
  },
  {
   "name": "failsafeCommandLink",
   "source": "failsafeManager.failsafeCmd",
   "target": "flightController.failsafeCmd",
   "description": "Return-to-launch command from failsafe manager."
  },
  {
   "name": "missionFlightCommandLink",
   "source": "missionManager.flightCmd",
   "target": "flightController.missionCmd",
   "description": "Route-following and abort commands from mission manager."
  },
  {
   "name": "avoidanceCommandLink",
   "source": "collisionAvoidance.avoidanceCmd",
   "target": "flightController.avoidanceCmd",
   "description": "Avoidance manoeuvre commands to flight controller."
  },
  {
   "name": "actuatorCommandLink",
   "source": "flightController.actuatorCmd",
   "target": "airframe.actuatorCmd",
   "description": "Actuator commands from flight controller to airframe."
  }
 ],
 "allocations": [
  {
   "requirement_id": "DM-1",
   "components": [
    "flightController"
   ],
   "rationale": "Autonomous GNSS route following is performed by the flight controller using its navigation function and the preloaded route."
  },
  {
   "requirement_id": "DM-2",
   "components": [
    "thermalPayload"
   ],
   "rationale": "Thermal image capture is performed solely by the thermal camera payload."
  },
  {
   "requirement_id": "DM-3",
   "components": [
    "anomalyDetector"
   ],
   "rationale": "Temperature anomaly detection is the function of the anomaly detector."
  },
  {
   "requirement_id": "DM-4",
   "components": [
    "datalinkTransceiver"
   ],
   "rationale": "The datalink transmits anomaly reports to the ground station; the GNSS position is supplied to the report by the anomaly detector from the flight controller navigation data."
  },
  {
   "requirement_id": "DM-5",
   "components": [
    "failsafeManager"
   ],
   "rationale": "Battery-threshold return-to-launch is a failsafe function monitoring power status."
  },
  {
   "requirement_id": "DM-6",
   "components": [
    "failsafeManager"
   ],
   "rationale": "Datalink-loss return-to-launch is a failsafe function monitoring link heartbeat."
  },
  {
   "requirement_id": "DM-7",
   "components": [
    "missionManager"
   ],
   "rationale": "Operator abort commands are received via the datalink and executed by the mission manager."
  },
  {
   "requirement_id": "DM-8",
   "components": [
    "powerSystem"
   ],
   "rationale": "Flight endurance is determined by the battery and power system with the thermal payload load."
  },
  {
   "requirement_id": "DM-9",
   "components": [
    "datalinkTransceiver"
   ],
   "rationale": "Line-of-sight datalink range is a property of the datalink transceiver."
  },
  {
   "requirement_id": "DM-10",
   "components": [
    "collisionAvoidance"
   ],
   "rationale": "Obstacle detection and avoidance for obstacles larger than 0.5 m is the collision avoidance function."
  },
  {
   "requirement_id": "DM-11",
   "components": [
    "airframe"
   ],
   "rationale": "Wind tolerance up to 12 m/s is a property of the airframe and propulsion."
  },
  {
   "requirement_id": "DM-12",
   "components": [
    "flightController"
   ],
   "rationale": "The altitude ceiling of 120 m AGL is enforced by the flight controller."
  }
 ],
 "verifications": [
  {
   "name": "routeFollowingTest",
   "requirement_ids": [
    "DM-1"
   ],
   "method": "demonstration",
   "description": "Fly a pre-planned pipeline route in a flight test and confirm GNSS waypoint tracking without operator input."
  },
  {
   "name": "thermalCaptureTest",
   "requirement_ids": [
    "DM-2"
   ],
   "method": "demonstration",
   "description": "Confirm thermal images of the pipeline are captured throughout a flight test."
  },
  {
   "name": "anomalyDetectionTest",
   "requirement_ids": [
    "DM-3"
   ],
   "method": "test",
   "description": "Feed recorded thermal datasets with seeded temperature anomalies into the detector and measure detection of anomalies indicating leaks."
  },
  {
   "name": "anomalyTransmissionTest",
   "requirement_ids": [
    "DM-4"
   ],
   "method": "test",
   "description": "Verify each detected anomaly reaches the ground station with its GNSS position attached."
  },
  {
   "name": "batteryReturnTest",
   "requirement_ids": [
    "DM-5"
   ],
   "method": "test",
   "description": "In hardware-in-the-loop, drain the simulated battery and verify return to launch when charge falls below 25 %."
  },
  {
   "name": "linkLossReturnTest",
   "requirement_ids": [
    "DM-6"
   ],
   "method": "test",
   "description": "Inject datalink loss and verify return to launch once loss exceeds 10 s, and no return for shorter losses."
  },
  {
   "name": "abortCommandTest",
   "requirement_ids": [
    "DM-7"
   ],
   "method": "demonstration",
   "description": "Issue abort from the ground station at multiple mission phases and verify the drone aborts the mission."
  },
  {
   "name": "enduranceTest",
   "requirement_ids": [
    "DM-8"
   ],
   "method": "test",
   "description": "Hover-and-fly endurance test with the thermal payload installed; verify at least 40 minutes of flight."
  },
  {
   "name": "datalinkRangeTest",
   "requirement_ids": [
    "DM-9"
   ],
   "method": "test",
   "description": "Line-of-sight link test at distances up to 5 km confirming maintained communication."
  },
  {
   "name": "obstacleAvoidanceTest",
   "requirement_ids": [
    "DM-10"
   ],
   "method": "test",
   "description": "Place obstacles larger than 0.5 m in the flight path and verify collision-free avoidance in simulation and flight test."
  },
  {
   "name": "windOperabilityTest",
   "requirement_ids": [
    "DM-11"
   ],
   "method": "test",
   "description": "Conduct flight tests in sustained wind up to 12 m/s and verify stable, controllable operation."
  },
  {
   "name": "altitudeLimitAnalysis",
   "requirement_ids": [
    "DM-12"
   ],
   "method": "analysis",
   "description": "Analyse the flight controller altitude limiting logic and verify through flight test that altitude never exceeds 120 m AGL."
  }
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

