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
  "id": "BS-01",
  "original_text": "Users shall be able to unlock a bike with the app or with a contactless card at the station terminal.",
  "normalized_text": "The system shall allow users to unlock a bike with the app or with a contactless card at the station terminal.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-02",
  "original_text": "The system shall end a rental when the bike is locked into any docking point.",
  "normalized_text": "The system shall end a rental when the bike is locked into any docking point.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-03",
  "original_text": "Docking stations shall charge the battery of each docked e-bike.",
  "normalized_text": "Docking stations shall charge the battery of each docked e-bike.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-04",
  "original_text": "The app shall show the number of available bikes and free docks at each station in real time.",
  "normalized_text": "The app shall show the number of available bikes and free docks at each station in real time.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-05",
  "original_text": "The system shall charge the user through the PSP at the end of each rental.",
  "normalized_text": "The system shall charge the user through the external payment service provider (PSP) at the end of each rental.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BS-06",
  "original_text": "A bike shall be released within 3 seconds after a valid unlock request.",
  "normalized_text": "The system shall release a bike within 3 seconds after a valid unlock request.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "bike release time after valid unlock request",
    "operator": "<=",
    "value": "3",
    "unit": "s",
    "source_quote": "A bike shall be released within 3 seconds after a valid unlock request.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BS-07",
  "original_text": "A fully charged e-bike shall provide at least 50 km of assisted range.",
  "normalized_text": "The system shall provide at least 50 km of assisted range for a fully charged e-bike.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "assisted range of fully charged e-bike",
    "operator": ">=",
    "value": "50",
    "unit": "km",
    "source_quote": "A fully charged e-bike shall provide at least 50 km of assisted range.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BS-08",
  "original_text": "Payment card data shall never be stored by the operator's systems.",
  "normalized_text": "The operator's systems shall never store payment card data.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "BS-09",
  "original_text": "Stations and bikes shall be weatherproof to IP65.",
  "normalized_text": "Stations and bikes shall be weatherproof to IP65.",
  "type": "non-functional",
  "subtype": "physical",
  "constraints": [
   {
    "parameter": "ingress protection rating",
    "operator": "=",
    "value": "IP65",
    "source_quote": "Stations and bikes shall be weatherproof to IP65.",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "BikeSharingSystem",
 "description": "The BikeSharingSystem is a station-based e-bike rental system. Users unlock bikes through a customer app or a contactless card at a station terminal. A rental service validates unlock requests, commands the docking station to release the bike, and ends the rental when the bike is locked into any docking point. Docking stations charge the batteries of docked e-bikes and report dock occupancy to an availability service, which publishes real-time bike and free-dock counts to the app. At rental end, the rental service instructs a payment adapter to charge the user through an external payment service provider (PSP). The payment adapter relays only tokenised payment data, so the operator's systems never store card data. The bikes and stations are designed to IP65 ingress protection.",
 "boundary": [
  "Inside: customerApp, stationTerminal, dockingStation, ebike, rentalService, availabilityService, paymentAdapter",
  "Outside: user (external actor who interacts with the app and terminal)",
  "Outside: paymentServiceProvider (external PSP that processes charges and holds card data)",
  "Outside: physical environment (weather) and the electrical grid supplying the docking stations"
 ],
 "components": [
  {
   "name": "BikeSharingSystem",
   "usage_name": "bikeSharingSystem",
   "description": "Root system of interest containing all internal parts.",
   "ports": [],
   "attributes": [],
   "external": false
  },
  {
   "name": "CustomerApp",
   "usage_name": "customerApp",
   "description": "Mobile application used by the user to request bike unlocks and to display real-time bike and dock availability per station.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "unlockRequestOut",
     "port_type": "UnlockRequestPort",
     "direction": "out",
     "items": [
      "UnlockRequest"
     ]
    },
    {
     "name": "availabilityIn",
     "port_type": "AvailabilityPort",
     "direction": "in",
     "items": [
      "AvailabilityReport"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StationTerminal",
   "usage_name": "stationTerminal",
   "description": "Terminal at each station with a contactless card reader used to submit unlock requests.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "cardReadOut",
     "port_type": "UnlockRequestPort",
     "direction": "out",
     "items": [
      "UnlockRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "DockingStation",
   "usage_name": "dockingStation",
   "description": "Station hardware with docking points that releases and locks bikes, detects docking events, charges docked e-bikes, and is weatherproof to IP65.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "unlockCmdIn",
     "port_type": "UnlockRequestPort",
     "direction": "in",
     "items": [
      "UnlockRequest"
     ]
    },
    {
     "name": "dockEventOut",
     "port_type": "DockEventPort",
     "direction": "out",
     "items": [
      "DockEvent"
     ]
    },
    {
     "name": "bikeLink",
     "port_type": "BikeLinkPort",
     "direction": "inout",
     "items": [
      "BikeLockCommand"
     ]
    },
    {
     "name": "chargeOut",
     "port_type": "ChargingPort",
     "direction": "out",
     "items": [
      "ChargeSupply"
     ]
    }
   ],
   "attributes": [
    {
     "name": "releaseTimeLimit",
     "type": "DurationValue",
     "value": "3",
     "unit": "s",
     "source_requirement": "BS-06"
    },
    {
     "name": "ingressProtection",
     "type": "String",
     "value": "IP65",
     "source_requirement": "BS-09"
    }
   ],
   "external": false
  },
  {
   "name": "Ebike",
   "usage_name": "ebike",
   "description": "Electric bike with a battery, assisted drive, and a dock-compatible lock, weatherproof to IP65.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "bikeLink",
     "port_type": "BikeLinkPort",
     "direction": "inout",
     "items": [
      "BikeLockCommand"
     ]
    },
    {
     "name": "chargeIn",
     "port_type": "ChargingPort",
     "direction": "in",
     "items": [
      "ChargeSupply"
     ]
    }
   ],
   "attributes": [
    {
     "name": "assistedRangeMin",
     "type": "Real",
     "value": "50",
     "unit": "km",
     "source_requirement": "BS-07"
    },
    {
     "name": "ingressProtection",
     "type": "String",
     "value": "IP65",
     "source_requirement": "BS-09"
    }
   ],
   "external": false
  },
  {
   "name": "RentalService",
   "usage_name": "rentalService",
   "description": "Back-end service that validates unlock requests, issues unlock commands, tracks rental state, ends rentals on docking events, and triggers the end-of-rental charge.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "unlockRequestIn",
     "port_type": "UnlockRequestPort",
     "direction": "in",
     "items": [
      "UnlockRequest"
     ]
    },
    {
     "name": "unlockCmdOut",
     "port_type": "UnlockRequestPort",
     "direction": "out",
     "items": [
      "UnlockRequest"
     ]
    },
    {
     "name": "dockEventIn",
     "port_type": "DockEventPort",
     "direction": "in",
     "items": [
      "DockEvent"
     ]
    },
    {
     "name": "paymentOut",
     "port_type": "PaymentPort",
     "direction": "out",
     "items": [
      "PaymentRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "AvailabilityService",
   "usage_name": "availabilityService",
   "description": "Service that aggregates dock events into per-station counts of available bikes and free docks and pushes them in real time to the app.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "dockEventIn",
     "port_type": "DockEventPort",
     "direction": "in",
     "items": [
      "DockEvent"
     ]
    },
    {
     "name": "availabilityOut",
     "port_type": "AvailabilityPort",
     "direction": "out",
     "items": [
      "AvailabilityReport"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PaymentAdapter",
   "usage_name": "paymentAdapter",
   "description": "Adapter that forwards end-of-rental charge requests to the external PSP using tokenised payment references only and never stores card data.",
   "parent": "bikeSharingSystem",
   "ports": [
    {
     "name": "paymentRequestIn",
     "port_type": "PaymentPort",
     "direction": "in",
     "items": [
      "PaymentRequest"
     ]
    },
    {
     "name": "pspLink",
     "port_type": "PspLinkPort",
     "direction": "inout",
     "items": [
      "PaymentRequest",
      "PaymentResult"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PaymentServiceProvider",
   "usage_name": "paymentServiceProvider",
   "description": "External PSP that processes card payments and holds the card data.",
   "ports": [
    {
     "name": "pspLink",
     "port_type": "PspLinkPort",
     "direction": "inout",
     "items": [
      "PaymentRequest",
      "PaymentResult"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "User",
   "usage_name": "user",
   "description": "Person renting bikes using the app or a contactless card.",
   "ports": [],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "UnlockRequestPort",
  "DockEventPort",
  "BikeLinkPort",
  "ChargingPort",
  "AvailabilityPort",
  "PaymentPort",
  "PspLinkPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "appUnlockRequest",
   "source": "customerApp.unlockRequestOut",
   "target": "rentalService.unlockRequestIn",
   "description": "App-originated unlock request for validation."
  },
  {
   "name": "cardUnlockRequest",
   "source": "stationTerminal.cardReadOut",
   "target": "rentalService.unlockRequestIn",
   "description": "Card-originated unlock request from the station terminal for validation."
  },
  {
   "name": "unlockCommand",
   "source": "rentalService.unlockCmdOut",
   "target": "dockingStation.unlockCmdIn",
   "description": "Validated unlock command sent to the docking point holding the bike."
  },
  {
   "name": "dockEventToRental",
   "source": "dockingStation.dockEventOut",
   "target": "rentalService.dockEventIn",
   "description": "Docking and undocking events used to end rentals when a bike is locked into any docking point."
  },
  {
   "name": "dockEventToAvailability",
   "source": "dockingStation.dockEventOut",
   "target": "availabilityService.dockEventIn",
   "description": "Dock occupancy events used to compute station availability."
  },
  {
   "name": "availabilityFeed",
   "source": "availabilityService.availabilityOut",
   "target": "customerApp.availabilityIn",
   "description": "Real-time per-station bike and free-dock counts pushed to the app."
  },
  {
   "name": "endOfRentalPayment",
   "source": "rentalService.paymentOut",
   "target": "paymentAdapter.paymentRequestIn",
   "description": "Charge request issued at the end of each rental."
  },
  {
   "name": "pspChannel",
   "source": "paymentAdapter.pspLink",
   "target": "paymentServiceProvider.pspLink",
   "description": "Tokenised charge request and result exchange with the external PSP."
  },
  {
   "name": "bikeDockLink",
   "source": "dockingStation.bikeLink",
   "target": "ebike.bikeLink",
   "description": "Mechanical lock and release command link between the dock and the bike."
  },
  {
   "name": "dockChargeLink",
   "source": "dockingStation.chargeOut",
   "target": "ebike.chargeIn",
   "description": "Charging supply from the docking point to the docked e-bike battery."
  }
 ],
 "allocations": [
  {
   "requirement_id": "BS-01",
   "components": [
    "customerApp",
    "stationTerminal",
    "rentalService"
   ],
   "rationale": "Unlock requests originate in the app or the station terminal; the rental service validates them before release. The unlock origin is shared, so several components realise the requirement."
  },
  {
   "requirement_id": "BS-02",
   "components": [
    "dockingStation",
    "rentalService"
   ],
   "rationale": "The docking station detects the lock event; the rental service ends the rental on that event. Both are needed, so the requirement is shared."
  },
  {
   "requirement_id": "BS-03",
   "components": [
    "dockingStation"
   ],
   "rationale": "Charging of docked e-bike batteries is performed by the docking point hardware."
  },
  {
   "requirement_id": "BS-04",
   "components": [
    "availabilityService"
   ],
   "rationale": "Aggregation of dock occupancy into real-time station counts is the single responsibility of the availability service, which feeds the app."
  },
  {
   "requirement_id": "BS-05",
   "components": [
    "paymentAdapter"
   ],
   "rationale": "The payment adapter is the only component that interfaces with the external PSP for end-of-rental charging."
  },
  {
   "requirement_id": "BS-06",
   "components": [
    "dockingStation"
   ],
   "rationale": "The bike is physically released by the docking point after a valid unlock command, so the release time limit is realised there."
  },
  {
   "requirement_id": "BS-07",
   "components": [
    "ebike"
   ],
   "rationale": "Assisted range is a property of the e-bike battery and drive system."
  },
  {
   "requirement_id": "BS-08",
   "components": [
    "paymentAdapter"
   ],
   "rationale": "The adapter relays only tokenised references to the PSP, so card data never enters the operator's systems."
  },
  {
   "requirement_id": "BS-09",
   "components": [
    "dockingStation",
    "ebike"
   ],
   "rationale": "Both stations and bikes must meet the IP65 rating, so the requirement is shared between the two physical components."
  }
 ],
 "verifications": [
  {
   "name": "verifyUnlockViaAppAndCard",
   "requirement_ids": [
    "BS-01"
   ],
   "method": "test",
   "description": "Execute end-to-end unlock scenarios using the app and a contactless card at a station terminal, and confirm that valid requests release a bike and invalid requests do not."
  },
  {
   "name": "verifyRentalEndOnDocking",
   "requirement_ids": [
    "BS-02"
   ],
   "method": "test",
   "description": "Lock a bike into each docking point type and confirm the rental ends and the end time is recorded."
  },
  {
   "name": "verifyDockedBatteryCharging",
   "requirement_ids": [
    "BS-03"
   ],
   "method": "test",
   "description": "Dock discharged e-bikes and measure battery state of charge over time to confirm charging occurs."
  },
  {
   "name": "verifyRealTimeAvailability",
   "requirement_ids": [
    "BS-04"
   ],
   "method": "test",
   "description": "Change dock occupancy and confirm the app shows updated bike and free-dock counts within the real-time latency budget."
  },
  {
   "name": "verifyEndOfRentalCharge",
   "requirement_ids": [
    "BS-05"
   ],
   "method": "demonstration",
   "description": "Complete rentals against the PSP sandbox and confirm one charge per rental is requested at rental end."
  },
  {
   "name": "verifyBikeReleaseTime",
   "requirement_ids": [
    "BS-06"
   ],
   "method": "test",
   "description": "Measure elapsed time from a valid unlock request to physical release over repeated trials and confirm it is at most 3 s."
  },
  {
   "name": "verifyAssistedRange",
   "requirement_ids": [
    "BS-07"
   ],
   "method": "test",
   "description": "Run a fully charged e-bike under the standard assisted-range test cycle and confirm at least 50 km is achieved."
  },
  {
   "name": "verifyNoCardDataStorage",
   "requirement_ids": [
    "BS-08"
   ],
   "method": "inspection",
   "description": "Inspect the data model, persistence layer, logs, and PSP messages to confirm no card data is stored or transmitted through operator systems."
  },
  {
   "name": "verifyIp65Rating",
   "requirement_ids": [
    "BS-09"
   ],
   "method": "test",
   "description": "Test sample stations and bikes against IEC 60529 IP65 dust and water jet procedures."
  }
 ],
 "assumptions": [
  "The docking points detect a bike lock event reliably and report it to the rental service as the end-of-rental trigger.",
  "Unlock requests from the app and the card terminal are validated by the same rental service instance.",
  "The contactless card is tokenised by the PSP or card scheme, so the terminal forwards only a payment token or card identifier, not the card data.",
  "Payment is charged once per rental at rental end and the PSP returns a result that the payment adapter reports back.",
  "Real-time availability means updates are pushed to the app within a few seconds of a dock event; the exact latency target is not specified.",
  "The docking station's power supply is grid-connected and sufficient to charge all docked e-bikes concurrently.",
  "Each e-bike is identified uniquely and its lock can be commanded only by the docking point that holds it.",
  "The user is identified by an account in the app; card-only users are identified by their card token.",
  "The e-bike battery capacity is sized to meet the 50 km assisted-range requirement; the capacity value is not stated in the source.",
  "Weatherproofing applies to the operating enclosure; connectors and cabling are covered by the same IP65 rating."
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

