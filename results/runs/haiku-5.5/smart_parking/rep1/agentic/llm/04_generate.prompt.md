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
  "normalized_text": "The system shall keep the entry barrier closed when the car park is full, except for vehicles with a valid season ticket.",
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
    "unit": "s",
    "source_quote": "updated no later than 5 seconds after a space changes state",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-008",
  "original_text": "Licence plates shall be recognised correctly in at least 98 percent of passages in daylight.",
  "normalized_text": "The system shall recognise licence plates correctly in at least 98 percent of passages in daylight.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "licence plate recognition rate",
    "operator": ">=",
    "value": "98",
    "unit": "percent",
    "source_quote": "recognised correctly in at least 98 percent of passages in daylight",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-009",
  "original_text": "Space sensors shall operate at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "normalized_text": "The system shall operate its space sensors at ambient temperatures between -20 \u00b0C and 50 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "ambient temperature",
    "operator": ">=",
    "value": "-20",
    "unit": "\u00b0C",
    "source_quote": "between -20 \u00b0C and 50 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "ambient temperature",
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
    "parameter": "licence plate data deletion time after vehicle departure",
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
 "description": "The SmartCarParkSystem manages a multi-level car park. Space sensors detect occupancy per parking space, and an occupancy controller aggregates these states into free-space counts per level. Level displays show the counts at each level entrance, and a mobile app service gives drivers the same counts before they arrive. A plate camera reads licence plates of vehicles entering and leaving. An access controller uses the occupancy counts and season-ticket status from the city payment platform to command an entry barrier, which stays closed when the car park is full unless the vehicle holds a valid season ticket. A parking session manager computes each vehicle's parking duration on departure and transmits it to the city payment platform, and a plate data retention manager deletes plate data 24 hours after departure unless payment is outstanding.",
 "boundary": [
  "INSIDE: SpaceSensor, OccupancyController, LevelDisplay, PlateCamera, AccessController, EntryBarrier, MobileAppService, ParkingSessionManager, PlateDataRetentionManager",
  "OUTSIDE: DriverDevice (driver's smartphone running the app), CityPaymentPlatform (city payment and season-ticket platform), vehicles and drivers, the physical car park structure"
 ],
 "components": [
  {
   "name": "SpaceSensor",
   "usage_name": "spaceSensor",
   "description": "Per-space occupancy sensor that detects whether a vehicle occupies its parking space and reports the state. Must operate between -20 °C and 50 °C.",
   "ports": [
    {
     "name": "occupancyOut",
     "port_type": "SensorReadingPort",
     "direction": "out",
     "items": [
      "OccupancyState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "operatingTempMin",
     "type": "Real",
     "value": "-20",
     "unit": "°C",
     "source_requirement": "REQ-009"
    },
    {
     "name": "operatingTempMax",
     "type": "Real",
     "value": "50",
     "unit": "°C",
     "source_requirement": "REQ-009"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "OccupancyController",
   "usage_name": "occupancyController",
   "description": "Aggregates per-space occupancy states into free-space counts per level and car park total, and distributes the counts to displays, the access controller and the mobile app service.",
   "ports": [
    {
     "name": "sensorIn",
     "port_type": "SensorReadingPort",
     "direction": "in",
     "items": [
      "OccupancyState"
     ]
    },
    {
     "name": "displayOut",
     "port_type": "OccupancyDataPort",
     "direction": "out",
     "items": [
      "OccupancyCount"
     ]
    },
    {
     "name": "accessOut",
     "port_type": "OccupancyDataPort",
     "direction": "out",
     "items": [
      "OccupancyCount"
     ]
    },
    {
     "name": "appOut",
     "port_type": "OccupancyDataPort",
     "direction": "out",
     "items": [
      "OccupancyCount"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxUpdateDelay",
     "type": "DurationValue",
     "value": "5",
     "unit": "s",
     "source_requirement": "REQ-007"
    }
   ],
   "external": false
  },
  {
   "name": "LevelDisplay",
   "usage_name": "levelDisplay",
   "description": "Display mounted at the entrance of each level showing the number of free spaces on that level.",
   "ports": [
    {
     "name": "displayIn",
     "port_type": "OccupancyDataPort",
     "direction": "in",
     "items": [
      "OccupancyCount"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "PlateCamera",
   "usage_name": "plateCamera",
   "description": "Camera with licence plate recognition at the car park entrance and exit that reads the plate of each passing vehicle.",
   "ports": [
    {
     "name": "plateOut",
     "port_type": "PlateReadPort",
     "direction": "out",
     "items": [
      "PlateRead"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minRecognitionRate",
     "type": "Real",
     "value": "98",
     "unit": "percent",
     "source_requirement": "REQ-008"
    }
   ],
   "external": false
  },
  {
   "name": "AccessController",
   "usage_name": "accessController",
   "description": "Decides whether the entry barrier opens. Keeps it closed when the car park is full unless the plate belongs to a valid season ticket. Emits vehicle entry and exit events.",
   "ports": [
    {
     "name": "plateIn",
     "port_type": "PlateReadPort",
     "direction": "in",
     "items": [
      "PlateRead"
     ]
    },
    {
     "name": "occupancyIn",
     "port_type": "OccupancyDataPort",
     "direction": "in",
     "items": [
      "OccupancyCount"
     ]
    },
    {
     "name": "seasonIn",
     "port_type": "SeasonTicketPort",
     "direction": "in",
     "items": [
      "SeasonTicketStatus"
     ]
    },
    {
     "name": "barrierOut",
     "port_type": "BarrierCommandPort",
     "direction": "out",
     "items": [
      "BarrierCommand"
     ]
    },
    {
     "name": "eventsOut",
     "port_type": "VehicleEventPort",
     "direction": "out",
     "items": [
      "VehicleEvent"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EntryBarrier",
   "usage_name": "entryBarrier",
   "description": "Physical barrier at the car park entry that opens or stays closed according to the access controller command.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "BarrierCommandPort",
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
   "name": "MobileAppService",
   "usage_name": "mobileAppService",
   "description": "Back-end service that provides current free-space counts to the driver's mobile app before arrival.",
   "ports": [
    {
     "name": "occupancyIn",
     "port_type": "OccupancyDataPort",
     "direction": "in",
     "items": [
      "OccupancyCount"
     ]
    },
    {
     "name": "driverOut",
     "port_type": "DriverAppPort",
     "direction": "out",
     "items": [
      "OccupancyCount"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ParkingSessionManager",
   "usage_name": "parkingSessionManager",
   "description": "Tracks entry and exit of each vehicle, computes its parking duration on departure and transmits the duration to the city payment platform. Forwards departure records to the retention manager.",
   "ports": [
    {
     "name": "eventsIn",
     "port_type": "VehicleEventPort",
     "direction": "in",
     "items": [
      "VehicleEvent"
     ]
    },
    {
     "name": "paymentOut",
     "port_type": "PaymentPort",
     "direction": "out",
     "items": [
      "ParkingDuration"
     ]
    },
    {
     "name": "departureOut",
     "port_type": "VehicleEventPort",
     "direction": "out",
     "items": [
      "VehicleEvent"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PlateDataRetentionManager",
   "usage_name": "plateDataRetentionManager",
   "description": "Holds licence plate data after departure and deletes it 24 hours after departure unless payment is outstanding.",
   "ports": [
    {
     "name": "eventsIn",
     "port_type": "VehicleEventPort",
     "direction": "in",
     "items": [
      "VehicleEvent"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "PaymentStatusPort",
     "direction": "in",
     "items": [
      "PaymentStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "retentionPeriod",
     "type": "DurationValue",
     "value": "24",
     "unit": "hours",
     "source_requirement": "REQ-010"
    }
   ],
   "external": false
  },
  {
   "name": "DriverDevice",
   "usage_name": "driverDevice",
   "description": "Driver's smartphone running the car park mobile app. External to the system.",
   "ports": [
    {
     "name": "appIn",
     "port_type": "DriverAppPort",
     "direction": "in",
     "items": [
      "OccupancyCount"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CityPaymentPlatform",
   "usage_name": "cityPaymentPlatform",
   "description": "City payment platform that receives parking durations, reports payment status and holds season-ticket validity. External to the system.",
   "ports": [
    {
     "name": "paymentIn",
     "port_type": "PaymentPort",
     "direction": "in",
     "items": [
      "ParkingDuration"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "PaymentStatusPort",
     "direction": "out",
     "items": [
      "PaymentStatus"
     ]
    },
    {
     "name": "seasonOut",
     "port_type": "SeasonTicketPort",
     "direction": "out",
     "items": [
      "SeasonTicketStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "SensorReadingPort",
  "OccupancyDataPort",
  "PlateReadPort",
  "BarrierCommandPort",
  "SeasonTicketPort",
  "VehicleEventPort",
  "PaymentPort",
  "PaymentStatusPort",
  "DriverAppPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "sensorReadings",
   "source": "spaceSensor.occupancyOut",
   "target": "occupancyController.sensorIn",
   "description": "Per-space occupancy states to the occupancy controller."
  },
  {
   "name": "displayFeed",
   "source": "occupancyController.displayOut",
   "target": "levelDisplay.displayIn",
   "description": "Free-space count per level to the level display."
  },
  {
   "name": "accessOccupancyFeed",
   "source": "occupancyController.accessOut",
   "target": "accessController.occupancyIn",
   "description": "Free-space counts used for the car-park-full decision."
  },
  {
   "name": "appOccupancyFeed",
   "source": "occupancyController.appOut",
   "target": "mobileAppService.occupancyIn",
   "description": "Free-space counts for the mobile app service."
  },
  {
   "name": "plateReads",
   "source": "plateCamera.plateOut",
   "target": "accessController.plateIn",
   "description": "Recognised licence plates of entering and leaving vehicles."
  },
  {
   "name": "barrierCommand",
   "source": "accessController.barrierOut",
   "target": "entryBarrier.commandIn",
   "description": "Open or keep-closed command for the entry barrier."
  },
  {
   "name": "vehicleEvents",
   "source": "accessController.eventsOut",
   "target": "parkingSessionManager.eventsIn",
   "description": "Vehicle entry and exit events with plate identifier."
  },
  {
   "name": "durationTransmission",
   "source": "parkingSessionManager.paymentOut",
   "target": "cityPaymentPlatform.paymentIn",
   "description": "Parking duration of a departing vehicle to the city payment platform."
  },
  {
   "name": "departureRecords",
   "source": "parkingSessionManager.departureOut",
   "target": "plateDataRetentionManager.eventsIn",
   "description": "Departure records starting the 24-hour retention timer."
  },
  {
   "name": "paymentStatusFeed",
   "source": "cityPaymentPlatform.statusOut",
   "target": "plateDataRetentionManager.statusIn",
   "description": "Payment status used to decide whether deletion is blocked."
  },
  {
   "name": "seasonTicketCheck",
   "source": "cityPaymentPlatform.seasonOut",
   "target": "accessController.seasonIn",
   "description": "Season-ticket validity for a given plate."
  },
  {
   "name": "driverOccupancyView",
   "source": "mobileAppService.driverOut",
   "target": "driverDevice.appIn",
   "description": "Free-space counts shown to the driver before arrival."
  }
 ],
 "allocations": [
  {
   "requirement_id": "REQ-001",
   "components": [
    "spaceSensor"
   ],
   "rationale": "Each space sensor detects occupancy of its own parking space."
  },
  {
   "requirement_id": "REQ-002",
   "components": [
    "levelDisplay"
   ],
   "rationale": "The level display shows the free-space count of its level; the count itself is computed by the occupancy controller."
  },
  {
   "requirement_id": "REQ-003",
   "components": [
    "plateCamera"
   ],
   "rationale": "The plate camera reads licence plates of vehicles entering and leaving."
  },
  {
   "requirement_id": "REQ-004",
   "components": [
    "accessController",
    "entryBarrier"
   ],
   "rationale": "Shared: the access controller decides on season-ticket and full-car-park status, and the entry barrier physically remains closed on command."
  },
  {
   "requirement_id": "REQ-005",
   "components": [
    "mobileAppService"
   ],
   "rationale": "The mobile app service provides current free-space counts to drivers before arrival."
  },
  {
   "requirement_id": "REQ-006",
   "components": [
    "parkingSessionManager"
   ],
   "rationale": "The session manager computes parking duration at departure and transmits it to the city payment platform."
  },
  {
   "requirement_id": "REQ-007",
   "components": [
    "occupancyController"
   ],
   "rationale": "The occupancy controller aggregates and distributes state changes and bounds the update delay to 5 s."
  },
  {
   "requirement_id": "REQ-008",
   "components": [
    "plateCamera"
   ],
   "rationale": "Recognition accuracy is a property of the plate camera."
  },
  {
   "requirement_id": "REQ-009",
   "components": [
    "spaceSensor"
   ],
   "rationale": "The environmental operating range applies to the space sensors."
  },
  {
   "requirement_id": "REQ-010",
   "components": [
    "plateDataRetentionManager"
   ],
   "rationale": "The retention manager enforces 24-hour deletion of plate data unless payment is outstanding."
  },
  {
   "requirement_id": "R-001",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-002",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-003",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-004",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-005",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-006",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-007",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-008",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-009",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  },
  {
   "requirement_id": "R-010",
   "components": [
    "spaceSensor"
   ],
   "rationale": "auto-allocated: missing in LLM output"
  }
 ],
 "verifications": [
  {
   "name": "verifySpaceDetection",
   "requirement_ids": [
    "REQ-001"
   ],
   "method": "test",
   "description": "Park and remove test vehicles in each space type and confirm that each sensor reports the correct occupancy state."
  },
  {
   "name": "verifyLevelDisplayCounts",
   "requirement_ids": [
    "REQ-002"
   ],
   "method": "demonstration",
   "description": "Compare the free-space count shown on each level display with the actual number of free spaces on that level."
  },
  {
   "name": "verifyPlateCapture",
   "requirement_ids": [
    "REQ-003"
   ],
   "method": "test",
   "description": "Drive test vehicles through entry and exit and confirm that every passage produces a plate read."
  },
  {
   "name": "verifyBarrierControl",
   "requirement_ids": [
    "REQ-004"
   ],
   "method": "test",
   "description": "Simulate full and not-full car park states with and without valid season tickets and confirm the barrier response."
  },
  {
   "name": "verifyAppOccupancy",
   "requirement_ids": [
    "REQ-005"
   ],
   "method": "demonstration",
   "description": "From a driver device before arrival, confirm that the app shows the current free-space count."
  },
  {
   "name": "verifyDurationTransmission",
   "requirement_ids": [
    "REQ-006"
   ],
   "method": "test",
   "description": "Check that the transmitted duration equals the time between entry and exit for each test vehicle."
  },
  {
   "name": "verifyUpdateLatency",
   "requirement_ids": [
    "REQ-007"
   ],
   "method": "test",
   "description": "Toggle space states and measure the time until the displayed count changes; it must be no more than 5 s."
  },
  {
   "name": "verifyPlateRecognitionRate",
   "requirement_ids": [
    "REQ-008"
   ],
   "method": "test",
   "description": "Run a daylight field trial with a statistically significant number of passages and confirm at least 98 percent correct reads."
  },
  {
   "name": "verifySensorTemperature",
   "requirement_ids": [
    "REQ-009"
   ],
   "method": "test",
   "description": "Operate sensors in an environmental chamber at -20 °C and 50 °C and confirm correct function."
  },
  {
   "name": "verifyPlateRetention",
   "requirement_ids": [
    "REQ-010"
   ],
   "method": "inspection",
   "description": "Inspect the retention configuration and deletion logic, and check by analysis that deletion happens 24 hours after departure unless payment is outstanding."
  },
  {
   "name": "residualVerification",
   "requirement_ids": [
    "R-001",
    "R-002",
    "R-003",
    "R-004",
    "R-005",
    "R-006",
    "R-007",
    "R-008",
    "R-009",
    "R-010"
   ],
   "method": "test",
   "description": "auto-added: missing in LLM output"
  }
 ],
 "assumptions": [
  "Season-ticket validity is held and checked by the city payment platform, and the access controller queries it per plate.",
  "Payment status (outstanding or settled) is reported by the city payment platform for each departed vehicle.",
  "Only the entry barrier is required by the requirements; no exit barrier is modelled.",
  "The plate camera covers both entry and exit passages, and departure is detected from its plate reads.",
  "The car park is full when the total free-space count is zero.",
  "Each level has one level display at its entrance.",
  "The mobile app is served by a back-end MobileAppService, and the driver's device is external.",
  "Occupancy counts are computed per level from per-space sensor states, and the controller is a single logical node.",
  "Plate data is held only by the access controller and session manager until deletion, and is not transmitted outside the system except as the parking duration.",
  "Communication links between sensors, controllers, displays and the payment platform are available and their latency is included in the 5 s update budget.",
  "Daylight is defined by the test environment as the time between sunrise and sunset under natural light.",
  "Requirements do not specify sensor technology, camera technology or communication protocols, so these are left open.",
  "R-001 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-002 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-003 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-004 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-005 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-006 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-007 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-008 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-009 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "R-010 was not allocated by the model; allocated to spaceSensor by default (review needed)",
  "verification added by default for R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010 (review needed)",
  "[consistency] allocation references unknown requirement REQ-001",
  "[consistency] allocation references unknown requirement REQ-002",
  "[consistency] allocation references unknown requirement REQ-003",
  "[consistency] allocation references unknown requirement REQ-004",
  "[consistency] allocation references unknown requirement REQ-005",
  "[consistency] allocation references unknown requirement REQ-006",
  "[consistency] allocation references unknown requirement REQ-007",
  "[consistency] allocation references unknown requirement REQ-008",
  "[consistency] allocation references unknown requirement REQ-009",
  "[consistency] allocation references unknown requirement REQ-010"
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

