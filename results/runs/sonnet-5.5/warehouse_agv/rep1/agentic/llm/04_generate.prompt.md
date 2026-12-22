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
  "id": "AGV-01",
  "original_text": "The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.",
  "normalized_text": "The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-02",
  "original_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
  "normalized_text": "Each AGV shall navigate to pick-up and drop-off locations without physical guide lines.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-03",
  "original_text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
  "normalized_text": "Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "pallet load",
    "operator": "<=",
    "value": "1,000",
    "unit": "kg",
    "source_quote": "a load of up to 1,000 kg",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-04",
  "original_text": "The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.",
  "normalized_text": "The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-05",
  "original_text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
  "normalized_text": "An AGV shall drive to a free charging station when its battery level falls below 20 %.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery level",
    "operator": "<",
    "value": "20",
    "unit": "%",
    "source_quote": "battery level falls below 20 %",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-06",
  "original_text": "The fleet manager shall report the completion of each transport order to the WMS.",
  "normalized_text": "The fleet manager shall report the completion of each transport order to the WMS.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "AGV-07",
  "original_text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
  "normalized_text": "An AGV shall stop before contact when a person is detected within 1 m in its direction of travel.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "person detection distance",
    "operator": "<=",
    "value": "1",
    "unit": "m",
    "source_quote": "within 1 m",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-08",
  "original_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
  "normalized_text": "AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "maximum speed (unloaded)",
    "operator": "<=",
    "value": "2",
    "unit": "m/s",
    "source_quote": "maximum speed of 2 m/s when unloaded",
    "verified_in_source": true
   },
   {
    "parameter": "maximum speed (loaded)",
    "operator": "<=",
    "value": "1.2",
    "unit": "m/s",
    "source_quote": "1.2 m/s when loaded",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-09",
  "original_text": "The fleet shall handle at least 120 pallet movements per hour.",
  "normalized_text": "The fleet shall handle at least 120 pallet movements per hour.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "throughput",
    "operator": ">=",
    "value": "120",
    "unit": "pallet movements per hour",
    "source_quote": "at least 120 pallet movements per hour",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-10",
  "original_text": "AGVs shall position pallets at drop-off locations with an accuracy of \u00b110 mm.",
  "normalized_text": "AGVs shall position pallets at drop-off locations with an accuracy of \u00b110 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "positioning accuracy",
    "operator": "<=",
    "value": "\u00b110",
    "unit": "mm",
    "source_quote": "an accuracy of \u00b110 mm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "AGV-11",
  "original_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
  "normalized_text": "If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "AgvTransportSystem",
 "description": "A guide-line-free automated guided vehicle (AGV) transport system for moving EUR pallets in a warehouse. A central FleetManager receives transport orders from the external WMS, assigns them to available AGVs, coordinates aisle-segment access to avoid opposing-direction conflicts, supervises charging-station use, and reports order completion. Each Agv is composed of a vehicle controller, a navigation unit, a drive unit, a lift unit, a safety unit with person detection, a battery management unit, and a fleet communication unit. ChargingStations are the energy interface. The architecture is kept minimal: only components required by AGV-01 to AGV-11 are included.",
 "boundary": [
  "Inside: FleetManager, Agv fleet (each with VehicleController, NavigationUnit, DriveUnit, LiftUnit, SafetyUnit, BatteryManager, FleetCommUnit), ChargingStation",
  "Outside (external): WarehouseManagementSystem (WMS), persons in the warehouse, EUR pallets, warehouse floor and building infrastructure, facility power supply"
 ],
 "components": [
  {
   "name": "WarehouseManagementSystem",
   "usage_name": "wms",
   "description": "External system that issues transport orders and receives completion reports.",
   "ports": [
    {
     "name": "orderPort",
     "port_type": "TransportOrderPort",
     "direction": "out",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "reportPort",
     "port_type": "OrderReportPort",
     "direction": "in",
     "items": [
      "CompletionReport"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Person",
   "usage_name": "person",
   "description": "External actor: a person who may be in the travel path of an AGV.",
   "ports": [],
   "attributes": [],
   "external": true
  },
  {
   "name": "FleetManager",
   "usage_name": "fleetManager",
   "description": "Central coordinator. Receives transport orders from the WMS, assigns each to an available AGV, grants aisle-segment reservations so that no two AGVs enter the same segment in opposite directions, directs charging station use, and reports completed orders to the WMS.",
   "ports": [
    {
     "name": "orderIn",
     "port_type": "TransportOrderPort",
     "direction": "in",
     "items": [
      "TransportOrder"
     ]
    },
    {
     "name": "reportOut",
     "port_type": "OrderReportPort",
     "direction": "out",
     "items": [
      "CompletionReport"
     ]
    },
    {
     "name": "agvLink",
     "port_type": "FleetLinkPort",
     "direction": "inout",
     "items": [
      "MissionCommand",
      "AgvStatus",
      "SegmentRequest",
      "SegmentGrant"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Agv",
   "usage_name": "agv",
   "description": "Autonomous guided vehicle that executes missions: navigates, lifts and lowers pallets, manages its battery, and stops safely. Composite of the sub-components below.",
   "ports": [
    {
     "name": "fleetLink",
     "port_type": "FleetLinkPort",
     "direction": "inout",
     "items": [
      "MissionCommand",
      "AgvStatus",
      "SegmentRequest",
      "SegmentGrant"
     ]
    },
    {
     "name": "chargePort",
     "port_type": "ChargingPowerPort",
     "direction": "in",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxPalletLoad",
     "type": "Real",
     "value": "1000",
     "unit": "kg",
     "source_requirement": "AGV-03"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "FleetCommUnit",
   "usage_name": "fleetCommUnit",
   "description": "Wireless communication endpoint of the AGV. Exchanges messages with the FleetManager and signals link loss to the VehicleController.",
   "parent": "Agv",
   "ports": [
    {
     "name": "fleetLink",
     "port_type": "FleetLinkPort",
     "direction": "inout",
     "items": [
      "MissionCommand",
      "AgvStatus",
      "SegmentRequest",
      "SegmentGrant"
     ]
    },
    {
     "name": "commToCtrl",
     "port_type": "CtrlLinkPort",
     "direction": "inout",
     "items": [
      "MissionCommand",
      "AgvStatus",
      "SegmentRequest",
      "SegmentGrant",
      "LinkState"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VehicleController",
   "usage_name": "vehicleController",
   "description": "Onboard controller that executes missions, sequences navigation, driving and lifting, triggers charging at low battery, requests aisle segments, and commands a safe stop on communication loss, waiting for reconnection.",
   "parent": "Agv",
   "ports": [
    {
     "name": "ctrlToComm",
     "port_type": "CtrlLinkPort",
     "direction": "inout",
     "items": [
      "MissionCommand",
      "AgvStatus",
      "SegmentRequest",
      "SegmentGrant",
      "LinkState"
     ]
    },
    {
     "name": "navCmd",
     "port_type": "NavPort",
     "direction": "inout",
     "items": [
      "Goal",
      "PathSetpoint",
      "Pose"
     ]
    },
    {
     "name": "driveCmd",
     "port_type": "DriveCommandPort",
     "direction": "out",
     "items": [
      "SpeedSetpoint"
     ]
    },
    {
     "name": "liftCmd",
     "port_type": "LiftCommandPort",
     "direction": "inout",
     "items": [
      "LiftCommand",
      "LiftStatus"
     ]
    },
    {
     "name": "batteryIn",
     "port_type": "BatteryStatusPort",
     "direction": "in",
     "items": [
      "BatteryLevel"
     ]
    },
    {
     "name": "safetyIn",
     "port_type": "SafetyStatusPort",
     "direction": "in",
     "items": [
      "SafetyStop"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxSpeedUnloaded",
     "type": "Real",
     "value": "2",
     "unit": "m/s",
     "source_requirement": "AGV-08"
    },
    {
     "name": "maxSpeedLoaded",
     "type": "Real",
     "value": "1.2",
     "unit": "m/s",
     "source_requirement": "AGV-08"
    },
    {
     "name": "chargeThreshold",
     "type": "Real",
     "value": "20",
     "unit": "%",
     "source_requirement": "AGV-05"
    }
   ],
   "external": false
  },
  {
   "name": "NavigationUnit",
   "usage_name": "navigationUnit",
   "description": "Guide-line-free localisation and path following using onboard sensing (e.g. natural-feature or lidar-based). Provides pose and path setpoints to reach pick-up, drop-off and charging locations.",
   "parent": "Agv",
   "ports": [
    {
     "name": "navLink",
     "port_type": "NavPort",
     "direction": "inout",
     "items": [
      "Goal",
      "PathSetpoint",
      "Pose"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriveUnit",
   "usage_name": "driveUnit",
   "description": "Traction and steering actuators. Executes speed setpoints and performs a safety-rated stop on request.",
   "parent": "Agv",
   "ports": [
    {
     "name": "driveIn",
     "port_type": "DriveCommandPort",
     "direction": "in",
     "items": [
      "SpeedSetpoint"
     ]
    },
    {
     "name": "safeStopIn",
     "port_type": "SafetyStatusPort",
     "direction": "in",
     "items": [
      "SafetyStop"
     ]
    },
    {
     "name": "driveEnergy",
     "port_type": "BatteryPowerPort",
     "direction": "in",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LiftUnit",
   "usage_name": "liftUnit",
   "description": "Fork/lift mechanism that lifts and lowers EUR pallets up to 1,000 kg and places pallets at drop-off locations with fine positioning.",
   "parent": "Agv",
   "ports": [
    {
     "name": "liftIn",
     "port_type": "LiftCommandPort",
     "direction": "inout",
     "items": [
      "LiftCommand",
      "LiftStatus"
     ]
    },
    {
     "name": "liftEnergy",
     "port_type": "BatteryPowerPort",
     "direction": "in",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [
    {
     "name": "ratedLoad",
     "type": "Real",
     "value": "1000",
     "unit": "kg",
     "source_requirement": "AGV-03"
    },
    {
     "name": "placementAccuracy",
     "type": "Real",
     "value": "10",
     "unit": "mm",
     "source_requirement": "AGV-10"
    }
   ],
   "external": false
  },
  {
   "name": "SafetyUnit",
   "usage_name": "safetyUnit",
   "description": "Safety-rated person detection in the direction of travel. Issues a stop command to the drive unit so that the AGV halts before contact when a person is within 1 m.",
   "parent": "Agv",
   "ports": [
    {
     "name": "safetyOut",
     "port_type": "SafetyStatusPort",
     "direction": "out",
     "items": [
      "SafetyStop"
     ]
    },
    {
     "name": "personSense",
     "port_type": "PersonDetectionPort",
     "direction": "in",
     "items": [
      "PersonSignature"
     ]
    }
   ],
   "attributes": [
    {
     "name": "detectionDistance",
     "type": "Real",
     "value": "1",
     "unit": "m",
     "source_requirement": "AGV-07"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryManager",
   "usage_name": "batteryManager",
   "description": "Battery pack and management: monitors state of charge, supplies energy to the drive and lift units, and accepts charging power from a ChargingStation.",
   "parent": "Agv",
   "ports": [
    {
     "name": "batteryOut",
     "port_type": "BatteryStatusPort",
     "direction": "out",
     "items": [
      "BatteryLevel"
     ]
    },
    {
     "name": "powerOut",
     "port_type": "BatteryPowerPort",
     "direction": "out",
     "items": [
      "ElectricalEnergy"
     ]
    },
    {
     "name": "chargeIn",
     "port_type": "ChargingPowerPort",
     "direction": "in",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ChargingStation",
   "usage_name": "chargingStation",
   "description": "Fixed station at which an AGV recharges its battery. Its free/occupied state is tracked by the FleetManager.",
   "ports": [
    {
     "name": "chargeOut",
     "port_type": "ChargingPowerPort",
     "direction": "out",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  }
 ],
 "port_types": [
  "TransportOrderPort",
  "OrderReportPort",
  "FleetLinkPort",
  "CtrlLinkPort",
  "NavPort",
  "DriveCommandPort",
  "LiftCommandPort",
  "BatteryStatusPort",
  "BatteryPowerPort",
  "SafetyStatusPort",
  "PersonDetectionPort",
  "ChargingPowerPort"
 ],
 "interfaces": [
  "TransportOrderInterface",
  "OrderReportInterface",
  "FleetLinkInterface",
  "CtrlLinkInterface",
  "NavInterface",
  "DriveCommandInterface",
  "LiftCommandInterface",
  "BatteryStatusInterface",
  "BatteryPowerInterface",
  "SafetyStatusInterface",
  "ChargingPowerInterface"
 ],
 "connections": [
  {
   "name": "wmsToFleetManager",
   "source": "wms.orderPort",
   "target": "fleetManager.orderIn",
   "interface": "TransportOrderInterface",
   "description": "Transport orders from WMS to FleetManager."
  },
  {
   "name": "fleetManagerToWms",
   "source": "fleetManager.reportOut",
   "target": "wms.reportPort",
   "interface": "OrderReportInterface",
   "description": "Order completion reports to WMS."
  },
  {
   "name": "fleetManagerToAgv",
   "source": "fleetManager.agvLink",
   "target": "agv.fleetLink",
   "interface": "FleetLinkInterface",
   "description": "Wireless link carrying missions, status, and aisle-segment requests/grants."
  },
  {
   "name": "agvLinkToComm",
   "source": "agv.fleetLink",
   "target": "fleetCommUnit.fleetLink",
   "interface": "FleetLinkInterface",
   "description": "Delegation of the AGV boundary port to FleetCommUnit."
  },
  {
   "name": "commToController",
   "source": "fleetCommUnit.commToCtrl",
   "target": "vehicleController.ctrlToComm",
   "interface": "CtrlLinkInterface",
   "description": "Messages and link state between communication unit and controller."
  },
  {
   "name": "controllerToNav",
   "source": "vehicleController.navCmd",
   "target": "navigationUnit.navLink",
   "interface": "NavInterface",
   "description": "Navigation goals, path setpoints and pose."
  },
  {
   "name": "controllerToDrive",
   "source": "vehicleController.driveCmd",
   "target": "driveUnit.driveIn",
   "interface": "DriveCommandInterface",
   "description": "Speed setpoints, limited by load state."
  },
  {
   "name": "controllerToLift",
   "source": "vehicleController.liftCmd",
   "target": "liftUnit.liftIn",
   "interface": "LiftCommandInterface",
   "description": "Lift and lower commands and status."
  },
  {
   "name": "batteryToController",
   "source": "batteryManager.batteryOut",
   "target": "vehicleController.batteryIn",
   "interface": "BatteryStatusInterface",
   "description": "Battery level reporting."
  },
  {
   "name": "safetyToController",
   "source": "safetyUnit.safetyOut",
   "target": "vehicleController.safetyIn",
   "interface": "SafetyStatusInterface",
   "description": "Safety stop status to controller."
  },
  {
   "name": "safetyToDrive",
   "source": "safetyUnit.safetyOut",
   "target": "driveUnit.safeStopIn",
   "interface": "SafetyStatusInterface",
   "description": "Direct safety stop path to the drive, independent of the controller."
  },
  {
   "name": "batteryToDrive",
   "source": "batteryManager.powerOut",
   "target": "driveUnit.driveEnergy",
   "interface": "BatteryPowerInterface",
   "description": "Traction power."
  },
  {
   "name": "batteryToLift",
   "source": "batteryManager.powerOut",
   "target": "liftUnit.liftEnergy",
   "interface": "BatteryPowerInterface",
   "description": "Lift power."
  },
  {
   "name": "stationToAgv",
   "source": "chargingStation.chargeOut",
   "target": "agv.chargePort",
   "interface": "ChargingPowerInterface",
   "description": "Charging power from station to AGV."
  },
  {
   "name": "agvChargeToBattery",
   "source": "agv.chargePort",
   "target": "batteryManager.chargeIn",
   "interface": "ChargingPowerInterface",
   "description": "Delegation of the AGV charging port to BatteryManager."
  }
 ],
 "allocations": [
  {
   "requirement_id": "AGV-01",
   "components": [
    "fleetManager"
   ],
   "rationale": "The FleetManager is the sole interface to the WMS for orders and performs AGV assignment."
  },
  {
   "requirement_id": "AGV-02",
   "components": [
    "navigationUnit"
   ],
   "rationale": "Guide-line-free localisation and path following is the NavigationUnit's responsibility."
  },
  {
   "requirement_id": "AGV-03",
   "components": [
    "liftUnit"
   ],
   "rationale": "The LiftUnit physically lifts and lowers pallets up to 1,000 kg."
  },
  {
   "requirement_id": "AGV-04",
   "components": [
    "fleetManager"
   ],
   "rationale": "Aisle-segment reservation is centrally arbitrated by the FleetManager."
  },
  {
   "requirement_id": "AGV-05",
   "components": [
    "vehicleController"
   ],
   "rationale": "The VehicleController evaluates battery level against the 20 % threshold and initiates the drive to a free charging station (free station identity supplied by the FleetManager, see assumptions)."
  },
  {
   "requirement_id": "AGV-06",
   "components": [
    "fleetManager"
   ],
   "rationale": "The FleetManager aggregates AGV status and reports completion to the WMS."
  },
  {
   "requirement_id": "AGV-07",
   "components": [
    "safetyUnit"
   ],
   "rationale": "The SafetyUnit detects persons and triggers the stop, acting directly on the DriveUnit."
  },
  {
   "requirement_id": "AGV-08",
   "components": [
    "vehicleController"
   ],
   "rationale": "The VehicleController limits speed setpoints depending on the load state."
  },
  {
   "requirement_id": "AGV-09",
   "components": [
    "fleetManager",
    "agv"
   ],
   "rationale": "Throughput is an emergent property of order assignment/scheduling in the FleetManager and the AGV fleet's travel, lift and charging performance; the fleet size is chosen to meet it."
  },
  {
   "requirement_id": "AGV-10",
   "components": [
    "liftUnit"
   ],
   "rationale": "Final pallet placement accuracy is achieved by the LiftUnit, using pose information from the navigation unit."
  },
  {
   "requirement_id": "AGV-11",
   "components": [
    "vehicleController"
   ],
   "rationale": "The VehicleController, informed of link loss by the FleetCommUnit, commands a safe stop and holds until reconnection."
  }
 ],
 "verifications": [
  {
   "name": "verifyOrderAssignment",
   "requirement_ids": [
    "AGV-01",
    "AGV-06"
   ],
   "method": "test",
   "description": "Inject transport orders from a WMS simulator; check that each is assigned to an available AGV and that a completion report is returned for each finished order."
  },
  {
   "name": "verifyGuidelessNavigation",
   "requirement_ids": [
    "AGV-02"
   ],
   "method": "demonstration",
   "description": "Demonstrate an AGV reaching pick-up, drop-off and charging locations on a floor without guide lines."
  },
  {
   "name": "verifyPalletLifting",
   "requirement_ids": [
    "AGV-03"
   ],
   "method": "test",
   "description": "Lift and lower standard EUR pallets loaded up to 1,000 kg."
  },
  {
   "name": "verifyAisleDeconfliction",
   "requirement_ids": [
    "AGV-04"
   ],
   "method": "test",
   "description": "Simulation and field test with two AGVs requesting the same aisle segment in opposite directions; verify only one is granted entry."
  },
  {
   "name": "verifyChargingTrigger",
   "requirement_ids": [
    "AGV-05"
   ],
   "method": "test",
   "description": "Lower the battery level below 20 % and verify the AGV drives to a free charging station."
  },
  {
   "name": "verifyPersonStop",
   "requirement_ids": [
    "AGV-07"
   ],
   "method": "test",
   "description": "Present a person or test body at and within 1 m in the direction of travel at maximum speed; verify the AGV stops before contact."
  },
  {
   "name": "verifySpeedLimits",
   "requirement_ids": [
    "AGV-08"
   ],
   "method": "test",
   "description": "Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s)."
  },
  {
   "name": "verifyThroughput",
   "requirement_ids": [
    "AGV-09"
   ],
   "method": "analysis",
   "description": "Discrete-event simulation of the warehouse layout and order profile to show at least 120 pallet movements per hour, confirmed in a site acceptance run."
  },
  {
   "name": "verifyPlacementAccuracy",
   "requirement_ids": [
    "AGV-10"
   ],
   "method": "test",
   "description": "Measure pallet position at drop-off locations over repeated cycles; verify deviation within ±10 mm."
  },
  {
   "name": "verifyCommLossBehaviour",
   "requirement_ids": [
    "AGV-11"
   ],
   "method": "test",
   "description": "Interrupt the wireless link; verify the AGV stops safely, waits, and resumes after reconnection."
  }
 ],
 "assumptions": [
  "The WMS is external and delivers orders and receives completion reports through a software interface; the protocol is not specified.",
  "Fleet communication between FleetManager and AGVs is wireless (e.g. WLAN) and carries missions, status, and aisle-segment requests/grants; the technology is not specified.",
  "The FleetManager keeps the map of aisle segments and charging stations, and tells the AGV which charging station is free (AGV-05); the free-station decision is thus made in the FleetManager but the trigger at 20 % and the drive to the station are on the AGV.",
  "Aisle segments are arbitrated by a reservation/grant scheme: an AGV must obtain a grant before entering a segment.",
  "Navigation is based on onboard sensing and a map (e.g. lidar-based natural-feature localisation); the specific technology is not selected.",
  "The SafetyUnit is independent of the VehicleController and acts directly on the DriveUnit, so that the person stop (AGV-07) does not depend on controller software.",
  "Person detection sensors are part of the SafetyUnit; 'safe stop' in AGV-11 means a controlled stop with the load held, without a defined stopping-distance requirement.",
  "A single Agv part definition is instantiated multiple times (1..*); the fleet size needed for 120 movements/hour is determined by throughput analysis and is not stated in the requirements.",
  "AGV-09 is shared between FleetManager and Agv because throughput depends on both scheduling and vehicle performance.",
  "AGV-10 is allocated to the LiftUnit for placement, assuming the NavigationUnit provides sufficient final positioning accuracy; the accuracy budget between navigation and lift is not specified.",
  "The AGV determines load state from the LiftUnit status (e.g. pallet present) in order to select the applicable speed limit.",
  "The ChargingStation is treated as inside the boundary, with at least one station; the number of stations is not specified.",
  "The charging station occupancy (free/occupied) is determined by the FleetManager from AGV status messages; no separate station-to-fleet-manager link is modelled.",
  "The PersonDetectionPort of SafetyUnit receives the physical signature of persons from the environment; it is not connected to a modelled component since Person is an external actor.",
  "A 'transport order' is a pick-up location plus a drop-off location; 'order completion' is a drop-off completed.",
  "[consistency] component fleetCommUnit has unknown parent Agv",
  "[consistency] component vehicleController has unknown parent Agv",
  "[consistency] component navigationUnit has unknown parent Agv",
  "[consistency] component driveUnit has unknown parent Agv",
  "[consistency] component liftUnit has unknown parent Agv",
  "[consistency] component safetyUnit has unknown parent Agv",
  "[consistency] component batteryManager has unknown parent Agv",
  "[consistency] component fleetCommUnit satisfies no requirement (possibly unnecessary)",
  "[consistency] component driveUnit satisfies no requirement (possibly unnecessary)",
  "[consistency] component batteryManager satisfies no requirement (possibly unnecessary)",
  "[consistency] component chargingStation satisfies no requirement (possibly unnecessary)"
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

