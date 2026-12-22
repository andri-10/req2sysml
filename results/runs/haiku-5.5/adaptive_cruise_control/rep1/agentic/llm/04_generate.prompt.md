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
  "id": "ACC-01",
  "original_text": "The driver shall be able to activate ACC and set a target speed between 30 and 180 km/h.",
  "normalized_text": "The ACC system shall allow the driver to activate ACC and set a target speed between 30 and 180 km/h.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "target speed",
    "operator": ">=",
    "value": "30",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   },
   {
    "parameter": "target speed",
    "operator": "<=",
    "value": "180",
    "unit": "km/h",
    "source_quote": "between 30 and 180 km/h",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-02",
  "original_text": "ACC shall maintain the set speed when no vehicle is detected ahead.",
  "normalized_text": "The ACC system shall maintain the set speed when no vehicle is detected ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-03",
  "original_text": "ACC shall detect a preceding vehicle in the same lane up to 150 m ahead.",
  "normalized_text": "The ACC system shall detect a preceding vehicle in the same lane up to 150 m ahead.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "detection range",
    "operator": "<=",
    "value": "150",
    "unit": "m",
    "source_quote": "up to 150 m ahead",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-04",
  "original_text": "ACC shall adjust the vehicle speed to keep the time gap selected by the driver to the preceding vehicle.",
  "normalized_text": "The ACC system shall adjust the vehicle speed to keep the driver-selected time gap to the preceding vehicle.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-05",
  "original_text": "The driver shall be able to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "normalized_text": "The ACC system shall allow the driver to select one of three time gaps: 1.0 s, 1.5 s or 2.0 s.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-06",
  "original_text": "ACC shall deactivate immediately when the driver presses the brake pedal.",
  "normalized_text": "The ACC system shall deactivate when the driver presses the brake pedal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-07",
  "original_text": "ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "normalized_text": "The ACC system shall warn the driver both acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-08",
  "original_text": "The deceleration commanded by ACC shall not exceed 3.5 m/s\u00b2.",
  "normalized_text": "The ACC system shall not command a deceleration exceeding 3.5 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "deceleration",
    "operator": "<=",
    "value": "3.5",
    "unit": "m/s\u00b2",
    "source_quote": "The deceleration commanded by ACC shall not exceed 3.5 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-09",
  "original_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "normalized_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "ACC-10",
  "original_text": "ACC shall react to a cut-in vehicle within 300 ms of its detection.",
  "normalized_text": "The ACC system shall react to a cut-in vehicle within 300 ms of its detection.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "reaction time",
    "operator": "<=",
    "value": "300",
    "unit": "ms",
    "source_quote": "within 300 ms of its detection",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "AdaptiveCruiseControl",
 "description": "The AdaptiveCruiseControl system is a longitudinal driver-assistance function that maintains a driver-selected set speed (30 to 180 km/h) when no preceding vehicle is detected, and otherwise adjusts vehicle speed to keep a driver-selected time gap (1.0, 1.5 or 2.0 s) to a preceding vehicle in the same lane, detected by a forward radar up to 150 m ahead. The system is decomposed into an ACC mode manager (AccController), a longitudinal speed and gap controller (SpeedGapController), a forward radar sensor (ForwardRadarSensor) and a driver interface (DriverInterface). The SpeedGapController enforces a commanded deceleration limit of 3.5 m/s^2 and requests a driver warning when the required deceleration exceeds the ACC braking limit. The AccController deactivates the function on brake pedal application and must react to a cut-in vehicle within 300 ms of its detection. The function is developed to ISO 26262 ASIL B. Vehicle signals, brake and propulsion actuation are provided by external vehicle systems.",
 "boundary": [
  "Inside: AccController (mode management, set speed and time gap handling, brake pedal deactivation, cut-in reaction)",
  "Inside: SpeedGapController (speed and time gap control law, deceleration limiting, warning request generation)",
  "Inside: ForwardRadarSensor (same-lane preceding vehicle and cut-in detection up to 150 m)",
  "Inside: DriverInterface (driver inputs for activation, set speed and time gap selection; acoustic and visual warning output)",
  "Outside: Driver (human operator providing inputs and receiving warnings)",
  "Outside: VehicleBus (provides vehicle speed and brake pedal status)",
  "Outside: VehicleBrakeSystem (executes commanded deceleration)",
  "Outside: VehiclePowertrain (executes commanded propulsion)"
 ],
 "components": [
  {
   "name": "AccController",
   "usage_name": "accController",
   "description": "Manages ACC mode and state. Handles activation, validates and stores the set speed (30 to 180 km/h) and selected time gap, monitors brake pedal to deactivate the function, forwards control requests to the SpeedGapController, and reacts to cut-in vehicles within 300 ms of detection. Carries the ASIL B development obligation for the function.",
   "ports": [
    {
     "name": "driverCommands",
     "port_type": "DriverCommandPort",
     "direction": "in",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "vehicleStatus",
     "port_type": "VehicleStatusPort",
     "direction": "in",
     "items": [
      "VehicleSignals"
     ]
    },
    {
     "name": "controlRequest",
     "port_type": "ControlRequestPort",
     "direction": "out",
     "items": [
      "ControlRequest"
     ]
    },
    {
     "name": "accStatus",
     "port_type": "AccStatusPort",
     "direction": "out",
     "items": [
      "AccStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "setSpeedMin",
     "type": "Real",
     "value": "30",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "setSpeedMax",
     "type": "Real",
     "value": "180",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "cutInReactionTimeLimit",
     "type": "Real",
     "value": "300",
     "unit": "ms",
     "source_requirement": "ACC-10"
    },
    {
     "name": "asilLevel",
     "type": "String",
     "value": "B",
     "source_requirement": "ACC-09"
    }
   ],
   "external": false
  },
  {
   "name": "SpeedGapController",
   "usage_name": "speedGapController",
   "description": "Computes longitudinal acceleration or deceleration. Maintains the set speed when no preceding vehicle is detected, and maintains the selected time gap when one is. Limits commanded deceleration to 3.5 m/s^2 and requests a warning when the required deceleration exceeds the ACC braking limit.",
   "ports": [
    {
     "name": "controlRequest",
     "port_type": "ControlRequestPort",
     "direction": "in",
     "items": [
      "ControlRequest"
     ]
    },
    {
     "name": "targetData",
     "port_type": "TargetObjectPort",
     "direction": "in",
     "items": [
      "TargetObjectList"
     ]
    },
    {
     "name": "vehicleStatus",
     "port_type": "VehicleStatusPort",
     "direction": "in",
     "items": [
      "VehicleSignals"
     ]
    },
    {
     "name": "propulsionCommand",
     "port_type": "PropulsionCommandPort",
     "direction": "out",
     "items": [
      "PropulsionCommand"
     ]
    },
    {
     "name": "brakeCommand",
     "port_type": "BrakeCommandPort",
     "direction": "out",
     "items": [
      "BrakeCommand"
     ]
    },
    {
     "name": "warningRequest",
     "port_type": "WarningPort",
     "direction": "out",
     "items": [
      "WarningSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "decelerationLimit",
     "type": "Real",
     "value": "3.5",
     "unit": "m/s^2",
     "source_requirement": "ACC-08"
    }
   ],
   "external": false
  },
  {
   "name": "ForwardRadarSensor",
   "usage_name": "forwardRadarSensor",
   "description": "Detects preceding vehicles in the same lane and cut-in vehicles up to 150 m ahead, and provides a target object list including range and relative speed.",
   "ports": [
    {
     "name": "targetData",
     "port_type": "TargetObjectPort",
     "direction": "out",
     "items": [
      "TargetObjectList"
     ]
    }
   ],
   "attributes": [
    {
     "name": "detectionRange",
     "type": "Real",
     "value": "150",
     "unit": "m",
     "source_requirement": "ACC-03"
    }
   ],
   "external": false
  },
  {
   "name": "DriverInterface",
   "usage_name": "driverInterface",
   "description": "Provides driver controls to activate or deactivate ACC, set the target speed, and select one of the three time gaps. Presents acoustic and visual warnings and displays ACC status.",
   "ports": [
    {
     "name": "driverCommands",
     "port_type": "DriverCommandPort",
     "direction": "out",
     "items": [
      "DriverCommand"
     ]
    },
    {
     "name": "accStatus",
     "port_type": "AccStatusPort",
     "direction": "in",
     "items": [
      "AccStatus"
     ]
    },
    {
     "name": "warningRequest",
     "port_type": "WarningPort",
     "direction": "in",
     "items": [
      "WarningSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "selectableTimeGaps",
     "type": "String",
     "value": "1.0, 1.5, 2.0",
     "unit": "s",
     "source_requirement": "ACC-05"
    }
   ],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Human operator who activates ACC, sets speed and time gap, applies the brake pedal, and receives acoustic and visual warnings.",
   "ports": [],
   "attributes": [],
   "external": true
  },
  {
   "name": "VehicleBus",
   "usage_name": "vehicleBus",
   "description": "External in-vehicle network providing ego vehicle speed and brake pedal status.",
   "ports": [
    {
     "name": "vehicleSignals",
     "port_type": "VehicleStatusPort",
     "direction": "out",
     "items": [
      "VehicleSignals"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "VehicleBrakeSystem",
   "usage_name": "vehicleBrakeSystem",
   "description": "External service brake system that executes commanded deceleration.",
   "ports": [
    {
     "name": "brakeCommand",
     "port_type": "BrakeCommandPort",
     "direction": "in",
     "items": [
      "BrakeCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "VehiclePowertrain",
   "usage_name": "vehiclePowertrain",
   "description": "External powertrain control that executes commanded propulsion (acceleration) requests.",
   "ports": [
    {
     "name": "propulsionCommand",
     "port_type": "PropulsionCommandPort",
     "direction": "in",
     "items": [
      "PropulsionCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DriverCommandPort",
  "VehicleStatusPort",
  "ControlRequestPort",
  "AccStatusPort",
  "TargetObjectPort",
  "PropulsionCommandPort",
  "BrakeCommandPort",
  "WarningPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "driverCommandsToAcc",
   "source": "driverInterface.driverCommands",
   "target": "accController.driverCommands",
   "description": "Driver activation, set speed, time gap and deactivation commands."
  },
  {
   "name": "accStatusToDriver",
   "source": "accController.accStatus",
   "target": "driverInterface.accStatus",
   "description": "ACC mode and state displayed to the driver."
  },
  {
   "name": "controlRequestToSpeedGap",
   "source": "accController.controlRequest",
   "target": "speedGapController.controlRequest",
   "description": "Active flag, set speed and selected time gap for the longitudinal controller."
  },
  {
   "name": "targetDataToSpeedGap",
   "source": "forwardRadarSensor.targetData",
   "target": "speedGapController.targetData",
   "description": "Preceding and cut-in target range and relative speed."
  },
  {
   "name": "vehicleSignalsToAcc",
   "source": "vehicleBus.vehicleSignals",
   "target": "accController.vehicleStatus",
   "description": "Brake pedal status for deactivation and cut-in handling context."
  },
  {
   "name": "vehicleSignalsToSpeedGap",
   "source": "vehicleBus.vehicleSignals",
   "target": "speedGapController.vehicleStatus",
   "description": "Ego vehicle speed for the speed and gap control law."
  },
  {
   "name": "brakeCommandOut",
   "source": "speedGapController.brakeCommand",
   "target": "vehicleBrakeSystem.brakeCommand",
   "description": "Deceleration request, limited to 3.5 m/s^2."
  },
  {
   "name": "propulsionCommandOut",
   "source": "speedGapController.propulsionCommand",
   "target": "vehiclePowertrain.propulsionCommand",
   "description": "Acceleration request to the powertrain."
  },
  {
   "name": "warningRequestToDriver",
   "source": "speedGapController.warningRequest",
   "target": "driverInterface.warningRequest",
   "description": "Request for acoustic and visual warning when required deceleration exceeds the ACC braking limit."
  }
 ],
 "allocations": [
  {
   "requirement_id": "ACC-01",
   "components": [
    "accController"
   ],
   "rationale": "AccController owns activation state and validates and stores the set speed within 30 to 180 km/h. DriverInterface only captures the input."
  },
  {
   "requirement_id": "ACC-02",
   "components": [
    "speedGapController"
   ],
   "rationale": "The speed control law holds the set speed when the radar reports no preceding target."
  },
  {
   "requirement_id": "ACC-03",
   "components": [
    "forwardRadarSensor"
   ],
   "rationale": "Detection of same-lane preceding vehicles up to 150 m is a sensing function."
  },
  {
   "requirement_id": "ACC-04",
   "components": [
    "speedGapController"
   ],
   "rationale": "The gap control law adjusts speed to maintain the selected time gap to the preceding vehicle."
  },
  {
   "requirement_id": "ACC-05",
   "components": [
    "driverInterface"
   ],
   "rationale": "Time gap selection among 1.0, 1.5 and 2.0 s is a driver input. The selected value is forwarded by AccController."
  },
  {
   "requirement_id": "ACC-06",
   "components": [
    "accController"
   ],
   "rationale": "AccController monitors the brake pedal status from the vehicle bus and performs deactivation."
  },
  {
   "requirement_id": "ACC-07",
   "components": [
    "driverInterface"
   ],
   "rationale": "DriverInterface presents the acoustic and visual warnings. The exceedance condition is raised by SpeedGapController as a warning request."
  },
  {
   "requirement_id": "ACC-08",
   "components": [
    "speedGapController"
   ],
   "rationale": "The deceleration limit of 3.5 m/s^2 is enforced on the brake command issued by SpeedGapController."
  },
  {
   "requirement_id": "ACC-09",
   "components": [
    "accController"
   ],
   "rationale": "ASIL B is a development and compliance obligation for the function. AccController, as the function coordinator, carries the safety requirements allocation. Other components inherit the rating by flow-down (see assumptions)."
  },
  {
   "requirement_id": "ACC-10",
   "components": [
    "accController"
   ],
   "rationale": "AccController receives the cut-in detection and issues the revised control request, so the 300 ms reaction time is a mode-manager latency. Sensor detection latency is not included."
  }
 ],
 "verifications": [
  {
   "name": "setSpeedRangeTest",
   "requirement_ids": [
    "ACC-01"
   ],
   "method": "test",
   "description": "On a HIL bench, activate ACC and attempt set speeds below 30 km/h, at 30 and 180 km/h, and above 180 km/h. Verify acceptance and rejection."
  },
  {
   "name": "setSpeedHoldTest",
   "requirement_ids": [
    "ACC-02"
   ],
   "method": "test",
   "description": "In a vehicle-in-the-loop run with no target, verify the vehicle holds the set speed within tolerance."
  },
  {
   "name": "radarDetectionRangeTest",
   "requirement_ids": [
    "ACC-03"
   ],
   "method": "test",
   "description": "Place a target vehicle at distances up to and beyond 150 m in the same lane. Verify detection up to 150 m and no detection beyond the specified range."
  },
  {
   "name": "timeGapControlTest",
   "requirement_ids": [
    "ACC-04"
   ],
   "method": "demonstration",
   "description": "Follow a lead vehicle at each selectable time gap and verify the achieved gap converges to the selected value."
  },
  {
   "name": "timeGapSelectionInspection",
   "requirement_ids": [
    "ACC-05"
   ],
   "method": "inspection",
   "description": "Inspect the HMI and confirm exactly three selectable time gaps (1.0, 1.5, 2.0 s) are offered."
  },
  {
   "name": "brakePedalDeactivationTest",
   "requirement_ids": [
    "ACC-06"
   ],
   "method": "test",
   "description": "Apply the brake pedal while ACC is active and verify deactivation and cancellation of control requests."
  },
  {
   "name": "decelerationWarningTest",
   "requirement_ids": [
    "ACC-07"
   ],
   "method": "test",
   "description": "Create a scenario in which the required deceleration exceeds the ACC braking limit. Verify both the acoustic and visual warnings are presented."
  },
  {
   "name": "decelerationLimitAnalysis",
   "requirement_ids": [
    "ACC-08"
   ],
   "method": "analysis",
   "description": "Analyse the deceleration command path and its saturation logic, and verify with a HIL test that the commanded deceleration never exceeds 3.5 m/s^2."
  },
  {
   "name": "iso26262ComplianceInspection",
   "requirement_ids": [
    "ACC-09"
   ],
   "method": "inspection",
   "description": "Review the ISO 26262 safety case, including the ASIL B hazard analysis, technical safety requirements, and verification evidence for the function."
  },
  {
   "name": "cutInReactionTimeTest",
   "requirement_ids": [
    "ACC-10"
   ],
   "method": "test",
   "description": "Inject a cut-in target detection event on a HIL bench and measure the time from detection to the revised control request. Verify it is within 300 ms."
  }
 ],
 "assumptions": [
  "Ego vehicle speed and brake pedal status are provided by an external VehicleBus; the system does not measure them directly.",
  "Deceleration and acceleration are executed by external VehicleBrakeSystem and VehiclePowertrain; the system only issues requests.",
  "The ForwardRadarSensor provides range, relative speed and lane association for each target, and is the sole source of preceding and cut-in detection.",
  "The ACC braking limit used for ACC-07 equals the 3.5 m/s^2 deceleration limit of ACC-08; no separate threshold is specified.",
  "The time gap selection has no default value in the requirements; a default is assumed to be set at activation by the DriverInterface.",
  "The set speed is interpreted as a vehicle ground speed in km/h.",
  "ASIL B is flowed down from the function to AccController and SpeedGapController; the ForwardRadarSensor and DriverInterface are assumed to meet the ASIL B integrity requirements via their own safety analyses.",
  "No redundant sensor or fallback channel is required by the requirements; a single radar is assumed.",
  "The cut-in reaction time in ACC-10 is measured from the ForwardRadarSensor detection event to the ControlRequest update, excluding sensor processing time.",
  "No driver override of the acceleration path (accelerator pedal) is specified; this is assumed to be handled by the external powertrain."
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

