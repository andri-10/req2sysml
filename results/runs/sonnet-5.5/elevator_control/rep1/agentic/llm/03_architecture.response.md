```json
{
  "system_name": "ElevatorGroupSystem",
  "description": "A logical architecture for a multi-car passenger elevator installation. A GroupController receives hall calls and the building fire signal, and assigns each hall call to the car with the shortest estimated arrival time. Each ElevatorCar has a CarController that sequences car calls, supervises overload and executes fire recall. The car also has a DoorOperator with obstruction detection, a DriveUnit that controls motion and levelling, a LoadWeighingDevice, an independent SafetyGear with overspeed governor, a CarOperatingPanel and an emergency Intercom to the 24-hour service centre. Only components that a requirement needs are included. The whole installation is subject to EN 81-20.",
  "boundary": [
    "Inside: ElevatorSystem root, GroupController, HallCallStation, ElevatorCar (1..* instances) with CarController, DoorOperator, DriveUnit, LoadWeighingDevice, SafetyGear, CarOperatingPanel and Intercom.",
    "Outside (external actors): Passenger, FireAlarmPanel (source of the building fire signal), ServiceCentre (24-hour remote service centre).",
    "Outside: building structure, hoistway, electrical supply, and the building fire detection system and its wiring."
  ],
  "components": [
    {
      "name": "ElevatorSystem", "usage_name": "elevatorSystem",
      "description": "Root of the installation. Carries installation-level compliance with EN 81-20.",
      "parent": null, "ports": [],
      "attributes": [
        {"name": "applicableStandard", "type": "String", "value": "EN 81-20", "unit": null, "source_requirement": "EL-2.5"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "GroupController", "usage_name": "groupController",
      "description": "Assigns each hall call to the car with the shortest estimated arrival time, and broadcasts the fire recall command to all cars. Its dispatch policy is dimensioned to meet the peak-traffic waiting time target.",
      "parent": "ElevatorSystem",
      "ports": [
        {"name": "hallCallIn", "port_type": "HallCallPort", "direction": "in", "items": ["HallCall"]},
        {"name": "fireIn", "port_type": "FireSignalPort", "direction": "in", "items": ["FireSignal"]},
        {"name": "dispatchOut", "port_type": "DispatchPort", "direction": "inout", "items": ["CarAssignment", "FireRecallCommand", "CarStatus"]}
      ],
      "attributes": [
        {"name": "maxAverageHallWaitPeak", "type": "Real", "value": "30", "unit": "s", "source_requirement": "EL-2.1"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "HallCallStation", "usage_name": "hallCallStation",
      "description": "Hall call buttons at the landings, which register passenger hall calls.",
      "parent": "ElevatorSystem",
      "ports": [
        {"name": "callOut", "port_type": "HallCallPort", "direction": "out", "items": ["HallCall"]}
      ],
      "attributes": [],
      "multiplicity": "1..*", "external": false
    },
    {
      "name": "ElevatorCar", "usage_name": "elevatorCar",
      "description": "One elevator car with its on-board control, door, drive, load sensing, safety, panel and intercom equipment.",
      "parent": "ElevatorSystem", "ports": [],
      "attributes": [],
      "multiplicity": "1..*", "external": false
    },
    {
      "name": "CarController", "usage_name": "carController",
      "description": "Per-car supervisory controller. It sequences registered car calls and assigned hall calls so that the current direction is served before reversing. It inhibits departure and requests overload indication when the load exceeds the threshold, and executes the fire recall (travel to ground floor, park with doors open).",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "dispatchIn", "port_type": "DispatchPort", "direction": "inout", "items": ["CarAssignment", "FireRecallCommand", "CarStatus"]},
        {"name": "panelIn", "port_type": "PanelPort", "direction": "inout", "items": ["CarCall", "OverloadIndication"]},
        {"name": "loadIn", "port_type": "LoadPort", "direction": "in", "items": ["LoadMeasurement"]},
        {"name": "doorCmd", "port_type": "DoorPort", "direction": "inout", "items": ["DoorCommand", "DoorStatus"]},
        {"name": "driveCmd", "port_type": "DrivePort", "direction": "inout", "items": ["MotionCommand", "PositionFeedback"]},
        {"name": "safetyIn", "port_type": "SafetyStatusPort", "direction": "in", "items": ["SafetyGearStatus"]}
      ],
      "attributes": [
        {"name": "overloadThreshold", "type": "Real", "value": "110", "unit": "% of rated load", "source_requirement": "EL-1.4"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "DoorOperator", "usage_name": "doorOperator",
      "description": "Opens and closes the car and landing doors. It detects obstructions while closing and reopens the doors.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "ctrl", "port_type": "DoorPort", "direction": "inout", "items": ["DoorCommand", "DoorStatus"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "DriveUnit", "usage_name": "driveUnit",
      "description": "Traction drive and motion control. It executes motion commands with limited acceleration and stops the car level with the landing.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "ctrl", "port_type": "DrivePort", "direction": "inout", "items": ["MotionCommand", "PositionFeedback"]}
      ],
      "attributes": [
        {"name": "maxAcceleration", "type": "Real", "value": "1.0", "unit": "m/s^2", "source_requirement": "EL-2.3"},
        {"name": "levellingTolerance", "type": "Real", "value": "5", "unit": "mm", "source_requirement": "EL-2.2"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "LoadWeighingDevice", "usage_name": "loadWeigher",
      "description": "Measures the car load as a percentage of rated load.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "loadOut", "port_type": "LoadPort", "direction": "out", "items": ["LoadMeasurement"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "SafetyGear", "usage_name": "safetyGear",
      "description": "Overspeed governor and safety gear. It engages mechanically on overspeed independently of the control system, and reports its status to the CarController.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "statusOut", "port_type": "SafetyStatusPort", "direction": "out", "items": ["SafetyGearStatus"]}
      ],
      "attributes": [
        {"name": "engagementSpeedThreshold", "type": "Real", "value": "115", "unit": "% of rated speed", "source_requirement": "EL-2.4"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "CarOperatingPanel", "usage_name": "carPanel",
      "description": "In-car panel with car call buttons and an overload indicator.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "panelOut", "port_type": "PanelPort", "direction": "inout", "items": ["CarCall", "OverloadIndication"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "EmergencyIntercom", "usage_name": "intercom",
      "description": "In-car emergency intercom providing a voice link to the 24-hour service centre.",
      "parent": "ElevatorCar",
      "ports": [
        {"name": "voiceLink", "port_type": "VoicePort", "direction": "inout", "items": ["VoiceChannel"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "Passenger", "usage_name": "passenger",
      "description": "Person using the elevator. External actor that interacts with the hall call stations, car panel and intercom.",
      "parent": null, "ports": [], "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "FireAlarmPanel", "usage_name": "fireAlarmPanel",
      "description": "Building fire system that issues the fire signal.",
      "parent": null,
      "ports": [
        {"name": "fireOut", "port_type": "FireSignalPort", "direction": "out", "items": ["FireSignal"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "ServiceCentre", "usage_name": "serviceCentre",
      "description": "24-hour remote service centre that answers emergency intercom calls.",
      "parent": null,
      "ports": [
        {"name": "voiceLink", "port_type": "VoicePort", "direction": "inout", "items": ["VoiceChannel"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    }
  ],
  "port_types": [
    "HallCallPort", "FireSignalPort", "DispatchPort", "PanelPort", "LoadPort",
    "DoorPort", "DrivePort", "SafetyStatusPort", "VoicePort"
  ],
  "interfaces": [
    "HallCallInterface", "FireSignalInterface", "DispatchInterface", "CarPanelInterface",
    "LoadInterface", "DoorControlInterface", "DriveControlInterface",
    "SafetyStatusInterface", "VoiceInterface"
  ],
  "connections": [
    {"name": "hallCallToGroup", "source": "hallCallStation.callOut", "target": "groupController.hallCallIn", "interface": "HallCallInterface", "description": "Registered hall calls are sent to the group controller."},
    {"name": "fireToGroup", "source": "fireAlarmPanel.fireOut", "target": "groupController.fireIn", "interface": "FireSignalInterface", "description": "The building fire signal is delivered to the group controller."},
    {"name": "groupToCar", "source": "groupController.dispatchOut", "target": "elevatorCar.carController.dispatchIn", "interface": "DispatchInterface", "description": "Car assignments and fire recall go to each car. Car status (position, direction, load, state) goes back for arrival time estimation."},
    {"name": "panelToCarController", "source": "elevatorCar.carPanel.panelOut", "target": "elevatorCar.carController.panelIn", "interface": "CarPanelInterface", "description": "Car calls go to the controller. The overload indication command goes to the panel."},
    {"name": "loadToCarController", "source": "elevatorCar.loadWeigher.loadOut", "target": "elevatorCar.carController.loadIn", "interface": "LoadInterface", "description": "Load measurement for overload detection."},
    {"name": "carControllerToDoor", "source": "elevatorCar.carController.doorCmd", "target": "elevatorCar.doorOperator.ctrl", "interface": "DoorControlInterface", "description": "Door open/close commands. Door status and obstruction events come back."},
    {"name": "carControllerToDrive", "source": "elevatorCar.carController.driveCmd", "target": "elevatorCar.driveUnit.ctrl", "interface": "DriveControlInterface", "description": "Motion commands. Position feedback comes back."},
    {"name": "safetyToCarController", "source": "elevatorCar.safetyGear.statusOut", "target": "elevatorCar.carController.safetyIn", "interface": "SafetyStatusInterface", "description": "Safety gear status, so that the controller inhibits further drive operation after engagement."},
    {"name": "intercomToServiceCentre", "source": "elevatorCar.intercom.voiceLink", "target": "serviceCentre.voiceLink", "interface": "VoiceInterface", "description": "Voice link between car and 24-hour service centre."}
  ],
  "allocations": [
    {"requirement_id": "EL-1.1", "components": ["groupController"], "rationale": "The group controller performs hall call assignment using estimated arrival times."},
    {"requirement_id": "EL-1.2", "components": ["carController"], "rationale": "Directional sequencing of car calls is per-car supervisory logic."},
    {"requirement_id": "EL-1.3", "components": ["doorOperator"], "rationale": "The door operator detects obstructions while closing and reopens the doors."},
    {"requirement_id": "EL-1.4", "components": ["carController", "loadWeigher", "carPanel"], "rationale": "The load weigher measures the load. The car controller inhibits departure above the threshold. The car panel indicates overload."},
    {"requirement_id": "EL-1.5", "components": ["groupController", "carController"], "rationale": "The group controller receives the fire signal and broadcasts recall. Each car controller executes the recall and parks with doors open."},
    {"requirement_id": "EL-1.6", "components": ["intercom"], "rationale": "The intercom provides the voice link to the service centre."},
    {"requirement_id": "EL-2.1", "components": ["groupController"], "rationale": "The waiting time under peak traffic is determined mainly by the dispatch policy."},
    {"requirement_id": "EL-2.2", "components": ["driveUnit"], "rationale": "The drive unit's motion control determines the stopping accuracy."},
    {"requirement_id": "EL-2.3", "components": ["driveUnit"], "rationale": "The drive unit's motion profile limits the acceleration."},
    {"requirement_id": "EL-2.4", "components": ["safetyGear"], "rationale": "The overspeed governor and safety gear engage above 115 % of rated speed."},
    {"requirement_id": "EL-2.5", "components": ["elevatorSystem"], "rationale": "Compliance is a property of the whole installation, so it is allocated to the root."}
  ],
  "verifications": [
    {"name": "verifyHallCallAssignment", "requirement_ids": ["EL-1.1"], "method": "test", "description": "In simulation or on a test rig, inject hall calls with known car states and check that each call is assigned to the car with the lowest estimated arrival time."},
    {"name": "verifyDirectionalServing", "requirement_ids": ["EL-1.2"], "method": "test", "description": "Register car calls above and below the car's position. Check that all calls in the current direction are served before the car reverses."},
    {"name": "verifyDoorReopen", "requirement_ids": ["EL-1.3"], "method": "test", "description": "Place an obstruction in the door path during closing and check that the doors reopen."},
    {"name": "verifyOverload", "requirement_ids": ["EL-1.4"], "method": "test", "description": "Load the car to just below and above 110 % of rated load. Check that the car departs below the threshold, and does not depart and indicates overload above it."},
    {"name": "verifyFireRecall", "requirement_ids": ["EL-1.5"], "method": "test", "description": "Apply the fire signal with cars at various positions and check that all cars go to the ground floor and park with doors open."},
    {"name": "verifyIntercom", "requirement_ids": ["EL-1.6"], "method": "demonstration", "description": "Make an emergency call from the car and demonstrate two-way voice contact with the service centre."},
    {"name": "verifyPeakWaitingTime", "requirement_ids": ["EL-2.1"], "method": "analysis", "description": "Run a traffic simulation with a peak traffic profile and show that the average hall call waiting time is at most 30 s."},
    {"name": "verifyLevelling", "requirement_ids": ["EL-2.2"], "method": "test", "description": "Measure the car-to-landing offset over repeated stops at all floors, with empty and loaded car, and check that it is within ±5 mm."},
    {"name": "verifyAcceleration", "requirement_ids": ["EL-2.3"], "method": "test", "description": "Record car acceleration with an accelerometer over full travel profiles and check that it never exceeds 1.0 m/s²."},
    {"name": "verifySafetyGearTrip", "requirement_ids": ["EL-2.4"], "method": "test", "description": "Perform a governor tripping speed test and a safety gear test, and check that engagement occurs when speed exceeds 115 % of rated speed."},
    {"name": "verifyStandardCompliance", "requirement_ids": ["EL-2.5"], "method": "inspection", "description": "Do an EN 81-20 conformity assessment of the installation by inspection and review of the design documentation and certificates."}
  ],
  "assumptions": [
    "The number of cars is not stated, so ElevatorCar has multiplicity 1..* (the group controller is only meaningful for 2 or more cars). The number of hall call stations is likewise 1..*.",
    "Each car has its own CarController, and the GroupController is a separate central unit. The requirements do not specify the controller topology.",
    "Fire recall is coordinated by the GroupController, which receives the fire signal and broadcasts a recall command. The CarController executes the recall locally.",
    "The fire signal is a discrete signal from an external building fire alarm panel. Fire-service operation after parking is out of scope.",
    "The SafetyGear includes its own overspeed governor and acts independently of the control system. Its only link to the controller is status reporting.",
    "Overload is detected by a dedicated LoadWeighingDevice. The overload indication is shown on the in-car CarOperatingPanel, since no other indicator location is specified.",
    "Obstruction detection is part of the DoorOperator (for example a light curtain or edge sensor). The sensor technology is not specified.",
    "EL-2.1 is treated as a system-level performance target that is met mainly by the dispatch algorithm. It is allocated to the GroupController and verified by traffic simulation, because the peak traffic profile is not given.",
    "EL-2.2 and EL-2.3 are realised by the DriveUnit's motion control. Door and car-control components do not affect them.",
    "EL-2.5 is allocated to the root ElevatorSystem, because compliance with EN 81-20 applies to the whole installation and not to one component.",
    "The EL-2.1 constraint source quote ('shall not exceed 30 seconds') differs from the requirement text ('at or below 30 seconds'). They are treated as equivalent (<= 30 s).",
    "Port items on connections are simplified. Port delegation from ElevatorCar to its internal parts is omitted, so connections target nested part ports directly.",
    "Passenger is an external actor that interacts with the hall call stations, car panel and intercom. These human interactions are not modelled as connections.",
    "No separate components are introduced for power supply, hoistway equipment, or maintenance and diagnostics, as no requirement needs them."
  ]
}
```