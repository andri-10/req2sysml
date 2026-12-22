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
  "id": "SC-F01",
  "original_text": "The system shall detect whether the classroom is occupied using presence sensors.",
  "normalized_text": "The system shall detect whether the classroom is occupied using presence sensors.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F02",
  "original_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.",
  "normalized_text": "The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "unoccupied duration before lights off",
    "operator": "=",
    "value": "10",
    "unit": "minutes",
    "source_quote": "unoccupied for 10 minutes",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-F03",
  "original_text": "The system shall adjust the light intensity according to the measured daylight level.",
  "normalized_text": "The system shall adjust the light intensity according to the measured daylight level.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F04",
  "original_text": "The system shall regulate the room temperature to the set point configured by the facility manager.",
  "normalized_text": "The system shall regulate the room temperature to the set point configured by the facility manager.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F05",
  "original_text": "The system shall record student attendance by reading student ID cards at the classroom entrance.",
  "normalized_text": "The system shall record student attendance by reading student ID cards at the classroom entrance.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F06",
  "original_text": "The system shall send attendance records to the campus identity management service at the end of each lecture.",
  "normalized_text": "The system shall send attendance records to the campus identity management service at the end of each lecture.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F07",
  "original_text": "The lecturer shall be able to start the projector and select the video input from the lectern control panel.",
  "normalized_text": "The system shall allow the lecturer to start the projector and select the video input from the lectern control panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F08",
  "original_text": "The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm.",
  "normalized_text": "The system shall measure the CO2 concentration and increase ventilation when the CO2 concentration exceeds 1000 ppm.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "CO2 concentration threshold",
    "operator": ">",
    "value": "1000",
    "unit": "ppm",
    "source_quote": "exceeds 1000 ppm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-F09",
  "original_text": "The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.",
  "normalized_text": "The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-F10",
  "original_text": "The system shall allow the facility manager to configure schedules and set points remotely.",
  "normalized_text": "The system shall allow the facility manager to configure schedules and set points remotely.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "SC-N01",
  "original_text": "The lights shall respond to an occupancy change within 2 seconds.",
  "normalized_text": "The system shall respond to an occupancy change by controlling the lights within 2 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "lighting response time",
    "operator": "<=",
    "value": "2",
    "unit": "seconds",
    "source_quote": "within 2 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N02",
  "original_text": "The room temperature shall be kept within \u00b11 \u00b0C of the set point during lectures.",
  "normalized_text": "The system shall keep the room temperature within \u00b11 \u00b0C of the set point during lectures.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "temperature deviation from set point",
    "operator": "\u00b1",
    "value": "1",
    "unit": "\u00b0C",
    "source_quote": "within \u00b11 \u00b0C of the set point during lectures",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N03",
  "original_text": "Attendance data shall be encrypted in transit and at rest.",
  "normalized_text": "The system shall encrypt attendance data in transit and at rest.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SC-N04",
  "original_text": "Only authenticated facility managers shall be able to change configuration settings.",
  "normalized_text": "The system shall allow only authenticated facility managers to change configuration settings.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "SC-N05",
  "original_text": "The lectern control panel shall be usable by a first-time lecturer without training.",
  "normalized_text": "The lectern control panel shall be usable by a first-time lecturer without training.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 },
 {
  "id": "SC-N06",
  "original_text": "The system shall be available 99.5 % of the time during teaching hours.",
  "normalized_text": "The system shall be available at least 99.5 % of the time during teaching hours.",
  "type": "non-functional",
  "subtype": "availability",
  "constraints": [
   {
    "parameter": "availability during teaching hours",
    "operator": ">=",
    "value": "99.5",
    "unit": "%",
    "source_quote": "available 99.5 % of the time during teaching hours",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "SC-N07",
  "original_text": "The system shall continue basic lighting control if the network connection to the campus services is lost.",
  "normalized_text": "The system shall continue basic lighting control if the network connection to the campus services is lost.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "SC-N08",
  "original_text": "The system should be easy to maintain.",
  "normalized_text": "The system should be easy to maintain.",
  "type": "non-functional",
  "subtype": "maintainability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartClassroomSystem",
 "description": "The SmartClassroomSystem is a building-automation and teaching-support system for a single classroom. It senses occupancy, daylight, temperature and CO2, and drives lighting, heating/cooling and ventilation accordingly. It records student attendance from ID cards and forwards it to the campus identity service after each lecture. It provides a lectern panel for projector control and room status, and a configuration service through which an authenticated facility manager sets schedules and set points remotely. Basic lighting control is designed to keep working without the campus network.",
 "boundary": [
  "Inside: occupancySensor, lightingControl, climateControl, airQualityControl, attendanceRecorder, attendanceSync, projectorControl, lecternPanel, roomController, configurationService (logical functions hosted on classroom-local controllers and their interfaces)",
  "Outside: physical sensors (presence, daylight, temperature, CO2, card reader hardware), actuators (luminaires, HVAC equipment, ventilation dampers, projector hardware), campus identity management service, campus network, facility manager's client device, lecturer and students as human actors"
 ],
 "components": [
  {
   "name": "OccupancySensor",
   "usage_name": "occupancySensor",
   "description": "Determines whether the classroom is occupied from presence sensor input and publishes the occupancy status.",
   "ports": [
    {
     "name": "occupancyOut",
     "port_type": "OccupancyPort",
     "direction": "out",
     "items": [
      "OccupancyStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LightingControl",
   "usage_name": "lightingControl",
   "description": "Switches luminaires on at occupancy, off after the unoccupied timeout, and adjusts intensity to measured daylight. Operates locally so basic lighting continues without network connectivity.",
   "ports": [
    {
     "name": "occupancyIn",
     "port_type": "OccupancyPort",
     "direction": "in",
     "items": [
      "OccupancyStatus"
     ]
    },
    {
     "name": "daylightIn",
     "port_type": "DaylightPort",
     "direction": "in",
     "items": [
      "IlluminanceReading"
     ]
    },
    {
     "name": "lightCommandOut",
     "port_type": "LightingCommandPort",
     "direction": "out",
     "items": [
      "LightCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "unoccupiedTimeout",
     "type": "DurationValue",
     "value": "10",
     "unit": "minutes",
     "source_requirement": "SC-F02"
    },
    {
     "name": "responseTimeLimit",
     "type": "DurationValue",
     "value": "2",
     "unit": "seconds",
     "source_requirement": "SC-N01"
    }
   ],
   "external": false
  },
  {
   "name": "ClimateControl",
   "usage_name": "climateControl",
   "description": "Regulates room temperature to the configured set point using temperature input and HVAC commands, and keeps the temperature within tolerance during lectures.",
   "ports": [
    {
     "name": "setpointIn",
     "port_type": "ClimateSetpointPort",
     "direction": "in",
     "items": [
      "TemperatureSetpoint"
     ]
    },
    {
     "name": "temperatureIn",
     "port_type": "TemperaturePort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "temperatureOut",
     "port_type": "TemperaturePort",
     "direction": "out",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "hvacCommandOut",
     "port_type": "HvacPort",
     "direction": "out",
     "items": [
      "HvacCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "temperatureTolerance",
     "type": "Real",
     "value": "1",
     "unit": "°C",
     "source_requirement": "SC-N02"
    }
   ],
   "external": false
  },
  {
   "name": "AirQualityControl",
   "usage_name": "airQualityControl",
   "description": "Measures CO2 concentration, publishes the reading, and commands increased ventilation when the threshold is exceeded.",
   "ports": [
    {
     "name": "co2In",
     "port_type": "CO2Port",
     "direction": "in",
     "items": [
      "CO2Reading"
     ]
    },
    {
     "name": "co2Out",
     "port_type": "CO2Port",
     "direction": "out",
     "items": [
      "CO2Reading"
     ]
    },
    {
     "name": "ventilationOut",
     "port_type": "VentilationPort",
     "direction": "out",
     "items": [
      "VentilationCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "co2Threshold",
     "type": "Real",
     "value": "1000",
     "unit": "ppm",
     "source_requirement": "SC-F08"
    }
   ],
   "external": false
  },
  {
   "name": "AttendanceRecorder",
   "usage_name": "attendanceRecorder",
   "description": "Reads student ID cards at the classroom entrance, creates attendance records, and holds them encrypted at rest until transfer.",
   "ports": [
    {
     "name": "cardIn",
     "port_type": "CardReaderPort",
     "direction": "in",
     "items": [
      "CardRead"
     ]
    },
    {
     "name": "attendanceOut",
     "port_type": "AttendancePort",
     "direction": "out",
     "items": [
      "AttendanceRecord"
     ]
    }
   ],
   "attributes": [
    {
     "name": "encryptionAtRest",
     "type": "Boolean",
     "value": "true",
     "source_requirement": "SC-N03"
    }
   ],
   "external": false
  },
  {
   "name": "AttendanceSync",
   "usage_name": "attendanceSync",
   "description": "Sends the lecture's attendance records to the campus identity management service at the end of each lecture over an encrypted channel.",
   "ports": [
    {
     "name": "attendanceIn",
     "port_type": "AttendancePort",
     "direction": "in",
     "items": [
      "AttendanceRecord"
     ]
    },
    {
     "name": "identityLink",
     "port_type": "IdentityPort",
     "direction": "inout",
     "items": [
      "AttendanceRecord"
     ]
    }
   ],
   "attributes": [
    {
     "name": "encryptionInTransit",
     "type": "Boolean",
     "value": "true",
     "source_requirement": "SC-N03"
    }
   ],
   "external": false
  },
  {
   "name": "ProjectorControl",
   "usage_name": "projectorControl",
   "description": "Starts the projector and selects the video input in response to lectern commands.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ProjectorCommandPort",
     "direction": "in",
     "items": [
      "ProjectorCommand"
     ]
    },
    {
     "name": "projectorOut",
     "port_type": "ProjectorDevicePort",
     "direction": "out",
     "items": [
      "ProjectorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LecternPanel",
   "usage_name": "lecternPanel",
   "description": "Touch control panel at the lectern. Provides projector control and displays current room status with a simple, guided interface usable without training.",
   "ports": [
    {
     "name": "lecternCommandOut",
     "port_type": "LecternPort",
     "direction": "out",
     "items": [
      "LecternCommand"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "RoomStatusPort",
     "direction": "in",
     "items": [
      "RoomStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RoomController",
   "usage_name": "roomController",
   "description": "Aggregates occupancy, temperature and CO2 readings into the room status, applies received configuration, and provides the system's local coordination point with the availability target.",
   "ports": [
    {
     "name": "occupancyIn",
     "port_type": "OccupancyPort",
     "direction": "in",
     "items": [
      "OccupancyStatus"
     ]
    },
    {
     "name": "temperatureIn",
     "port_type": "TemperaturePort",
     "direction": "in",
     "items": [
      "TemperatureReading"
     ]
    },
    {
     "name": "co2In",
     "port_type": "CO2Port",
     "direction": "in",
     "items": [
      "CO2Reading"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "RoomStatusPort",
     "direction": "out",
     "items": [
      "RoomStatus"
     ]
    },
    {
     "name": "configIn",
     "port_type": "ConfigurationPort",
     "direction": "in",
     "items": [
      "SystemConfiguration"
     ]
    }
   ],
   "attributes": [
    {
     "name": "availabilityTarget",
     "type": "Real",
     "value": "99.5",
     "unit": "%",
     "source_requirement": "SC-N06"
    }
   ],
   "external": false
  },
  {
   "name": "ConfigurationService",
   "usage_name": "configurationService",
   "description": "Accepts authenticated facility manager requests to configure schedules and set points, and distributes the resulting configuration to the room controller and climate control.",
   "ports": [
    {
     "name": "managementIn",
     "port_type": "ManagementPort",
     "direction": "inout",
     "items": [
      "ConfigurationRequest"
     ]
    },
    {
     "name": "configOut",
     "port_type": "ConfigurationPort",
     "direction": "out",
     "items": [
      "SystemConfiguration"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "ClimateSetpointPort",
     "direction": "out",
     "items": [
      "TemperatureSetpoint"
     ]
    }
   ],
   "attributes": [
    {
     "name": "authenticationRequired",
     "type": "Boolean",
     "value": "true",
     "source_requirement": "SC-N04"
    }
   ],
   "external": false
  },
  {
   "name": "CampusIdentityService",
   "usage_name": "campusIdentityService",
   "description": "External campus identity management service that receives attendance records.",
   "ports": [
    {
     "name": "identityIn",
     "port_type": "IdentityPort",
     "direction": "inout",
     "items": [
      "AttendanceRecord"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "FacilityManager",
   "usage_name": "facilityManager",
   "description": "External actor (facility manager) who configures schedules and set points remotely.",
   "ports": [
    {
     "name": "managementPort",
     "port_type": "ManagementPort",
     "direction": "inout",
     "items": [
      "ConfigurationRequest"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "OccupancyPort",
  "DaylightPort",
  "LightingCommandPort",
  "ClimateSetpointPort",
  "TemperaturePort",
  "HvacPort",
  "CO2Port",
  "VentilationPort",
  "CardReaderPort",
  "AttendancePort",
  "IdentityPort",
  "ProjectorCommandPort",
  "ProjectorDevicePort",
  "LecternPort",
  "RoomStatusPort",
  "ConfigurationPort",
  "ManagementPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "occupancyToLighting",
   "source": "occupancySensor.occupancyOut",
   "target": "lightingControl.occupancyIn",
   "description": "Occupancy status drives light switching (SC-F01, SC-F02)."
  },
  {
   "name": "occupancyToRoom",
   "source": "occupancySensor.occupancyOut",
   "target": "roomController.occupancyIn",
   "description": "Occupancy status is included in the room status (SC-F09)."
  },
  {
   "name": "setpointToClimate",
   "source": "configurationService.setpointOut",
   "target": "climateControl.setpointIn",
   "description": "Facility manager set point delivered to temperature regulation (SC-F04, SC-F10)."
  },
  {
   "name": "temperatureToRoom",
   "source": "climateControl.temperatureOut",
   "target": "roomController.temperatureIn",
   "description": "Temperature reading included in the room status (SC-F09)."
  },
  {
   "name": "co2ToRoom",
   "source": "airQualityControl.co2Out",
   "target": "roomController.co2In",
   "description": "CO2 reading included in the room status (SC-F09)."
  },
  {
   "name": "configToRoom",
   "source": "configurationService.configOut",
   "target": "roomController.configIn",
   "description": "Schedules and set points delivered to the room controller (SC-F10)."
  },
  {
   "name": "statusToLectern",
   "source": "roomController.statusOut",
   "target": "lecternPanel.statusIn",
   "description": "Room status shown on the lectern panel (SC-F09)."
  },
  {
   "name": "lecternToProjector",
   "source": "lecternPanel.lecternCommandOut",
   "target": "projectorControl.commandIn",
   "description": "Lecturer's projector start and input selection commands (SC-F07)."
  },
  {
   "name": "attendanceToSync",
   "source": "attendanceRecorder.attendanceOut",
   "target": "attendanceSync.attendanceIn",
   "description": "Attendance records passed for end-of-lecture transfer (SC-F05, SC-F06)."
  },
  {
   "name": "syncToIdentity",
   "source": "attendanceSync.identityLink",
   "target": "campusIdentityService.identityIn",
   "description": "Encrypted transfer of attendance records to the campus identity service (SC-F06, SC-N03)."
  },
  {
   "name": "managerToConfig",
   "source": "facilityManager.managementPort",
   "target": "configurationService.managementIn",
   "description": "Authenticated remote configuration requests from the facility manager (SC-F10, SC-N04)."
  }
 ],
 "allocations": [
  {
   "requirement_id": "SC-F01",
   "components": [
    "occupancySensor"
   ],
   "rationale": "Presence detection is the sole responsibility of the occupancy sensing function."
  },
  {
   "requirement_id": "SC-F02",
   "components": [
    "lightingControl"
   ],
   "rationale": "Light switching on occupancy change and after the 10-minute unoccupied timeout is lighting logic."
  },
  {
   "requirement_id": "SC-F03",
   "components": [
    "lightingControl"
   ],
   "rationale": "Daylight-based intensity adjustment is lighting logic using the daylight input."
  },
  {
   "requirement_id": "SC-F04",
   "components": [
    "climateControl"
   ],
   "rationale": "Temperature regulation to the set point is the climate control function."
  },
  {
   "requirement_id": "SC-F05",
   "components": [
    "attendanceRecorder"
   ],
   "rationale": "Card reading at the entrance and record creation are attendance recorder functions."
  },
  {
   "requirement_id": "SC-F06",
   "components": [
    "attendanceSync"
   ],
   "rationale": "End-of-lecture transfer to the identity service is the attendance sync function."
  },
  {
   "requirement_id": "SC-F07",
   "components": [
    "projectorControl",
    "lecternPanel"
   ],
   "rationale": "The lectern panel provides the lecturer's control input, and the projector control function executes start and input selection."
  },
  {
   "requirement_id": "SC-F08",
   "components": [
    "airQualityControl"
   ],
   "rationale": "CO2 measurement and threshold-based ventilation commands are air quality control functions."
  },
  {
   "requirement_id": "SC-F09",
   "components": [
    "lecternPanel",
    "roomController"
   ],
   "rationale": "The room controller aggregates occupancy, temperature and CO2 into room status; the lectern panel displays it."
  },
  {
   "requirement_id": "SC-F10",
   "components": [
    "configurationService"
   ],
   "rationale": "Remote schedule and set point management is the configuration service function."
  },
  {
   "requirement_id": "SC-N01",
   "components": [
    "lightingControl"
   ],
   "rationale": "The 2-second lighting response is a timing property of the lighting control function, which reacts to occupancy input locally."
  },
  {
   "requirement_id": "SC-N02",
   "components": [
    "climateControl"
   ],
   "rationale": "Temperature tolerance during lectures is a property of the climate control regulation loop."
  },
  {
   "requirement_id": "SC-N03",
   "components": [
    "attendanceRecorder",
    "attendanceSync"
   ],
   "rationale": "Attendance data is stored by the recorder (at rest) and transmitted by the sync function (in transit); both are genuinely involved."
  },
  {
   "requirement_id": "SC-N04",
   "components": [
    "configurationService"
   ],
   "rationale": "Authentication of configuration changes is enforced at the configuration service entry point."
  },
  {
   "requirement_id": "SC-N05",
   "components": [
    "lecternPanel"
   ],
   "rationale": "Usability without training is a property of the lectern panel user interface."
  },
  {
   "requirement_id": "SC-N06",
   "components": [
    "roomController"
   ],
   "rationale": "Availability during teaching hours is governed by the central room controller, which the other functions depend on."
  },
  {
   "requirement_id": "SC-N07",
   "components": [
    "lightingControl"
   ],
   "rationale": "Basic lighting is designed to run locally on occupancy and daylight inputs, independent of campus network connectivity."
  },
  {
   "requirement_id": "SC-N08",
   "components": [
    "roomController"
   ],
   "rationale": "Maintainability is addressed by keeping the room controller as the single coordination point with a modular, decoupled component structure."
  }
 ],
 "verifications": [
  {
   "name": "verifyOccupancyDetection",
   "requirement_ids": [
    "SC-F01"
   ],
   "method": "test",
   "description": "Enter and leave the room with the presence sensor and confirm the occupancy status changes accordingly."
  },
  {
   "name": "verifyLightSwitchingAndTiming",
   "requirement_ids": [
    "SC-F02",
    "SC-N01"
   ],
   "method": "test",
   "description": "Measure light switch-on within 2 s of occupancy and switch-off after 10 minutes of vacancy, using timed occupancy stimuli."
  },
  {
   "name": "verifyDaylightDimming",
   "requirement_ids": [
    "SC-F03"
   ],
   "method": "test",
   "description": "Vary the daylight level and verify the luminaire intensity follows it."
  },
  {
   "name": "verifyTemperatureRegulation",
   "requirement_ids": [
    "SC-F04",
    "SC-N02"
   ],
   "method": "test",
   "description": "Set a set point, run a simulated lecture thermal load, and verify temperature stays within ±1 °C of the set point."
  },
  {
   "name": "verifyAttendanceCapture",
   "requirement_ids": [
    "SC-F05"
   ],
   "method": "demonstration",
   "description": "Present student ID cards at the entrance and confirm each read produces an attendance record."
  },
  {
   "name": "verifyAttendanceTransferAndEncryption",
   "requirement_ids": [
    "SC-F06",
    "SC-N03"
   ],
   "method": "test",
   "description": "Confirm records are sent to the identity service at lecture end, and inspect that records are encrypted in transit and at rest."
  },
  {
   "name": "verifyProjectorControl",
   "requirement_ids": [
    "SC-F07",
    "SC-N05"
   ],
   "method": "demonstration",
   "description": "Have first-time lecturers without training start the projector and select a video input from the lectern panel."
  },
  {
   "name": "verifyVentilationResponse",
   "requirement_ids": [
    "SC-F08"
   ],
   "method": "test",
   "description": "Inject CO2 values above and below 1000 ppm and verify ventilation increases only above the threshold."
  },
  {
   "name": "verifyRoomStatusDisplay",
   "requirement_ids": [
    "SC-F09"
   ],
   "method": "inspection",
   "description": "Inspect the lectern panel display and confirm occupancy, temperature and CO2 values are shown and match the sensor readings."
  },
  {
   "name": "verifyRemoteConfiguration",
   "requirement_ids": [
    "SC-F10",
    "SC-N04"
   ],
   "method": "test",
   "description": "Change schedules and set points remotely as an authenticated facility manager, and confirm unauthenticated or unauthorised changes are rejected."
  },
  {
   "name": "verifyAvailability",
   "requirement_ids": [
    "SC-N06"
   ],
   "method": "analysis",
   "description": "Compute expected availability from component MTBF/MTTR and redundancy, and confirm it meets 99.5 % during teaching hours; validate with operational monitoring data."
  },
  {
   "name": "verifyOfflineLighting",
   "requirement_ids": [
    "SC-N07"
   ],
   "method": "test",
   "description": "Disconnect the campus network and confirm occupancy-based and daylight-based lighting control still operates."
  },
  {
   "name": "verifyMaintainability",
   "requirement_ids": [
    "SC-N08"
   ],
   "method": "inspection",
   "description": "Review the architecture and documentation to confirm components are modular, interfaces are documented, and configuration is centralised."
  }
 ],
 "assumptions": [
  "Physical sensors (presence, daylight, temperature, CO2) and the card reader hardware are outside the modelled components and feed the corresponding input ports; their interfaces are not specified in the requirements.",
  "Physical actuators (luminaires, HVAC equipment, ventilation dampers, projector hardware) are outside the modelled components and receive the command outputs; no output connections are modelled for them.",
  "Presence sensing is assumed to be implemented by a dedicated occupancy function, which is then shared with lighting and the room controller.",
  "The 10-minute unoccupied timeout is applied as a single fixed value; it is not stated to be configurable and is therefore not exposed through the configuration service.",
  "Schedules configured remotely (SC-F10) are assumed to apply to the room controller and climate set points; lighting is assumed to remain occupancy- and daylight-driven.",
  "Ventilation is assumed to be commanded directly by air quality control to ventilation actuators, independent of the climate control loop.",
  "Basic lighting (SC-N07) is assumed to be defined as occupancy-based switching and daylight-based dimming, executed locally without campus network connectivity.",
  "The room controller is assumed to be hosted on classroom-local hardware so that the room status and availability target can be met without depending on the campus network.",
  "Attendance records are assumed to be buffered locally until the end-of-lecture transfer succeeds, so that records are not lost during network outage.",
  "Facility manager authentication is assumed to be delegated to the campus identity infrastructure; the mechanism is not specified in the requirements.",
  "The lectern panel is assumed to be the sole lecturer interface; no other control devices are considered.",
  "SC-N08 (maintainability) is treated as a system-wide quality attribute and allocated to the room controller as the central, modular coordination point; no specific maintainability mechanism is required by the source."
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

