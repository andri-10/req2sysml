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
  "normalized_text": "The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and for night.",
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
  "normalized_text": "The system should minimise its energy use.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "If the climate computer fails, the vents shall move to a safe position.",
  "normalized_text": "If the climate computer fails, the system shall move the vents to a safe position.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "The screens of the software should be clear and not overloaded.",
  "normalized_text": "The system's software screens should be clear and not overloaded.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "GreenhouseClimateSystem",
 "description": "The GreenhouseClimateSystem regulates greenhouse air temperature to grower-chosen day and night setpoints, controls humidity by opening roof vents, closes the energy screen at night to limit heat loss, and doses CO2 during daylight when the vents are closed. A climate computer hosts the control functions, a setpoint store holds the grower's day and night setpoints, and the grower changes these setpoints from an office PC interface whose screens are kept uncluttered. An independent fail-safe watchdog monitors the climate computer heartbeat and moves the roof vents to a safe position if the computer fails. Control actions are scheduled to minimise energy use. Sensing and actuation of the physical greenhouse, and the grower, are external to the system.",
 "boundary": [
  "Inside: climate computer and its control functions (temperature, ventilation, energy screen, CO2 dosing), setpoint store, fail-safe watchdog, office PC software interface.",
  "Outside: greenhouse physical environment (air, sensors), physical actuators (roof vent motors, energy screen motor, CO2 dosing valve), the grower as the human operator."
 ],
 "components": [
  {
   "name": "GreenhouseEnvironment",
   "usage_name": "greenhouseEnvironment",
   "description": "Physical greenhouse air and its sensors providing temperature, humidity and daylight readings.",
   "ports": [
    {
     "name": "environmentOut",
     "port_type": "EnvironmentDataPort",
     "direction": "out",
     "items": [
      "EnvironmentReading"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "GreenhouseActuators",
   "usage_name": "greenhouseActuators",
   "description": "Physical roof vent motors, energy screen motor and CO2 dosing valve that execute commands.",
   "ports": [
    {
     "name": "ventCommandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "screenCommandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    },
    {
     "name": "co2CommandIn",
     "port_type": "ActuatorCommandPort",
     "direction": "in",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Grower",
   "usage_name": "grower",
   "description": "Human grower who chooses day and night setpoints and monitors the greenhouse from the office PC.",
   "ports": [],
   "attributes": [],
   "external": true
  },
  {
   "name": "ClimateComputer",
   "usage_name": "climateComputer",
   "description": "Central climate computer that hosts the control functions and their scheduling; it arbitrates actuation so that energy use is minimised and emits a heartbeat for failure detection.",
   "ports": [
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
     "name": "heartbeatPeriod",
     "type": "DurationValue",
     "unit": "s",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "SetpointStore",
   "usage_name": "setpointStore",
   "description": "Stores the grower-chosen day and night temperature setpoints and distributes them to the controllers.",
   "parent": "climateComputer",
   "ports": [
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "Setpoint"
     ]
    },
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "Setpoint"
     ]
    }
   ],
   "attributes": [
    {
     "name": "dayTemperatureSetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    },
    {
     "name": "nightTemperatureSetpoint",
     "type": "Real",
     "unit": "degC",
     "source_requirement": "R-001"
    }
   ],
   "external": false
  },
  {
   "name": "TemperatureController",
   "usage_name": "temperatureController",
   "description": "Regulates air temperature to the active day or night setpoint by generating ventilation demand.",
   "parent": "climateComputer",
   "ports": [
    {
     "name": "environmentIn",
     "port_type": "EnvironmentDataPort",
     "direction": "in",
     "items": [
      "EnvironmentReading"
     ]
    },
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "Setpoint"
     ]
    },
    {
     "name": "ventDemandOut",
     "port_type": "DemandPort",
     "direction": "out",
     "items": [
      "ControlDemand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VentController",
   "usage_name": "ventController",
   "description": "Opens and closes roof vents in response to humidity and temperature demand, and reports vent state.",
   "parent": "climateComputer",
   "ports": [
    {
     "name": "environmentIn",
     "port_type": "EnvironmentDataPort",
     "direction": "in",
     "items": [
      "EnvironmentReading"
     ]
    },
    {
     "name": "temperatureDemandIn",
     "port_type": "DemandPort",
     "direction": "in",
     "items": [
      "ControlDemand"
     ]
    },
    {
     "name": "ventStateOut",
     "port_type": "VentStatePort",
     "direction": "out",
     "items": [
      "VentState"
     ]
    },
    {
     "name": "ventCommandOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "humidityLimit",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-002"
    }
   ],
   "external": false
  },
  {
   "name": "EnergyScreenController",
   "usage_name": "energyScreenController",
   "description": "Closes the energy screen during night periods to reduce heat loss.",
   "parent": "climateComputer",
   "ports": [
    {
     "name": "environmentIn",
     "port_type": "EnvironmentDataPort",
     "direction": "in",
     "items": [
      "EnvironmentReading"
     ]
    },
    {
     "name": "setpointIn",
     "port_type": "SetpointPort",
     "direction": "in",
     "items": [
      "Setpoint"
     ]
    },
    {
     "name": "screenCommandOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Co2DosingController",
   "usage_name": "co2DosingController",
   "description": "Doses CO2 only during daylight and only while the roof vents are closed.",
   "parent": "climateComputer",
   "ports": [
    {
     "name": "environmentIn",
     "port_type": "EnvironmentDataPort",
     "direction": "in",
     "items": [
      "EnvironmentReading"
     ]
    },
    {
     "name": "ventStateIn",
     "port_type": "VentStatePort",
     "direction": "in",
     "items": [
      "VentState"
     ]
    },
    {
     "name": "co2CommandOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FailSafeWatchdog",
   "usage_name": "failSafeWatchdog",
   "description": "Independent watchdog outside the climate computer that monitors its heartbeat and commands the roof vents to a safe position on failure.",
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
     "name": "safeCommandOut",
     "port_type": "ActuatorCommandPort",
     "direction": "out",
     "items": [
      "ActuatorCommand"
     ]
    }
   ],
   "attributes": [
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
   "name": "OfficeInterface",
   "usage_name": "officeInterface",
   "description": "Software running on the office PC through which the grower changes setpoints and views greenhouse status on clear, uncluttered screens.",
   "ports": [
    {
     "name": "setpointOut",
     "port_type": "SetpointPort",
     "direction": "out",
     "items": [
      "Setpoint"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "EnvironmentDataPort",
     "direction": "in",
     "items": [
      "EnvironmentReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  }
 ],
 "port_types": [
  "EnvironmentDataPort",
  "SetpointPort",
  "DemandPort",
  "VentStatePort",
  "ActuatorCommandPort",
  "HeartbeatPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "envTemperatureLink",
   "source": "greenhouseEnvironment.environmentOut",
   "target": "temperatureController.environmentIn",
   "description": "Air temperature and humidity readings to temperature control."
  },
  {
   "name": "envVentLink",
   "source": "greenhouseEnvironment.environmentOut",
   "target": "ventController.environmentIn",
   "description": "Humidity readings to vent control."
  },
  {
   "name": "envScreenLink",
   "source": "greenhouseEnvironment.environmentOut",
   "target": "energyScreenController.environmentIn",
   "description": "Readings for night detection and screen control."
  },
  {
   "name": "envCo2Link",
   "source": "greenhouseEnvironment.environmentOut",
   "target": "co2DosingController.environmentIn",
   "description": "Daylight reading for CO2 dosing."
  },
  {
   "name": "envOfficeLink",
   "source": "greenhouseEnvironment.environmentOut",
   "target": "officeInterface.statusIn",
   "description": "Status readings displayed to the grower."
  },
  {
   "name": "operatorSetpointLink",
   "source": "officeInterface.setpointOut",
   "target": "setpointStore.setpointIn",
   "description": "Grower-chosen day and night setpoints from the office PC."
  },
  {
   "name": "setpointTemperatureLink",
   "source": "setpointStore.setpointOut",
   "target": "temperatureController.setpointIn",
   "description": "Active temperature setpoint to temperature control."
  },
  {
   "name": "setpointScreenLink",
   "source": "setpointStore.setpointOut",
   "target": "energyScreenController.setpointIn",
   "description": "Day and night setpoint information for screen control."
  },
  {
   "name": "temperatureDemandLink",
   "source": "temperatureController.ventDemandOut",
   "target": "ventController.temperatureDemandIn",
   "description": "Ventilation demand from temperature control."
  },
  {
   "name": "ventStateLink",
   "source": "ventController.ventStateOut",
   "target": "co2DosingController.ventStateIn",
   "description": "Vent open or closed state, used to permit CO2 dosing."
  },
  {
   "name": "ventCommandLink",
   "source": "ventController.ventCommandOut",
   "target": "greenhouseActuators.ventCommandIn",
   "description": "Roof vent commands from normal control."
  },
  {
   "name": "screenCommandLink",
   "source": "energyScreenController.screenCommandOut",
   "target": "greenhouseActuators.screenCommandIn",
   "description": "Energy screen commands."
  },
  {
   "name": "co2CommandLink",
   "source": "co2DosingController.co2CommandOut",
   "target": "greenhouseActuators.co2CommandIn",
   "description": "CO2 dosing commands."
  },
  {
   "name": "heartbeatLink",
   "source": "climateComputer.heartbeatOut",
   "target": "failSafeWatchdog.heartbeatIn",
   "description": "Heartbeat from the climate computer to the independent watchdog."
  },
  {
   "name": "failSafeVentLink",
   "source": "failSafeWatchdog.safeCommandOut",
   "target": "greenhouseActuators.ventCommandIn",
   "description": "Safe-position vent command issued when the climate computer fails; overrides normal vent commands."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "temperatureController",
    "setpointStore"
   ],
   "rationale": "Temperature controller regulates air temperature to the active setpoint; the setpoint store holds the day and night setpoints it tracks. Genuinely shared."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "ventController"
   ],
   "rationale": "Vent controller opens roof vents when humidity exceeds its limit."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "energyScreenController"
   ],
   "rationale": "Energy screen controller closes the screen at night to reduce heat loss."
  },
  {
   "requirement_id": "CO2",
   "components": [
    "co2DosingController"
   ],
   "rationale": "CO2 dosing controller doses only in daylight and only when vents are reported closed."
  },
  {
   "requirement_id": "CO2-2",
   "components": [
    "officeInterface"
   ],
   "rationale": "Office PC interface is the grower's means to change setpoints; the store receives them through the operatorSetpointLink."
  },
  {
   "requirement_id": "CO2-3",
   "components": [
    "climateComputer"
   ],
   "rationale": "The climate computer schedules and arbitrates actuation (time-gated screen, daylight-only dosing, vent demand only when needed) to minimise energy use."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "failSafeWatchdog"
   ],
   "rationale": "Independent watchdog detects loss of the climate computer heartbeat and drives the vents to the safe position; independence keeps it working if the computer fails."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "officeInterface"
   ],
   "rationale": "Clarity and uncluttered layout of the software screens are properties of the office PC interface."
  }
 ],
 "verifications": [
  {
   "name": "setpointTrackingTest",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "In a simulated greenhouse, verify that air temperature converges to the day setpoint in daytime and the night setpoint at night."
  },
  {
   "name": "humidityVentOpeningTest",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Inject humidity above the limit and verify that the roof vents open."
  },
  {
   "name": "nightScreenClosureTest",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Simulate the transition to night and verify the energy screen closes."
  },
  {
   "name": "daylightCo2DosingTest",
   "requirement_ids": [
    "CO2"
   ],
   "method": "test",
   "description": "Verify CO2 is dosed only when daylight is detected and the vents are closed, and never while vents are open."
  },
  {
   "name": "officeSetpointDemonstration",
   "requirement_ids": [
    "CO2-2"
   ],
   "method": "demonstration",
   "description": "From the office PC, change day and night setpoints and show the store and controllers adopt them."
  },
  {
   "name": "energyUseAnalysis",
   "requirement_ids": [
    "CO2-3"
   ],
   "method": "analysis",
   "description": "Estimate and compare actuator energy use of the scheduling policy against a baseline over a representative day."
  },
  {
   "name": "computerFailureFaultInjectionTest",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Stop the climate computer heartbeat and verify the watchdog moves the vents to the safe position within the required time."
  },
  {
   "name": "screenUsabilityInspection",
   "requirement_ids": [
    "R-008"
   ],
   "method": "inspection",
   "description": "Review office PC screens against a usability checklist for clarity and absence of overloading."
  }
 ],
 "assumptions": [
  "No heating actuator is specified; temperature is regulated only through roof vents and the energy screen.",
  "Daylight and night are detected from the greenhouse environment sensors (solar radiation or light level); the detection threshold is not specified.",
  "Setpoints are single values per period (day and night) for temperature; no separate CO2 setpoint is specified, so CO2 dosing is gated only by daylight and vent state.",
  "Humidity limit, safe vent position and heartbeat period are not specified and are left as attributes without values.",
  "The fail-safe watchdog is a separate hardware or firmware element independent of the climate computer software, so it can act when the computer fails.",
  "The safe-position vent command from the watchdog takes priority over normal vent commands on the shared actuator port.",
  "The office PC interface communicates with the climate computer over a local network; communication protocol and latency are not specified.",
  "The grower is the only user of the office PC interface; no multi-user access control is required.",
  "Energy minimisation is realised through scheduling and gating of actuation rather than through a dedicated energy model or optimisation algorithm.",
  "Sensor and actuator fault handling beyond the climate computer failure case is not in scope of the given requirements."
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

