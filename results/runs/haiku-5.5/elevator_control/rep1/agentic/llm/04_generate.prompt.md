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
  "normalized_text": "The door system shall reopen the doors when an obstruction is detected while the doors are closing.",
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
    "parameter": "car load as a percentage of rated load",
    "operator": ">",
    "value": "110",
    "unit": "%",
    "source_quote": "exceeds 110 % of rated load",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EL-1.5",
  "original_text": "On receipt of the fire signal, all elevators shall travel to the ground floor and park with doors open.",
  "normalized_text": "On receipt of the fire signal, the elevator group control system shall cause all elevators to travel to the ground floor and park with doors open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-1.6",
  "original_text": "Passengers shall be able to contact the 24-hour service centre via the emergency intercom in the car.",
  "normalized_text": "The elevator car shall provide an emergency intercom through which passengers can contact the 24-hour service centre.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EL-2.1",
  "original_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
  "normalized_text": "The average waiting time for hall calls shall not exceed 30 seconds during peak traffic.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "average waiting time for hall calls",
    "operator": "<=",
    "value": "30",
    "unit": "s",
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
    "parameter": "car stopping level deviation from landing",
    "operator": "\u00b1",
    "value": "5",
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
  "subtype": "other",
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
    "parameter": "car speed as a percentage of rated speed",
    "operator": ">",
    "value": "115",
    "unit": "%",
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
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "ElevatorGroupController",
   "usage_name": "elevatorGroupController",
   "description": "Assigns each hall call to the car with the shortest estimated arrival time, handles fire recall, and manages waiting time across the group.",
   "parent": "elevatorInstallation",
   "ports": [
    {
     "name": "fireRecallPort",
     "port_type": "FireSignalPort",
     "direction": "in",
     "items": [
      "FireSignal"
     ]
    },
    {
     "name": "dispatchPort",
     "port_type": "DispatchPort",
     "direction": "out",
     "items": [
      "CarAssignment"
     ]
    },
    {
     "name": "hallCallPort",
     "port_type": "HallCallPort",
     "direction": "in",
     "items": [
      "HallCall"
     ]
    }
   ],
   "attributes": [
    {
     "name": "waitingTimeLimit",
     "type": "Real",
     "value": "30",
     "unit": "s",
     "source_requirement": "EL-2.1"
    }
   ],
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
    {
     "name": "dispatchPort",
     "port_type": "DispatchPort",
     "direction": "in",
     "items": [
      "CarAssignment"
     ]
    },
    {
     "name": "motionPort",
     "port_type": "MotionPort",
     "direction": "out",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "doorCommandPort",
     "port_type": "DoorCommandPort",
     "direction": "out",
     "items": [
      "DoorCommand"
     ]
    },
    {
     "name": "loadStatusPort",
     "port_type": "LoadStatusPort",
     "direction": "in",
     "items": [
      "LoadStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DriveSystem",
   "usage_name": "driveSystem",
   "description": "Drives the car, levels it at landings, and limits acceleration. Reports measured speed to the safety gear.",
   "parent": "elevatorCar",
   "ports": [
    {
     "name": "motionPort",
     "port_type": "MotionPort",
     "direction": "in",
     "items": [
      "MotionCommand"
     ]
    },
    {
     "name": "speedPort",
     "port_type": "SpeedPort",
     "direction": "out",
     "items": [
      "SpeedSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "levelingTolerance",
     "type": "Real",
     "value": "5",
     "unit": "mm",
     "source_requirement": "EL-2.2"
    },
    {
     "name": "maxAcceleration",
     "type": "Real",
     "value": "1",
     "unit": "m/s²",
     "source_requirement": "EL-2.3"
    }
   ],
   "external": false
  },
  {
   "name": "DoorSystem",
   "usage_name": "doorSystem",
   "description": "Operates the car doors and detects obstruction during closing. Reopens the doors when an obstruction is detected.",
   "parent": "elevatorCar",
   "ports": [
    {
     "name": "doorCommandPort",
     "port_type": "DoorCommandPort",
     "direction": "in",
     "items": [
      "DoorCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "LoadMonitor",
   "usage_name": "loadMonitor",
   "description": "Measures car load and reports it as a percentage of rated load. Signals overload when the threshold is exceeded.",
   "parent": "elevatorCar",
   "ports": [
    {
     "name": "loadStatusPort",
     "port_type": "LoadStatusPort",
     "direction": "out",
     "items": [
      "LoadStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "overloadThreshold",
     "type": "Real",
     "value": "110",
     "unit": "%",
     "source_requirement": "EL-1.4"
    }
   ],
   "external": false
  },
  {
   "name": "SafetyGear",
   "usage_name": "safetyGear",
   "description": "Monitors car speed independently of the drive and engages the safety gear when the overspeed threshold is exceeded.",
   "parent": "elevatorCar",
   "ports": [
    {
     "name": "speedPort",
     "port_type": "SpeedPort",
     "direction": "in",
     "items": [
      "SpeedSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "overspeedTripThreshold",
     "type": "Real",
     "value": "115",
     "unit": "%",
     "source_requirement": "EL-2.4"
    }
   ],
   "external": false
  },
  {
   "name": "EmergencyIntercom",
   "usage_name": "emergencyIntercom",
   "description": "Provides two-way voice communication between the car passengers and the 24-hour service centre.",
   "parent": "elevatorCar",
   "ports": [
    {
     "name": "intercomPort",
     "port_type": "IntercomPort",
     "direction": "inout",
     "items": [
      "IntercomCall"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FireAlarmSystem",
   "usage_name": "fireAlarmSystem",
   "description": "External building fire-alarm system that issues the fire signal to the elevator installation.",
   "ports": [
    {
     "name": "fireSignalPort",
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
   "description": "External 24-hour service centre that answers emergency intercom calls from the car.",
   "ports": [
    {
     "name": "intercomPort",
     "port_type": "IntercomPort",
     "direction": "inout",
     "items": [
      "IntercomCall"
     ]
    }
   ],
   "attributes": [],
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
   "description": "Delivers the fire signal that triggers recall of all cars to the ground floor."
  },
  {
   "name": "carAssignmentLink",
   "source": "elevatorGroupController.dispatchPort",
   "target": "carController.dispatchPort",
   "description": "Passes the hall-call assignment chosen by shortest estimated arrival time to the car controller."
  },
  {
   "name": "motionCommandLink",
   "source": "carController.motionPort",
   "target": "driveSystem.motionPort",
   "description": "Sends motion commands (target landing and profile) from the car controller to the drive."
  },
  {
   "name": "doorCommandLink",
   "source": "carController.doorCommandPort",
   "target": "doorSystem.doorCommandPort",
   "description": "Sends open and close commands from the car controller to the door system."
  },
  {
   "name": "loadStatusLink",
   "source": "loadMonitor.loadStatusPort",
   "target": "carController.loadStatusPort",
   "description": "Reports car load status so the car controller can inhibit departure on overload."
  },
  {
   "name": "speedSignalLink",
   "source": "driveSystem.speedPort",
   "target": "safetyGear.speedPort",
   "description": "Provides measured car speed to the safety gear overspeed monitor."
  },
  {
   "name": "intercomLink",
   "source": "emergencyIntercom.intercomPort",
   "target": "serviceCentre.intercomPort",
   "description": "Carries two-way voice traffic between the car and the 24-hour service centre."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EL-1.1",
   "components": [
    "elevatorGroupController"
   ],
   "rationale": "Only the group controller sees all hall calls and all car positions, so it performs the shortest-ETA assignment."
  },
  {
   "requirement_id": "EL-1.2",
   "components": [
    "carController"
   ],
   "rationale": "Car call registration, stop sequencing, and direction logic belong to the car controller."
  },
  {
   "requirement_id": "EL-1.3",
   "components": [
    "doorSystem"
   ],
   "rationale": "The door system senses obstruction and commands reopening during closing."
  },
  {
   "requirement_id": "EL-1.4",
   "components": [
    "loadMonitor"
   ],
   "rationale": "The load monitor measures car load and evaluates the 110 % overload threshold. The car controller uses its output to inhibit departure."
  },
  {
   "requirement_id": "EL-1.5",
   "components": [
    "elevatorGroupController"
   ],
   "rationale": "The group controller receives the fire signal and recalls all cars to the ground floor with doors open."
  },
  {
   "requirement_id": "EL-1.6",
   "components": [
    "emergencyIntercom"
   ],
   "rationale": "The intercom provides the passenger-to-service-centre communication path inside the car."
  },
  {
   "requirement_id": "EL-2.1",
   "components": [
    "elevatorGroupController"
   ],
   "rationale": "Hall-call waiting time is determined by group-level dispatch across all cars."
  },
  {
   "requirement_id": "EL-2.2",
   "components": [
    "driveSystem"
   ],
   "rationale": "The drive controls car motion and levelling at the landing."
  },
  {
   "requirement_id": "EL-2.3",
   "components": [
    "driveSystem"
   ],
   "rationale": "The drive generates the car motion profile and therefore limits acceleration."
  },
  {
   "requirement_id": "EL-2.4",
   "components": [
    "safetyGear"
   ],
   "rationale": "The safety gear is the protective device that engages on overspeed. It monitors speed independently of the drive."
  },
  {
   "requirement_id": "EL-2.5",
   "components": [
    "elevatorInstallation"
   ],
   "rationale": "EN 81-20 compliance is a property of the whole installation, not of any single subsystem."
  }
 ],
 "verifications": [
  {
   "name": "hallCallAssignmentTest",
   "requirement_ids": [
    "EL-1.1"
   ],
   "method": "test",
   "description": "Inject hall calls with known car positions and verify each is assigned to the car with the minimum estimated arrival time."
  },
  {
   "name": "carCallDirectionTest",
   "requirement_ids": [
    "EL-1.2"
   ],
   "method": "test",
   "description": "Register car and hall calls in both directions and verify all car calls in the current direction are served before reversal."
  },
  {
   "name": "doorObstructionTest",
   "requirement_ids": [
    "EL-1.3"
   ],
   "method": "test",
   "description": "Place an obstruction in the door path during closing and verify the doors reopen."
  },
  {
   "name": "overloadInhibitTest",
   "requirement_ids": [
    "EL-1.4"
   ],
   "method": "test",
   "description": "Load the car at 100 %, 110 %, and 111 % of rated load and verify departure is inhibited and the overload indicator is shown above 110 %."
  },
  {
   "name": "fireRecallTest",
   "requirement_ids": [
    "EL-1.5"
   ],
   "method": "demonstration",
   "description": "Issue a fire signal with cars at various floors and verify all cars reach the ground floor and park with doors open."
  },
  {
   "name": "intercomCallTest",
   "requirement_ids": [
    "EL-1.6"
   ],
   "method": "demonstration",
   "description": "Press the car intercom and verify a voice connection is established with the 24-hour service centre."
  },
  {
   "name": "peakWaitingTimeAnalysis",
   "requirement_ids": [
    "EL-2.1"
   ],
   "method": "analysis",
   "description": "Simulate peak-traffic hall-call arrivals with the group controller algorithm and verify the mean hall-call waiting time is at most 30 s."
  },
  {
   "name": "levelingAccuracyMeasurement",
   "requirement_ids": [
    "EL-2.2"
   ],
   "method": "test",
   "description": "Measure car stopping position relative to the landing across repeated stops and verify deviation is within ±5 mm."
  },
  {
   "name": "accelerationMeasurement",
   "requirement_ids": [
    "EL-2.3"
   ],
   "method": "test",
   "description": "Instrument the car during full-speed runs and verify peak acceleration does not exceed 1.0 m/s²."
  },
  {
   "name": "overspeedTripTest",
   "requirement_ids": [
    "EL-2.4"
   ],
   "method": "test",
   "description": "Drive the car above 115 % of rated speed in a controlled test and verify the safety gear engages."
  },
  {
   "name": "en81ComplianceInspection",
   "requirement_ids": [
    "EL-2.5"
   ],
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

