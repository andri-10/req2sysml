```json
{
  "system_name": "ElevatorInstallation",
  "description": "The ElevatorInstallation is a group of one or more elevator cars serving a common set of landings, coordinated by a single group controller. The group controller assigns hall calls to cars, recalls all cars to the ground floor on a fire signal, and meets the waiting-time target under peak traffic. Each car has its own car controller, drive, door system, load monitor, overspeed safety gear, and emergency intercom. The car controller serves registered car calls in the current direction before reversing and blocks departure on overload. The drive provides levelling within the stated tolerance and limits acceleration. The door system reopens on obstruction during closing. The safety gear engages above the overspeed threshold. The intercom links passengers to a 24-hour service centre. The installation as a whole must comply with EN 81-20.",
  "boundary": [
    "Inside: ElevatorGroupController, ElevatorCar and its subsystems (CarController, DriveSystem, DoorSystem, LoadMonitor, SafetyGear, EmergencyIntercom)",
    "Outside: FireAlarmSystem (external source of the fire signal), ServiceCentre (external 24-hour service centre reached by intercom), landing hall-call devices and passengers (sources of stimuli, not modelled as components)",
    "Outside: building fire-alarm wiring, building power supply, and the service centre's staffing and operation"
  ],
  "components": [
    {
      "name": "ElevatorInstallation",
      "usage_name": "elevatorInstallation",
      "description": "Top-level installation of the elevator system of interest. Carries the installation-wide EN 81-20 compliance obligation.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ElevatorGroupController",
      "usage_name": "elevatorGroupController",
      "description": "Assigns each hall call to the car with the shortest estimated arrival time, handles fire recall, and manages waiting time across the group.",
      "parent": "elevatorInstallation",
      "ports": [
        {"name": "fireRecallPort", "port_type": "FireSignalPort", "direction": "in", "items": ["FireSignal"]},
        {"name": "dispatchPort", "port_type": "DispatchPort", "direction": "out", "items": ["CarAssignment"]},
        {"name": "hallCallPort", "port_type": "HallCallPort", "direction": "in", "items": ["HallCall"]}
      ],
      "attributes": [
        {"name": "waitingTimeLimit", "type": "Real", "value": 30, "unit": "s", "source_requirement": "EL-2.1"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ElevatorCar",
      "usage_name": "elevatorCar",
      "description": "A physical elevator car. It groups the car-level subsystems that realise the car behaviour. Multiple cars are served by the group controller.",
      "parent": "elevatorInstallation",
      "ports": [],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "CarController",
      "usage_name": "carController",
      "description": "Registers car calls, sequences stops, serves all car calls in the current direction before reversing, accepts car assignments from the group, and inhibits departure on overload.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "dispatchPort", "port_type": "DispatchPort", "direction": "in", "items": ["CarAssignment"]},
        {"name": "motionPort", "port_type": "MotionPort", "direction": "out", "items": ["MotionCommand"]},
        {"name": "doorCommandPort", "port_type": "DoorCommandPort", "direction": "out", "items": ["DoorCommand"]},
        {"name": "loadStatusPort", "port_type": "LoadStatusPort", "direction": "in", "items": ["LoadStatus"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DriveSystem",
      "usage_name": "driveSystem",
      "description": "Drives the car, levels it at landings, and limits acceleration. Reports measured speed to the safety gear.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "motionPort", "port_type": "MotionPort", "direction": "in", "items": ["MotionCommand"]},
        {"name": "speedPort", "port_type": "SpeedPort", "direction": "out", "items": ["SpeedSignal"]}
      ],
      "attributes": [
        {"name": "levelingTolerance", "type": "Real", "value": 5, "unit": "mm", "source_requirement": "EL-2.2"},
        {"name": "maxAcceleration", "type": "Real", "value": 1.0, "unit": "m/s²", "source_requirement": "EL-2.3"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "DoorSystem",
      "usage_name": "doorSystem",
      "description": "Operates the car doors and detects obstruction during closing. Reopens the doors when an obstruction is detected.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "doorCommandPort", "port_type": "DoorCommandPort", "direction": "in", "items": ["DoorCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LoadMonitor",
      "usage_name": "loadMonitor",
      "description": "Measures car load and reports it as a percentage of rated load. Signals overload when the threshold is exceeded.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "loadStatusPort", "port_type": "LoadStatusPort", "direction": "out", "items": ["LoadStatus"]}
      ],
      "attributes": [
        {"name": "overloadThreshold", "type": "Real", "value": 110, "unit": "%", "source_requirement": "EL-1.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SafetyGear",
      "usage_name": "safetyGear",
      "description": "Monitors car speed independently of the drive and engages the safety gear when the overspeed threshold is exceeded.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "speedPort", "port_type": "SpeedPort", "direction": "in", "items": ["SpeedSignal"]}
      ],
      "attributes": [
        {"name": "overspeedTripThreshold", "type": "Real", "value": 115, "unit": "%", "source_requirement": "EL-2.4"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EmergencyIntercom",
      "usage_name": "emergencyIntercom",
      "description": "Provides two-way voice communication between the car passengers and the 24-hour service centre.",
      "parent": "elevatorCar",
      "ports": [
        {"name": "intercomPort", "port_type": "IntercomPort", "direction": "inout", "items": ["IntercomCall"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FireAlarmSystem",
      "usage_name": "fireAlarmSystem",
      "description": "External building fire-alarm system that issues the fire signal to the elevator installation.",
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
      "description": "External 24-hour service centre that answers emergency intercom calls from the car.",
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
    "FireSignalPort",
    "DispatchPort",
    "HallCallPort",
    "MotionPort",
    "DoorCommandPort",
    "LoadStatusPort",
    "SpeedPort",
    "IntercomPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "fireRecallLink",
      "source": "fireAlarmSystem.fireSignalPort",
      "target": "elevatorGroupController.fireRecallPort",
      "interface": null,
      "description": "Delivers the fire signal that triggers recall of all cars to the ground floor."
    },
    {
      "name": "carAssignmentLink",
      "source": "elevatorGroupController.dispatchPort",
      "target": "carController.dispatchPort",
      "interface": null,
      "description": "Passes the hall-call assignment chosen by shortest estimated arrival time to the car controller."
    },
    {
      "name": "motionCommandLink",
      "source": "carController.motionPort",
      "target": "driveSystem.motionPort",
      "interface": null,
      "description": "Sends motion commands (target landing and profile) from the car controller to the drive."
    },
    {
      "name": "doorCommandLink",
      "source": "carController.doorCommandPort",
      "target": "doorSystem.doorCommandPort",
      "interface": null,
      "description": "Sends open and close commands from the car controller to the door system."
    },
    {
      "name": "loadStatusLink",
      "source": "loadMonitor.loadStatusPort",
      "target": "carController.loadStatusPort",
      "interface": null,
      "description": "Reports car load status so the car controller can inhibit departure on overload."
    },
    {
      "name": "speedSignalLink",
      "source": "driveSystem.speedPort",
      "target": "safetyGear.speedPort",
      "interface": null,
      "description": "Provides measured car speed to the safety gear overspeed monitor."
    },
    {
      "name": "intercomLink",
      "source": "emergencyIntercom.intercomPort",
      "target": "serviceCentre.intercomPort",
      "interface": null,
      "description": "Carries two-way voice traffic between the car and the 24-hour service centre."
    }
  ],
  "allocations": [
    {
      "requirement_id": "EL-1.1",
      "components": ["elevatorGroupController"],
      "rationale": "Only the group controller sees all hall calls and all car positions, so it performs the shortest-ETA assignment."
    },
    {
      "requirement_id": "EL-1.2",
      "components": ["carController"],
      "rationale": "Car call registration, stop sequencing, and direction logic belong to the car controller."
    },
    {
      "requirement_id": "EL-1.3",
      "components": ["doorSystem"],
      "rationale": "The door system senses obstruction and commands reopening during closing."
    },
    {
      "requirement_id": "EL-1.4",
      "components": ["loadMonitor"],
      "rationale": "The load monitor measures car load and evaluates the 110 % overload threshold. The car controller uses its output to inhibit departure."
    },
    {
      "requirement_id": "EL-1.5",
      "components": ["elevatorGroupController"],
      "rationale": "The group controller receives the fire signal and recalls all cars to the ground floor with doors open."
    },
    {
      "requirement_id": "EL-1.6",
      "components": ["emergencyIntercom"],
      "rationale": "The intercom provides the passenger-to-service-centre communication path inside the car."
    },
    {
      "requirement_id": "EL-2.1",
      "components": ["elevatorGroupController"],
      "rationale": "Hall-call waiting time is determined by group-level dispatch across all cars."
    },
    {
      "requirement_id": "EL-2.2",
      "components": ["driveSystem"],
      "rationale": "The drive controls car motion and levelling at the landing."
    },
    {
      "requirement_id": "EL-2.3",
      "components": ["driveSystem"],
      "rationale": "The drive generates the car motion profile and therefore limits acceleration."
    },
    {
      "requirement_id": "EL-2.4",
      "components": ["safetyGear"],
      "rationale": "The safety gear is the protective device that engages on overspeed. It monitors speed independently of the drive."
    },
    {
      "requirement_id": "EL-2.5",
      "components": ["elevatorInstallation"],
      "rationale": "EN 81-20 compliance is a property of the whole installation, not of any single subsystem."
    }
  ],
  "verifications": [
    {
      "name": "hallCallAssignmentTest",
      "requirement_ids": ["EL-1.1"],
      "method": "test",
      "description": "Inject hall calls with known car positions and verify each is assigned to the car with the minimum estimated arrival time."
    },
    {
      "name": "carCallDirectionTest",
      "requirement_ids": ["EL-1.2"],
      "method": "test",
      "description": "Register car and hall calls in both directions and verify all car calls in the current direction are served before reversal."
    },
    {
      "name": "doorObstructionTest",
      "requirement_ids": ["EL-1.3"],
      "method": "test",
      "description": "Place an obstruction in the door path during closing and verify the doors reopen."
    },
    {
      "name": "overloadInhibitTest",
      "requirement_ids": ["EL-1.4"],
      "method": "test",
      "description": "Load the car at 100 %, 110 %, and 111 % of rated load and verify departure is inhibited and the overload indicator is shown above 110 %."
    },
    {
      "name": "fireRecallTest",
      "requirement_ids": ["EL-1.5"],
      "method": "demonstration",
      "description": "Issue a fire signal with cars at various floors and verify all cars reach the ground floor and park with doors open."
    },
    {
      "name": "intercomCallTest",
      "requirement_ids": ["EL-1.6"],
      "method": "demonstration",
      "description": "Press the car intercom and verify a voice connection is established with the 24-hour service centre."
    },
    {
      "name": "peakWaitingTimeAnalysis",
      "requirement_ids": ["EL-2.1"],
      "method": "analysis",
      "description": "Simulate peak-traffic hall-call arrivals with the group controller algorithm and verify the mean hall-call waiting time is at most 30 s."
    },
    {
      "name": "levelingAccuracyMeasurement",
      "requirement_ids": ["EL-2.2"],
      "method": "test",
      "description": "Measure car stopping position relative to the landing across repeated stops and verify deviation is within ±5 mm."
    },
    {
      "name": "accelerationMeasurement",
      "requirement_ids": ["EL-2.3"],
      "method": "test",
      "description": "Instrument the car during full-speed runs and verify peak acceleration does not exceed 1.0 m/s²."
    },
    {
      "name": "overspeedTripTest",
      "requirement_ids": ["EL-2.4"],
      "method": "test",
      "description": "Drive the car above 115 % of rated speed in a controlled test and verify the safety gear engages."
    },
    {
      "name": "en81ComplianceInspection",
      "requirement_ids": ["EL-2.5"],
      "method": "inspection",
      "description": "Review the installation documentation and conduct site inspection against each clause of EN 81-20, with a notified-body sign-off."
    }
  ],
  "assumptions": [
    "The group controller estimates arrival time from car position, direction, and the committed stop list. The exact ETA algorithm is not specified.",
    "Hall calls originate from landing devices. Those devices are outside the modelled boundary and no hall-call interface port is modelled.",
    "The fire signal is a discrete recall command from an external fire-alarm system. Its signal protocol and whether it is fail-safe are not specified.",
    "Car load is measured by a weighing or load-sensing device inside the car. Rated load is not given, so the 110 % threshold is applied to rated load as a ratio.",
    "Rated speed is not given. The 115 % overspeed threshold is applied to rated speed, and the safety gear monitors speed independently of the drive.",
    "Obstruction detection is a function of the door system and is not modelled as a separate sensor component.",
    "Each car has its own car controller, drive, door system, load monitor, safety gear, and intercom. The group controller is the only shared component.",
    "The emergency intercom is powered from a backup source so it works during a building power failure. This is not stated in the requirements.",
    "Peak traffic is treated as a defined traffic profile for the EL-2.1 analysis. The profile itself is not given.",
    "Acceleration limit EL-2.3 is applied to measured car acceleration in normal operation, not to emergency stops.",
    "EN 81-20 is treated as an installation-wide obligation allocated to the top-level installation. No component-level clause mapping is specified."
  ]
}
```