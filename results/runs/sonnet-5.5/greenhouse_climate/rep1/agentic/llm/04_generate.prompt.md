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
  "id": "R-001",
  "original_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
  "normalized_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The roof vents shall open when the humidity is too high.",
  "normalized_text": "The system shall open the roof vents when the humidity is too high.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The energy screen shall close at night to reduce heat loss.",
  "normalized_text": "The system shall close the energy screen at night to reduce heat loss.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2",
  "original_text": "CO2 shall be dosed during daylight when the vents are closed.",
  "normalized_text": "The system shall dose CO2 during daylight when the vents are closed.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-2",
  "original_text": "The grower shall be able to change setpoints from the office PC.",
  "normalized_text": "The system shall allow the grower to change setpoints from the office PC.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "CO2-3",
  "original_text": "The system should use as little energy as possible.",
  "normalized_text": "The system should use as little energy as possible.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "If the climate computer fails, the vents shall move to a safe position.",
  "normalized_text": "If the climate computer fails, the system shall move the vents to a safe position.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "The screens of the software should be clear and not overloaded.",
  "normalized_text": "The software screens should be clear and not overloaded.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "GreenhouseClimateControlSystem",
 "description": "A logical architecture for greenhouse climate control. A central ClimateController reads indoor air temperature, humidity and daylight from sensors. It compares them with the grower's day and night setpoints and commands the heating, roof vents, energy screen and CO2 doser. A GrowerInterface on the office PC lets the grower change setpoints and see status through simple screens. An independent FailsafeUnit watches a heartbeat from the ClimateController. If the heartbeat is lost, it drives the roof vents to a safe position. Energy use is minimised inside the controller's control strategy, for example by preferring the screen and vent actions over heating where possible and by dosing CO2 only when it is useful.",
 "boundary": [
  "Inside: ClimateController, ClimateSensorUnit, DaylightSensor, HeatingSystem, RoofVentActuator, EnergyScreenActuator, Co2Doser, GrowerInterface, FailsafeUnit.",
  "Outside: the Grower (human user) and the greenhouse physical environment (air, crop, weather, sun).",
  "Outside: the energy supplies (heat source, CO2 supply, electrical power), which are assumed available."
 ],
 "components": [
  {
   "name": "ClimateController",
   "usage_name": "climateController",
   "description": "The climate computer. It holds the day and night temperature setpoints and the humidity limit, and it determines day or night from the light level. It runs the control logic for heating, vent opening on high humidity, night-time screen closure and daylight CO2 dosing with vents closed. It applies the energy-minimising strategy and emits a heartbeat for the FailsafeUnit.",
   "ports": [
    {
     "name": "climateMeasurementIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "AirTemperatureReading",
      "HumidityReading"
     ]
    },
    {
     "name": "lightMeasurementIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "LightLevelReading"
     ]
    },
    {
     "name": "ventPositionIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "VentPositionReading"
     ]
    },
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "SetpointSet"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "StatusPort",
     "direction": "out",
     "items": [
      "ClimateStatus"
     ]
    },
    {
     "name": "heatingCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "HeatingCommand"
     ]
    },
    {
     "name": "ventCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "VentCommand"
     ]
    },
    {
     "name": "screenCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ScreenCommand"
     ]
    },
    {
     "name": "co2CmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "Co2DosingCommand"
     ]
    },
    {
     "name": "heartbeatOut",
     "port_type": "HeartbeatPort",
     "direction": "out",
     "items": [
      "Heartbeat"
     ]
    }
   ],
   "attributes": [
    {
     "name": "daySetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "nightSetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "humidityLimit",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-002"
    },
    {
     "name": "daylightThreshold",
     "type": "Real",
     "unit": "lux",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "ClimateSensorUnit",
   "usage_name": "climateSensor",
   "description": "Measures greenhouse air temperature and relative humidity and reports them to the ClimateController.",
   "ports": [
    {
     "name": "measurementOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "AirTemperatureReading",
      "HumidityReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DaylightSensor",
   "usage_name": "daylightSensor",
   "description": "Measures outside light level so the controller can distinguish day from night.",
   "ports": [
    {
     "name": "measurementOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "LightLevelReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "HeatingSystem",
   "usage_name": "heatingSystem",
   "description": "Adds heat to the greenhouse air as commanded by the ClimateController.",
   "ports": [
    {
     "name": "heatingCmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "HeatingCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RoofVentActuator",
   "usage_name": "roofVentActuator",
   "description": "Drives the roof vents to the commanded position and reports the actual position. A failsafe command from the FailsafeUnit overrides the controller command.",
   "ports": [
    {
     "name": "ventCmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "VentCommand"
     ]
    },
    {
     "name": "failsafeCmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "SafeVentCommand"
     ]
    },
    {
     "name": "positionOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "VentPositionReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EnergyScreenActuator",
   "usage_name": "energyScreenActuator",
   "description": "Opens and closes the energy screen as commanded by the ClimateController.",
   "ports": [
    {
     "name": "screenCmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ScreenCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Co2Doser",
   "usage_name": "co2Doser",
   "description": "Releases CO2 into the greenhouse as commanded by the ClimateController.",
   "ports": [
    {
     "name": "co2CmdIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "Co2DosingCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "GrowerInterface",
   "usage_name": "growerInterface",
   "description": "Software on the office PC. It lets the grower view climate status and change setpoints, using clear screens that show only the essential information.",
   "ports": [
    {
     "name": "userPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "SetpointEntry",
      "StatusDisplay"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "SetpointSet"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "StatusPort",
     "direction": "in",
     "items": [
      "ClimateStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FailsafeUnit",
   "usage_name": "failsafeUnit",
   "description": "An independent supervisor that monitors the ClimateController heartbeat. On heartbeat loss it commands the roof vents to the safe position.",
   "ports": [
    {
     "name": "heartbeatIn",
     "port_type": "HeartbeatPort",
     "direction": "in",
     "items": [
      "Heartbeat"
     ]
    },
    {
     "name": "safeVentCmdOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "SafeVentCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "heartbeatTimeout",
     "type": "DurationValue",
     "unit": "s",
     "source_requirement": "R-007"
    },
    {
     "name": "safeVentPosition",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "Grower",
   "usage_name": "grower",
   "description": "The human grower who sets climate targets and monitors the greenhouse.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UserInteractionPort",
     "direction": "inout",
     "items": [
      "SetpointEntry",
      "StatusDisplay"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "MeasurementPort",
  "ActuatorCommandPort",
  "SetpointPort",
  "StatusPort",
  "HeartbeatPort",
  "UserInteractionPort"
 ],
 "interfaces": [
  "MeasurementInterface",
  "ActuatorCommandInterface",
  "SetpointInterface",
  "StatusInterface",
  "HeartbeatInterface",
  "UserInteractionInterface"
 ],
 "connections": [
  {
   "name": "climateMeasurementLink",
   "source": "climateSensor.measurementOut",
   "target": "climateController.climateMeasurementIn",
   "interface": "MeasurementInterface",
   "description": "Air temperature and humidity to the controller."
  },
  {
   "name": "lightMeasurementLink",
   "source": "daylightSensor.measurementOut",
   "target": "climateController.lightMeasurementIn",
   "interface": "MeasurementInterface",
   "description": "Light level to the controller."
  },
  {
   "name": "ventPositionLink",
   "source": "roofVentActuator.positionOut",
   "target": "climateController.ventPositionIn",
   "interface": "MeasurementInterface",
   "description": "Vent position feedback, used to check that the vents are closed before CO2 dosing."
  },
  {
   "name": "heatingCmdLink",
   "source": "climateController.heatingCmdOut",
   "target": "heatingSystem.heatingCmdIn",
   "interface": "ActuatorCommandInterface",
   "description": "Heating command."
  },
  {
   "name": "ventCmdLink",
   "source": "climateController.ventCmdOut",
   "target": "roofVentActuator.ventCmdIn",
   "interface": "ActuatorCommandInterface",
   "description": "Vent position command."
  },
  {
   "name": "screenCmdLink",
   "source": "climateController.screenCmdOut",
   "target": "energyScreenActuator.screenCmdIn",
   "interface": "ActuatorCommandInterface",
   "description": "Energy screen command."
  },
  {
   "name": "co2CmdLink",
   "source": "climateController.co2CmdOut",
   "target": "co2Doser.co2CmdIn",
   "interface": "ActuatorCommandInterface",
   "description": "CO2 dosing command."
  },
  {
   "name": "heartbeatLink",
   "source": "climateController.heartbeatOut",
   "target": "failsafeUnit.heartbeatIn",
   "interface": "HeartbeatInterface",
   "description": "Controller liveness signal."
  },
  {
   "name": "failsafeVentLink",
   "source": "failsafeUnit.safeVentCmdOut",
   "target": "roofVentActuator.failsafeCmdIn",
   "interface": "ActuatorCommandInterface",
   "description": "Safe-position vent command on controller failure."
  },
  {
   "name": "setpointLink",
   "source": "growerInterface.setpointOut",
   "target": "climateController.setpointIn",
   "interface": "SetpointInterface",
   "description": "Grower setpoint changes to the controller."
  },
  {
   "name": "statusLink",
   "source": "climateController.statusOut",
   "target": "growerInterface.statusIn",
   "interface": "StatusInterface",
   "description": "Climate status to the office PC."
  },
  {
   "name": "growerUiLink",
   "source": "grower.uiPort",
   "target": "growerInterface.userPort",
   "interface": "UserInteractionInterface",
   "description": "Grower interaction with the office PC software."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "climateController",
    "heatingSystem"
   ],
   "rationale": "The controller compares air temperature with the day or night setpoint and commands the heating system that supplies the heat."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "climateController",
    "roofVentActuator"
   ],
   "rationale": "The controller detects high humidity and commands the vent actuator to open."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "climateController",
    "energyScreenActuator"
   ],
   "rationale": "The controller determines night from the light level and commands the screen actuator to close."
  },
  {
   "requirement_id": "CO2",
   "components": [
    "climateController",
    "co2Doser"
   ],
   "rationale": "The controller decides when it is daylight and the vents are closed, and the doser releases the CO2."
  },
  {
   "requirement_id": "CO2-2",
   "components": [
    "growerInterface"
   ],
   "rationale": "The office PC software is the means for the grower to enter and send setpoint changes. The controller only stores and applies them."
  },
  {
   "requirement_id": "CO2-3",
   "components": [
    "climateController"
   ],
   "rationale": "The energy-minimising strategy is a property of the control logic that coordinates all actuators."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "failsafeUnit",
    "roofVentActuator"
   ],
   "rationale": "The independent failsafe unit detects controller failure and the vent actuator executes the safe-position override."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "growerInterface"
   ],
   "rationale": "Screen clarity and usability are properties of the grower-facing software."
  }
 ],
 "verifications": [
  {
   "name": "temperatureSetpointTracking",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Set different day and night setpoints and verify that the air temperature settles at each within the agreed tolerance."
  },
  {
   "name": "humidityVentOpening",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Inject a humidity above the limit and verify that the roof vents are commanded open."
  },
  {
   "name": "nightScreenClosure",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Simulate night-time light levels and verify that the energy screen closes."
  },
  {
   "name": "co2DosingConditions",
   "requirement_ids": [
    "CO2"
   ],
   "method": "test",
   "description": "Verify that CO2 dosing is active only in daylight with vents closed, and inactive at night or with vents open."
  },
  {
   "name": "remoteSetpointChange",
   "requirement_ids": [
    "CO2-2"
   ],
   "method": "demonstration",
   "description": "From the office PC, change a setpoint and show that the controller applies it."
  },
  {
   "name": "energyUseEvaluation",
   "requirement_ids": [
    "CO2-3"
   ],
   "method": "analysis",
   "description": "Simulate typical seasonal weather and compare energy use with a baseline strategy to confirm the strategy minimises energy while meeting the setpoints."
  },
  {
   "name": "controllerFailureSafeVents",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Stop the controller heartbeat (power off or fault injection) and verify that the vents reach the safe position within the timeout."
  },
  {
   "name": "screenUsabilityReview",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review the software screens against usability guidelines and run a short grower walkthrough to check that they are clear and not overloaded."
  }
 ],
 "assumptions": [
  "Heating is the only means of raising temperature, and the roof vents are also used to lower it. No separate cooling equipment is assumed.",
  "Day and night are determined from a daylight sensor and a threshold, not from a clock schedule.",
  "The grower's 'setpoint' covers day and night temperature setpoints. The humidity limit is a configurable attribute and is changed in the same way.",
  "The 'safe position' of the vents is a configurable value (for example, partially open) to be agreed with the grower. Its value is not given in the requirements.",
  "The FailsafeUnit is independent of the climate computer so that a computer failure does not disable it. Its detection mechanism is a heartbeat with a timeout.",
  "The RoofVentActuator gives priority to the failsafe command over the controller command.",
  "Vent position feedback is needed to check the 'vents closed' condition for CO2 dosing.",
  "Energy minimisation is a soft goal ('should') and is met by the control strategy in the ClimateController. No dedicated energy component or energy metering is introduced.",
  "The setpoint, humidity limit, light threshold and timeout values are left unspecified (null) and are to be set during commissioning.",
  "Usability of the screens (R-008) is judged by inspection and a grower walkthrough, since no measurable criteria are given.",
  "The office PC hardware and network are outside the scope. Only the GrowerInterface software is modelled, and the link to the controller is treated as a logical connection.",
  "Energy supplies (heat source, CO2 supply, electrical power) are assumed available and are not modelled.",
  "[consistency] component climateSensor satisfies no requirement (possibly unnecessary)",
  "[consistency] component daylightSensor satisfies no requirement (possibly unnecessary)"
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

