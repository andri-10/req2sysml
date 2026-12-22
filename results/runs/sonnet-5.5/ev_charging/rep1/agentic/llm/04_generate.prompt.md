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
  "normalized_text": "The station shall authorise a charging session by RFID card or by a remote start command from the CPO back-end.",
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
    "source_quote": "up to 150 kW",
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
  "normalized_text": "The display shall show the state of charge, the delivered energy and the elapsed time during charging.",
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
    "source_quote": "within 100 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-009",
  "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
  "normalized_text": "The energy meter shall be calibration-law compliant (MID class B).",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 },
 {
  "id": "EVC-010",
  "original_text": "The station shall achieve an availability of at least 97 % per calendar year.",
  "normalized_text": "The station shall achieve an availability of at least 97 % per calendar year.",
  "type": "non-functional",
  "subtype": "availability",
  "constraints": [
   {
    "parameter": "availability per calendar year",
    "operator": ">=",
    "value": "97",
    "unit": "%",
    "source_quote": "at least 97 % per calendar year",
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
    "parameter": "minimum ambient operating temperature",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "from -25 \u00b0C to 45 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "maximum ambient operating temperature",
    "operator": "<=",
    "value": "45",
    "unit": "\u00b0C",
    "source_quote": "from -25 \u00b0C to 45 \u00b0C",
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
  "normalized_text": "The station shall provide user instructions on the display in at least English and German.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "DcChargingStation",
 "description": "A DC electric vehicle charging station delivering up to 150 kW. It authorises sessions via RFID or remote start from the CPO back-end, negotiates parameters with the vehicle per ISO 15118-2, delivers and meters DC energy with MID-compliant metering, monitors insulation and interrupts charging within 100 ms on a fault, shows session data to the user in English and German, and reports to the CPO back-end over OCPP 2.0.1 secured by mutual TLS.",
 "boundary": [
  "Inside: StationController, RfidReader, PowerConverter, EnergyMeter, InsulationMonitor, ContactorUnit, VehicleCommunicationController, BackendCommunicationUnit, UserInterface",
  "Outside (external): Driver, ElectricVehicle, CpoBackend, GridSupply",
  "Enclosure and thermal management are implementation details; their environmental performance is allocated to the whole station via the StationController assumption"
 ],
 "components": [
  {
   "name": "DcChargingStation",
   "usage_name": "dcChargingStation",
   "description": "System of interest; top-level container of all station parts. Carries system-level environmental and availability attributes.",
   "ports": [],
   "attributes": [
    {
     "name": "minAmbientTemperature",
     "type": "Real",
     "value": "-25",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
    {
     "name": "maxAmbientTemperature",
     "type": "Real",
     "value": "45",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
    {
     "name": "minAnnualAvailability",
     "type": "Real",
     "value": "97",
     "unit": "%",
     "source_requirement": "EVC-010"
    }
   ],
   "external": false
  },
  {
   "name": "StationController",
   "usage_name": "stationController",
   "description": "Orchestrates the charging session: authorisation decision, session state machine, start/stop handling, and reaction to faults.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "authIn",
     "port_type": "AuthPort",
     "direction": "in",
     "items": [
      "AuthorisationRequest"
     ]
    },
    {
     "name": "remoteCmdIn",
     "port_type": "BackendCtrlPort",
     "direction": "in",
     "items": [
      "RemoteStartCommand"
     ]
    },
    {
     "name": "sessionEventOut",
     "port_type": "BackendCtrlPort",
     "direction": "out",
     "items": [
      "SessionEvent",
      "MeterValues"
     ]
    },
    {
     "name": "vehicleCtrl",
     "port_type": "VehicleCtrlPort",
     "direction": "inout",
     "items": [
      "ChargingParameters",
      "VehicleStatus"
     ]
    },
    {
     "name": "powerCtrl",
     "port_type": "PowerCtrlPort",
     "direction": "out",
     "items": [
      "PowerSetpoint"
     ]
    },
    {
     "name": "contactorCtrl",
     "port_type": "SwitchCtrlPort",
     "direction": "out",
     "items": [
      "ContactorCommand"
     ]
    },
    {
     "name": "meterIn",
     "port_type": "MeterDataPort",
     "direction": "in",
     "items": [
      "MeterValues"
     ]
    },
    {
     "name": "faultIn",
     "port_type": "FaultPort",
     "direction": "in",
     "items": [
      "InsulationFaultSignal"
     ]
    },
    {
     "name": "uiOut",
     "port_type": "DisplayPort",
     "direction": "out",
     "items": [
      "SessionDisplayData"
     ]
    },
    {
     "name": "stopIn",
     "port_type": "StopPort",
     "direction": "in",
     "items": [
      "StopRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "RfidReader",
   "usage_name": "rfidReader",
   "description": "Reads RFID cards for session authorisation and for stop by re-presenting the same card.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "cardIn",
     "port_type": "CardPort",
     "direction": "in",
     "items": [
      "RfidCardId"
     ]
    },
    {
     "name": "authOut",
     "port_type": "AuthPort",
     "direction": "out",
     "items": [
      "AuthorisationRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VehicleCommunicationController",
   "usage_name": "vehicleComm",
   "description": "Implements the ISO 15118-2 stack (SECC) for parameter negotiation and charge-loop communication with the vehicle.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "ctrlPort",
     "port_type": "VehicleCtrlPort",
     "direction": "inout",
     "items": [
      "ChargingParameters",
      "VehicleStatus"
     ]
    },
    {
     "name": "evLink",
     "port_type": "VehicleLinkPort",
     "direction": "inout",
     "items": [
      "Iso15118Message"
     ]
    }
   ],
   "attributes": [
    {
     "name": "protocolStandard",
     "type": "String",
     "value": "ISO 15118-2",
     "source_requirement": "EVC-002"
    }
   ],
   "external": false
  },
  {
   "name": "PowerConverter",
   "usage_name": "powerConverter",
   "description": "AC/DC power stage delivering regulated DC output up to 150 kW to the vehicle.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "gridIn",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "ctrlIn",
     "port_type": "PowerCtrlPort",
     "direction": "in",
     "items": [
      "PowerSetpoint"
     ]
    },
    {
     "name": "dcOut",
     "port_type": "DcPowerPort",
     "direction": "out",
     "items": [
      "DcPower"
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
   "description": "MID class B compliant DC energy meter measuring energy delivered per session.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "dcIn",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "dcOut",
     "port_type": "DcPowerPort",
     "direction": "out",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "dataOut",
     "port_type": "MeterDataPort",
     "direction": "out",
     "items": [
      "MeterValues"
     ]
    }
   ],
   "attributes": [
    {
     "name": "accuracyClass",
     "type": "String",
     "value": "MID class B",
     "source_requirement": "EVC-009"
    }
   ],
   "external": false
  },
  {
   "name": "InsulationMonitor",
   "usage_name": "insulationMonitor",
   "description": "Monitors DC insulation resistance and raises a fault signal directly to the contactor unit and controller.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "dcSense",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "faultToContactor",
     "port_type": "FaultPort",
     "direction": "out",
     "items": [
      "InsulationFaultSignal"
     ]
    },
    {
     "name": "faultToController",
     "port_type": "FaultPort",
     "direction": "out",
     "items": [
      "InsulationFaultSignal"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxInterruptionTime",
     "type": "DurationValue",
     "value": "100",
     "unit": "ms",
     "source_requirement": "EVC-008"
    }
   ],
   "external": false
  },
  {
   "name": "ContactorUnit",
   "usage_name": "contactorUnit",
   "description": "DC output switching device that opens on controller command or directly on insulation fault, interrupting energy transfer.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "dcIn",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "dcOut",
     "port_type": "DcPowerPort",
     "direction": "out",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "cmdIn",
     "port_type": "SwitchCtrlPort",
     "direction": "in",
     "items": [
      "ContactorCommand"
     ]
    },
    {
     "name": "faultIn",
     "port_type": "FaultPort",
     "direction": "in",
     "items": [
      "InsulationFaultSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BackendCommunicationUnit",
   "usage_name": "backendComm",
   "description": "OCPP 2.0.1 client over TLS with client certificates; handles remote start and reports session events and meter values.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "ctrlPort",
     "port_type": "BackendCtrlPort",
     "direction": "inout",
     "items": [
      "RemoteStartCommand",
      "SessionEvent",
      "MeterValues"
     ]
    },
    {
     "name": "cpoLink",
     "port_type": "BackendLinkPort",
     "direction": "inout",
     "items": [
      "OcppMessage"
     ]
    }
   ],
   "attributes": [
    {
     "name": "protocolStandard",
     "type": "String",
     "value": "OCPP 2.0.1",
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
   "name": "UserInterface",
   "usage_name": "userInterface",
   "description": "Display and stop button; shows state of charge, delivered energy, elapsed time and instructions in English and German.",
   "parent": "DcChargingStation",
   "ports": [
    {
     "name": "displayIn",
     "port_type": "DisplayPort",
     "direction": "in",
     "items": [
      "SessionDisplayData"
     ]
    },
    {
     "name": "stopOut",
     "port_type": "StopPort",
     "direction": "out",
     "items": [
      "StopRequest"
     ]
    },
    {
     "name": "userIo",
     "port_type": "UserIoPort",
     "direction": "inout",
     "items": [
      "UserInformation",
      "ButtonPress"
     ]
    }
   ],
   "attributes": [
    {
     "name": "supportedLanguages",
     "type": "String",
     "value": "English, German",
     "source_requirement": "EVC-013"
    }
   ],
   "external": false
  },
  {
   "name": "Driver",
   "usage_name": "driver",
   "description": "Person presenting RFID card, pressing stop and reading the display.",
   "ports": [
    {
     "name": "cardOut",
     "port_type": "CardPort",
     "direction": "out",
     "items": [
      "RfidCardId"
     ]
    },
    {
     "name": "userIo",
     "port_type": "UserIoPort",
     "direction": "inout",
     "items": [
      "UserInformation",
      "ButtonPress"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ElectricVehicle",
   "usage_name": "electricVehicle",
   "description": "Vehicle being charged; ISO 15118-2 peer and DC power sink.",
   "ports": [
    {
     "name": "commLink",
     "port_type": "VehicleLinkPort",
     "direction": "inout",
     "items": [
      "Iso15118Message"
     ]
    },
    {
     "name": "dcIn",
     "port_type": "DcPowerPort",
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
   "description": "Charge point operator central system.",
   "ports": [
    {
     "name": "stationLink",
     "port_type": "BackendLinkPort",
     "direction": "inout",
     "items": [
      "OcppMessage"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "GridSupply",
   "usage_name": "gridSupply",
   "description": "Upstream AC grid connection.",
   "ports": [
    {
     "name": "acOut",
     "port_type": "AcPowerPort",
     "direction": "out",
     "items": [
      "AcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "AuthPort",
  "BackendCtrlPort",
  "VehicleCtrlPort",
  "PowerCtrlPort",
  "SwitchCtrlPort",
  "MeterDataPort",
  "FaultPort",
  "DisplayPort",
  "StopPort",
  "CardPort",
  "VehicleLinkPort",
  "AcPowerPort",
  "DcPowerPort",
  "BackendLinkPort",
  "UserIoPort"
 ],
 "interfaces": [
  "AuthInterface",
  "BackendCtrlInterface",
  "VehicleCtrlInterface",
  "PowerCtrlInterface",
  "SwitchCtrlInterface",
  "MeterDataInterface",
  "FaultInterface",
  "DisplayInterface",
  "StopInterface",
  "CardInterface",
  "VehicleLinkInterface",
  "AcPowerInterface",
  "DcPowerInterface",
  "BackendLinkInterface",
  "UserIoInterface"
 ],
 "connections": [
  {
   "name": "cardToReader",
   "source": "driver.cardOut",
   "target": "rfidReader.cardIn",
   "interface": "CardInterface",
   "description": "Driver presents RFID card."
  },
  {
   "name": "readerToController",
   "source": "rfidReader.authOut",
   "target": "stationController.authIn",
   "interface": "AuthInterface",
   "description": "Card identifier forwarded for authorisation and stop."
  },
  {
   "name": "backendToController",
   "source": "backendComm.ctrlPort",
   "target": "stationController.remoteCmdIn",
   "interface": "BackendCtrlInterface",
   "description": "Remote start commands from the CPO."
  },
  {
   "name": "controllerToBackend",
   "source": "stationController.sessionEventOut",
   "target": "backendComm.ctrlPort",
   "interface": "BackendCtrlInterface",
   "description": "Session start/stop events and meter values for OCPP reporting."
  },
  {
   "name": "cpoToStation",
   "source": "backendComm.cpoLink",
   "target": "cpoBackend.stationLink",
   "interface": "BackendLinkInterface",
   "description": "OCPP 2.0.1 over mutual TLS."
  },
  {
   "name": "controllerToVehicleComm",
   "source": "stationController.vehicleCtrl",
   "target": "vehicleComm.ctrlPort",
   "interface": "VehicleCtrlInterface",
   "description": "Charging parameter negotiation and status exchange."
  },
  {
   "name": "vehicleCommToEv",
   "source": "vehicleComm.evLink",
   "target": "electricVehicle.commLink",
   "interface": "VehicleLinkInterface",
   "description": "ISO 15118-2 communication."
  },
  {
   "name": "controllerToConverter",
   "source": "stationController.powerCtrl",
   "target": "powerConverter.ctrlIn",
   "interface": "PowerCtrlInterface",
   "description": "Power setpoint."
  },
  {
   "name": "gridToConverter",
   "source": "gridSupply.acOut",
   "target": "powerConverter.gridIn",
   "interface": "AcPowerInterface",
   "description": "AC input power."
  },
  {
   "name": "converterToMeter",
   "source": "powerConverter.dcOut",
   "target": "energyMeter.dcIn",
   "interface": "DcPowerInterface",
   "description": "DC power through meter."
  },
  {
   "name": "meterToContactor",
   "source": "energyMeter.dcOut",
   "target": "contactorUnit.dcIn",
   "interface": "DcPowerInterface",
   "description": "Metered DC power to the contactor."
  },
  {
   "name": "contactorToEv",
   "source": "contactorUnit.dcOut",
   "target": "electricVehicle.dcIn",
   "interface": "DcPowerInterface",
   "description": "DC charging power to vehicle."
  },
  {
   "name": "meterToController",
   "source": "energyMeter.dataOut",
   "target": "stationController.meterIn",
   "interface": "MeterDataInterface",
   "description": "Session energy and meter values."
  },
  {
   "name": "controllerToContactor",
   "source": "stationController.contactorCtrl",
   "target": "contactorUnit.cmdIn",
   "interface": "SwitchCtrlInterface",
   "description": "Normal open/close commands."
  },
  {
   "name": "faultToContactorLink",
   "source": "insulationMonitor.faultToContactor",
   "target": "contactorUnit.faultIn",
   "interface": "FaultInterface",
   "description": "Direct hard-wired fault path to meet 100 ms."
  },
  {
   "name": "faultToControllerLink",
   "source": "insulationMonitor.faultToController",
   "target": "stationController.faultIn",
   "interface": "FaultInterface",
   "description": "Fault notification for session termination and reporting."
  },
  {
   "name": "controllerToDisplay",
   "source": "stationController.uiOut",
   "target": "userInterface.displayIn",
   "interface": "DisplayInterface",
   "description": "SoC, energy, elapsed time and prompts."
  },
  {
   "name": "stopButtonToController",
   "source": "userInterface.stopOut",
   "target": "stationController.stopIn",
   "interface": "StopInterface",
   "description": "Stop button request."
  },
  {
   "name": "driverToUi",
   "source": "driver.userIo",
   "target": "userInterface.userIo",
   "interface": "UserIoInterface",
   "description": "Display output and button input."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EVC-001",
   "components": [
    "stationController",
    "rfidReader"
   ],
   "rationale": "RfidReader acquires the card; StationController decides authorisation for RFID and remote start (remote command arrives through backendComm)."
  },
  {
   "requirement_id": "EVC-002",
   "components": [
    "vehicleComm"
   ],
   "rationale": "The ISO 15118-2 stack negotiates parameters with the vehicle."
  },
  {
   "requirement_id": "EVC-003",
   "components": [
    "powerConverter"
   ],
   "rationale": "The power stage determines maximum DC output power."
  },
  {
   "requirement_id": "EVC-004",
   "components": [
    "energyMeter"
   ],
   "rationale": "The meter measures session energy."
  },
  {
   "requirement_id": "EVC-005",
   "components": [
    "userInterface"
   ],
   "rationale": "The display presents SoC, energy and elapsed time supplied by the controller."
  },
  {
   "requirement_id": "EVC-006",
   "components": [
    "backendComm"
   ],
   "rationale": "OCPP 2.0.1 client reports start, stop and meter values."
  },
  {
   "requirement_id": "EVC-007",
   "components": [
    "stationController"
   ],
   "rationale": "Controller handles stop triggers (same card or stop button) and commands the contactor and converter."
  },
  {
   "requirement_id": "EVC-008",
   "components": [
    "insulationMonitor",
    "contactorUnit"
   ],
   "rationale": "Detection and switching-off together determine the 100 ms interruption time via the direct fault path."
  },
  {
   "requirement_id": "EVC-009",
   "components": [
    "energyMeter"
   ],
   "rationale": "The meter itself must be MID class B."
  },
  {
   "requirement_id": "EVC-010",
   "components": [
    "dcChargingStation"
   ],
   "rationale": "Availability is a system-level property."
  },
  {
   "requirement_id": "EVC-011",
   "components": [
    "dcChargingStation"
   ],
   "rationale": "Ambient range applies to the whole station."
  },
  {
   "requirement_id": "EVC-012",
   "components": [
    "backendComm"
   ],
   "rationale": "The back-end communication unit terminates the TLS connection with client certificates."
  },
  {
   "requirement_id": "EVC-013",
   "components": [
    "userInterface"
   ],
   "rationale": "The display provides bilingual instructions."
  }
 ],
 "verifications": [
  {
   "name": "verifyAuthorisation",
   "requirement_ids": [
    "EVC-001"
   ],
   "method": "test",
   "description": "Start sessions with a valid RFID card and with a remote start command from a CPO simulator; verify invalid cards are rejected."
  },
  {
   "name": "verifyIso15118Negotiation",
   "requirement_ids": [
    "EVC-002"
   ],
   "method": "test",
   "description": "Conformance test against an ISO 15118-2 vehicle simulator; verify no energy transfer before negotiation completes."
  },
  {
   "name": "verifyMaxPower",
   "requirement_ids": [
    "EVC-003"
   ],
   "method": "test",
   "description": "Load-bank test delivering 150 kW DC and checking output does not exceed the limit."
  },
  {
   "name": "verifyEnergyMeasurement",
   "requirement_ids": [
    "EVC-004",
    "EVC-009"
   ],
   "method": "test",
   "description": "Compare metered energy with a reference meter; check MID class B conformity certificate (inspection of documentation)."
  },
  {
   "name": "verifyDisplayContent",
   "requirement_ids": [
    "EVC-005",
    "EVC-013"
   ],
   "method": "demonstration",
   "description": "Run a session and check displayed SoC, energy, elapsed time and instructions in English and German."
  },
  {
   "name": "verifyOcppReporting",
   "requirement_ids": [
    "EVC-006"
   ],
   "method": "test",
   "description": "Check StartTransaction/stop and meter value messages against an OCPP 2.0.1 test server."
  },
  {
   "name": "verifyStopTriggers",
   "requirement_ids": [
    "EVC-007"
   ],
   "method": "test",
   "description": "Stop the session by re-presenting the card and by the stop button; verify energy transfer ceases."
  },
  {
   "name": "verifyInsulationFaultResponse",
   "requirement_ids": [
    "EVC-008"
   ],
   "method": "test",
   "description": "Inject an insulation fault and measure time from detection to current interruption (<= 100 ms)."
  },
  {
   "name": "verifyAvailability",
   "requirement_ids": [
    "EVC-010"
   ],
   "method": "analysis",
   "description": "Reliability and availability analysis (FMEA, MTBF/MTTR) showing >= 97 % per year; confirmed with field data."
  },
  {
   "name": "verifyTemperatureRange",
   "requirement_ids": [
    "EVC-011"
   ],
   "method": "test",
   "description": "Climatic chamber test at -25 °C and 45 °C with functional charging checks."
  },
  {
   "name": "verifyTlsSecurity",
   "requirement_ids": [
    "EVC-012"
   ],
   "method": "test",
   "description": "Verify the connection is refused without a valid client certificate and that TLS is established with one."
  }
 ],
 "assumptions": [
  "The ISO 15118-2 stack runs in a dedicated VehicleCommunicationController separate from the StationController; the physical layer (PLC/control pilot) is included in it.",
  "Remote start commands from the CPO are delivered by BackendCommunicationUnit to StationController, which makes the authorisation decision for both RFID and remote start.",
  "Stop by re-presenting the card is detected by StationController by matching the card ID with the session-authorising ID.",
  "A direct hard-wired fault path from InsulationMonitor to ContactorUnit is assumed so that the 100 ms limit does not depend on software scheduling in StationController.",
  "The energy meter is placed in the DC path between PowerConverter and ContactorUnit; ContactorUnit is the final element before the vehicle.",
  "The StationController supplies state of charge (received from the vehicle via ISO 15118-2), delivered energy and elapsed time to the display; the language selection mechanism is a UI function (e.g. default or user selectable) not specified in the requirements.",
  "The stop button and display are combined in the UserInterface component.",
  "Enclosure, cooling/heating and other environmental protection are not modelled as separate logical components; EVC-010 and EVC-011 are allocated to the whole station and verified at system level.",
  "Only one charging connector (single outlet) is assumed; no multiplicity is modelled.",
  "Cable, connector and AC-side protection devices are not modelled as they are not required by the requirements.",
  "The ISO 15118-2 session also requires start of charge permission; the ISO 15118 SoC value is assumed to be available from VehicleStatus.",
  "[consistency] component stationController has unknown parent DcChargingStation",
  "[consistency] component rfidReader has unknown parent DcChargingStation",
  "[consistency] component vehicleComm has unknown parent DcChargingStation",
  "[consistency] component powerConverter has unknown parent DcChargingStation",
  "[consistency] component energyMeter has unknown parent DcChargingStation",
  "[consistency] component insulationMonitor has unknown parent DcChargingStation",
  "[consistency] component contactorUnit has unknown parent DcChargingStation",
  "[consistency] component backendComm has unknown parent DcChargingStation",
  "[consistency] component userInterface has unknown parent DcChargingStation"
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

