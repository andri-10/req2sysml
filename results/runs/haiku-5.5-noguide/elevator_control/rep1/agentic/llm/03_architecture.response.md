```json
{
  "system_name": "ElevatorInstallation",
  "description": "The ElevatorInstallation is a group of passenger lift cars that serves hall and car calls within a building. A GroupController assigns each hall call to the car with the shortest estimated arrival time and issues fire recall commands. Each car is governed by a CarController that serves car calls in the direction of travel, inhibits departure on overload, and commands a DriveUnit for motion and a DoorController for door operation. A LoadMonitor reports car load, and a SafetyGearAssembly engages on overspeed. An EmergencyIntercom connects the car to a 24-hour service centre. The installation is designed to comply with EN 81-20. The model represents the logical decomposition of one car's control chain under a shared group controller; physical hoistway, landing, and building interfaces are outside the boundary.",
  "boundary": [
    "Inside: GroupController (hall call assignment, fire recall dispatch, waiting-time performance)",
    "Inside: CarController (car call handling, direction logic, overload departure inhibit)",
    "Inside: DriveUnit (motion profile, acceleration limit, levelling)",
    "Inside: DoorController (door closing and obstruction reopen)",
    "Inside: LoadMonitor (car load measurement against rated load)",
    "Inside: SafetyGearAssembly (overspeed detection and safety gear engagement)",
    "Inside: EmergencyIntercom (in-car link to the service centre)",
    "Inside: ElevatorInstallation (root context for installation-wide compliance)",
    "Outside: Passenger (hall and car call input, intercom user)",
    "Outside: FireAlarmSystem (building fire signal source)",
    "Outside: ServiceCentre (24-hour staffed service centre)",
    "Outside: building fire-control logic, hoistway, landings, counterweight, and machine room hardware",
    "Outside: the EN 81-20 certifying body and its assessment process"
  ],
  "components": [
    {
      "name": "ElevatorInstallation",
      "usage_name": "elevatorInstallation",
      "description": "Root system of interest. Carries installation-wide compliance with EN 81-20.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "complianceStandard", "type": "String", "value": "EN 81-20", "unit": null, "source_requirement": "EL-2.5"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GroupController",
      "usage_name": "groupController",
      "description": "Assigns hall calls to the car with the shortest estimated arrival time, meets the peak waiting-time target, and sends fire recall to all cars.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "hallCallPort", "port_type": "CallPort", "direction": "in", "items": ["HallCall"]},
        {"name": "carDispatchPort", "port_type": "DispatchPort", "direction": "out", "items": ["CarAssignment", "FireRecall"]},
        {"name": "fireSignalPort", "port_type": "FireSignalPort", "direction": "in", "items": ["FireSignal"]}
      ],
      "attributes": [
        {"name": "averageHallWaitLimit", "type": "DurationValue", "value": 30, "unit": "seconds", "source_requirement": "EL-2.1"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "CarController",
      "usage_name": "carController",
      "description": "Registers car calls, serves them in the current direction before reversing, and inhibits departure when the car is overloaded.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "carCallPort", "port_type": "CallPort", "direction": "in", "items": ["CarCall"]},
        {"name": "dispatchPort", "port_type": "DispatchPort", "direction": "in", "items": ["CarAssignment", "FireRecall"]},
        {"name": "motionCmdPort", "port_type": "MotionCommandPort", "direction": "out", "items": ["MotionCommand"]},
        {"name": "doorCmdPort", "port_type": "DoorCommandPort", "direction": "out", "items": ["DoorCommand"]},
        {"name": "loadPort", "port_type": "LoadSignalPort", "direction": "in", "items": ["LoadReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriveUnit",
      "usage_name": "driveUnit",
      "description": "Executes motion commands with acceleration limited to 1.0 m/s² and levels the car at the landing within ±5 mm. Stops on safety trip.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "motionCmdPort", "port_type": "MotionCommandPort", "direction": "in", "items": ["MotionCommand"]},
        {"name": "safetyTripPort", "port_type": "SafetyTripPort", "direction": "in", "items": ["SafetyTrip"]}
      ],
      "attributes": [
        {"name": "maxAcceleration", "type": "Real", "value": 1.0, "unit": "m/s²", "source_requirement": "EL-2.3"},
        {"name": "levellingTolerance", "type": "Real", "value": 5, "unit": "mm", "source_requirement": "EL-2.2"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DoorController",
      "usage_name": "doorController",
      "description": "Operates the car doors and reopens them when an obstruction is detected during closing.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "doorCmdPort", "port_type": "DoorCommandPort", "direction": "in", "items": ["DoorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LoadMonitor",
      "usage_name": "loadMonitor",
      "description": "Measures car load and reports it as a percentage of rated load to the car controller.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "loadPort", "port_type": "LoadSignalPort", "direction": "out", "items": ["LoadReading"]}
      ],
      "attributes": [
        {"name": "overloadThreshold", "type": "Real", "value": 110, "unit": "%", "source_requirement": "EL-1.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyGearAssembly",
      "usage_name": "safetyGearAssembly",
      "description": "Mechanical overspeed governor and safety gear that engage the car when speed exceeds 115 % of rated speed.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "safetyTripPort", "port_type": "SafetyTripPort", "direction": "out", "items": ["SafetyTrip"]}
      ],
      "attributes": [
        {"name": "tripSpeedThreshold", "type": "Real", "value": 115, "unit": "%", "source_requirement": "EL-2.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EmergencyIntercom",
      "usage_name": "emergencyIntercom",
      "description": "In-car intercom that connects passengers to the 24-hour service centre.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "intercomPort", "port_type": "IntercomPort", "direction": "inout", "items": ["IntercomCall"]}
      ],
      "attributes": [
        {"name": "serviceCentreHours", "type": "Integer", "value": 24, "unit": "hours", "source_requirement": "EL-1.6"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Passenger",
      "usage_name": "passenger",
      "description": "External actor who places hall and car calls and uses the in-car intercom.",
      "parent": null,
      "ports": [
        {"name": "callPort", "port_type": "CallPort", "direction": "out", "items": ["HallCall", "CarCall"]},
        {"name": "intercomPort", "port_type": "IntercomPort", "direction": "inout", "items": ["IntercomCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "FireAlarmSystem",
      "usage_name": "fireAlarmSystem",
      "description": "External building system that issues the fire signal.",
      "parent": null,
      "ports": [
        {"name": "fireSignalPort", "port_type": "FireSignalPort", "direction": "out", "items": ["FireSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "ServiceCentre",
      "usage_name": "serviceCentre",
      "description": "External 24-hour service centre that answers intercom calls.",
      "parent": null,
      "ports": [
        {"name": "intercomPort", "port_type": "IntercomPort", "direction": "inout", "items": ["IntercomCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "CallPort",
    "DispatchPort",
    "MotionCommandPort",
    "DoorCommandPort",
    "LoadSignalPort",
    "FireSignalPort",
    "IntercomPort",
    "SafetyTripPort"
  ],
  "interfaces": [
    "DispatchInterface"
  ],
  "connections": [
    {
      "name": "hallCallRequests",
      "source": "passenger.callPort",
      "target": "groupController.hallCallPort",
      "interface": null,
      "description": "Hall calls registered by passengers at landings."
    },
    {
      "name": "carCallRequests",
      "source": "passenger.callPort",
      "target": "carController.carCallPort",
      "interface": null,
      "description": "Car calls registered by passengers inside the car."
    },
    {
      "name": "carAssignments",
      "source": "groupController.carDispatchPort",
      "target": "carController.dispatchPort",
      "interface": "DispatchInterface",
      "description": "Hall call assignments and fire recall commands sent from the group to each car."
    },
    {
      "name": "motionCommands",
      "source": "carController.motionCmdPort",
      "target": "driveUnit.motionCmdPort",
      "interface": null,
      "description": "Start, stop, and direction commands to the drive."
    },
    {
      "name": "doorCommands",
      "source": "carController.doorCmdPort",
      "target": "doorController.doorCmdPort",
      "interface": null,
      "description": "Open and close commands to the door controller."
    },
    {
      "name": "loadSignal",
      "source": "loadMonitor.loadPort",
      "target": "carController.loadPort",
      "interface": null,
      "description": "Car load reading used for overload inhibit."
    },
    {
      "name": "fireRecallSignal",
      "source": "fireAlarmSystem.fireSignalPort",
      "target": "groupController.fireSignalPort",
      "interface": null,
      "description": "Building fire signal that triggers recall of all cars."
    },
    {
      "name": "safetyTripSignal",
      "source": "safetyGearAssembly.safetyTripPort",
      "target": "driveUnit.safetyTripPort",
      "interface": null,
      "description": "Overspeed trip that stops the drive when the safety gear engages."
    },
    {
      "name": "passengerIntercom",
      "source": "passenger.intercomPort",
      "target": "emergencyIntercom.intercomPort",
      "interface": null,
      "description": "Voice link from the car occupant to the intercom."
    },
    {
      "name": "serviceCentreLink",
      "source": "emergencyIntercom.intercomPort",
      "target": "serviceCentre.intercomPort",
      "interface": null,
      "description": "Intercom connection to the 24-hour service centre."
    }
  ],
  "allocations": [
    {
      "requirement_id": "EL-1.1",
      "components": ["groupController"],
      "rationale": "The group controller holds the estimated-arrival-time assignment logic across all cars."
    },
    {
      "requirement_id": "EL-1.2",
      "components": ["carController"],
      "rationale": "Car call registration and direction-of-travel sequencing are car-level logic."
    },
    {
      "requirement_id": "EL-1.3",
      "components": ["doorController"],
      "rationale": "Obstruction detection and reopen during closing are door-operation functions."
    },
    {
      "requirement_id": "EL-1.4",
      "components": ["loadMonitor", "carController"],
      "rationale": "The load monitor measures car load against the 110 % threshold, and the car controller inhibits departure and indicates overload. Both are needed, so the requirement is genuinely shared."
    },
    {
      "requirement_id": "EL-1.5",
      "components": ["groupController"],
      "rationale": "The group controller receives the fire signal and recalls all cars to the ground floor."
    },
    {
      "requirement_id": "EL-1.6",
      "components": ["emergencyIntercom"],
      "rationale": "The in-car intercom provides the passenger link to the service centre."
    },
    {
      "requirement_id": "EL-2.1",
      "components": ["groupController"],
      "rationale": "Average hall call waiting time is determined mainly by dispatch decisions made by the group controller."
    },
    {
      "requirement_id": "EL-2.2",
      "components": ["driveUnit"],
      "rationale": "Levelling accuracy at the landing is a drive and levelling function."
    },
    {
      "requirement_id": "EL-2.3",
      "components": ["driveUnit"],
      "rationale": "Acceleration limiting is part of the motion profile generated by the drive."
    },
    {
      "requirement_id": "EL-2.4",
      "components": ["safetyGearAssembly"],
      "rationale": "Overspeed detection and safety gear engagement are performed by the safety gear assembly."
    },
    {
      "requirement_id": "EL-2.5",
      "components": ["elevatorInstallation"],
      "rationale": "Compliance with EN 81-20 applies to the whole installation and has no narrower owning component."
    }
  ],
  "verifications": [
    {
      "name": "verifyHallCallAssignment",
      "requirement_ids": ["EL-1.1"],
      "method": "test",
      "description": "Simulate multi-car hall call scenarios and confirm each call is assigned to the car with the lowest estimated arrival time."
    },
    {
      "name": "verifyCarCallDirectionSequencing",
      "requirement_ids": ["EL-1.2"],
      "method": "test",
      "description": "Register car calls in both directions and confirm all calls in the current direction are served before reversal."
    },
    {
      "name": "verifyDoorReopenOnObstruction",
      "requirement_ids": ["EL-1.3"],
      "method": "test",
      "description": "Introduce an obstruction during door closing on a test rig and confirm the doors reopen."
    },
    {
      "name": "verifyOverloadDepartureInhibit",
      "requirement_ids": ["EL-1.4"],
      "method": "test",
      "description": "Apply loads of 105 % and 111 % of rated load and confirm departure is inhibited and overload is indicated above 110 %."
    },
    {
      "name": "verifyFireRecall",
      "requirement_ids": ["EL-1.5"],
      "method": "demonstration",
      "description": "Issue a fire signal with cars at various floors and confirm all cars reach the ground floor and park with doors open."
    },
    {
      "name": "verifyEmergencyIntercom",
      "requirement_ids": ["EL-1.6"],
      "method": "demonstration",
      "description": "Activate the in-car intercom and confirm a two-way connection to the 24-hour service centre."
    },
    {
      "name": "verifyPeakHallCallWaitingTime",
      "requirement_ids": ["EL-2.1"],
      "method": "analysis",
      "description": "Simulate peak traffic profiles and confirm the average hall call waiting time does not exceed 30 seconds."
    },
    {
      "name": "verifyLevellingAccuracy",
      "requirement_ids": ["EL-2.2"],
      "method": "test",
      "description": "Measure car position relative to the landing at multiple stops and confirm all stops fall within ±5 mm."
    },
    {
      "name": "verifyAccelerationLimit",
      "requirement_ids": ["EL-2.3"],
      "method": "test",
      "description": "Record car acceleration over representative trips and confirm it never exceeds 1.0 m/s²."
    },
    {
      "name": "verifyOverspeedSafetyGear",
      "requirement_ids": ["EL-2.4"],
      "method": "test",
      "description": "Apply an overspeed condition on a test rig and confirm the safety gear engages above 115 % of rated speed."
    },
    {
      "name": "verifyEn8120Compliance",
      "requirement_ids": ["EL-2.5"],
      "method": "inspection",
      "description": "Review design documentation, type-examination records, and installation checklists against EN 81-20 clauses."
    }
  ],
  "assumptions": [
    "The model represents one car's control chain under a shared group controller. Replication per car in a multi-car group is implied but not modelled explicitly.",
    "Hall call and car call registration are performed by the passenger; the physical button hardware is not modelled.",
    "The estimated-arrival-time algorithm is not specified and is treated as an internal behaviour of the group controller.",
    "Peak traffic is not defined quantitatively. The waiting-time verification assumes a representative peak traffic profile.",
    "Rated load and rated speed values are not given, so overload and overspeed are expressed as percentages only.",
    "Overload indication is a local signal in the car (for example a display or buzzer). It is not modelled as a separate component.",
    "The obstruction sensor is part of the door controller's sensing function and is not modelled as a separate component.",
    "The safety gear is a mechanical overspeed governor and safety gear assembly that signals the drive to stop. The electrical trip is modelled as a SafetyTrip signal.",
    "The fire signal is supplied by an external FireAlarmSystem. Building fire-control logic is outside the boundary.",
    "The 24-hour service centre is an external staffed service. Its availability is not verified by this installation.",
    "EN 81-20 compliance is treated as an installation-wide property verified by inspection and documentation review, not by a single component's behaviour.",
    "Car and landing hardware, hoistway, and machine room equipment are outside the logical boundary and are not decomposed."
  ]
}
```