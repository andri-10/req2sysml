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
    "parameter": "battery level (charging trigger)",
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
    "source_quote": "within 1 m in its direction of travel",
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
    "parameter": "pallet positioning accuracy",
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
 "system_name": "AgvFleetSystem",
 "description": "Logical architecture of a guide-line-free AGV fleet for pallet transport. A FleetManager (order management and traffic management) receives transport orders from the external WMS, assigns them to available AGVs, deconflicts aisle usage and reports completion. Each Agv is composed of a communication unit, a navigation unit, a load handler, a drive unit, a power manager and a safety controller. ChargingStations provide energy. Only parts required by the requirements are modelled.",
 "boundary": [
  "Inside: FleetManager (OrderManager, TrafficManager), Agv fleet (each with AgvCommUnit, NavigationUnit, LoadHandler, DriveUnit, PowerManager, SafetyController) and ChargingStation(s).",
  "Outside: Wms (external system that issues transport orders and receives completion reports), the warehouse building and aisle layout, pallets and their contents, and persons working in the warehouse.",
  "The facility network infrastructure (e.g. WLAN) is outside the boundary. Only the AGV-side communication endpoint and the fleet-manager-side interface are modelled."
 ],
 "components": [
  {
   "name": "Wms",
   "usage_name": "wms",
   "description": "External warehouse management system. Sends transport orders and receives completion reports.",
   "ports": [
    {
     "name": "fleetInterface",
     "port_type": "WmsInterfacePort",
     "direction": "inout",
     "items": [
      "TransportOrder",
      "OrderCompletion"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "FleetManager",
   "usage_name": "fleetManager",
   "description": "Central fleet coordination. It aggregates order management and traffic management and exposes one wireless-facing link to the AGVs.",
   "ports": [
    {
     "name": "agvLink",
     "port_type": "FleetLinkPort",
     "direction": "inout",
     "items": [
      "TransportAssignment",
      "RouteReservation",
      "AgvStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "requiredThroughput",
     "type": "Real",
     "value": "120",
     "unit": "pallet movements per hour",
     "source_requirement": "AGV-09"
    }
   ],
   "external": false
  },
  {
   "name": "OrderManager",
   "usage_name": "orderManager",
   "description": "Receives transport orders from the WMS, assigns each to an available AGV based on AGV status, and reports order completion to the WMS.",
   "parent": "FleetManager",
   "ports": [
    {
     "name": "wmsInterface",
     "port_type": "WmsInterfacePort",
     "direction": "inout",
     "items": [
      "TransportOrder",
      "OrderCompletion"
     ]
    },
    {
     "name": "trafficLink",
     "port_type": "RouteCoordinationPort",
     "direction": "inout",
     "items": [
      "RouteRequest",
      "RouteReservation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "TrafficManager",
   "usage_name": "trafficManager",
   "description": "Reserves aisle segments and prevents two AGVs from entering the same aisle segment in opposite directions.",
   "parent": "FleetManager",
   "ports": [
    {
     "name": "orderLink",
     "port_type": "RouteCoordinationPort",
     "direction": "inout",
     "items": [
      "RouteRequest",
      "RouteReservation"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Agv",
   "usage_name": "agv",
   "description": "Autonomous guided vehicle that carries one EUR pallet at a time. It is the composition root for the vehicle-level parts.",
   "ports": [],
   "attributes": [
    {
     "name": "movementsPerHourTarget",
     "type": "Real",
     "unit": "pallet movements per hour",
     "source_requirement": "AGV-09"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "AgvCommUnit",
   "usage_name": "commUnit",
   "description": "Vehicle-side communication endpoint to the fleet manager. It monitors link health and reports link loss.",
   "parent": "Agv",
   "ports": [
    {
     "name": "fleetLink",
     "port_type": "FleetLinkPort",
     "direction": "inout",
     "items": [
      "TransportAssignment",
      "RouteReservation",
      "AgvStatus"
     ]
    },
    {
     "name": "missionLink",
     "port_type": "AgvMissionPort",
     "direction": "inout",
     "items": [
      "TransportAssignment",
      "RouteReservation",
      "AgvStatus"
     ]
    },
    {
     "name": "linkStateOut",
     "port_type": "LinkStatePort",
     "direction": "out",
     "items": [
      "LinkState"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "NavigationUnit",
   "usage_name": "navigationUnit",
   "description": "Natural-feature or sensor-based localisation, path following and docking at pick-up and drop-off locations without guide lines. Executes missions, including charging trips, and commands the drive and load handler.",
   "parent": "Agv",
   "ports": [
    {
     "name": "missionLink",
     "port_type": "AgvMissionPort",
     "direction": "inout",
     "items": [
      "TransportAssignment",
      "RouteReservation",
      "AgvStatus"
     ]
    },
    {
     "name": "motionCmdOut",
     "port_type": "MotionCommandPort",
     "direction": "out",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "liftCmdOut",
     "port_type": "LiftCommandPort",
     "direction": "out",
     "items": [
      "LiftCommand"
     ]
    },
    {
     "name": "chargeRequestIn",
     "port_type": "ChargeRequestPort",
     "direction": "in",
     "items": [
      "ChargeRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "dropOffPositionTolerance",
     "type": "Real",
     "value": "10",
     "unit": "mm",
     "source_requirement": "AGV-10"
    }
   ],
   "external": false
  },
  {
   "name": "LoadHandler",
   "usage_name": "loadHandler",
   "description": "Fork or lift mechanism that lifts and lowers standard EUR pallets and places them precisely.",
   "parent": "Agv",
   "ports": [
    {
     "name": "liftCmdIn",
     "port_type": "LiftCommandPort",
     "direction": "in",
     "items": [
      "LiftCommand"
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
   "name": "DriveUnit",
   "usage_name": "driveUnit",
   "description": "Traction and steering. It enforces the load-dependent speed limit and executes safety stops with priority over motion commands.",
   "parent": "Agv",
   "ports": [
    {
     "name": "motionCmdIn",
     "port_type": "MotionCommandPort",
     "direction": "in",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "safetyStopIn",
     "port_type": "SafetyStopPort",
     "direction": "in",
     "items": [
      "StopCommand"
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
    }
   ],
   "external": false
  },
  {
   "name": "PowerManager",
   "usage_name": "powerManager",
   "description": "Battery and charge management. It monitors battery level and requests a charging trip below the threshold.",
   "parent": "Agv",
   "ports": [
    {
     "name": "chargeRequestOut",
     "port_type": "ChargeRequestPort",
     "direction": "out",
     "items": [
      "ChargeRequest"
     ]
    },
    {
     "name": "chargerPort",
     "port_type": "ChargingPort",
     "direction": "inout",
     "items": [
      "ElectricalEnergy"
     ]
    }
   ],
   "attributes": [
    {
     "name": "chargeTriggerLevel",
     "type": "Real",
     "value": "20",
     "unit": "%",
     "source_requirement": "AGV-05"
    }
   ],
   "external": false
  },
  {
   "name": "SafetyController",
   "usage_name": "safetyController",
   "description": "Detects persons in the direction of travel with its own sensors and commands a stop before contact. It also commands a safe stop when the fleet link is lost and holds it until reconnection.",
   "parent": "Agv",
   "ports": [
    {
     "name": "linkStateIn",
     "port_type": "LinkStatePort",
     "direction": "in",
     "items": [
      "LinkState"
     ]
    },
    {
     "name": "stopOut",
     "port_type": "SafetyStopPort",
     "direction": "out",
     "items": [
      "StopCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "personStopDistance",
     "type": "Real",
     "value": "1",
     "unit": "m",
     "source_requirement": "AGV-07"
    }
   ],
   "external": false
  },
  {
   "name": "ChargingStation",
   "usage_name": "chargingStation",
   "description": "Fixed station that supplies energy to a docked AGV and reports whether it is free.",
   "ports": [
    {
     "name": "agvPort",
     "port_type": "ChargingPort",
     "direction": "inout",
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
  "WmsInterfacePort",
  "FleetLinkPort",
  "RouteCoordinationPort",
  "AgvMissionPort",
  "LinkStatePort",
  "MotionCommandPort",
  "LiftCommandPort",
  "ChargeRequestPort",
  "SafetyStopPort",
  "ChargingPort"
 ],
 "interfaces": [
  "WmsOrderInterface",
  "FleetWirelessInterface",
  "RouteCoordinationInterface",
  "AgvInternalInterface",
  "ChargingInterface"
 ],
 "connections": [
  {
   "name": "wmsToOrderManager",
   "source": "wms.fleetInterface",
   "target": "orderManager.wmsInterface",
   "interface": "WmsOrderInterface",
   "description": "Transport orders in, completion reports out."
  },
  {
   "name": "orderToTraffic",
   "source": "orderManager.trafficLink",
   "target": "trafficManager.orderLink",
   "interface": "RouteCoordinationInterface",
   "description": "Route requests and reservations for assigned orders."
  },
  {
   "name": "fleetToAgv",
   "source": "fleetManager.agvLink",
   "target": "commUnit.fleetLink",
   "interface": "FleetWirelessInterface",
   "description": "Assignments, route reservations and AGV status exchanged over the facility network."
  },
  {
   "name": "commToNavigation",
   "source": "commUnit.missionLink",
   "target": "navigationUnit.missionLink",
   "interface": "AgvInternalInterface",
   "description": "Missions and reservations passed to navigation. Status passed back."
  },
  {
   "name": "commToSafety",
   "source": "commUnit.linkStateOut",
   "target": "safetyController.linkStateIn",
   "interface": "AgvInternalInterface",
   "description": "Link-health signal that triggers a safe stop on communication loss."
  },
  {
   "name": "navigationToDrive",
   "source": "navigationUnit.motionCmdOut",
   "target": "driveUnit.motionCmdIn",
   "interface": "AgvInternalInterface",
   "description": "Velocity and steering commands."
  },
  {
   "name": "navigationToLoadHandler",
   "source": "navigationUnit.liftCmdOut",
   "target": "loadHandler.liftCmdIn",
   "interface": "AgvInternalInterface",
   "description": "Lift and lower commands at pick-up and drop-off."
  },
  {
   "name": "safetyToDrive",
   "source": "safetyController.stopOut",
   "target": "driveUnit.safetyStopIn",
   "interface": "AgvInternalInterface",
   "description": "Safety stop that overrides motion commands."
  },
  {
   "name": "powerToNavigation",
   "source": "powerManager.chargeRequestOut",
   "target": "navigationUnit.chargeRequestIn",
   "interface": "AgvInternalInterface",
   "description": "Request for a charging trip when battery level is below the threshold."
  },
  {
   "name": "agvToCharger",
   "source": "powerManager.chargerPort",
   "target": "chargingStation.agvPort",
   "interface": "ChargingInterface",
   "description": "Energy transfer while docked at the charging station."
  }
 ],
 "allocations": [
  {
   "requirement_id": "AGV-01",
   "components": [
    "orderManager"
   ],
   "rationale": "Order intake and AGV assignment are order-management functions."
  },
  {
   "requirement_id": "AGV-02",
   "components": [
    "navigationUnit"
   ],
   "rationale": "Guide-line-free localisation and path following are navigation functions."
  },
  {
   "requirement_id": "AGV-03",
   "components": [
    "loadHandler"
   ],
   "rationale": "The load handler lifts and lowers pallets and defines the rated load."
  },
  {
   "requirement_id": "AGV-04",
   "components": [
    "trafficManager"
   ],
   "rationale": "Aisle-segment reservation with direction exclusion is a central traffic function."
  },
  {
   "requirement_id": "AGV-05",
   "components": [
    "powerManager",
    "navigationUnit",
    "chargingStation"
   ],
   "rationale": "PowerManager detects the 20 % threshold, NavigationUnit drives to the station, ChargingStation provides the free charging place."
  },
  {
   "requirement_id": "AGV-06",
   "components": [
    "orderManager"
   ],
   "rationale": "Order completion is tracked and reported to the WMS by order management."
  },
  {
   "requirement_id": "AGV-07",
   "components": [
    "safetyController",
    "driveUnit"
   ],
   "rationale": "SafetyController detects persons and issues the stop. DriveUnit executes the stop before contact."
  },
  {
   "requirement_id": "AGV-08",
   "components": [
    "driveUnit"
   ],
   "rationale": "DriveUnit enforces the load-dependent speed limit."
  },
  {
   "requirement_id": "AGV-09",
   "components": [
    "fleetManager",
    "agv"
   ],
   "rationale": "Throughput is an emergent fleet-level property of assignment and vehicle performance."
  },
  {
   "requirement_id": "AGV-10",
   "components": [
    "navigationUnit",
    "loadHandler"
   ],
   "rationale": "Docking pose accuracy (navigation) and lift mechanism placement accuracy (load handler) jointly determine the ±10 mm result."
  },
  {
   "requirement_id": "AGV-11",
   "components": [
    "commUnit",
    "safetyController"
   ],
   "rationale": "AgvCommUnit detects link loss. SafetyController commands and holds the stop until reconnection."
  }
 ],
 "verifications": [
  {
   "name": "orderAssignmentTest",
   "requirement_ids": [
    "AGV-01",
    "AGV-06"
   ],
   "method": "test",
   "description": "Inject WMS orders in a simulated or real fleet. Check that each is assigned to an available AGV and that a completion report reaches the WMS."
  },
  {
   "name": "guidelessNavigationDemo",
   "requirement_ids": [
    "AGV-02"
   ],
   "method": "demonstration",
   "description": "Demonstrate pick-up and drop-off runs on a floor without guide lines."
  },
  {
   "name": "palletLoadTest",
   "requirement_ids": [
    "AGV-03"
   ],
   "method": "test",
   "description": "Lift and lower a EUR pallet loaded to 1,000 kg and check correct operation."
  },
  {
   "name": "opposingTrafficSimulation",
   "requirement_ids": [
    "AGV-04"
   ],
   "method": "analysis",
   "description": "Simulate and test head-on route requests in one aisle segment. Verify that opposing entry is never granted."
  },
  {
   "name": "lowBatteryChargingTest",
   "requirement_ids": [
    "AGV-05"
   ],
   "method": "test",
   "description": "Lower the battery level below 20 % and check that the AGV drives to a free charging station."
  },
  {
   "name": "personStopTest",
   "requirement_ids": [
    "AGV-07"
   ],
   "method": "test",
   "description": "Present a person dummy at 1 m in the direction of travel at maximum speed. Verify the AGV stops before contact."
  },
  {
   "name": "speedLimitTest",
   "requirement_ids": [
    "AGV-08"
   ],
   "method": "test",
   "description": "Measure maximum speed unloaded (≤ 2 m/s) and loaded (≤ 1.2 m/s)."
  },
  {
   "name": "throughputSimulation",
   "requirement_ids": [
    "AGV-09"
   ],
   "method": "analysis",
   "description": "Run a discrete-event simulation of the layout and fleet size, confirm with a site trial, to show at least 120 movements per hour."
  },
  {
   "name": "positioningAccuracyTest",
   "requirement_ids": [
    "AGV-10"
   ],
   "method": "test",
   "description": "Measure pallet pose at drop-off over repeated runs and check it is within ±10 mm."
  },
  {
   "name": "commLossTest",
   "requirement_ids": [
    "AGV-11"
   ],
   "method": "test",
   "description": "Interrupt the fleet link during motion. Verify the AGV stops safely, remains stopped, and resumes only after reconnection."
  }
 ],
 "assumptions": [
  "A single AGV carries one pallet per transport order, and one pallet movement equals one transport order (basis for AGV-09).",
  "The fleet manager is a central, stationary software system. It communicates with AGVs over a wireless facility network that is outside the boundary.",
  "The fleet manager's order manager and traffic manager are separate logical parts. The agv-facing link is exposed on FleetManager and relayed internally to the children.",
  "'Available AGV' means an AGV that is not executing an order, not charging and not in a stopped or fault state. 'Free charging station' means one not occupied or reserved by another AGV.",
  "The assignment strategy (e.g. nearest available AGV) is not specified. It is a design choice that must satisfy AGV-09.",
  "The AGV navigates using on-board sensing and a stored map (natural-feature or similar localisation). The technology is not fixed.",
  "Person detection and the safety stop are done on-board by a dedicated SafetyController, independent of the fleet manager. This is also required by AGV-11.",
  "A safe stop on communication loss means controlled braking, with the load kept lowered or secured, and a hold until the link is restored.",
  "The 1 m person detection distance is the detection range at which a stop must be initiated. The stopping distance at maximum speed must fit within it, which is to be shown in the safety analysis.",
  "The AGV decides when to charge on its own (battery level below 20 %), then informs the fleet manager through AgvStatus. The fleet manager does not command charging.",
  "The loaded speed limit applies whenever a pallet is on the forks. The DriveUnit receives the loaded or unloaded state from the load handler, which is not modelled as a separate connection.",
  "AGV-09 is allocated to fleetManager and agv jointly, since throughput is an emergent fleet-level property. The number of AGVs is determined by simulation.",
  "AGV-10 is split between navigation and load handling, with no separate error budget. The allocation of the ±10 mm budget is to be refined.",
  "Pallet type recognition and pallet-presence sensing are assumed to be part of LoadHandler and NavigationUnit and are not modelled as separate parts.",
  "Item definitions (TransportOrder, OrderCompletion, TransportAssignment, RouteRequest, RouteReservation, AgvStatus, LinkState, MotionCommand, LiftCommand, StopCommand, ChargeRequest, ElectricalEnergy) are to be defined in the SysML model with attributes left open.",
  "The WMS is a single external system whose interface protocol is not specified.",
  "[consistency] component orderManager has unknown parent FleetManager",
  "[consistency] component trafficManager has unknown parent FleetManager",
  "[consistency] component commUnit has unknown parent Agv",
  "[consistency] component navigationUnit has unknown parent Agv",
  "[consistency] component loadHandler has unknown parent Agv",
  "[consistency] component driveUnit has unknown parent Agv",
  "[consistency] component powerManager has unknown parent Agv",
  "[consistency] component safetyController has unknown parent Agv"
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

