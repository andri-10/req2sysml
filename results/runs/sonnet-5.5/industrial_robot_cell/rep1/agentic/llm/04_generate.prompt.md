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
  "id": "RC-F1",
  "original_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
  "normalized_text": "The robot shall pick components from the feeder and insert them into the circuit board.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F2",
  "original_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
  "normalized_text": "The vision system shall determine the position and orientation of each circuit board before insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F3",
  "original_text": "The cell shall reject boards on which a component is missing after insertion.",
  "normalized_text": "The cell shall reject boards on which a component is missing after insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F4",
  "original_text": "The cell shall transport finished boards to the outfeed conveyor.",
  "normalized_text": "The cell shall transport finished boards to the outfeed conveyor.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F5",
  "original_text": "The operator shall be able to select the product variant on the operator panel.",
  "normalized_text": "The cell shall allow the operator to select the product variant on the operator panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F6",
  "original_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "normalized_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-N1",
  "original_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
  "normalized_text": "The robot shall reduce its speed to 250 mm/s when a person enters the collaborative zone.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "robot speed in collaborative zone when person present",
    "operator": "=",
    "value": "250",
    "unit": "mm/s",
    "source_quote": "reduce its speed to 250 mm/s",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N2",
  "original_text": "Pressing an emergency stop button shall stop all robot motion within 500 ms.",
  "normalized_text": "The robot shall stop all motion within 500 ms of an emergency stop button being pressed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "emergency stop response time",
    "operator": "<=",
    "value": "500",
    "unit": "ms",
    "source_quote": "within 500 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N3",
  "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
  "normalized_text": "The contact force of the robot on a human body region shall not exceed the limits defined in ISO/TS 15066.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "RC-N4",
  "original_text": "The cycle time per board shall not exceed 45 seconds.",
  "normalized_text": "The cell shall complete the cycle time per board in no more than 45 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "cycle time per board",
    "operator": "<=",
    "value": "45",
    "unit": "seconds",
    "source_quote": "shall not exceed 45 seconds",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N5",
  "original_text": "Components shall be placed with a positional accuracy of \u00b10.1 mm.",
  "normalized_text": "The robot shall place components with a positional accuracy of \u00b10.1 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "component placement positional accuracy",
    "operator": "<=",
    "value": "\u00b10.1",
    "unit": "mm",
    "source_quote": "positional accuracy of \u00b10.1 mm",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "CircuitBoardAssemblyCell",
 "description": "A collaborative robotic cell that picks electronic components from a feeder and inserts them into circuit boards. A vision system locates each board before insertion, an inspection function detects missing components after insertion and rejects defective boards, and good boards are transported to the outfeed conveyor. A cell controller sequences operation, handles variant selection from an operator panel, counts good and rejected boards and reports them to the MES per shift. A safety controller supervises the collaborative zone, limits robot speed when a person is present and stops motion on emergency stop. Force limits per ISO/TS 15066 are realised by the robot's collaborative configuration.",
 "boundary": [
  "Inside: Robot arm with end effector, component feeder, vision system, missing-component inspection, board handling to outfeed, cell controller, safety controller, operator panel, emergency stop button, collaborative zone sensor.",
  "Outside (external): Operator (person), MES, infeed of boards (upstream), outfeed conveyor, power supply.",
  "Assumption: the outfeed conveyor is treated as an external receiving system; the cell transports boards to it."
 ],
 "components": [
  {
   "name": "CellController",
   "usage_name": "cellController",
   "description": "Sequences the pick-and-place cycle, coordinates vision, robot, inspection and board transport, manages the selected product variant, counts good and rejected boards and generates the shift report.",
   "ports": [
    {
     "name": "variantIn",
     "port_type": "VariantPort",
     "direction": "in",
     "items": [
      "ProductVariant"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "StatusPort",
     "direction": "out",
     "items": [
      "CellStatus"
     ]
    },
    {
     "name": "visionIf",
     "port_type": "VisionDataPort",
     "direction": "in",
     "items": [
      "BoardPose"
     ]
    },
    {
     "name": "triggerOut",
     "port_type": "VisionTriggerPort",
     "direction": "out",
     "items": [
      "CaptureRequest"
     ]
    },
    {
     "name": "robotCmd",
     "port_type": "RobotCommandPort",
     "direction": "out",
     "items": [
      "PickPlaceCommand"
     ]
    },
    {
     "name": "inspectionIn",
     "port_type": "InspectionResultPort",
     "direction": "in",
     "items": [
      "InspectionResult"
     ]
    },
    {
     "name": "handlingCmd",
     "port_type": "HandlingCommandPort",
     "direction": "out",
     "items": [
      "BoardRouteCommand"
     ]
    },
    {
     "name": "reportOut",
     "port_type": "ShiftReportPort",
     "direction": "out",
     "items": [
      "ShiftReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxCycleTime",
     "type": "DurationValue",
     "value": "45",
     "unit": "s",
     "source_requirement": "RC-N4"
    },
    {
     "name": "goodBoardCount",
     "type": "Integer",
     "source_requirement": "RC-F6"
    },
    {
     "name": "rejectedBoardCount",
     "type": "Integer",
     "source_requirement": "RC-F6"
    }
   ],
   "external": false
  },
  {
   "name": "OperatorPanel",
   "usage_name": "operatorPanel",
   "description": "Human-machine interface on which the operator selects the product variant and sees cell status.",
   "ports": [
    {
     "name": "variantOut",
     "port_type": "VariantPort",
     "direction": "out",
     "items": [
      "ProductVariant"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "StatusPort",
     "direction": "in",
     "items": [
      "CellStatus"
     ]
    },
    {
     "name": "operatorIf",
     "port_type": "OperatorInteractionPort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RobotArm",
   "usage_name": "robotArm",
   "description": "Collaborative robot with gripper that picks components from the feeder and inserts them into the board; its power-and-force-limited configuration keeps contact forces within ISO/TS 15066 limits and it reduces speed or stops on safety command.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "RobotCommandPort",
     "direction": "in",
     "items": [
      "PickPlaceCommand"
     ]
    },
    {
     "name": "safetyIn",
     "port_type": "SafetyCommandPort",
     "direction": "in",
     "items": [
      "SafetyCommand"
     ]
    },
    {
     "name": "componentIn",
     "port_type": "ComponentFlowPort",
     "direction": "in",
     "items": [
      "Component"
     ]
    },
    {
     "name": "boardIo",
     "port_type": "BoardFlowPort",
     "direction": "inout",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [
    {
     "name": "collaborativeSpeedLimit",
     "type": "Real",
     "value": "250",
     "unit": "mm/s",
     "source_requirement": "RC-N1"
    },
    {
     "name": "stopResponseTime",
     "type": "DurationValue",
     "value": "500",
     "unit": "ms",
     "source_requirement": "RC-N2"
    },
    {
     "name": "placementAccuracy",
     "type": "Real",
     "value": "0.1",
     "unit": "mm",
     "source_requirement": "RC-N5"
    }
   ],
   "external": false
  },
  {
   "name": "ComponentFeeder",
   "usage_name": "componentFeeder",
   "description": "Presents components at a defined pick position for the robot.",
   "ports": [
    {
     "name": "componentOut",
     "port_type": "ComponentFlowPort",
     "direction": "out",
     "items": [
      "Component"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VisionSystem",
   "usage_name": "visionSystem",
   "description": "Camera and image processing determining position and orientation of each board before insertion.",
   "ports": [
    {
     "name": "triggerIn",
     "port_type": "VisionTriggerPort",
     "direction": "in",
     "items": [
      "CaptureRequest"
     ]
    },
    {
     "name": "poseOut",
     "port_type": "VisionDataPort",
     "direction": "out",
     "items": [
      "BoardPose"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "InsertionInspector",
   "usage_name": "insertionInspector",
   "description": "Checks each board after insertion for missing components and reports the result.",
   "ports": [
    {
     "name": "resultOut",
     "port_type": "InspectionResultPort",
     "direction": "out",
     "items": [
      "InspectionResult"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BoardHandler",
   "usage_name": "boardHandler",
   "description": "Transports finished boards to the outfeed conveyor and diverts rejected boards to a reject location.",
   "ports": [
    {
     "name": "routeIn",
     "port_type": "HandlingCommandPort",
     "direction": "in",
     "items": [
      "BoardRouteCommand"
     ]
    },
    {
     "name": "goodBoardOut",
     "port_type": "OutfeedPort",
     "direction": "out",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SafetyController",
   "usage_name": "safetyController",
   "description": "Safety-rated controller that evaluates the zone sensor and emergency stop button and commands the robot to reduce speed or stop.",
   "ports": [
    {
     "name": "zoneIn",
     "port_type": "PresenceSignalPort",
     "direction": "in",
     "items": [
      "PresenceSignal"
     ]
    },
    {
     "name": "estopIn",
     "port_type": "EmergencyStopPort",
     "direction": "in",
     "items": [
      "EmergencyStopSignal"
     ]
    },
    {
     "name": "safetyOut",
     "port_type": "SafetyCommandPort",
     "direction": "out",
     "items": [
      "SafetyCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ZoneSensor",
   "usage_name": "zoneSensor",
   "description": "Detects presence of a person in the collaborative zone.",
   "ports": [
    {
     "name": "presenceOut",
     "port_type": "PresenceSignalPort",
     "direction": "out",
     "items": [
      "PresenceSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EmergencyStopButton",
   "usage_name": "emergencyStopButton",
   "description": "Operator-actuated emergency stop device.",
   "ports": [
    {
     "name": "estopOut",
     "port_type": "EmergencyStopPort",
     "direction": "out",
     "items": [
      "EmergencyStopSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Person who selects the product variant and works near the cell.",
   "ports": [
    {
     "name": "panelIf",
     "port_type": "OperatorInteractionPort",
     "direction": "inout",
     "items": [
      "OperatorInput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Mes",
   "usage_name": "mes",
   "description": "Manufacturing execution system receiving shift production counts.",
   "ports": [
    {
     "name": "reportIn",
     "port_type": "ShiftReportPort",
     "direction": "in",
     "items": [
      "ShiftReport"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "OutfeedConveyor",
   "usage_name": "outfeedConveyor",
   "description": "Downstream conveyor receiving finished boards.",
   "ports": [
    {
     "name": "boardIn",
     "port_type": "OutfeedPort",
     "direction": "in",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "VariantPort",
  "StatusPort",
  "VisionDataPort",
  "VisionTriggerPort",
  "RobotCommandPort",
  "InspectionResultPort",
  "HandlingCommandPort",
  "ShiftReportPort",
  "OperatorInteractionPort",
  "SafetyCommandPort",
  "ComponentFlowPort",
  "BoardFlowPort",
  "PresenceSignalPort",
  "EmergencyStopPort",
  "OutfeedPort"
 ],
 "interfaces": [
  "VariantInterface",
  "StatusInterface",
  "VisionDataInterface",
  "VisionTriggerInterface",
  "RobotCommandInterface",
  "InspectionResultInterface",
  "HandlingCommandInterface",
  "ShiftReportInterface",
  "OperatorInterface",
  "SafetyCommandInterface",
  "ComponentFlowInterface",
  "PresenceInterface",
  "EmergencyStopInterface",
  "OutfeedInterface"
 ],
 "connections": [
  {
   "name": "operatorToPanel",
   "source": "operator.panelIf",
   "target": "operatorPanel.operatorIf",
   "interface": "OperatorInterface",
   "description": "Operator selects the product variant on the panel."
  },
  {
   "name": "variantSelection",
   "source": "operatorPanel.variantOut",
   "target": "cellController.variantIn",
   "interface": "VariantInterface",
   "description": "Selected product variant passed to the controller."
  },
  {
   "name": "statusToPanel",
   "source": "cellController.statusOut",
   "target": "operatorPanel.statusIn",
   "interface": "StatusInterface",
   "description": "Cell status shown to the operator."
  },
  {
   "name": "visionTrigger",
   "source": "cellController.triggerOut",
   "target": "visionSystem.triggerIn",
   "interface": "VisionTriggerInterface",
   "description": "Controller requests board image capture before insertion."
  },
  {
   "name": "boardPoseFlow",
   "source": "visionSystem.poseOut",
   "target": "cellController.visionIf",
   "interface": "VisionDataInterface",
   "description": "Board position and orientation sent to the controller."
  },
  {
   "name": "robotCommands",
   "source": "cellController.robotCmd",
   "target": "robotArm.cmdIn",
   "interface": "RobotCommandInterface",
   "description": "Pick-and-place commands incl. corrected board pose."
  },
  {
   "name": "componentSupply",
   "source": "componentFeeder.componentOut",
   "target": "robotArm.componentIn",
   "interface": "ComponentFlowInterface",
   "description": "Robot picks components from the feeder."
  },
  {
   "name": "inspectionResult",
   "source": "insertionInspector.resultOut",
   "target": "cellController.inspectionIn",
   "interface": "InspectionResultInterface",
   "description": "Missing-component check result."
  },
  {
   "name": "routeCommands",
   "source": "cellController.handlingCmd",
   "target": "boardHandler.routeIn",
   "interface": "HandlingCommandInterface",
   "description": "Route good boards to outfeed and reject defective boards."
  },
  {
   "name": "goodBoardTransport",
   "source": "boardHandler.goodBoardOut",
   "target": "outfeedConveyor.boardIn",
   "interface": "OutfeedInterface",
   "description": "Finished boards delivered to the outfeed conveyor."
  },
  {
   "name": "shiftReport",
   "source": "cellController.reportOut",
   "target": "mes.reportIn",
   "interface": "ShiftReportInterface",
   "description": "Good and rejected counts reported to MES after each shift."
  },
  {
   "name": "presenceDetection",
   "source": "zoneSensor.presenceOut",
   "target": "safetyController.zoneIn",
   "interface": "PresenceInterface",
   "description": "Person presence in collaborative zone."
  },
  {
   "name": "emergencyStopSignal",
   "source": "emergencyStopButton.estopOut",
   "target": "safetyController.estopIn",
   "interface": "EmergencyStopInterface",
   "description": "Emergency stop activation."
  },
  {
   "name": "safetyCommands",
   "source": "safetyController.safetyOut",
   "target": "robotArm.safetyIn",
   "interface": "SafetyCommandInterface",
   "description": "Speed-limit and stop commands to the robot."
  }
 ],
 "allocations": [
  {
   "requirement_id": "RC-F1",
   "components": [
    "robotArm",
    "componentFeeder"
   ],
   "rationale": "Robot picks from the feeder, which presents components, and inserts them into the board."
  },
  {
   "requirement_id": "RC-F2",
   "components": [
    "visionSystem"
   ],
   "rationale": "The vision system determines board pose."
  },
  {
   "requirement_id": "RC-F3",
   "components": [
    "insertionInspector",
    "boardHandler"
   ],
   "rationale": "Inspector detects missing components; board handler physically rejects the board."
  },
  {
   "requirement_id": "RC-F4",
   "components": [
    "boardHandler"
   ],
   "rationale": "Board handler transports finished boards to the outfeed conveyor."
  },
  {
   "requirement_id": "RC-F5",
   "components": [
    "operatorPanel"
   ],
   "rationale": "Variant selection is done on the operator panel."
  },
  {
   "requirement_id": "RC-F6",
   "components": [
    "cellController"
   ],
   "rationale": "Controller counts boards and reports to MES."
  },
  {
   "requirement_id": "RC-N1",
   "components": [
    "safetyController",
    "zoneSensor",
    "robotArm"
   ],
   "rationale": "Sensor detects presence, safety controller commands, robot limits speed to 250 mm/s."
  },
  {
   "requirement_id": "RC-N2",
   "components": [
    "emergencyStopButton",
    "safetyController",
    "robotArm"
   ],
   "rationale": "E-stop chain from button through safety controller to robot stop within 500 ms."
  },
  {
   "requirement_id": "RC-N3",
   "components": [
    "robotArm"
   ],
   "rationale": "Contact force is a property of the collaborative robot configuration (force/power limiting)."
  },
  {
   "requirement_id": "RC-N4",
   "components": [
    "cellController"
   ],
   "rationale": "The controller sequences the cycle and owns the 45 s cycle time budget."
  },
  {
   "requirement_id": "RC-N5",
   "components": [
    "robotArm"
   ],
   "rationale": "Placement accuracy is a robot performance characteristic, supported by vision pose input."
  }
 ],
 "verifications": [
  {
   "name": "pickAndInsertTest",
   "requirement_ids": [
    "RC-F1"
   ],
   "method": "test",
   "description": "Run pick-and-insert cycles and confirm components are picked from the feeder and inserted into boards."
  },
  {
   "name": "boardPoseTest",
   "requirement_ids": [
    "RC-F2"
   ],
   "method": "test",
   "description": "Present boards at varied positions and orientations and compare vision output with reference."
  },
  {
   "name": "missingComponentRejectTest",
   "requirement_ids": [
    "RC-F3"
   ],
   "method": "test",
   "description": "Run boards with deliberately omitted components and verify they are rejected."
  },
  {
   "name": "outfeedTransportDemo",
   "requirement_ids": [
    "RC-F4"
   ],
   "method": "demonstration",
   "description": "Demonstrate finished boards arriving at the outfeed conveyor."
  },
  {
   "name": "variantSelectionDemo",
   "requirement_ids": [
    "RC-F5"
   ],
   "method": "demonstration",
   "description": "Select each variant on the panel and confirm the controller applies it."
  },
  {
   "name": "shiftReportTest",
   "requirement_ids": [
    "RC-F6"
   ],
   "method": "test",
   "description": "Run a shift with known good and rejected counts and verify the MES report."
  },
  {
   "name": "collaborativeSpeedTest",
   "requirement_ids": [
    "RC-N1"
   ],
   "method": "test",
   "description": "Enter the collaborative zone and measure the robot speed to confirm it is limited to 250 mm/s."
  },
  {
   "name": "emergencyStopTimingTest",
   "requirement_ids": [
    "RC-N2"
   ],
   "method": "test",
   "description": "Press the emergency stop during motion and measure time to standstill is at most 500 ms."
  },
  {
   "name": "contactForceAnalysisAndTest",
   "requirement_ids": [
    "RC-N3"
   ],
   "method": "analysis",
   "description": "Risk assessment and measurement of contact force and pressure per body region against ISO/TS 15066 limits."
  },
  {
   "name": "cycleTimeTest",
   "requirement_ids": [
    "RC-N4"
   ],
   "method": "test",
   "description": "Measure cycle time per board over a representative run and confirm at most 45 s."
  },
  {
   "name": "placementAccuracyTest",
   "requirement_ids": [
    "RC-N5"
   ],
   "method": "test",
   "description": "Measure placed component positions against nominal and confirm within ±0.1 mm."
  }
 ],
 "assumptions": [
  "The robot's collaborative (power-and-force-limiting) configuration is what satisfies the ISO/TS 15066 contact force limits; no separate force-sensing component is added.",
  "A dedicated SafetyController, ZoneSensor and EmergencyStopButton are separated from the CellController so safety functions are independent of production logic.",
  "Missing-component detection is performed by a separate InsertionInspector; whether it reuses the vision hardware is left open.",
  "BoardHandler both transports good boards to the outfeed and diverts rejected boards to a reject location; the reject location is part of the handler.",
  "Board infeed is outside the boundary and boards are assumed to be presented in the robot work area.",
  "The CellController owns the cycle time budget, but achieving 45 s is shared with robot motion performance.",
  "Shift end is known to the CellController (e.g. from a shift schedule or MES signal); the mechanism is not specified.",
  "The cell controller passes the board pose from the vision system to the robot as part of pick-and-place commands.",
  "The 250 mm/s speed limit and 500 ms stop time are implemented in the robot/safety chain; stop response time covers detection, safety logic and robot stopping.",
  "Interface definitions are named one per connection type; port types carry the item flows."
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

