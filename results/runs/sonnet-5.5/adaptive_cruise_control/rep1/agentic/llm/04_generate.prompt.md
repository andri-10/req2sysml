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
    "parameter": "detection distance",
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
  "constraints": [
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.0",
    "unit": "s",
    "source_quote": "1.0 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "1.5",
    "unit": "s",
    "source_quote": "1.5 s",
    "verified_in_source": true
   },
   {
    "parameter": "selectable time gap",
    "operator": "=",
    "value": "2.0",
    "unit": "s",
    "source_quote": "2.0 s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-06",
  "original_text": "ACC shall deactivate immediately when the driver presses the brake pedal.",
  "normalized_text": "The ACC system shall deactivate immediately when the driver presses the brake pedal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "ACC-07",
  "original_text": "ACC shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
  "normalized_text": "The ACC system shall warn the driver acoustically and visually when the required deceleration exceeds the ACC braking limit.",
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
    "parameter": "commanded deceleration",
    "operator": "<=",
    "value": "3.5",
    "unit": "m/s\u00b2",
    "source_quote": "shall not exceed 3.5 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "ACC-09",
  "original_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "normalized_text": "The ACC function shall be developed according to ISO 26262 ASIL B.",
  "type": "non-functional",
  "subtype": "safety",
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
    "parameter": "reaction time to cut-in vehicle",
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
 "system_name": "AdaptiveCruiseControlSystem",
 "description": "Logical architecture of an Adaptive Cruise Control (ACC) system. A driver interface captures activation, target speed and time gap selections and brake pedal input. A forward object sensor and a target selection function detect the preceding vehicle in the same lane (up to 150 m) and cut-in vehicles. A speed and distance controller maintains the set speed when the lane ahead is free, or regulates speed to keep the selected time gap otherwise. A safety monitor limits commanded deceleration to 3.5 m/s2, detects when required deceleration exceeds this limit and requests warnings. Warnings are presented acoustically and visually by the driver interface. Longitudinal commands are sent to the external powertrain and brake actuation. The function is developed to ISO 26262 ASIL B.",
 "boundary": [
  "Inside: DriverInterface (HMI inputs and warning outputs), ForwardObjectSensor, TargetSelector, AccController, SafetyMonitor.",
  "Outside (external): Driver, PrecedingVehicle and cut-in vehicles (environment), VehicleStateSource (ego speed, brake pedal status), PowertrainAndBrakeActuation (executes acceleration/deceleration commands)."
 ],
 "components": [
  {
   "name": "DriverInterface",
   "usage_name": "driverInterface",
   "description": "Captures driver inputs (ACC activation, target speed, time gap selection) and presents acoustic and visual warnings.",
   "ports": [
    {
     "name": "driverIn",
     "port_type": "DriverInputPort",
     "direction": "in",
     "items": [
      "DriverInput"
     ]
    },
    {
     "name": "driverOut",
     "port_type": "DriverWarningPort",
     "direction": "out",
     "items": [
      "WarningSignal"
     ]
    },
    {
     "name": "settingsOut",
     "port_type": "AccSettingsPort",
     "direction": "out",
     "items": [
      "AccSettings"
     ]
    },
    {
     "name": "warningIn",
     "port_type": "WarningRequestPort",
     "direction": "in",
     "items": [
      "WarningRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minTargetSpeed",
     "type": "Real",
     "value": "30",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "maxTargetSpeed",
     "type": "Real",
     "value": "180",
     "unit": "km/h",
     "source_requirement": "ACC-01"
    },
    {
     "name": "selectableTimeGap1",
     "type": "Real",
     "value": "1.0",
     "unit": "s",
     "source_requirement": "ACC-05"
    },
    {
     "name": "selectableTimeGap2",
     "type": "Real",
     "value": "1.5",
     "unit": "s",
     "source_requirement": "ACC-05"
    },
    {
     "name": "selectableTimeGap3",
     "type": "Real",
     "value": "2.0",
     "unit": "s",
     "source_requirement": "ACC-05"
    }
   ],
   "external": false
  },
  {
   "name": "ForwardObjectSensor",
   "usage_name": "forwardObjectSensor",
   "description": "Senses objects ahead and provides range and relative speed measurements.",
   "ports": [
    {
     "name": "environmentIn",
     "port_type": "EnvironmentPort",
     "direction": "in",
     "items": [
      "ReflectedSignal"
     ]
    },
    {
     "name": "objectsOut",
     "port_type": "ObjectListPort",
     "direction": "out",
     "items": [
      "ObjectList"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDetectionRange",
     "type": "Real",
     "value": "150",
     "unit": "m",
     "source_requirement": "ACC-03"
    }
   ],
   "external": false
  },
  {
   "name": "TargetSelector",
   "usage_name": "targetSelector",
   "description": "Selects the preceding vehicle in the ego lane from the object list, and detects cut-in vehicles.",
   "ports": [
    {
     "name": "objectsIn",
     "port_type": "ObjectListPort",
     "direction": "in",
     "items": [
      "ObjectList"
     ]
    },
    {
     "name": "vehicleStateIn",
     "port_type": "VehicleStatePort",
     "direction": "in",
     "items": [
      "VehicleState"
     ]
    },
    {
     "name": "targetOut",
     "port_type": "TargetPort",
     "direction": "out",
     "items": [
      "TargetInfo"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCutInReactionTime",
     "type": "DurationValue",
     "value": "300",
     "unit": "ms",
     "source_requirement": "ACC-10"
    }
   ],
   "external": false
  },
  {
   "name": "AccController",
   "usage_name": "accController",
   "description": "Manages ACC activation state, deactivates on brake pedal, and computes the acceleration/deceleration demand for speed control or time-gap control.",
   "ports": [
    {
     "name": "settingsIn",
     "port_type": "AccSettingsPort",
     "direction": "in",
     "items": [
      "AccSettings"
     ]
    },
    {
     "name": "targetIn",
     "port_type": "TargetPort",
     "direction": "in",
     "items": [
      "TargetInfo"
     ]
    },
    {
     "name": "vehicleStateIn",
     "port_type": "VehicleStatePort",
     "direction": "in",
     "items": [
      "VehicleState"
     ]
    },
    {
     "name": "demandOut",
     "port_type": "AccelerationDemandPort",
     "direction": "out",
     "items": [
      "AccelerationDemand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "AccStatusPort",
     "direction": "out",
     "items": [
      "AccStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SafetyMonitor",
   "usage_name": "safetyMonitor",
   "description": "Limits commanded deceleration, and requests a warning when the required deceleration exceeds the ACC braking limit. Implemented to ASIL B.",
   "ports": [
    {
     "name": "demandIn",
     "port_type": "AccelerationDemandPort",
     "direction": "in",
     "items": [
      "AccelerationDemand"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "ActuationCommandPort",
     "direction": "out",
     "items": [
      "ActuationCommand"
     ]
    },
    {
     "name": "warningOut",
     "port_type": "WarningRequestPort",
     "direction": "out",
     "items": [
      "WarningRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCommandedDeceleration",
     "type": "Real",
     "value": "3.5",
     "unit": "m/s2",
     "source_requirement": "ACC-08"
    },
    {
     "name": "asilLevel",
     "type": "String",
     "value": "ASIL_B",
     "source_requirement": "ACC-09"
    }
   ],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Human driver operating the ACC.",
   "ports": [
    {
     "name": "inputOut",
     "port_type": "DriverInputPort",
     "direction": "out",
     "items": [
      "DriverInput"
     ]
    },
    {
     "name": "warningIn",
     "port_type": "DriverWarningPort",
     "direction": "in",
     "items": [
      "WarningSignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "TrafficEnvironment",
   "usage_name": "trafficEnvironment",
   "description": "Preceding and cut-in vehicles and the road scene perceived by the sensor.",
   "ports": [
    {
     "name": "sceneOut",
     "port_type": "EnvironmentPort",
     "direction": "out",
     "items": [
      "ReflectedSignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "VehicleStateSource",
   "usage_name": "vehicleStateSource",
   "description": "Provides ego speed and brake pedal status.",
   "ports": [
    {
     "name": "stateOut",
     "port_type": "VehicleStatePort",
     "direction": "out",
     "items": [
      "VehicleState"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PowertrainAndBrakeActuation",
   "usage_name": "powertrainAndBrakeActuation",
   "description": "Executes acceleration and deceleration commands.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ActuationCommandPort",
     "direction": "in",
     "items": [
      "ActuationCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DriverInputPort",
  "DriverWarningPort",
  "AccSettingsPort",
  "WarningRequestPort",
  "EnvironmentPort",
  "ObjectListPort",
  "VehicleStatePort",
  "TargetPort",
  "AccelerationDemandPort",
  "AccStatusPort",
  "ActuationCommandPort"
 ],
 "interfaces": [
  "DriverInputInterface",
  "DriverWarningInterface",
  "AccSettingsInterface",
  "WarningRequestInterface",
  "EnvironmentInterface",
  "ObjectListInterface",
  "VehicleStateInterface",
  "TargetInterface",
  "AccelerationDemandInterface",
  "ActuationCommandInterface"
 ],
 "connections": [
  {
   "name": "driverToHmi",
   "source": "driver.inputOut",
   "target": "driverInterface.driverIn",
   "interface": "DriverInputInterface",
   "description": "Driver inputs: activation, target speed, time gap."
  },
  {
   "name": "hmiToDriver",
   "source": "driverInterface.driverOut",
   "target": "driver.warningIn",
   "interface": "DriverWarningInterface",
   "description": "Acoustic and visual warnings to driver."
  },
  {
   "name": "settingsToController",
   "source": "driverInterface.settingsOut",
   "target": "accController.settingsIn",
   "interface": "AccSettingsInterface",
   "description": "Activation, target speed and time gap settings."
  },
  {
   "name": "sceneToSensor",
   "source": "trafficEnvironment.sceneOut",
   "target": "forwardObjectSensor.environmentIn",
   "interface": "EnvironmentInterface",
   "description": "Reflected signals from vehicles ahead."
  },
  {
   "name": "objectsToSelector",
   "source": "forwardObjectSensor.objectsOut",
   "target": "targetSelector.objectsIn",
   "interface": "ObjectListInterface",
   "description": "Detected object list."
  },
  {
   "name": "stateToSelector",
   "source": "vehicleStateSource.stateOut",
   "target": "targetSelector.vehicleStateIn",
   "interface": "VehicleStateInterface",
   "description": "Ego state for lane/target selection."
  },
  {
   "name": "stateToController",
   "source": "vehicleStateSource.stateOut",
   "target": "accController.vehicleStateIn",
   "interface": "VehicleStateInterface",
   "description": "Ego speed and brake pedal status."
  },
  {
   "name": "targetToController",
   "source": "targetSelector.targetOut",
   "target": "accController.targetIn",
   "interface": "TargetInterface",
   "description": "Preceding/cut-in target data."
  },
  {
   "name": "demandToMonitor",
   "source": "accController.demandOut",
   "target": "safetyMonitor.demandIn",
   "interface": "AccelerationDemandInterface",
   "description": "Requested acceleration/deceleration."
  },
  {
   "name": "commandToActuation",
   "source": "safetyMonitor.commandOut",
   "target": "powertrainAndBrakeActuation.commandIn",
   "interface": "ActuationCommandInterface",
   "description": "Limited actuation command."
  },
  {
   "name": "warningRequestToHmi",
   "source": "safetyMonitor.warningOut",
   "target": "driverInterface.warningIn",
   "interface": "WarningRequestInterface",
   "description": "Warning request when required deceleration exceeds limit."
  }
 ],
 "allocations": [
  {
   "requirement_id": "ACC-01",
   "components": [
    "driverInterface"
   ],
   "rationale": "HMI captures activation and target speed within 30-180 km/h."
  },
  {
   "requirement_id": "ACC-02",
   "components": [
    "accController"
   ],
   "rationale": "Speed control mode when no target is present."
  },
  {
   "requirement_id": "ACC-03",
   "components": [
    "forwardObjectSensor",
    "targetSelector"
   ],
   "rationale": "Sensor provides range up to 150 m; selector identifies same-lane preceding vehicle."
  },
  {
   "requirement_id": "ACC-04",
   "components": [
    "accController"
   ],
   "rationale": "Gap control computes speed adjustment."
  },
  {
   "requirement_id": "ACC-05",
   "components": [
    "driverInterface"
   ],
   "rationale": "Driver selects one of three time gaps."
  },
  {
   "requirement_id": "ACC-06",
   "components": [
    "accController"
   ],
   "rationale": "Controller deactivates on brake pedal status."
  },
  {
   "requirement_id": "ACC-07",
   "components": [
    "safetyMonitor",
    "driverInterface"
   ],
   "rationale": "Monitor detects limit exceedance; HMI outputs acoustic and visual warning."
  },
  {
   "requirement_id": "ACC-08",
   "components": [
    "safetyMonitor"
   ],
   "rationale": "Saturates commanded deceleration at 3.5 m/s2."
  },
  {
   "requirement_id": "ACC-09",
   "components": [
    "safetyMonitor",
    "accController"
   ],
   "rationale": "Safety-relevant control and monitoring elements developed to ASIL B."
  },
  {
   "requirement_id": "ACC-10",
   "components": [
    "targetSelector",
    "accController"
   ],
   "rationale": "Cut-in detection and controller reaction share the 300 ms budget."
  }
 ],
 "verifications": [
  {
   "name": "targetSpeedRangeTest",
   "requirement_ids": [
    "ACC-01"
   ],
   "method": "test",
   "description": "Activate ACC and set speeds at and beyond 30 and 180 km/h; verify acceptance only within range."
  },
  {
   "name": "freeRoadSpeedHoldTest",
   "requirement_ids": [
    "ACC-02"
   ],
   "method": "test",
   "description": "Drive with no vehicle ahead; verify set speed is maintained."
  },
  {
   "name": "detectionRangeTest",
   "requirement_ids": [
    "ACC-03"
   ],
   "method": "test",
   "description": "Approach a vehicle in the same lane; verify detection up to 150 m."
  },
  {
   "name": "timeGapControlTest",
   "requirement_ids": [
    "ACC-04",
    "ACC-05"
   ],
   "method": "test",
   "description": "Select each of 1.0, 1.5 and 2.0 s and verify the gap to the preceding vehicle is kept."
  },
  {
   "name": "brakeDeactivationTest",
   "requirement_ids": [
    "ACC-06"
   ],
   "method": "test",
   "description": "Press brake while ACC active; measure deactivation delay."
  },
  {
   "name": "decelerationWarningTest",
   "requirement_ids": [
    "ACC-07"
   ],
   "method": "test",
   "description": "Create scenario where required deceleration exceeds limit; verify acoustic and visual warning."
  },
  {
   "name": "decelerationLimitAnalysis",
   "requirement_ids": [
    "ACC-08"
   ],
   "method": "analysis",
   "description": "Analysis and test that commanded deceleration never exceeds 3.5 m/s2."
  },
  {
   "name": "asilBProcessInspection",
   "requirement_ids": [
    "ACC-09"
   ],
   "method": "inspection",
   "description": "Inspect ISO 26262 ASIL B work products (HARA, safety concept, verification records)."
  },
  {
   "name": "cutInReactionTest",
   "requirement_ids": [
    "ACC-10"
   ],
   "method": "test",
   "description": "Cut-in scenario; verify reaction within 300 ms of detection."
  }
 ],
 "assumptions": [
  "Ego speed and brake pedal status are supplied by an external vehicle bus source (VehicleStateSource) rather than a dedicated ACC sensor.",
  "Sensor technology (radar/camera) is not specified; a generic ForwardObjectSensor is used.",
  "Lane assignment of objects is performed in TargetSelector using ego vehicle state data.",
  "ACC-08 is interpreted as a limit on commanded deceleration enforced by an independent SafetyMonitor, which is also the ACC braking limit referenced by ACC-07.",
  "ACC-09 is allocated to SafetyMonitor and AccController as safety-relevant elements; process compliance applies to the whole function.",
  "The 300 ms cut-in reaction time is measured from detection in TargetSelector to the changed demand from AccController.",
  "Acoustic and visual warning output devices are part of DriverInterface.",
  "Driver brake deactivation is derived from brake pedal status in VehicleState; the brake pedal itself is outside the system.",
  "Activation state is managed in AccController; DriverInterface only forwards driver requests.",
  "Actuation of powertrain and brakes is external and receives limited acceleration/deceleration commands.",
  "The set of three time gaps is fixed and modelled as attributes of DriverInterface.",
  "Item definitions (e.g. DriverInput, AccSettings, ObjectList, TargetInfo, VehicleState, AccelerationDemand, ActuationCommand, WarningRequest, WarningSignal, ReflectedSignal, AccStatus) are assumed to be defined with the port types.",
  "AccStatus output from AccController is not connected to any consumer because no requirement needs it."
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

