```json
{
  "system_name": "AgvPalletTransportSystem",
  "description": "The AGV pallet transport system automates intralogistics transport of standard EUR pallets within a warehouse. A central FleetManager receives transport orders from an external Warehouse Management System (WMS), assigns each order to an available AGV, prevents opposing-direction entry into the same aisle segment, and reports order completion back to the WMS. Each AGV is a driverless vehicle that navigates without guide lines, lifts and positions pallets of up to 1,000 kg, limits its speed according to load state, stops for detected persons, returns to a charging station when its battery is low, and stops safely when communication with the FleetManager is lost. The onboard functions are decomposed into navigation, lifting, drive control, person detection, safety monitoring, battery management and communication link components.",
  "boundary": [
    "Inside: FleetManager, CommunicationLink, NavigationUnit, LiftingUnit, DriveUnit, PersonDetectionSensor, SafetyMonitor, BatteryManager",
    "Outside: WarehouseManagementSystem (external source of transport orders and recipient of completion reports)",
    "Outside: physical charging stations, warehouse floor and aisle layout, pallets and their contents, and human personnel (external actors that interact with the system but are not designed here)"
  ],
  "components": [
    {
      "name": "FleetManager",
      "usage_name": "fleetManager",
      "description": "Central fleet controller that receives transport orders from the WMS, assigns them to available AGVs, enforces aisle-segment direction exclusion, monitors pallet movement throughput, and reports order completion to the WMS.",
      "parent": null,
      "ports": [
        {"name": "wmsPort", "port_type": "WmsPort", "direction": "inout", "items": ["TransportOrder", "CompletionReport"]},
        {"name": "agvLinkPort", "port_type": "AgvLinkPort", "direction": "inout", "items": ["TaskAssignment", "AgvStatus"]}
      ],
      "attributes": [
        {"name": "minPalletMovementsPerHour", "type": "Real", "value": 120, "unit": "pallet movements per hour", "source_requirement": "AGV-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "WarehouseManagementSystem",
      "usage_name": "warehouseManagementSystem",
      "description": "External warehouse management system that issues transport orders to the fleet and receives order completion reports.",
      "parent": null,
      "ports": [
        {"name": "fleetPort", "port_type": "WmsPort", "direction": "inout", "items": ["TransportOrder", "CompletionReport"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CommunicationLink",
      "usage_name": "communicationLink",
      "description": "Onboard wireless link between an AGV and the FleetManager. Detects loss of communication and signals the SafetyMonitor.",
      "parent": null,
      "ports": [
        {"name": "fleetLinkPort", "port_type": "AgvLinkPort", "direction": "inout", "items": ["TaskAssignment", "AgvStatus"]},
        {"name": "linkLossPort", "port_type": "LinkStatusPort", "direction": "out", "items": ["LinkStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "NavigationUnit",
      "usage_name": "navigationUnit",
      "description": "Guide-line-free navigation and localisation. Plans and follows routes to pick-up and drop-off locations and provides the pose needed for pallet positioning.",
      "parent": null,
      "ports": [
        {"name": "taskPort", "port_type": "AgvLinkPort", "direction": "in", "items": ["TaskAssignment"]},
        {"name": "driveCommandPort", "port_type": "DriveCommandPort", "direction": "out", "items": ["MotionCommand"]},
        {"name": "poseOutPort", "port_type": "PoseReportPort", "direction": "out", "items": ["VehiclePose"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LiftingUnit",
      "usage_name": "liftingUnit",
      "description": "Fork or lifting mechanism that lifts and lowers standard EUR pallets up to 1,000 kg and positions them at drop-off locations.",
      "parent": null,
      "ports": [
        {"name": "liftCommandPort", "port_type": "LiftCommandPort", "direction": "in", "items": ["LiftCommand"]},
        {"name": "loadStatusPort", "port_type": "LoadStatusPort", "direction": "out", "items": ["LoadState"]}
      ],
      "attributes": [
        {"name": "maxLoadCapacity", "type": "Real", "value": 1000, "unit": "kg", "source_requirement": "AGV-03"},
        {"name": "palletPositioningAccuracy", "type": "Real", "value": 10, "unit": "mm", "source_requirement": "AGV-10"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriveUnit",
      "usage_name": "driveUnit",
      "description": "Traction and steering drive. Executes motion commands while limiting speed to 2 m/s when unloaded and 1.2 m/s when loaded.",
      "parent": null,
      "ports": [
        {"name": "driveCommandPort", "port_type": "DriveCommandPort", "direction": "in", "items": ["MotionCommand"]},
        {"name": "loadStatusPort", "port_type": "LoadStatusPort", "direction": "in", "items": ["LoadState"]},
        {"name": "stopPort", "port_type": "StopPort", "direction": "in", "items": ["StopCommand"]}
      ],
      "attributes": [
        {"name": "maxSpeedUnloaded", "type": "Real", "value": 2, "unit": "m/s", "source_requirement": "AGV-08"},
        {"name": "maxSpeedLoaded", "type": "Real", "value": 1.2, "unit": "m/s", "source_requirement": "AGV-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PersonDetectionSensor",
      "usage_name": "personDetectionSensor",
      "description": "Forward-facing sensing that detects persons in the direction of travel within 1 m.",
      "parent": null,
      "ports": [
        {"name": "detectionPort", "port_type": "DetectionPort", "direction": "out", "items": ["PersonDetection"]}
      ],
      "attributes": [
        {"name": "detectionDistance", "type": "Real", "value": 1, "unit": "m", "source_requirement": "AGV-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyMonitor",
      "usage_name": "safetyMonitor",
      "description": "Independent safety function that commands an immediate stop when a person is detected ahead or when communication with the FleetManager is lost.",
      "parent": null,
      "ports": [
        {"name": "detectionPort", "port_type": "DetectionPort", "direction": "in", "items": ["PersonDetection"]},
        {"name": "linkLossPort", "port_type": "LinkStatusPort", "direction": "in", "items": ["LinkStatus"]},
        {"name": "stopPort", "port_type": "StopPort", "direction": "out", "items": ["StopCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryManager",
      "usage_name": "batteryManager",
      "description": "Monitors battery state of charge and requests a drive to a free charging station when the level falls below 20 %.",
      "parent": null,
      "ports": [
        {"name": "taskPort", "port_type": "AgvLinkPort", "direction": "out", "items": ["TaskAssignment"]},
        {"name": "chargingPort", "port_type": "ChargingPort", "direction": "out", "items": ["ChargingRequest"]}
      ],
      "attributes": [
        {"name": "batteryLevelThreshold", "type": "Real", "value": 20, "unit": "%", "source_requirement": "AGV-05"}
      ],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": [
    "WmsPort",
    "AgvLinkPort",
    "LinkStatusPort",
    "DriveCommandPort",
    "PoseReportPort",
    "LiftCommandPort",
    "LoadStatusPort",
    "StopPort",
    "DetectionPort",
    "ChargingPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "wmsToFleet",
      "source": "warehouseManagementSystem.fleetPort",
      "target": "fleetManager.wmsPort",
      "interface": null,
      "description": "Transport orders from the WMS and completion reports back to the WMS (AGV-01, AGV-06)."
    },
    {
      "name": "fleetToCommLink",
      "source": "fleetManager.agvLinkPort",
      "target": "communicationLink.fleetLinkPort",
      "interface": null,
      "description": "Wireless task assignment and status exchange between FleetManager and each AGV (AGV-01, AGV-11)."
    },
    {
      "name": "linkLossToSafety",
      "source": "communicationLink.linkLossPort",
      "target": "safetyMonitor.linkLossPort",
      "interface": null,
      "description": "Communication loss indication triggering a safe stop (AGV-11)."
    },
    {
      "name": "taskToNavigation",
      "source": "communicationLink.fleetLinkPort",
      "target": "navigationUnit.taskPort",
      "interface": null,
      "description": "Pick-up and drop-off targets passed to navigation (AGV-02)."
    },
    {
      "name": "motionCommandToDrive",
      "source": "navigationUnit.driveCommandPort",
      "target": "driveUnit.driveCommandPort",
      "interface": null,
      "description": "Motion commands executed under speed limits (AGV-02, AGV-08)."
    },
    {
      "name": "stopToDrive",
      "source": "safetyMonitor.stopPort",
      "target": "driveUnit.stopPort",
      "interface": null,
      "description": "Immediate stop command to the drive (AGV-07, AGV-11)."
    },
    {
      "name": "personDetectionToSafety",
      "source": "personDetectionSensor.detectionPort",
      "target": "safetyMonitor.detectionPort",
      "interface": null,
      "description": "Person detection within 1 m in direction of travel (AGV-07)."
    },
    {
      "name": "loadStatusToDrive",
      "source": "liftingUnit.loadStatusPort",
      "target": "driveUnit.loadStatusPort",
      "interface": null,
      "description": "Loaded or unloaded state used for speed selection (AGV-08)."
    },
    {
      "name": "poseToLifting",
      "source": "navigationUnit.poseOutPort",
      "target": "liftingUnit.liftCommandPort",
      "interface": null,
      "description": "Pose information used for pallet positioning at drop-off (AGV-10)."
    },
    {
      "name": "batteryTaskToComm",
      "source": "batteryManager.taskPort",
      "target": "communicationLink.fleetLinkPort",
      "interface": null,
      "description": "Charging-station drive request routed via the FleetManager (AGV-05)."
    }
  ],
  "allocations": [
    {
      "requirement_id": "AGV-01",
      "components": ["fleetManager", "communicationLink"],
      "rationale": "FleetManager receives WMS orders and assigns them to AGVs; CommunicationLink carries the assignment to the AGV."
    },
    {
      "requirement_id": "AGV-02",
      "components": ["navigationUnit"],
      "rationale": "Guide-line-free navigation to pick-up and drop-off locations is the function of the NavigationUnit."
    },
    {
      "requirement_id": "AGV-03",
      "components": ["liftingUnit"],
      "rationale": "Lifting and lowering of EUR pallets up to 1,000 kg is performed by the LiftingUnit."
    },
    {
      "requirement_id": "AGV-04",
      "components": ["fleetManager"],
      "rationale": "Aisle-segment occupancy and direction exclusion is a centralised fleet-level decision."
    },
    {
      "requirement_id": "AGV-05",
      "components": ["batteryManager"],
      "rationale": "Battery level monitoring and the charging-station request below 20 % belong to the BatteryManager."
    },
    {
      "requirement_id": "AGV-06",
      "components": ["fleetManager"],
      "rationale": "The FleetManager tracks order status and reports completion to the WMS."
    },
    {
      "requirement_id": "AGV-07",
      "components": ["personDetectionSensor", "safetyMonitor"],
      "rationale": "The sensor detects persons within 1 m ahead; the SafetyMonitor commands the stop before contact."
    },
    {
      "requirement_id": "AGV-08",
      "components": ["driveUnit"],
      "rationale": "The DriveUnit enforces the unloaded and loaded maximum speeds based on load state."
    },
    {
      "requirement_id": "AGV-09",
      "components": ["fleetManager"],
      "rationale": "Fleet-level throughput of pallet movements is achieved through assignment and scheduling by the FleetManager. Fleet capacity is an emergent property of all AGVs together."
    },
    {
      "requirement_id": "AGV-10",
      "components": ["liftingUnit", "navigationUnit"],
      "rationale": "Positioning accuracy of the pallet at drop-off is shared between precise navigation (pose) and the lifting mechanism (final placement)."
    },
    {
      "requirement_id": "AGV-11",
      "components": ["communicationLink", "safetyMonitor"],
      "rationale": "The CommunicationLink detects communication loss; the SafetyMonitor brings the AGV to a safe stop and holds until reconnection."
    }
  ],
  "verifications": [
    {
      "name": "transportOrderAssignmentTest",
      "requirement_ids": ["AGV-01"],
      "method": "test",
      "description": "Inject transport orders from a simulated WMS and verify each is assigned to exactly one available AGV."
    },
    {
      "name": "guideLessNavigationDemo",
      "requirement_ids": ["AGV-02"],
      "method": "demonstration",
      "description": "Run an AGV between pick-up and drop-off locations on a floor with no guide lines and verify arrival at target."
    },
    {
      "name": "liftCapacityTest",
      "requirement_ids": ["AGV-03"],
      "method": "test",
      "description": "Lift and lower a standard EUR pallet loaded to 1,000 kg and verify successful operation."
    },
    {
      "name": "aisleDirectionExclusionAnalysis",
      "requirement_ids": ["AGV-04"],
      "method": "analysis",
      "description": "Analyse the FleetManager aisle reservation logic and run simulations of opposing-direction requests to show no concurrent opposing occupancy."
    },
    {
      "name": "lowBatteryChargingTest",
      "requirement_ids": ["AGV-05"],
      "method": "test",
      "description": "Drain battery below 20 % and verify the AGV drives to a free charging station."
    },
    {
      "name": "completionReportingTest",
      "requirement_ids": ["AGV-06"],
      "method": "test",
      "description": "Complete transport orders and verify a completion report reaches the WMS for each."
    },
    {
      "name": "personStopDemonstration",
      "requirement_ids": ["AGV-07"],
      "method": "demonstration",
      "description": "Place a test person within 1 m in the direction of travel and verify the AGV stops before contact."
    },
    {
      "name": "speedLimitTest",
      "requirement_ids": ["AGV-08"],
      "method": "test",
      "description": "Measure maximum speed unloaded (<= 2 m/s) and loaded (<= 1.2 m/s)."
    },
    {
      "name": "fleetThroughputTest",
      "requirement_ids": ["AGV-09"],
      "method": "test",
      "description": "Run a representative workload for one hour and verify at least 120 pallet movements are completed."
    },
    {
      "name": "palletPositioningAccuracyTest",
      "requirement_ids": ["AGV-10"],
      "method": "test",
      "description": "Place pallets at drop-off locations and measure positional error, verifying it is within ±10 mm."
    },
    {
      "name": "commLossSafeStopTest",
      "requirement_ids": ["AGV-11"],
      "method": "test",
      "description": "Interrupt communication during motion and verify the AGV stops safely and waits until reconnection."
    }
  ],
  "assumptions": [
    "The WMS communicates with the FleetManager over a defined interface outside this system; message formats are not specified.",
    "Communication between AGVs and the FleetManager is wireless; the protocol, bandwidth and loss-detection timeout are not specified.",
    "The number of AGVs in the fleet is not specified; onboard components are assumed to be replicated per AGV without a fixed multiplicity.",
    "Aisle segments and their occupancy are managed centrally by the FleetManager; the aisle layout is external.",
    "Charging stations are physical external infrastructure; their count and allocation policy are managed by the FleetManager or BatteryManager.",
    "The 20 % battery threshold is a trigger for seeking a charging station and does not define a minimum charge per charge cycle.",
    "The person detection sensor is assumed to cover the direction of travel; sensor technology and field-of-view are not specified.",
    "Speed limits are enforced in the DriveUnit based on the loaded state reported by the LiftingUnit.",
    "Positioning accuracy at drop-off is assumed to be achieved jointly by navigation pose estimation and lifting-mechanism placement.",
    "Safe stop behaviour on communication loss is assumed to be a controlled deceleration followed by holding until reconnection; the timeout value is not specified.",
    "Pallet movement throughput is assumed to be a fleet-level metric measured over one hour under representative load.",
    "Transport order, completion report, and status items are assumed to be logical data items; their fields are not defined in the requirements."
  ]
}
```