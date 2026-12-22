```json
{
  "system_name": "AgvFleetSystem",
  "description": "The AgvFleetSystem is an automated guided vehicle fleet that moves standard EUR pallets within a warehouse. A FleetManager receives transport orders from the external Warehouse Management System (WMS), assigns each order to an available AGV, prevents opposing traffic in aisle segments, and reports order completion back to the WMS. Each AgvVehicle navigates without guide lines, lifts and lowers pallets of up to 1,000 kg, respects speed limits, positions pallets with ±10 mm accuracy, and charges itself when its battery falls below 20 %. Each vehicle also stops before contact when a person is detected within 1 m in its direction of travel, and stops safely while waiting when communication with the FleetManager is lost. The WMS and charging stations are external to the system boundary.",
  "boundary": [
    "Inside: FleetManager, AgvVehicle and its sub-units (VehicleController, NavigationUnit, LiftUnit, BatteryManager, PersonDetectionSafety), including their software and onboard sensors and actuators",
    "Outside: Warehouse Management System (WMS) that issues transport orders and receives completion reports",
    "Outside: ChargingStation infrastructure, facility floor plan, aisle layout and physical pallets/racking",
    "Outside: Warehouse personnel, whose presence is sensed but not modelled as a system actor"
  ],
  "components": [
    {
      "name": "AgvFleetSystem",
      "usage_name": "agvFleetSystem",
      "description": "Root system of interest comprising the fleet manager and the AGV vehicles.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FleetManager",
      "usage_name": "fleetManager",
      "description": "Central coordinator that accepts transport orders from the WMS, assigns them to available AGVs, enforces opposing-direction aisle exclusion, tracks fleet throughput and reports order completion to the WMS.",
      "parent": "agvFleetSystem",
      "ports": [
        {
          "name": "wmsPort",
          "port_type": "WmsOrderPort",
          "direction": "inout",
          "items": ["TransportOrder", "OrderCompletionReport"]
        },
        {
          "name": "vehiclePort",
          "port_type": "FleetVehiclePort",
          "direction": "inout",
          "items": ["MissionAssignment", "VehicleStatus"]
        }
      ],
      "attributes": [
        {
          "name": "requiredThroughput",
          "type": "Real",
          "value": 120,
          "unit": "pallet movements per hour",
          "source_requirement": "AGV-09"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AgvVehicle",
      "usage_name": "agvVehicle",
      "description": "A single automated guided vehicle composed of control, navigation, lifting, battery and safety sub-units.",
      "parent": "agvFleetSystem",
      "ports": [],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "VehicleController",
      "usage_name": "vehicleController",
      "description": "Onboard controller that executes missions from the FleetManager, coordinates sub-units, and performs a safe stop and wait when communication is lost.",
      "parent": "agvVehicle",
      "ports": [
        {
          "name": "fleetPort",
          "port_type": "FleetVehiclePort",
          "direction": "inout",
          "items": ["MissionAssignment", "VehicleStatus"]
        },
        {
          "name": "motionPort",
          "port_type": "MotionCommandPort",
          "direction": "inout",
          "items": ["MotionCommand"]
        },
        {
          "name": "liftPort",
          "port_type": "LiftCommandPort",
          "direction": "inout",
          "items": ["LiftCommand"]
        },
        {
          "name": "batteryPort",
          "port_type": "BatteryStatusPort",
          "direction": "in",
          "items": ["BatteryStatus"]
        },
        {
          "name": "safetyPort",
          "port_type": "SafetyStatusPort",
          "direction": "in",
          "items": ["SafetyStatus"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NavigationUnit",
      "usage_name": "navigationUnit",
      "description": "Guideline-free navigation and drive control, including speed limiting by load state and drop-off positioning.",
      "parent": "agvVehicle",
      "ports": [
        {
          "name": "motionPort",
          "port_type": "MotionCommandPort",
          "direction": "inout",
          "items": ["MotionCommand"]
        }
      ],
      "attributes": [
        {
          "name": "maxSpeedUnloaded",
          "type": "Real",
          "value": 2,
          "unit": "m/s",
          "source_requirement": "AGV-08"
        },
        {
          "name": "maxSpeedLoaded",
          "type": "Real",
          "value": 1.2,
          "unit": "m/s",
          "source_requirement": "AGV-08"
        },
        {
          "name": "dropOffPositionAccuracy",
          "type": "Real",
          "value": 10,
          "unit": "mm",
          "source_requirement": "AGV-10"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LiftUnit",
      "usage_name": "liftUnit",
      "description": "Mechanism that lifts and lowers standard EUR pallets up to the rated load.",
      "parent": "agvVehicle",
      "ports": [
        {
          "name": "liftPort",
          "port_type": "LiftCommandPort",
          "direction": "inout",
          "items": ["LiftCommand"]
        }
      ],
      "attributes": [
        {
          "name": "ratedLoad",
          "type": "Real",
          "value": 1000,
          "unit": "kg",
          "source_requirement": "AGV-03"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryManager",
      "usage_name": "batteryManager",
      "description": "Monitors battery state, triggers charging when the level falls below threshold, and requests a free charging station.",
      "parent": "agvVehicle",
      "ports": [
        {
          "name": "batteryPort",
          "port_type": "BatteryStatusPort",
          "direction": "out",
          "items": ["BatteryStatus"]
        },
        {
          "name": "chargingPort",
          "port_type": "ChargingPort",
          "direction": "inout",
          "items": ["ChargingRequest"]
        }
      ],
      "attributes": [
        {
          "name": "chargeThreshold",
          "type": "Real",
          "value": 20,
          "unit": "%",
          "source_requirement": "AGV-05"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PersonDetectionSafety",
      "usage_name": "personDetectionSafety",
      "description": "Safety function that detects persons in the direction of travel and commands a stop before contact.",
      "parent": "agvVehicle",
      "ports": [
        {
          "name": "safetyPort",
          "port_type": "SafetyStatusPort",
          "direction": "out",
          "items": ["SafetyStatus"]
        }
      ],
      "attributes": [
        {
          "name": "personDetectionDistance",
          "type": "Real",
          "value": 1,
          "unit": "m",
          "source_requirement": "AGV-07"
        }
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ChargingStation",
      "usage_name": "chargingStation",
      "description": "Facility charging infrastructure that the AGVs dock with when their battery is low. Its availability is tracked for dispatching.",
      "parent": null,
      "ports": [
        {
          "name": "chargingPort",
          "port_type": "ChargingPort",
          "direction": "inout",
          "items": ["ChargingRequest"]
        }
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "WarehouseManagementSystem",
      "usage_name": "wms",
      "description": "External warehouse management system that issues transport orders and receives completion reports.",
      "parent": null,
      "ports": [
        {
          "name": "wmsOrderPort",
          "port_type": "WmsOrderPort",
          "direction": "inout",
          "items": ["TransportOrder", "OrderCompletionReport"]
        }
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "WmsOrderPort",
    "FleetVehiclePort",
    "MotionCommandPort",
    "LiftCommandPort",
    "BatteryStatusPort",
    "ChargingPort",
    "SafetyStatusPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "wmsToFleetManager",
      "source": "wms.wmsOrderPort",
      "target": "fleetManager.wmsPort",
      "interface": null,
      "description": "Transport orders flow from the WMS to the FleetManager; order completion reports flow back."
    },
    {
      "name": "fleetManagerToVehicle",
      "source": "fleetManager.vehiclePort",
      "target": "vehicleController.fleetPort",
      "interface": null,
      "description": "Mission assignments are sent to each AGV and vehicle status is returned to the FleetManager. Loss of this link triggers the safe stop."
    },
    {
      "name": "controllerToNavigation",
      "source": "vehicleController.motionPort",
      "target": "navigationUnit.motionPort",
      "interface": null,
      "description": "Motion commands from the VehicleController to the NavigationUnit."
    },
    {
      "name": "controllerToLift",
      "source": "vehicleController.liftPort",
      "target": "liftUnit.liftPort",
      "interface": null,
      "description": "Lift and lower commands from the VehicleController to the LiftUnit."
    },
    {
      "name": "batteryToController",
      "source": "batteryManager.batteryPort",
      "target": "vehicleController.batteryPort",
      "interface": null,
      "description": "Battery state reported to the VehicleController."
    },
    {
      "name": "safetyToController",
      "source": "personDetectionSafety.safetyPort",
      "target": "vehicleController.safetyPort",
      "interface": null,
      "description": "Person detection status reported to the VehicleController, which issues the stop command."
    },
    {
      "name": "batteryToChargingStation",
      "source": "batteryManager.chargingPort",
      "target": "chargingStation.chargingPort",
      "interface": null,
      "description": "Charging request and docking coordination between the BatteryManager and a free charging station."
    }
  ],
  "allocations": [
    {
      "requirement_id": "AGV-01",
      "components": ["fleetManager"],
      "rationale": "Receiving WMS orders and assigning them to available AGVs is fleet-level coordination."
    },
    {
      "requirement_id": "AGV-02",
      "components": ["navigationUnit"],
      "rationale": "Guideline-free navigation to pick-up and drop-off points is the responsibility of the NavigationUnit."
    },
    {
      "requirement_id": "AGV-03",
      "components": ["liftUnit"],
      "rationale": "Lifting and lowering EUR pallets up to 1,000 kg is performed by the LiftUnit."
    },
    {
      "requirement_id": "AGV-04",
      "components": ["fleetManager"],
      "rationale": "Opposing-direction aisle segment exclusion requires a fleet-wide view of reservations."
    },
    {
      "requirement_id": "AGV-05",
      "components": ["batteryManager"],
      "rationale": "The BatteryManager monitors the 20 % threshold and triggers the drive to a free charging station."
    },
    {
      "requirement_id": "AGV-06",
      "components": ["fleetManager"],
      "rationale": "Order completion is tracked and reported to the WMS by the FleetManager."
    },
    {
      "requirement_id": "AGV-07",
      "components": ["personDetectionSafety"],
      "rationale": "Person detection within 1 m and the resulting stop are the function of the PersonDetectionSafety unit."
    },
    {
      "requirement_id": "AGV-08",
      "components": ["navigationUnit"],
      "rationale": "Speed limits for unloaded and loaded travel are enforced by drive control in the NavigationUnit."
    },
    {
      "requirement_id": "AGV-09",
      "components": ["fleetManager"],
      "rationale": "Fleet throughput depends on the dispatching and coordination performed by the FleetManager across all vehicles."
    },
    {
      "requirement_id": "AGV-10",
      "components": ["navigationUnit"],
      "rationale": "Drop-off positioning accuracy is achieved through the NavigationUnit's motion control."
    },
    {
      "requirement_id": "AGV-11",
      "components": ["vehicleController"],
      "rationale": "The VehicleController monitors the FleetManager link and commands the safe stop and wait on communication loss."
    }
  ],
  "verifications": [
    {
      "name": "transportOrderAssignmentTest",
      "requirement_ids": ["AGV-01"],
      "method": "test",
      "description": "Inject WMS transport orders with varying numbers of available AGVs and verify each order is assigned to exactly one available AGV."
    },
    {
      "name": "guidelineFreeNavigationDemo",
      "requirement_ids": ["AGV-02"],
      "method": "demonstration",
      "description": "Run AGVs between pick-up and drop-off points on a floor with no guide lines and confirm successful arrival at each location."
    },
    {
      "name": "liftLoadRatingTest",
      "requirement_ids": ["AGV-03"],
      "method": "test",
      "description": "Lift and lower standard EUR pallets at the rated load of 1,000 kg and verify successful operation without fault."
    },
    {
      "name": "aisleOpposingDirectionAnalysis",
      "requirement_ids": ["AGV-04"],
      "method": "analysis",
      "description": "Analyse the reservation logic of the FleetManager to show that no two AGVs can be granted opposing directions in the same aisle segment, and verify by simulation."
    },
    {
      "name": "lowBatteryChargingTest",
      "requirement_ids": ["AGV-05"],
      "method": "test",
      "description": "Drain battery below 20 % and verify the AGV drives to an available charging station without being assigned new orders."
    },
    {
      "name": "orderCompletionReportTest",
      "requirement_ids": ["AGV-06"],
      "method": "test",
      "description": "Complete transport orders and verify a completion report is received by the WMS for each order."
    },
    {
      "name": "personDetectionStopTest",
      "requirement_ids": ["AGV-07"],
      "method": "test",
      "description": "Place a person target at distances around 1 m in the direction of travel and verify the AGV stops before contact in each case."
    },
    {
      "name": "speedLimitMeasurement",
      "requirement_ids": ["AGV-08"],
      "method": "test",
      "description": "Measure maximum speed when unloaded and loaded and verify the limits of 2 m/s and 1.2 m/s respectively are not exceeded."
    },
    {
      "name": "throughputSimulation",
      "requirement_ids": ["AGV-09"],
      "method": "analysis",
      "description": "Simulate the fleet under peak load and verify throughput of at least 120 pallet movements per hour."
    },
    {
      "name": "dropOffAccuracyMeasurement",
      "requirement_ids": ["AGV-10"],
      "method": "test",
      "description": "Measure pallet position at drop-off locations over repeated cycles and verify all results are within ±10 mm."
    },
    {
      "name": "commsLossSafeStopTest",
      "requirement_ids": ["AGV-11"],
      "method": "test",
      "description": "Disconnect the AGV from the FleetManager during motion and verify it stops safely and waits until the connection is restored."
    }
  ],
  "assumptions": [
    "The fleet size (number of AgvVehicle instances) is not specified and is modelled as 1..*.",
    "Charging stations are external infrastructure; their availability is assumed to be tracked by the FleetManager or reported to the BatteryManager.",
    "The WMS interface protocol, message format and transport are not specified and are modelled abstractly as WmsOrderPort items.",
    "The communication-loss detection timeout is not specified; the VehicleController is assumed to detect loss via a heartbeat or equivalent mechanism.",
    "Navigation uses a facility map and onboard localisation, which is an implementation choice not stated in the requirements.",
    "Standard EUR pallets are assumed to be the 1200 x 800 mm pallet footprint; pallet dimensions are not otherwise constrained.",
    "Person detection is assumed to be performed by onboard sensors on the vehicle; sensor technology is not specified.",
    "The maximum speed limits apply to the AgvVehicle drive; the 2 m/s and 1.2 m/s values are modelled as NavigationUnit attributes.",
    "Aisle segment reservations are assumed to be managed centrally by the FleetManager rather than through peer-to-peer vehicle negotiation.",
    "The safe stop on communication loss is assumed to be a controlled deceleration to standstill followed by holding position until reconnection.",
    "Pallet positioning accuracy at drop-off is assumed to be achieved by the NavigationUnit and not by a separate fine-positioning mechanism.",
    "The LiftUnit is assumed to be a single lift mechanism per AGV handling one pallet at a time."
  ]
}
```