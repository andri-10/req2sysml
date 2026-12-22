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
  "normalized_text": "The assembly cell shall reject any circuit board on which a component is missing after insertion.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F4",
  "original_text": "The cell shall transport finished boards to the outfeed conveyor.",
  "normalized_text": "The assembly cell shall transport finished circuit boards to the outfeed conveyor.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F5",
  "original_text": "The operator shall be able to select the product variant on the operator panel.",
  "normalized_text": "The operator shall be able to select the product variant on the operator panel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "RC-F6",
  "original_text": "The cell shall report the number of good and rejected boards to the MES after each shift.",
  "normalized_text": "The assembly cell shall report the number of good and rejected boards to the external MES after each shift.",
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
    "parameter": "robot speed when person enters collaborative zone",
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
  "normalized_text": "The system shall stop all robot motion within 500 ms of an emergency stop button being pressed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "emergency stop response time",
    "operator": "<=",
    "value": "500",
    "unit": "ms",
    "source_quote": "stop all robot motion within 500 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N3",
  "original_text": "The contact force of the robot on a human body region shall not exceed the limits of ISO/TS 15066.",
  "normalized_text": "The contact force of the robot on any human body region shall not exceed the limits defined in ISO/TS 15066.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 },
 {
  "id": "RC-N4",
  "original_text": "The cycle time per board shall not exceed 45 seconds.",
  "normalized_text": "The cycle time per board shall not exceed 45 seconds.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "cycle time per board",
    "operator": "<=",
    "value": "45",
    "unit": "s",
    "source_quote": "The cycle time per board shall not exceed 45 seconds.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "RC-N5",
  "original_text": "Components shall be placed with a positional accuracy of \u00b10.1 mm.",
  "normalized_text": "Components shall be placed with a positional accuracy of \u00b10.1 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "component placement positional accuracy",
    "operator": "\u00b1",
    "value": "0.1",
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
 "description": "The CircuitBoardAssemblyCell is a collaborative robotic cell that picks components from an external feeder, inserts them into circuit boards, verifies the result, and routes boards to an outfeed or a rejection station. A vision system measures each board's pose before insertion and inspects it afterwards for missing components. A safety controller monitors human presence and the emergency stop, and reduces robot speed or stops motion as required. An operator panel selects the product variant, and a cell controller coordinates the cycle, enforces the 45 s cycle-time budget, and reports good and rejected counts to the external MES after each shift. The cell is decomposed into a minimal set of logical components, each allocated to the requirements it realises.",
 "boundary": [
  "inside: CircuitBoardAssemblyCell, RobotManipulator, VisionSystem, SafetyController, BoardTransport, RejectionStation, OperatorPanel, CellController",
  "outside: ComponentFeeder (supplies components), OutfeedConveyor (receives good boards), ExternalMes (receives shift reports), Operator (selects variant via panel), EmergencyStopButton (physical input), PresenceSensor (human presence sensing), upstream board supply"
 ],
 "components": [
  {
   "name": "CircuitBoardAssemblyCell",
   "usage_name": "circuitBoardAssemblyCell",
   "description": "The system of interest: the complete assembly cell.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "RobotManipulator",
   "usage_name": "robotManipulator",
   "description": "Collaborative robot that picks components from the feeder and inserts them into the board at the vision-determined pose, under speed and force limits.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "componentSupply",
     "port_type": "ComponentSupplyPort",
     "direction": "in",
     "items": [
      "Component"
     ]
    },
    {
     "name": "boardPose",
     "port_type": "BoardPosePort",
     "direction": "in",
     "items": [
      "BoardPose"
     ]
    },
    {
     "name": "motionCommand",
     "port_type": "MotionCommandPort",
     "direction": "in",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "safetySignal",
     "port_type": "SafetySignalPort",
     "direction": "in",
     "items": [
      "SafetySignal"
     ]
    },
    {
     "name": "boardHandoff",
     "port_type": "BoardTransferPort",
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
     "name": "placementAccuracy",
     "type": "Real",
     "value": "0.1",
     "unit": "mm",
     "source_requirement": "RC-N5"
    },
    {
     "name": "contactForceLimitStandard",
     "type": "String",
     "value": "ISO/TS 15066",
     "source_requirement": "RC-N3"
    }
   ],
   "external": false
  },
  {
   "name": "VisionSystem",
   "usage_name": "visionSystem",
   "description": "Determines the position and orientation of each board before insertion and inspects boards after insertion for missing components.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "boardPose",
     "port_type": "BoardPosePort",
     "direction": "out",
     "items": [
      "BoardPose"
     ]
    },
    {
     "name": "inspectionResult",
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
   "name": "SafetyController",
   "usage_name": "safetyController",
   "description": "Monitors human presence in the collaborative zone and the emergency stop input, and commands speed reduction or stop of robot motion.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "emergencyStopInput",
     "port_type": "SafetySignalPort",
     "direction": "in",
     "items": [
      "SafetySignal"
     ]
    },
    {
     "name": "personPresence",
     "port_type": "SafetySignalPort",
     "direction": "in",
     "items": [
      "SafetySignal"
     ]
    },
    {
     "name": "safetySignal",
     "port_type": "SafetySignalPort",
     "direction": "out",
     "items": [
      "SafetySignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "emergencyStopResponseTime",
     "type": "DurationValue",
     "value": "500",
     "unit": "ms",
     "source_requirement": "RC-N2"
    }
   ],
   "external": false
  },
  {
   "name": "BoardTransport",
   "usage_name": "boardTransport",
   "description": "Moves boards within the cell to the robot work position, to the outfeed conveyor, and to the rejection station.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "transportCommand",
     "port_type": "MotionCommandPort",
     "direction": "in",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "boardHandoff",
     "port_type": "BoardTransferPort",
     "direction": "inout",
     "items": [
      "CircuitBoard"
     ]
    },
    {
     "name": "finishedBoardOut",
     "port_type": "BoardTransferPort",
     "direction": "out",
     "items": [
      "CircuitBoard"
     ]
    },
    {
     "name": "rejectBoardOut",
     "port_type": "BoardTransferPort",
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
   "name": "RejectionStation",
   "usage_name": "rejectionStation",
   "description": "Receives boards diverted by the inspection result and holds boards with a missing component out of the good flow.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "inspectionResult",
     "port_type": "InspectionResultPort",
     "direction": "in",
     "items": [
      "InspectionResult"
     ]
    },
    {
     "name": "rejectedBoardIn",
     "port_type": "BoardTransferPort",
     "direction": "in",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OperatorPanel",
   "usage_name": "operatorPanel",
   "description": "Human-machine interface where the operator selects the product variant.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "variantSelection",
     "port_type": "VariantSelectionPort",
     "direction": "out",
     "items": [
      "VariantSelection"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "CellController",
   "usage_name": "cellController",
   "description": "Coordinates the assembly sequence, applies the selected variant, enforces the cycle-time budget, and accumulates and reports good and rejected board counts to the MES.",
   "parent": "circuitBoardAssemblyCell",
   "ports": [
    {
     "name": "variantSelection",
     "port_type": "VariantSelectionPort",
     "direction": "in",
     "items": [
      "VariantSelection"
     ]
    },
    {
     "name": "inspectionResult",
     "port_type": "InspectionResultPort",
     "direction": "in",
     "items": [
      "InspectionResult"
     ]
    },
    {
     "name": "motionCommand",
     "port_type": "MotionCommandPort",
     "direction": "out",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "transportCommand",
     "port_type": "MotionCommandPort",
     "direction": "out",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "productionReport",
     "port_type": "ProductionReportPort",
     "direction": "out",
     "items": [
      "ProductionReport"
     ]
    }
   ],
   "attributes": [
    {
     "name": "cycleTimeLimit",
     "type": "DurationValue",
     "value": "45",
     "unit": "s",
     "source_requirement": "RC-N4"
    }
   ],
   "external": false
  },
  {
   "name": "ComponentFeeder",
   "usage_name": "componentFeeder",
   "description": "External source of components picked by the robot.",
   "ports": [
    {
     "name": "componentSupply",
     "port_type": "ComponentSupplyPort",
     "direction": "out",
     "items": [
      "Component"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "OutfeedConveyor",
   "usage_name": "outfeedConveyor",
   "description": "External conveyor that receives finished, good boards.",
   "ports": [
    {
     "name": "finishedBoardIn",
     "port_type": "BoardTransferPort",
     "direction": "in",
     "items": [
      "CircuitBoard"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ExternalMes",
   "usage_name": "externalMes",
   "description": "External manufacturing execution system receiving shift production reports.",
   "ports": [
    {
     "name": "productionReportIn",
     "port_type": "ProductionReportPort",
     "direction": "in",
     "items": [
      "ProductionReport"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Operator",
   "usage_name": "operator",
   "description": "Human who selects the product variant on the operator panel.",
   "ports": [],
   "attributes": [],
   "external": true
  },
  {
   "name": "EmergencyStopButton",
   "usage_name": "emergencyStopButton",
   "description": "Physical emergency stop input to the safety controller.",
   "ports": [
    {
     "name": "estopSignal",
     "port_type": "SafetySignalPort",
     "direction": "out",
     "items": [
      "SafetySignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PresenceSensor",
   "usage_name": "presenceSensor",
   "description": "External sensing device that detects a person entering the collaborative zone.",
   "ports": [
    {
     "name": "presenceSignal",
     "port_type": "SafetySignalPort",
     "direction": "out",
     "items": [
      "SafetySignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "BoardTransferPort",
  "ComponentSupplyPort",
  "BoardPosePort",
  "SafetySignalPort",
  "MotionCommandPort",
  "VariantSelectionPort",
  "InspectionResultPort",
  "ProductionReportPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "componentFeedToRobot",
   "source": "componentFeeder.componentSupply",
   "target": "robotManipulator.componentSupply",
   "description": "Components supplied from feeder to robot pick point."
  },
  {
   "name": "boardPoseToRobot",
   "source": "visionSystem.boardPose",
   "target": "robotManipulator.boardPose",
   "description": "Board position and orientation used to correct insertion."
  },
  {
   "name": "motionCommandToRobot",
   "source": "cellController.motionCommand",
   "target": "robotManipulator.motionCommand",
   "description": "Sequence commands for pick and insert motions."
  },
  {
   "name": "transportCommandToBoardTransport",
   "source": "cellController.transportCommand",
   "target": "boardTransport.transportCommand",
   "description": "Board movement commands."
  },
  {
   "name": "boardHandoffToRobot",
   "source": "boardTransport.boardHandoff",
   "target": "robotManipulator.boardHandoff",
   "description": "Board transfer between transport and robot work position."
  },
  {
   "name": "finishedBoardToOutfeed",
   "source": "boardTransport.finishedBoardOut",
   "target": "outfeedConveyor.finishedBoardIn",
   "description": "Good boards transported to the outfeed conveyor."
  },
  {
   "name": "rejectedBoardToStation",
   "source": "boardTransport.rejectBoardOut",
   "target": "rejectionStation.rejectedBoardIn",
   "description": "Boards with missing components routed to the rejection station."
  },
  {
   "name": "inspectionToRejection",
   "source": "visionSystem.inspectionResult",
   "target": "rejectionStation.inspectionResult",
   "description": "Post-insertion inspection result that triggers rejection."
  },
  {
   "name": "inspectionToController",
   "source": "visionSystem.inspectionResult",
   "target": "cellController.inspectionResult",
   "description": "Inspection result used for good and rejected counting."
  },
  {
   "name": "variantSelectionToController",
   "source": "operatorPanel.variantSelection",
   "target": "cellController.variantSelection",
   "description": "Operator-selected product variant."
  },
  {
   "name": "estopToSafety",
   "source": "emergencyStopButton.estopSignal",
   "target": "safetyController.emergencyStopInput",
   "description": "Emergency stop activation."
  },
  {
   "name": "presenceToSafety",
   "source": "presenceSensor.presenceSignal",
   "target": "safetyController.personPresence",
   "description": "Person detected in collaborative zone."
  },
  {
   "name": "safetySignalToRobot",
   "source": "safetyController.safetySignal",
   "target": "robotManipulator.safetySignal",
   "description": "Speed reduction and stop commands to the robot."
  },
  {
   "name": "productionReportToMes",
   "source": "cellController.productionReport",
   "target": "externalMes.productionReportIn",
   "description": "Shift good and rejected board counts sent to MES."
  }
 ],
 "allocations": [
  {
   "requirement_id": "RC-F1",
   "components": [
    "robotManipulator"
   ],
   "rationale": "The robot performs pick and insert motions; feeder and insertion are its primary function."
  },
  {
   "requirement_id": "RC-F2",
   "components": [
    "visionSystem"
   ],
   "rationale": "The vision system is the only element that measures board pose before insertion."
  },
  {
   "requirement_id": "RC-F3",
   "components": [
    "visionSystem",
    "rejectionStation"
   ],
   "rationale": "Vision detects missing components after insertion; the rejection station physically separates the failed board. Genuinely shared."
  },
  {
   "requirement_id": "RC-F4",
   "components": [
    "boardTransport"
   ],
   "rationale": "Board transport moves finished boards to the outfeed conveyor."
  },
  {
   "requirement_id": "RC-F5",
   "components": [
    "operatorPanel"
   ],
   "rationale": "The operator panel is the operator interface for variant selection; the cell controller applies the choice."
  },
  {
   "requirement_id": "RC-F6",
   "components": [
    "cellController"
   ],
   "rationale": "The cell controller accumulates good and rejected counts and sends the shift report to the MES."
  },
  {
   "requirement_id": "RC-N1",
   "components": [
    "safetyController",
    "robotManipulator"
   ],
   "rationale": "The safety controller detects person presence and commands the reduction; the robot executes the speed limit. Genuinely shared."
  },
  {
   "requirement_id": "RC-N2",
   "components": [
    "safetyController"
   ],
   "rationale": "The safety controller processes the emergency stop input and removes motion power within 500 ms."
  },
  {
   "requirement_id": "RC-N3",
   "components": [
    "robotManipulator"
   ],
   "rationale": "Contact force limiting is a property of the robot's collaborative operation."
  },
  {
   "requirement_id": "RC-N4",
   "components": [
    "cellController"
   ],
   "rationale": "Cycle time is a sequencing and coordination property managed by the cell controller."
  },
  {
   "requirement_id": "RC-N5",
   "components": [
    "robotManipulator"
   ],
   "rationale": "Positional accuracy of component placement is a property of the robot manipulator."
  }
 ],
 "verifications": [
  {
   "name": "verifyPickAndInsert",
   "requirement_ids": [
    "RC-F1"
   ],
   "method": "test",
   "description": "Run pick-and-insert trials from the feeder and confirm components are placed in the board."
  },
  {
   "name": "verifyBoardPoseMeasurement",
   "requirement_ids": [
    "RC-F2"
   ],
   "method": "test",
   "description": "Present boards in known poses and confirm the vision system reports pose within tolerance before insertion."
  },
  {
   "name": "verifyMissingComponentRejection",
   "requirement_ids": [
    "RC-F3"
   ],
   "method": "test",
   "description": "Insert test boards with deliberately omitted components and confirm each is detected and diverted to rejection."
  },
  {
   "name": "demonstrateOutfeedTransport",
   "requirement_ids": [
    "RC-F4"
   ],
   "method": "demonstration",
   "description": "Demonstrate that good boards reach the outfeed conveyor end to end."
  },
  {
   "name": "demonstrateVariantSelection",
   "requirement_ids": [
    "RC-F5"
   ],
   "method": "demonstration",
   "description": "Select each product variant on the operator panel and confirm the cell runs the matching program."
  },
  {
   "name": "inspectMesReport",
   "requirement_ids": [
    "RC-F6"
   ],
   "method": "inspection",
   "description": "Inspect the shift report received by the MES and compare good and rejected counts against the cell log."
  },
  {
   "name": "testPersonSpeedReduction",
   "requirement_ids": [
    "RC-N1"
   ],
   "method": "test",
   "description": "Trigger the presence sensor and measure robot TCP speed, confirming it does not exceed 250 mm/s."
  },
  {
   "name": "testEmergencyStopResponse",
   "requirement_ids": [
    "RC-N2"
   ],
   "method": "test",
   "description": "Press the emergency stop during motion and measure time to zero robot motion; confirm 500 ms or less."
  },
  {
   "name": "analyseContactForce",
   "requirement_ids": [
    "RC-N3"
   ],
   "method": "analysis",
   "description": "Analyse robot contact force per body region against ISO/TS 15066 limits, supported by force measurement trials."
  },
  {
   "name": "measureCycleTime",
   "requirement_ids": [
    "RC-N4"
   ],
   "method": "test",
   "description": "Measure cycle time over a statistically significant number of boards and confirm 45 s or less per board."
  },
  {
   "name": "measurePlacementAccuracy",
   "requirement_ids": [
    "RC-N5"
   ],
   "method": "test",
   "description": "Measure placed component positions against nominal and confirm deviation within ±0.1 mm."
  }
 ],
 "assumptions": [
  "Board infeed from an upstream source is not specified; the BoardTransport is assumed to receive boards from outside the boundary.",
  "The ComponentFeeder, OutfeedConveyor, and ExternalMes are external to the system; their internal behaviour is out of scope.",
  "Human presence is detected by an external PresenceSensor; the sensing technology (e.g., scanner or light curtain) is not specified.",
  "The EmergencyStopButton is a hardwired input to the SafetyController, and motion removal is performed by the safety controller through the robot drive.",
  "The 250 mm/s limit is assumed to apply to the robot TCP speed during person presence.",
  "ISO/TS 15066 limits are applied via the collaborative operation mode; no specific body-region force values are defined in the requirements.",
  "Good and rejected counts are assumed to be accumulated by the CellController from the inspection results per shift.",
  "The rejection station holds failed boards for manual handling; the disposition of rejected boards is not specified.",
  "Variant selection is assumed to load a corresponding robot program and vision model within the CellController.",
  "The 45 s cycle time is assumed to include board transport and inspection, measured per board in steady-state operation.",
  "Placement accuracy of ±0.1 mm is assumed to be achieved by the robot with vision-based pose correction and calibration.",
  "Vision inspection after insertion is assumed to use the same vision hardware as the pre-insertion pose measurement."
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

