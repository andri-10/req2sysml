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
  "id": "EL-1.1",
  "original_text": "The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.",
  "normalized_text": "The group controller shall assign each hall call to the elevator with the shortest estimated arrival time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.2",
  "original_text": "The elevator shall serve all registered car calls in its current direction of travel before reversing.",
  "normalized_text": "The elevator shall serve all registered car calls in its current direction of travel before reversing.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.3",
  "original_text": "The doors shall reopen when an obstruction is detected while closing.",
  "normalized_text": "The doors shall reopen when an obstruction is detected while closing.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.4",
  "original_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
  "normalized_text": "The elevator shall not depart and shall indicate overload when the car load exceeds 110 % of rated load.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "car load (overload threshold)",
    "operator": ">",
    "value": "110",
    "unit": "% of rated load",
    "source_quote": "exceeds 110 % of rated load",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-1.5",
  "original_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
  "normalized_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.6",
  "original_text": "Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.",
  "normalized_text": "The elevator shall provide an emergency intercom in the car enabling passengers to contact the 24-hour service centre.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "service centre availability",
    "operator": "=",
    "value": "24",
    "unit": "hour",
    "source_quote": "24-hour service centre",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.1",
  "original_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
  "normalized_text": "The system shall keep the average waiting time for hall calls at or below 30 seconds during peak traffic.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "average hall call waiting time",
    "operator": "<=",
    "value": "30",
    "unit": "seconds",
    "source_quote": "shall not exceed 30 seconds during peak traffic",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.2",
  "original_text": "The car shall stop level with the landing within \u00b15 mm.",
  "normalized_text": "The car shall stop level with the landing within \u00b15 mm.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "landing levelling accuracy",
    "operator": "<=",
    "value": "\u00b15",
    "unit": "mm",
    "source_quote": "within \u00b15 mm",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.3",
  "original_text": "Car acceleration shall not exceed 1.0 m/s\u00b2 to ensure passenger comfort.",
  "normalized_text": "Car acceleration shall not exceed 1.0 m/s\u00b2.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": [
   {
    "parameter": "car acceleration",
    "operator": "<=",
    "value": "1.0",
    "unit": "m/s\u00b2",
    "source_quote": "shall not exceed 1.0 m/s\u00b2",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.4",
  "original_text": "The safety gear shall engage when the car speed exceeds 115 % of rated speed.",
  "normalized_text": "The safety gear shall engage when the car speed exceeds 115 % of rated speed.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "car speed (safety gear trigger)",
    "operator": ">",
    "value": "115",
    "unit": "% of rated speed",
    "source_quote": "exceeds 115 % of rated speed",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-2.5",
  "original_text": "The installation shall comply with EN 81-20.",
  "normalized_text": "The installation shall comply with EN 81-20.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ElevatorGroupSystem",
 "description": "Logical architecture of a multi-car elevator installation. A GroupController assigns hall calls to the car with the shortest estimated arrival time. Each ElevatorCar is composed of a CarController (call serving, direction logic, overload and fire-recall behaviour), a DriveSubsystem (motion, acceleration limit, levelling), a DoorSystem (door operation with obstruction detection), a LoadSensor, a SafetyChain (overspeed detection and safety gear) and an EmergencyIntercom to the external service centre. Hall call buttons and a fire alarm interface are the external interactions. The architecture contains only elements required by EL-1.1 to EL-2.5.",
 "boundary": [
  "Inside: GroupController, HallCallPanel, ElevatorCar and its parts (CarController, DriveSubsystem, DoorSystem, LoadSensor, SafetyChain, EmergencyIntercom, CarOperatingPanel)",
  "Outside: Passenger, ServiceCentre (24-hour), FireAlarmSystem (source of the fire signal), building power supply, building structure/hoistway civil works"
 ],
 "components": [
  {
   "name": "GroupController",
   "usage_name": "groupController",
   "description": "Collects hall calls, estimates arrival time per car and assigns each hall call to the car with the shortest estimated arrival time. Forwards the fire signal to all cars.",
   "ports": [
    {
     "name": "hallCallIn",
     "port_type": "HallCallPort",
     "direction": "in",
     "items": [
      "HallCall"
     ]
    },
    {
     "name": "fireIn",
     "port_type": "FireSignalPort",
     "direction": "in",
     "items": [
      "FireSignal"
     ]
    },
    {
     "name": "carLink",
     "port_type": "CarCoordinationPort",
     "direction": "inout",
     "items": [
      "CarStatus",
      "CallAssignment",
      "FireSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxAverageHallWaitTime",
     "type": "DurationValue",
     "value": "30",
     "unit": "s",
     "source_requirement": "EL-2.1"
    }
   ],
   "external": false
  },
  {
   "name": "HallCallPanel",
   "usage_name": "hallCallPanel",
   "description": "Hall call buttons at each landing used by passengers to register hall calls.",
   "ports": [
    {
     "name": "passengerIn",
     "port_type": "PassengerInputPort",
     "direction": "in",
     "items": [
      "ButtonPress"
     ]
    },
    {
     "name": "callOut",
     "port_type": "HallCallPort",
     "direction": "out",
     "items": [
      "HallCall"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ElevatorCar",
   "usage_name": "elevatorCar",
   "description": "Composite of one elevator car with its control, drive, door, load, safety and communication parts.",
   "ports": [
    {
     "name": "groupLink",
     "port_type": "CarCoordinationPort",
     "direction": "inout",
     "items": [
      "CarStatus",
      "CallAssignment",
      "FireSignal"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "CarController",
   "usage_name": "carController",
   "description": "Maintains the call queue, serves car calls in the current direction before reversing, inhibits departure and indicates overload, and executes fire recall (go to ground floor, park with doors open).",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "groupLink",
     "port_type": "CarCoordinationPort",
     "direction": "inout",
     "items": [
      "CarStatus",
      "CallAssignment",
      "FireSignal"
     ]
    },
    {
     "name": "panelIn",
     "port_type": "PassengerInputPort",
     "direction": "in",
     "items": [
      "ButtonPress"
     ]
    },
    {
     "name": "driveCmd",
     "port_type": "DriveControlPort",
     "direction": "inout",
     "items": [
      "MotionCommand",
      "PositionFeedback"
     ]
    },
    {
     "name": "doorCmd",
     "port_type": "DoorControlPort",
     "direction": "inout",
     "items": [
      "DoorCommand",
      "DoorStatus"
     ]
    },
    {
     "name": "loadIn",
     "port_type": "LoadPort",
     "direction": "in",
     "items": [
      "LoadMeasurement"
     ]
    },
    {
     "name": "overloadIndication",
     "port_type": "IndicationPort",
     "direction": "out",
     "items": [
      "OverloadIndication"
     ]
    }
   ],
   "attributes": [
    {
     "name": "overloadThreshold",
     "type": "Real",
     "value": "110",
     "unit": "% of rated load",
     "source_requirement": "EL-1.4"
    },
    {
     "name": "fireRecallFloor",
     "type": "Integer",
     "value": "0",
     "source_requirement": "EL-1.5"
    }
   ],
   "external": false
  },
  {
   "name": "CarOperatingPanel",
   "usage_name": "carOperatingPanel",
   "description": "In-car buttons for car call registration and overload indicator.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "passengerIn",
     "port_type": "PassengerInputPort",
     "direction": "in",
     "items": [
      "ButtonPress"
     ]
    },
    {
     "name": "callOut",
     "port_type": "PassengerInputPort",
     "direction": "out",
     "items": [
      "ButtonPress"
     ]
    },
    {
     "name": "indicationIn",
     "port_type": "IndicationPort",
     "direction": "in",
     "items": [
      "OverloadIndication"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriveSubsystem",
   "usage_name": "driveSubsystem",
   "description": "Traction drive and brake moving the car, limiting acceleration and levelling the car at landings.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "driveCtrl",
     "port_type": "DriveControlPort",
     "direction": "inout",
     "items": [
      "MotionCommand",
      "PositionFeedback"
     ]
    },
    {
     "name": "speedOut",
     "port_type": "SpeedPort",
     "direction": "out",
     "items": [
      "SpeedMeasurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxAcceleration",
     "type": "Real",
     "value": "1.0",
     "unit": "m/s^2",
     "source_requirement": "EL-2.3"
    },
    {
     "name": "levellingTolerance",
     "type": "Real",
     "value": "5",
     "unit": "mm",
     "source_requirement": "EL-2.2"
    }
   ],
   "external": false
  },
  {
   "name": "DoorSystem",
   "usage_name": "doorSystem",
   "description": "Car and landing door operator with obstruction detection that reopens the doors when an obstruction is detected while closing.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "doorCtrl",
     "port_type": "DoorControlPort",
     "direction": "inout",
     "items": [
      "DoorCommand",
      "DoorStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LoadSensor",
   "usage_name": "loadSensor",
   "description": "Measures car load.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "loadOut",
     "port_type": "LoadPort",
     "direction": "out",
     "items": [
      "LoadMeasurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "ratedLoad",
     "type": "Real",
     "unit": "kg"
    }
   ],
   "external": false
  },
  {
   "name": "SafetyChain",
   "usage_name": "safetyChain",
   "description": "Independent overspeed monitoring and safety gear that engages when car speed exceeds 115 % of rated speed.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "speedIn",
     "port_type": "SpeedPort",
     "direction": "in",
     "items": [
      "SpeedMeasurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "safetyGearTripThreshold",
     "type": "Real",
     "value": "115",
     "unit": "% of rated speed",
     "source_requirement": "EL-2.4"
    }
   ],
   "external": false
  },
  {
   "name": "EmergencyIntercom",
   "usage_name": "emergencyIntercom",
   "description": "In-car two-way voice link to the 24-hour service centre.",
   "parent": "ElevatorCar",
   "ports": [
    {
     "name": "serviceLink",
     "port_type": "VoiceLinkPort",
     "direction": "inout",
     "items": [
      "VoiceChannel"
     ]
    }
   ],
   "attributes": [
    {
     "name": "serviceCentreAvailability",
     "type": "Integer",
     "value": "24",
     "unit": "hour",
     "source_requirement": "EL-1.6"
    }
   ],
   "external": false
  },
  {
   "name": "FireAlarmSystem",
   "usage_name": "fireAlarmSystem",
   "description": "Building fire detection system providing the fire signal.",
   "ports": [
    {
     "name": "fireOut",
     "port_type": "FireSignalPort",
     "direction": "out",
     "items": [
      "FireSignal"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ServiceCentre",
   "usage_name": "serviceCentre",
   "description": "Remote 24-hour service centre answering intercom calls.",
   "ports": [
    {
     "name": "voiceLink",
     "port_type": "VoiceLinkPort",
     "direction": "inout",
     "items": [
      "VoiceChannel"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "HallCallPort",
  "FireSignalPort",
  "CarCoordinationPort",
  "PassengerInputPort",
  "DriveControlPort",
  "DoorControlPort",
  "LoadPort",
  "IndicationPort",
  "SpeedPort",
  "VoiceLinkPort"
 ],
 "interfaces": [
  "HallCallInterface",
  "FireSignalInterface",
  "CarCoordinationInterface",
  "PassengerInputInterface",
  "DriveControlInterface",
  "DoorControlInterface",
  "LoadInterface",
  "IndicationInterface",
  "SpeedInterface",
  "VoiceLinkInterface"
 ],
 "connections": [
  {
   "name": "hallCallToGroup",
   "source": "hallCallPanel.callOut",
   "target": "groupController.hallCallIn",
   "interface": "HallCallInterface",
   "description": "Hall calls registered at landings go to the group controller."
  },
  {
   "name": "fireToGroup",
   "source": "fireAlarmSystem.fireOut",
   "target": "groupController.fireIn",
   "interface": "FireSignalInterface",
   "description": "Fire signal delivered to the group controller for distribution to all cars."
  },
  {
   "name": "groupToCarController",
   "source": "groupController.carLink",
   "target": "carController.groupLink",
   "interface": "CarCoordinationInterface",
   "description": "Call assignments, car status (position, direction, queue for arrival-time estimation) and fire recall command."
  },
  {
   "name": "carPanelToController",
   "source": "carOperatingPanel.callOut",
   "target": "carController.panelIn",
   "interface": "PassengerInputInterface",
   "description": "Car calls."
  },
  {
   "name": "controllerToDrive",
   "source": "carController.driveCmd",
   "target": "driveSubsystem.driveCtrl",
   "interface": "DriveControlInterface",
   "description": "Motion commands and position feedback."
  },
  {
   "name": "controllerToDoors",
   "source": "carController.doorCmd",
   "target": "doorSystem.doorCtrl",
   "interface": "DoorControlInterface",
   "description": "Door open/close commands and door status including obstruction."
  },
  {
   "name": "loadToController",
   "source": "loadSensor.loadOut",
   "target": "carController.loadIn",
   "interface": "LoadInterface",
   "description": "Car load measurement."
  },
  {
   "name": "overloadToPanel",
   "source": "carController.overloadIndication",
   "target": "carOperatingPanel.indicationIn",
   "interface": "IndicationInterface",
   "description": "Overload indication to passengers."
  },
  {
   "name": "speedToSafety",
   "source": "driveSubsystem.speedOut",
   "target": "safetyChain.speedIn",
   "interface": "SpeedInterface",
   "description": "Car speed for overspeed monitoring."
  },
  {
   "name": "intercomToService",
   "source": "emergencyIntercom.serviceLink",
   "target": "serviceCentre.voiceLink",
   "interface": "VoiceLinkInterface",
   "description": "Voice link between car and service centre."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EL-1.1",
   "components": [
    "groupController"
   ],
   "rationale": "Hall call assignment by shortest estimated arrival time is the group controller's function."
  },
  {
   "requirement_id": "EL-1.2",
   "components": [
    "carController"
   ],
   "rationale": "Call serving order and direction reversal logic is in the car controller."
  },
  {
   "requirement_id": "EL-1.3",
   "components": [
    "doorSystem"
   ],
   "rationale": "Obstruction detection and reopening are door operator functions."
  },
  {
   "requirement_id": "EL-1.4",
   "components": [
    "carController",
    "loadSensor"
   ],
   "rationale": "LoadSensor measures load; CarController compares with threshold, inhibits departure and indicates overload."
  },
  {
   "requirement_id": "EL-1.5",
   "components": [
    "carController"
   ],
   "rationale": "Fire recall sequencing (travel to ground, park, doors open) is executed by each car controller; the group controller only relays the signal."
  },
  {
   "requirement_id": "EL-1.6",
   "components": [
    "emergencyIntercom"
   ],
   "rationale": "The intercom provides the in-car link to the service centre."
  },
  {
   "requirement_id": "EL-2.1",
   "components": [
    "groupController"
   ],
   "rationale": "Average waiting time is governed by group dispatching."
  },
  {
   "requirement_id": "EL-2.2",
   "components": [
    "driveSubsystem"
   ],
   "rationale": "Levelling accuracy is achieved by the drive and positioning."
  },
  {
   "requirement_id": "EL-2.3",
   "components": [
    "driveSubsystem"
   ],
   "rationale": "Acceleration is limited by the drive."
  },
  {
   "requirement_id": "EL-2.4",
   "components": [
    "safetyChain"
   ],
   "rationale": "Overspeed detection and safety gear engagement."
  },
  {
   "requirement_id": "EL-2.5",
   "components": [
    "elevatorCar"
   ],
   "rationale": "EN 81-20 compliance applies to the elevator installation as a whole; the car composite is the most specific part that contains the safety-relevant parts."
  }
 ],
 "verifications": [
  {
   "name": "verifyHallCallAssignment",
   "requirement_ids": [
    "EL-1.1"
   ],
   "method": "test",
   "description": "Simulate hall calls with cars at varied positions and check assignment to the lowest estimated arrival time."
  },
  {
   "name": "verifyDirectionalServing",
   "requirement_ids": [
    "EL-1.2"
   ],
   "method": "test",
   "description": "Register car calls in both directions and check all calls in the current direction are served before reversing."
  },
  {
   "name": "verifyDoorReopen",
   "requirement_ids": [
    "EL-1.3"
   ],
   "method": "test",
   "description": "Insert an obstruction during door closing and check the doors reopen."
  },
  {
   "name": "verifyOverload",
   "requirement_ids": [
    "EL-1.4"
   ],
   "method": "test",
   "description": "Load the car above and below 110 % of rated load and check departure inhibition and indication."
  },
  {
   "name": "verifyFireRecall",
   "requirement_ids": [
    "EL-1.5"
   ],
   "method": "test",
   "description": "Inject the fire signal and check all cars go to the ground floor and park with doors open."
  },
  {
   "name": "verifyIntercom",
   "requirement_ids": [
    "EL-1.6"
   ],
   "method": "demonstration",
   "description": "Place a call from the car and check connection to the service centre; verify 24-hour availability by inspection of the service contract."
  },
  {
   "name": "verifyWaitingTime",
   "requirement_ids": [
    "EL-2.1"
   ],
   "method": "analysis",
   "description": "Run traffic simulation with a peak traffic profile and check average hall call waiting time is at most 30 s."
  },
  {
   "name": "verifyLevelling",
   "requirement_ids": [
    "EL-2.2"
   ],
   "method": "test",
   "description": "Measure the car-to-landing offset over repeated stops at all floors and loads."
  },
  {
   "name": "verifyAcceleration",
   "requirement_ids": [
    "EL-2.3"
   ],
   "method": "test",
   "description": "Measure car acceleration with an accelerometer across load cases."
  },
  {
   "name": "verifySafetyGear",
   "requirement_ids": [
    "EL-2.4"
   ],
   "method": "test",
   "description": "Perform an overspeed trip test and check the safety gear engages above 115 % of rated speed."
  },
  {
   "name": "verifyStandardCompliance",
   "requirement_ids": [
    "EL-2.5"
   ],
   "method": "inspection",
   "description": "Conformity assessment against EN 81-20 by inspection of design documents and the installation."
  }
 ],
 "assumptions": [
  "Elevators are a group of one or more cars (multiplicity 1..*) sharing one GroupController.",
  "The fire signal comes from an external FireAlarmSystem to the GroupController, which relays it to all cars; each CarController executes the recall.",
  "Ground floor is floor index 0 and the fire recall floor is the ground floor.",
  "Estimated arrival time is computed by the GroupController from CarStatus data reported by each car.",
  "Overload detection logic (threshold comparison) resides in CarController; LoadSensor only measures.",
  "Overload indication is given on the in-car operating panel.",
  "Obstruction detection sensor is part of DoorSystem and reopening is autonomous within the door operator, with status reported to CarController.",
  "SafetyChain is independent of CarController and uses speed from the drive; a mechanical governor is abstracted into SafetyChain.",
  "EL-2.5 is allocated to ElevatorCar as a composite-level compliance requirement; the GroupController and panels are assumed to comply through the same assessment.",
  "The 24-hour availability of the service centre is an external service property, not realised by the intercom hardware.",
  "EL-2.1 is verified by simulation because the peak traffic profile is not defined in the requirements; the building traffic profile is an assumption to be agreed.",
  "Rated load and rated speed values are not specified and remain open parameters.",
  "Mechanical parts (hoistway, guide rails, ropes, counterweight) are not modelled as they are not required by the logical requirements.",
  "[consistency] component carController has unknown parent ElevatorCar",
  "[consistency] component carOperatingPanel has unknown parent ElevatorCar",
  "[consistency] component driveSubsystem has unknown parent ElevatorCar",
  "[consistency] component doorSystem has unknown parent ElevatorCar",
  "[consistency] component loadSensor has unknown parent ElevatorCar",
  "[consistency] component safetyChain has unknown parent ElevatorCar",
  "[consistency] component emergencyIntercom has unknown parent ElevatorCar",
  "[consistency] component hallCallPanel satisfies no requirement (possibly unnecessary)",
  "[consistency] component carOperatingPanel satisfies no requirement (possibly unnecessary)"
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

