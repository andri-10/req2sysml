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
  "id": "EVC-001",
  "original_text": "The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.",
  "normalized_text": "The station shall authorise a charging session either by RFID card or by a remote start command from the CPO back-end.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-002",
  "original_text": "The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.",
  "normalized_text": "The station shall negotiate charging parameters with the vehicle according to ISO 15118-2 before energy transfer starts.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-003",
  "original_text": "The station shall deliver DC charging power of up to 150 kW.",
  "normalized_text": "The station shall deliver DC charging power of up to 150 kW.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "DC charging power",
    "operator": "<=",
    "value": "150",
    "unit": "kW",
    "source_quote": "deliver DC charging power of up to 150 kW",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-004",
  "original_text": "The station shall measure the energy delivered in each session.",
  "normalized_text": "The station shall measure the energy delivered in each session.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-005",
  "original_text": "The display shall show the state of charge, the delivered energy and the elapsed time during charging.",
  "normalized_text": "The station display shall show the state of charge, the delivered energy and the elapsed time during charging.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-006",
  "original_text": "The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.",
  "normalized_text": "The station shall report session start, session stop and meter values to the CPO back-end using OCPP 2.0.1.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-007",
  "original_text": "The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.",
  "normalized_text": "The station shall stop energy transfer when the user presents the authorising RFID card again or presses the stop button.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EVC-008",
  "original_text": "The station shall interrupt charging within 100 ms when an insulation fault is detected.",
  "normalized_text": "The station shall interrupt charging within 100 ms when an insulation fault is detected.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "charging interruption time after insulation fault detection",
    "operator": "<=",
    "value": "100",
    "unit": "ms",
    "source_quote": "interrupt charging within 100 ms when an insulation fault is detected",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-009",
  "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
  "normalized_text": "The energy meter shall be calibration-law compliant, meeting MID class B.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "EVC-010",
  "original_text": "The station shall achieve an availability of at least 97 % per calendar year.",
  "normalized_text": "The station shall achieve an availability of at least 97 % per calendar year.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "availability",
    "operator": ">=",
    "value": "97",
    "unit": "%",
    "source_quote": "an availability of at least 97 % per calendar year",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-011",
  "original_text": "The station shall operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C.",
  "normalized_text": "The station shall operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "ambient temperature (minimum)",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "ambient temperature (maximum)",
    "operator": "<=",
    "value": "45",
    "unit": "\u00b0C",
    "source_quote": "operate at ambient temperatures from -25 \u00b0C to 45 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-012",
  "original_text": "Communication with the CPO back-end shall use TLS with client certificates.",
  "normalized_text": "The station shall use TLS with client certificates for communication with the CPO back-end.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "EVC-013",
  "original_text": "User instructions on the display shall be available in at least English and German.",
  "normalized_text": "The station display shall present user instructions in at least English and German.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "DcChargingStation",
 "description": "A DC fast-charging station that authorises charging sessions by RFID card or remote start from the CPO back-end, negotiates charging parameters with the vehicle over ISO 15118-2, and delivers up to 150 kW of DC power. An energy meter measures delivered energy, and a user interface shows session status and presents bilingual instructions. An insulation monitor interrupts power within 100 ms of a fault. An OCPP 2.0.1 gateway reports session and meter data to the CPO back-end over TLS with client certificates. The station is housed in an enclosure rated for -25 °C to 45 °C and targets 97 % availability per calendar year.",
 "boundary": [
  "Inside: chargingStation and its parts chargingController, vehicleCommModule, powerConversionUnit, energyMeter, insulationMonitor, userInterface, ocppGateway, enclosure",
  "Outside: evDriver (user presenting RFID card or pressing stop button), evVehicle (vehicle requesting charge via ISO 15118-2), cpoBackend (CPO back-end issuing remote start and receiving OCPP reports)"
 ],
 "components": [
  {
   "name": "ChargingStation",
   "usage_name": "chargingStation",
   "description": "Root system of interest. Carries system-level availability target.",
   "ports": [],
   "attributes": [
    {
     "name": "availabilityTarget",
     "type": "Real",
     "value": "97",
     "unit": "%",
     "source_requirement": "EVC-010"
    }
   ],
   "external": false
  },
  {
   "name": "ChargingController",
   "usage_name": "chargingController",
   "description": "Session state machine. Authorises sessions from RFID or remote start, stops sessions on card re-presentation or stop button, and coordinates session status and events.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "userCommand",
     "port_type": "UserIoPort",
     "direction": "in",
     "items": [
      "SessionCommand"
     ]
    },
    {
     "name": "remoteCommand",
     "port_type": "BackendLinkPort",
     "direction": "in",
     "items": [
      "SessionCommand"
     ]
    },
    {
     "name": "sessionStatus",
     "port_type": "UserIoPort",
     "direction": "out",
     "items": [
      "SessionStatus"
     ]
    },
    {
     "name": "sessionEvents",
     "port_type": "BackendLinkPort",
     "direction": "out",
     "items": [
      "SessionEvent"
     ]
    },
    {
     "name": "meterValues",
     "port_type": "MeterPort",
     "direction": "in",
     "items": [
      "MeterReading"
     ]
    },
    {
     "name": "safetyEvent",
     "port_type": "SafetyPort",
     "direction": "in",
     "items": [
      "SafetyEvent"
     ]
    },
    {
     "name": "vehicleSession",
     "port_type": "SessionPort",
     "direction": "inout",
     "items": [
      "SessionState"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VehicleCommModule",
   "usage_name": "vehicleCommModule",
   "description": "Implements ISO 15118-2 communication with the vehicle and negotiates charging parameters before energy transfer.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "sessionControl",
     "port_type": "SessionPort",
     "direction": "in",
     "items": [
      "SessionState"
     ]
    },
    {
     "name": "vehicleLink",
     "port_type": "VehicleLinkPort",
     "direction": "inout",
     "items": [
      "VehicleMessage"
     ]
    },
    {
     "name": "powerRequest",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "PowerRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PowerConversionUnit",
   "usage_name": "powerConversionUnit",
   "description": "Converts grid power to DC and delivers it to the vehicle at up to 150 kW. Opens the power path on a safety trip.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "powerRequest",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "PowerRequest"
     ]
    },
    {
     "name": "dcOutput",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "safetyTrip",
     "port_type": "SafetyPort",
     "direction": "in",
     "items": [
      "SafetyTrip"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxDcPower",
     "type": "Real",
     "value": "150",
     "unit": "kW",
     "source_requirement": "EVC-003"
    }
   ],
   "external": false
  },
  {
   "name": "EnergyMeter",
   "usage_name": "energyMeter",
   "description": "Measures energy delivered in each session with MID class B calibration-law compliance.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "powerInlet",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "powerOutlet",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "meterValues",
     "port_type": "MeterPort",
     "direction": "out",
     "items": [
      "MeterReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "meterClass",
     "type": "String",
     "value": "B",
     "source_requirement": "EVC-009"
    }
   ],
   "external": false
  },
  {
   "name": "InsulationMonitor",
   "usage_name": "insulationMonitor",
   "description": "Detects insulation faults on the DC output and triggers immediate interruption of charging.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "safetyTrip",
     "port_type": "SafetyPort",
     "direction": "out",
     "items": [
      "SafetyTrip"
     ]
    },
    {
     "name": "faultNotice",
     "port_type": "SafetyPort",
     "direction": "out",
     "items": [
      "SafetyEvent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "interruptionTimeLimit",
     "type": "Real",
     "value": "100",
     "unit": "ms",
     "source_requirement": "EVC-008"
    }
   ],
   "external": false
  },
  {
   "name": "UserInterface",
   "usage_name": "userInterface",
   "description": "Provides the RFID reader, stop button, session display (state of charge, delivered energy, elapsed time) and bilingual instructions.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "driverIo",
     "port_type": "UserIoPort",
     "direction": "inout",
     "items": [
      "SessionCommand",
      "UserMessage"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "UserIoPort",
     "direction": "in",
     "items": [
      "SessionStatus"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "UserIoPort",
     "direction": "out",
     "items": [
      "SessionCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "instructionLanguages",
     "type": "String",
     "value": "English, German",
     "source_requirement": "EVC-013"
    }
   ],
   "external": false
  },
  {
   "name": "OcppGateway",
   "usage_name": "ocppGateway",
   "description": "Reports session start, session stop and meter values to the CPO back-end using OCPP 2.0.1 over TLS with client certificates, and relays remote start commands.",
   "parent": "chargingStation",
   "ports": [
    {
     "name": "backendLink",
     "port_type": "BackendLinkPort",
     "direction": "inout",
     "items": [
      "SessionCommand",
      "SessionEvent",
      "MeterReading"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "BackendLinkPort",
     "direction": "out",
     "items": [
      "SessionCommand"
     ]
    },
    {
     "name": "sessionEventsIn",
     "port_type": "BackendLinkPort",
     "direction": "in",
     "items": [
      "SessionEvent"
     ]
    },
    {
     "name": "meterValuesIn",
     "port_type": "MeterPort",
     "direction": "in",
     "items": [
      "MeterReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "ocppVersion",
     "type": "String",
     "value": "2.0.1",
     "source_requirement": "EVC-006"
    },
    {
     "name": "transportSecurity",
     "type": "String",
     "value": "TLS with client certificates",
     "source_requirement": "EVC-012"
    }
   ],
   "external": false
  },
  {
   "name": "Enclosure",
   "usage_name": "enclosure",
   "description": "Physical housing and thermal management that keeps all parts within the rated ambient range.",
   "parent": "chargingStation",
   "ports": [],
   "attributes": [
    {
     "name": "ambientTemperatureMin",
     "type": "Real",
     "value": "-25",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
    {
     "name": "ambientTemperatureMax",
     "type": "Real",
     "value": "45",
     "unit": "°C",
     "source_requirement": "EVC-011"
    }
   ],
   "external": false
  },
  {
   "name": "EvDriver",
   "usage_name": "evDriver",
   "description": "External actor: user presenting RFID card or pressing stop button.",
   "ports": [
    {
     "name": "userIo",
     "port_type": "UserIoPort",
     "direction": "inout",
     "items": [
      "SessionCommand",
      "UserMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "EvVehicle",
   "usage_name": "evVehicle",
   "description": "External actor: electric vehicle negotiating via ISO 15118-2 and receiving DC energy.",
   "ports": [
    {
     "name": "vehicleLink",
     "port_type": "VehicleLinkPort",
     "direction": "inout",
     "items": [
      "VehicleMessage"
     ]
    },
    {
     "name": "dcInput",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "CpoBackend",
   "usage_name": "cpoBackend",
   "description": "External actor: CPO back-end issuing remote start and receiving OCPP 2.0.1 reports.",
   "ports": [
    {
     "name": "backendLink",
     "port_type": "BackendLinkPort",
     "direction": "inout",
     "items": [
      "SessionCommand",
      "SessionEvent",
      "MeterReading"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "UserIoPort",
  "BackendLinkPort",
  "VehicleLinkPort",
  "PowerPort",
  "MeterPort",
  "SafetyPort",
  "SessionPort"
 ],
 "interfaces": [
  "Ocpp201Interface",
  "Iso15118Interface"
 ],
 "connections": [
  {
   "name": "driverToUserInterface",
   "source": "evDriver.userIo",
   "target": "userInterface.driverIo",
   "description": "RFID presentation and stop button input from the driver."
  },
  {
   "name": "userCommandToController",
   "source": "userInterface.commandOut",
   "target": "chargingController.userCommand",
   "description": "Authorisation and stop commands from the user interface."
  },
  {
   "name": "statusToUserInterface",
   "source": "chargingController.sessionStatus",
   "target": "userInterface.statusIn",
   "description": "State of charge, delivered energy and elapsed time for display."
  },
  {
   "name": "backendToOcppGateway",
   "source": "cpoBackend.backendLink",
   "target": "ocppGateway.backendLink",
   "interface": "Ocpp201Interface",
   "description": "OCPP 2.0.1 link to the CPO back-end over TLS."
  },
  {
   "name": "remoteCommandToController",
   "source": "ocppGateway.commandOut",
   "target": "chargingController.remoteCommand",
   "description": "Remote start command relayed from the CPO back-end."
  },
  {
   "name": "sessionEventsToOcppGateway",
   "source": "chargingController.sessionEvents",
   "target": "ocppGateway.sessionEventsIn",
   "description": "Session start and stop events for reporting."
  },
  {
   "name": "meterValuesToOcppGateway",
   "source": "energyMeter.meterValues",
   "target": "ocppGateway.meterValuesIn",
   "description": "Meter values for OCPP reporting."
  },
  {
   "name": "meterValuesToController",
   "source": "energyMeter.meterValues",
   "target": "chargingController.meterValues",
   "description": "Meter values used for session energy and status."
  },
  {
   "name": "sessionControlToVehicleComm",
   "source": "chargingController.vehicleSession",
   "target": "vehicleCommModule.sessionControl",
   "description": "Session state controlling ISO 15118-2 negotiation."
  },
  {
   "name": "vehicleLink",
   "source": "evVehicle.vehicleLink",
   "target": "vehicleCommModule.vehicleLink",
   "interface": "Iso15118Iso15118Interface",
   "description": "ISO 15118-2 communication with the vehicle."
  },
  {
   "name": "powerRequestToConversionUnit",
   "source": "vehicleCommModule.powerRequest",
   "target": "powerConversionUnit.powerRequest",
   "description": "Negotiated charging parameters applied to the power unit."
  },
  {
   "name": "dcOutputToEnergyMeter",
   "source": "powerConversionUnit.dcOutput",
   "target": "energyMeter.powerInlet",
   "description": "DC energy path through the meter."
  },
  {
   "name": "dcOutputToVehicle",
   "source": "energyMeter.powerOutlet",
   "target": "evVehicle.dcInput",
   "description": "Metered DC energy delivered to the vehicle."
  },
  {
   "name": "insulationTrip",
   "source": "insulationMonitor.safetyTrip",
   "target": "powerConversionUnit.safetyTrip",
   "description": "Immediate interruption of the DC power path on insulation fault."
  },
  {
   "name": "insulationNotice",
   "source": "insulationMonitor.faultNotice",
   "target": "chargingController.safetyEvent",
   "description": "Insulation fault notification to the session controller."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EVC-001",
   "components": [
    "chargingController"
   ],
   "rationale": "Session authorisation logic for RFID and remote start resides in the session state machine."
  },
  {
   "requirement_id": "EVC-002",
   "components": [
    "vehicleCommModule"
   ],
   "rationale": "ISO 15118-2 parameter negotiation is a vehicle communication function."
  },
  {
   "requirement_id": "EVC-003",
   "components": [
    "powerConversionUnit"
   ],
   "rationale": "DC power conversion and delivery determines the 150 kW capability."
  },
  {
   "requirement_id": "EVC-004",
   "components": [
    "energyMeter"
   ],
   "rationale": "Energy measurement per session is the meter's function."
  },
  {
   "requirement_id": "EVC-005",
   "components": [
    "userInterface"
   ],
   "rationale": "Display of session status is a user interface function."
  },
  {
   "requirement_id": "EVC-006",
   "components": [
    "ocppGateway"
   ],
   "rationale": "OCPP 2.0.1 reporting is handled by the gateway."
  },
  {
   "requirement_id": "EVC-007",
   "components": [
    "chargingController"
   ],
   "rationale": "Stop decision on card re-presentation or stop button belongs to the session state machine."
  },
  {
   "requirement_id": "EVC-008",
   "components": [
    "insulationMonitor",
    "powerConversionUnit"
   ],
   "rationale": "The monitor detects the fault and the power unit opens the DC path; both are needed to interrupt within 100 ms."
  },
  {
   "requirement_id": "EVC-009",
   "components": [
    "energyMeter"
   ],
   "rationale": "MID class B compliance applies to the meter itself."
  },
  {
   "requirement_id": "EVC-010",
   "components": [
    "chargingStation"
   ],
   "rationale": "Availability is a property of the station as a whole."
  },
  {
   "requirement_id": "EVC-011",
   "components": [
    "enclosure"
   ],
   "rationale": "Ambient operating range is provided by the housing and thermal management."
  },
  {
   "requirement_id": "EVC-012",
   "components": [
    "ocppGateway"
   ],
   "rationale": "TLS with client certificates is the transport security of the CPO link."
  },
  {
   "requirement_id": "EVC-013",
   "components": [
    "userInterface"
   ],
   "rationale": "Bilingual user instructions are presented by the user interface."
  }
 ],
 "verifications": [
  {
   "name": "verifySessionAuthorisation",
   "requirement_ids": [
    "EVC-001"
   ],
   "method": "test",
   "description": "Authorise sessions via RFID and via remote start from a simulated CPO back-end and confirm session start."
  },
  {
   "name": "verifyIso15118Negotiation",
   "requirement_ids": [
    "EVC-002"
   ],
   "method": "test",
   "description": "Run ISO 15118-2 conformance test cases against a reference vehicle and confirm parameter negotiation precedes energy transfer."
  },
  {
   "name": "verifyDcPowerRating",
   "requirement_ids": [
    "EVC-003"
   ],
   "method": "test",
   "description": "Measure delivered DC power under maximum load and confirm it does not exceed 150 kW."
  },
  {
   "name": "verifyEnergyMeasurement",
   "requirement_ids": [
    "EVC-004"
   ],
   "method": "test",
   "description": "Compare per-session energy reported by the meter against a reference meter."
  },
  {
   "name": "verifyDisplayContent",
   "requirement_ids": [
    "EVC-005"
   ],
   "method": "demonstration",
   "description": "During a charging session, confirm the display shows state of charge, delivered energy and elapsed time."
  },
  {
   "name": "verifyOcppReporting",
   "requirement_ids": [
    "EVC-006"
   ],
   "method": "test",
   "description": "Confirm OCPP 2.0.1 conformance for session start, session stop and meter value messages against the CPO test system."
  },
  {
   "name": "verifySessionStop",
   "requirement_ids": [
    "EVC-007"
   ],
   "method": "test",
   "description": "Stop sessions by re-presenting the RFID card and by pressing the stop button; confirm energy transfer ends."
  },
  {
   "name": "verifyInsulationInterruptTime",
   "requirement_ids": [
    "EVC-008"
   ],
   "method": "test",
   "description": "Inject an insulation fault and measure the time from fault to DC power interruption; confirm it is 100 ms or less."
  },
  {
   "name": "verifyMidClassB",
   "requirement_ids": [
    "EVC-009"
   ],
   "method": "inspection",
   "description": "Inspect the meter type approval and MID class B certificate and confirm accuracy class."
  },
  {
   "name": "analyseAvailability",
   "requirement_ids": [
    "EVC-010"
   ],
   "method": "analysis",
   "description": "Model failure rates and repair times from component reliability data and confirm predicted availability is at least 97 % per calendar year."
  },
  {
   "name": "testAmbientRange",
   "requirement_ids": [
    "EVC-011"
   ],
   "method": "test",
   "description": "Operate the station in an environmental chamber at -25 °C and 45 °C and confirm functional operation."
  },
  {
   "name": "verifyTlsClientCertificates",
   "requirement_ids": [
    "EVC-012"
   ],
   "method": "test",
   "description": "Attempt connections without a client certificate and with an invalid one; confirm rejection, and confirm a valid certificate establishes TLS."
  },
  {
   "name": "inspectBilingualInstructions",
   "requirement_ids": [
    "EVC-013"
   ],
   "method": "inspection",
   "description": "Inspect the user interface software and labels to confirm instructions are available in English and German."
  }
 ],
 "assumptions": [
  "The RFID reader and stop button are physical parts of the user interface and are not separate components.",
  "The station is DC-only with one connector; AC charging, cable and connector design are outside the scope of these requirements.",
  "ISO 15118-2 is used without Plug and Charge (ISO 15118-20), and no payment or contract certificate handling is in scope.",
  "The energy meter is an integral part of the power path and is located between the power conversion unit and the vehicle connector.",
  "Insulation interruption is executed by opening the DC power path in the power conversion unit, and the 100 ms limit applies to that action.",
  "OCPP 2.0.1 is carried over WebSocket with TLS; the TLS handshake uses client certificates issued by the CPO.",
  "The 97 % availability target includes planned maintenance downtime unless the CPO contract states otherwise.",
  "The -25 °C to 45 °C range is an operating range; storage temperature requirements are not specified.",
  "English and German are the only languages required; additional languages are not in scope.",
  "Session status values are derived from meter readings and the vehicle state of charge reported over ISO 15118-2.",
  "The station is powered from a grid connection that is outside the system boundary.",
  "Remote start commands from the CPO back-end are authorised without an RFID card once the CPO connection is established and TLS is verified."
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

