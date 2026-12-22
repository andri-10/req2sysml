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
  "id": "R-001",
  "original_text": "Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it.",
  "normalized_text": "The system shall equip each parking space with a sensor that detects whether a vehicle occupies it.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
  "normalized_text": "The system shall show the number of free spaces per level on the display at the entrance of each level.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
  "normalized_text": "The system shall read the licence plate of each vehicle entering or leaving the car park.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-004",
  "original_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
  "normalized_text": "The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "Drivers shall be able to check the current number of free spaces in a mobile app before arriving.",
  "normalized_text": "The system shall allow drivers to check the current number of free spaces in a mobile app before arriving.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "original_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
  "normalized_text": "The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state.",
  "normalized_text": "The system shall update displayed occupancy figures no later than 5 seconds after a space changes state.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "occupancy display update delay",
    "operator": "<=",
    "value": "5",
    "unit": "seconds",
    "source_quote": "no later than 5 seconds after a space changes state",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-008",
  "original_text": "Licence plates shall be recognised correctly in at least 98 percent of passages in daylight.",
  "normalized_text": "The system shall recognise licence plates correctly in at least 98 percent of passages in daylight.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "licence plate recognition rate in daylight",
    "operator": ">=",
    "value": "98",
    "unit": "percent of passages",
    "source_quote": "at least 98 percent of passages in daylight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-009",
  "original_text": "Space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "normalized_text": "The space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "minimum ambient operating temperature",
    "operator": ">=",
    "value": "-20",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "maximum ambient operating temperature",
    "operator": "<=",
    "value": "50",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-010",
  "original_text": "Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding.",
  "normalized_text": "The system shall delete licence plate data 24 hours after the vehicle has left, unless payment is outstanding.",
  "type": "non-functional",
  "subtype": "privacy",
  "constraints": [
   {
    "parameter": "licence plate data retention after departure",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "deleted 24 hours after the vehicle has left",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartCarParkSystem",
 "description": "A sensor-based car park management system. Each parking space has an occupancy sensor. An occupancy manager aggregates the sensor states into free-space counts per level, which feed the level entrance displays and a mobile app. Plate readers at the entry and exit read licence plates. An access controller uses the plate and the full/not-full status to decide whether the entry barrier opens, and a season-ticket holder is always let in. A parking session manager records entry and exit times, computes the parking duration, transmits it to the city payment platform on exit, and deletes plate data 24 hours after departure unless payment is outstanding.",
 "boundary": [
  "Inside: space sensors, level displays, plate readers, entry barrier, occupancy manager, access controller, parking session manager, mobile app.",
  "Outside (external): Driver (user of the mobile app and of the car park), CityPaymentPlatform (receives parking durations and reports payment status).",
  "Outside: payment calculation, tariff and the actual payment transaction, which belong to the city payment platform.",
  "Outside: the exit barrier. No requirement mentions one, so it is not modelled."
 ],
 "components": [
  {
   "name": "SpaceSensor",
   "usage_name": "spaceSensor",
   "description": "Detects whether a vehicle occupies one parking space and reports each state change.",
   "ports": [
    {
     "name": "occupancyOut",
     "port_type": "SpaceStatePort",
     "direction": "out",
     "items": [
      "SpaceOccupancyState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minOperatingTemperature",
     "type": "Real",
     "value": "-20",
     "unit": "°C",
     "source_requirement": "R-009"
    },
    {
     "name": "maxOperatingTemperature",
     "type": "Real",
     "value": "50",
     "unit": "°C",
     "source_requirement": "R-009"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "OccupancyManager",
   "usage_name": "occupancyManager",
   "description": "Aggregates space states into free-space counts per level and for the whole car park. Distributes the counts to the level displays and the mobile app. Reports the car-park-full status to the access controller.",
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "SpaceStatePort",
     "direction": "in",
     "items": [
      "SpaceOccupancyState"
     ]
    },
    {
     "name": "displayOut",
     "port_type": "OccupancyFigurePort",
     "direction": "out",
     "items": [
      "LevelFreeCount"
     ]
    },
    {
     "name": "appOut",
     "port_type": "OccupancyFigurePort",
     "direction": "out",
     "items": [
      "LevelFreeCount"
     ]
    },
    {
     "name": "fullStatusOut",
     "port_type": "FullStatusPort",
     "direction": "out",
     "items": [
      "FullStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDisplayUpdateDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "s",
     "source_requirement": "R-007"
    }
   ],
   "external": false
  },
  {
   "name": "LevelDisplay",
   "usage_name": "levelDisplay",
   "description": "Display at the entrance of a level that shows the number of free spaces on that level.",
   "ports": [
    {
     "name": "figuresIn",
     "port_type": "OccupancyFigurePort",
     "direction": "in",
     "items": [
      "LevelFreeCount"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "MobileApp",
   "usage_name": "mobileApp",
   "description": "Mobile application that lets a driver check the current number of free spaces before arriving.",
   "ports": [
    {
     "name": "figuresIn",
     "port_type": "OccupancyFigurePort",
     "direction": "in",
     "items": [
      "LevelFreeCount"
     ]
    },
    {
     "name": "userIo",
     "port_type": "DriverAppPort",
     "direction": "inout",
     "items": [
      "OccupancyQuery",
      "OccupancyAnswer"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PlateReader",
   "usage_name": "plateReader",
   "description": "Camera-based reader that reads the licence plate of each vehicle entering or leaving.",
   "ports": [
    {
     "name": "accessPlateOut",
     "port_type": "PlateEventPort",
     "direction": "out",
     "items": [
      "PlateEvent"
     ]
    },
    {
     "name": "sessionPlateOut",
     "port_type": "PlateEventPort",
     "direction": "out",
     "items": [
      "PlateEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "daylightRecognitionRate",
     "type": "Real",
     "value": "98",
     "unit": "percent",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "2",
   "external": false
  },
  {
   "name": "AccessController",
   "usage_name": "accessController",
   "description": "Decides whether the entry barrier opens. It keeps the barrier closed when the car park is full, unless the plate belongs to a valid season ticket.",
   "ports": [
    {
     "name": "plateIn",
     "port_type": "PlateEventPort",
     "direction": "in",
     "items": [
      "PlateEvent"
     ]
    },
    {
     "name": "fullStatusIn",
     "port_type": "FullStatusPort",
     "direction": "in",
     "items": [
      "FullStatus"
     ]
    },
    {
     "name": "barrierCmdOut",
     "port_type": "BarrierControlPort",
     "direction": "out",
     "items": [
      "BarrierCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EntryBarrier",
   "usage_name": "entryBarrier",
   "description": "Physical barrier at the car park entry. It opens or stays closed on command.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "BarrierControlPort",
     "direction": "in",
     "items": [
      "BarrierCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ParkingSessionManager",
   "usage_name": "parkingSessionManager",
   "description": "Keeps a parking session per plate from entry to exit and computes the parking duration. Transmits the duration to the city payment platform on exit. Deletes plate data 24 hours after departure unless payment is outstanding.",
   "ports": [
    {
     "name": "plateIn",
     "port_type": "PlateEventPort",
     "direction": "in",
     "items": [
      "PlateEvent"
     ]
    },
    {
     "name": "paymentIo",
     "port_type": "PaymentTransferPort",
     "direction": "inout",
     "items": [
      "ParkingDurationRecord",
      "PaymentStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "plateDataRetention",
     "type": "DurationValue",
     "value": "24",
     "unit": "h",
     "source_requirement": "R-010"
    }
   ],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Person who drives a vehicle and uses the mobile app. External actor.",
   "ports": [
    {
     "name": "appPort",
     "port_type": "DriverAppPort",
     "direction": "inout",
     "items": [
      "OccupancyQuery",
      "OccupancyAnswer"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CityPaymentPlatform",
   "usage_name": "cityPaymentPlatform",
   "description": "External city platform that receives parking durations and handles payment. It returns the payment status.",
   "ports": [
    {
     "name": "durationIo",
     "port_type": "PaymentTransferPort",
     "direction": "inout",
     "items": [
      "ParkingDurationRecord",
      "PaymentStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "SpaceStatePort",
  "OccupancyFigurePort",
  "FullStatusPort",
  "PlateEventPort",
  "BarrierControlPort",
  "PaymentTransferPort",
  "DriverAppPort"
 ],
 "interfaces": [
  "SpaceStateInterface",
  "OccupancyFigureInterface",
  "FullStatusInterface",
  "PlateEventInterface",
  "BarrierControlInterface",
  "PaymentTransferInterface",
  "DriverAppInterface"
 ],
 "connections": [
  {
   "name": "sensorToOccupancy",
   "source": "spaceSensor.occupancyOut",
   "target": "occupancyManager.sensorIn",
   "interface": "SpaceStateInterface",
   "description": "Each space sensor reports occupancy state changes to the occupancy manager."
  },
  {
   "name": "occupancyToDisplay",
   "source": "occupancyManager.displayOut",
   "target": "levelDisplay.figuresIn",
   "interface": "OccupancyFigureInterface",
   "description": "Free-space count per level goes to that level's display."
  },
  {
   "name": "occupancyToApp",
   "source": "occupancyManager.appOut",
   "target": "mobileApp.figuresIn",
   "interface": "OccupancyFigureInterface",
   "description": "Current free-space counts go to the mobile app."
  },
  {
   "name": "occupancyToAccess",
   "source": "occupancyManager.fullStatusOut",
   "target": "accessController.fullStatusIn",
   "interface": "FullStatusInterface",
   "description": "Car-park-full status goes to the access controller."
  },
  {
   "name": "readerToAccess",
   "source": "plateReader.accessPlateOut",
   "target": "accessController.plateIn",
   "interface": "PlateEventInterface",
   "description": "Plate events go to the access controller for the season ticket check at entry."
  },
  {
   "name": "readerToSession",
   "source": "plateReader.sessionPlateOut",
   "target": "parkingSessionManager.plateIn",
   "interface": "PlateEventInterface",
   "description": "Plate events at entry and exit go to the session manager."
  },
  {
   "name": "accessToBarrier",
   "source": "accessController.barrierCmdOut",
   "target": "entryBarrier.cmdIn",
   "interface": "BarrierControlInterface",
   "description": "Open or keep-closed commands go to the entry barrier."
  },
  {
   "name": "sessionToPayment",
   "source": "parkingSessionManager.paymentIo",
   "target": "cityPaymentPlatform.durationIo",
   "interface": "PaymentTransferInterface",
   "description": "Parking duration is sent on exit. Payment status is returned."
  },
  {
   "name": "driverToApp",
   "source": "driver.appPort",
   "target": "mobileApp.userIo",
   "interface": "DriverAppInterface",
   "description": "The driver queries the number of free spaces in the app and receives the answer."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "spaceSensor"
   ],
   "rationale": "The sensor at each space detects whether it is occupied."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "levelDisplay",
    "occupancyManager"
   ],
   "rationale": "The occupancy manager computes the count per level and the level display shows it."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "plateReader"
   ],
   "rationale": "The plate readers at entry and exit read the plates."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "accessController",
    "entryBarrier"
   ],
   "rationale": "The access controller decides on full status and season ticket, and the barrier executes the decision."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "mobileApp",
    "occupancyManager"
   ],
   "rationale": "The app presents the free-space count that the occupancy manager supplies."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "parkingSessionManager"
   ],
   "rationale": "It computes the parking duration and sends it to the payment platform on exit."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "occupancyManager"
   ],
   "rationale": "The occupancy manager's aggregation and distribution path determines the delay from state change to displayed figure."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "plateReader"
   ],
   "rationale": "The recognition rate is a property of the plate reader."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "spaceSensor"
   ],
   "rationale": "The temperature range applies to the space sensors."
  },
  {
   "requirement_id": "R-010",
   "components": [
    "parkingSessionManager"
   ],
   "rationale": "It owns the stored plate data and the retention and deletion rule."
  }
 ],
 "verifications": [
  {
   "name": "verifySpaceDetection",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Park and remove a vehicle at sample spaces and check that the sensor state matches."
  },
  {
   "name": "verifyLevelDisplay",
   "requirement_ids": [
    "R-002"
   ],
   "method": "demonstration",
   "description": "Change the occupancy on several levels and check that each display shows the correct free count for its level."
  },
  {
   "name": "verifyPlateReading",
   "requirement_ids": [
    "R-003"
   ],
   "method": "demonstration",
   "description": "Drive vehicles through the entry and exit and check that a plate event is produced for each."
  },
  {
   "name": "verifyFullBarrierBehaviour",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "With the car park full, check that the barrier stays closed for a non-season vehicle and opens for a valid season-ticket vehicle."
  },
  {
   "name": "verifyMobileAppCount",
   "requirement_ids": [
    "R-005"
   ],
   "method": "demonstration",
   "description": "Query the mobile app and compare the shown free count with the actual occupancy."
  },
  {
   "name": "verifyDurationTransmission",
   "requirement_ids": [
    "R-006"
   ],
   "method": "test",
   "description": "Run an entry and exit with a known stay and check that the platform receives the correct duration on exit."
  },
  {
   "name": "verifyUpdateLatency",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Toggle space states and measure the time to the display and app update. Check that it is at most 5 s."
  },
  {
   "name": "verifyRecognitionRate",
   "requirement_ids": [
    "R-008"
   ],
   "method": "test",
   "description": "Run a statistically sufficient set of daylight passages and check that at least 98 percent of plates are read correctly."
  },
  {
   "name": "verifySensorTemperatureRange",
   "requirement_ids": [
    "R-009"
   ],
   "method": "test",
   "description": "Test the sensors in an environmental chamber from -20 °C to 50 °C and check that detection works across the range."
  },
  {
   "name": "verifyPlateDataDeletion",
   "requirement_ids": [
    "R-010"
   ],
   "method": "test",
   "description": "Check that plate data is deleted 24 h after departure when paid, and retained while payment is outstanding. Use a time-accelerated or clock-controlled test."
  }
 ],
 "assumptions": [
  "Only the entry has a barrier. The exit barrier is not modelled because no requirement mentions it.",
  "One PlateReader part def is instantiated twice, once at the entry and once at the exit.",
  "Season tickets are linked to licence plates. The access controller holds or can query the season-ticket validity data, and its source is not specified.",
  "The car park is 'full' when the number of free spaces over all levels is zero. OccupancyManager derives this and sends it as FullStatus.",
  "The mobile app and its supporting service are treated as one MobileApp component inside the boundary. The driver is external.",
  "The occupancy figures shown in the app are the same counts as on the level displays, and they have to meet the 5 s update delay of R-007.",
  "The 5 s update delay of R-007 is the end-to-end budget from sensor state change to displayed figure. Its split across sensor, network and manager is left to detailed design.",
  "The payment platform returns a PaymentStatus, so ParkingSessionManager can tell whether payment is outstanding and apply the exception in R-010.",
  "The 24 h retention of R-010 starts when the exit plate event is recorded.",
  "Parking duration is the time between the entry plate event and the exit plate event of the same plate.",
  "The 98 percent plate recognition rate of R-008 applies per passage, to entry and exit alike. Night-time performance is not specified.",
  "The sensor temperature range of R-009 is an environmental attribute of SpaceSensor. The other components have no environmental requirement.",
  "Communication technology, network topology and physical sensor type are not decided here."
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

