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
  "type": "functional",
  "subtype": null,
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
  "normalized_text": "The station shall measure the energy delivered in each charging session.",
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
    "parameter": "availability",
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
    "source_quote": "from -25 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "maximum ambient operating temperature",
    "operator": "<=",
    "value": "45",
    "unit": "\u00b0C",
    "source_quote": "to 45 \u00b0C",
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
  "normalized_text": "The station display shall provide user instructions in at least English and German.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "DcChargingStation",
 "description": "A DC fast-charging station delivering up to 150 kW to electric vehicles. It authorises sessions via RFID or remote start from the CPO back-end, negotiates parameters with the vehicle per ISO 15118-2, delivers and meters DC energy (MID class B), monitors insulation and interrupts charging within 100 ms on a fault, informs the user via a bilingual display and stop button, and reports to the CPO back-end over OCPP 2.0.1 secured by mutual TLS. The architecture is minimal: one coordinating controller, one backend communication unit, one vehicle communication unit, a power stage with safety monitoring, a certified meter and a user interface.",
 "boundary": [
  "Inside: StationController, BackendGateway, VehicleCommController, PowerModule, InsulationMonitor, EnergyMeter, RfidReader, UserDisplay, StopButton, EnclosureThermal",
  "Outside: Vehicle (EV), Driver (user), CpoBackend, RFID card, AC grid supply"
 ],
 "components": [
  {
   "name": "StationController",
   "usage_name": "stationController",
   "description": "Coordinates session lifecycle: authorisation decision, start/stop sequencing, parameter handoff to power stage, session data aggregation and availability supervision.",
   "ports": [
    {
     "name": "authIn",
     "port_type": "AuthPort",
     "direction": "in",
     "items": [
      "AuthRequest"
     ]
    },
    {
     "name": "stopIn",
     "port_type": "StopCommandPort",
     "direction": "in",
     "items": [
      "StopCommand"
     ]
    },
    {
     "name": "backendPort",
     "port_type": "SessionDataPort",
     "direction": "inout",
     "items": [
      "RemoteStartCommand",
      "SessionEvent",
      "MeterValue"
     ]
    },
    {
     "name": "vehiclePort",
     "port_type": "ChargeParamPort",
     "direction": "inout",
     "items": [
      "ChargeParameters",
      "VehicleStatus"
     ]
    },
    {
     "name": "powerCtrl",
     "port_type": "PowerControlPort",
     "direction": "out",
     "items": [
      "PowerSetpoint",
      "ContactorCommand"
     ]
    },
    {
     "name": "meterIn",
     "port_type": "MeterDataPort",
     "direction": "in",
     "items": [
      "MeterValue"
     ]
    },
    {
     "name": "displayOut",
     "port_type": "DisplayDataPort",
     "direction": "out",
     "items": [
      "DisplayContent"
     ]
    },
    {
     "name": "faultIn",
     "port_type": "FaultSignalPort",
     "direction": "in",
     "items": [
      "FaultSignal"
     ]
    }
   ],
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
   "name": "RfidReader",
   "usage_name": "rfidReader",
   "description": "Reads RFID cards for authorisation and for stopping a session when the same card is presented again.",
   "ports": [
    {
     "name": "authOut",
     "port_type": "AuthPort",
     "direction": "out",
     "items": [
      "AuthRequest"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "StopButton",
   "usage_name": "stopButton",
   "description": "Physical button the user presses to stop energy transfer.",
   "ports": [
    {
     "name": "stopOut",
     "port_type": "StopCommandPort",
     "direction": "out",
     "items": [
      "StopCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "UserDisplay",
   "usage_name": "userDisplay",
   "description": "Shows state of charge, delivered energy, elapsed time and user instructions in English and German.",
   "ports": [
    {
     "name": "displayIn",
     "port_type": "DisplayDataPort",
     "direction": "in",
     "items": [
      "DisplayContent"
     ]
    }
   ],
   "attributes": [
    {
     "name": "supportedLanguageCount",
     "type": "Integer",
     "value": "2",
     "source_requirement": "EVC-013"
    }
   ],
   "external": false
  },
  {
   "name": "BackendGateway",
   "usage_name": "backendGateway",
   "description": "Implements OCPP 2.0.1 client over TLS with client certificates; relays remote start commands and reports session start/stop and meter values.",
   "ports": [
    {
     "name": "controllerPort",
     "port_type": "SessionDataPort",
     "direction": "inout",
     "items": [
      "RemoteStartCommand",
      "SessionEvent",
      "MeterValue"
     ]
    },
    {
     "name": "cpoLink",
     "port_type": "CpoLinkPort",
     "direction": "inout",
     "items": [
      "OcppMessage"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "VehicleCommController",
   "usage_name": "vehicleCommController",
   "description": "Implements ISO 15118-2 communication and negotiates charging parameters with the vehicle before energy transfer.",
   "ports": [
    {
     "name": "controllerPort",
     "port_type": "ChargeParamPort",
     "direction": "inout",
     "items": [
      "ChargeParameters",
      "VehicleStatus"
     ]
    },
    {
     "name": "vehicleLink",
     "port_type": "VehicleLinkPort",
     "direction": "inout",
     "items": [
      "Iso15118Message"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PowerModule",
   "usage_name": "powerModule",
   "description": "AC/DC conversion and output contactors delivering up to 150 kW DC; opens contactors and stops power on fault within the time limit.",
   "ports": [
    {
     "name": "ctrlIn",
     "port_type": "PowerControlPort",
     "direction": "in",
     "items": [
      "PowerSetpoint",
      "ContactorCommand"
     ]
    },
    {
     "name": "faultCmdIn",
     "port_type": "FaultSignalPort",
     "direction": "in",
     "items": [
      "FaultSignal"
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
    },
    {
     "name": "faultInterruptTime",
     "type": "DurationValue",
     "value": "100",
     "unit": "ms",
     "source_requirement": "EVC-008"
    }
   ],
   "external": false
  },
  {
   "name": "InsulationMonitor",
   "usage_name": "insulationMonitor",
   "description": "Monitors DC insulation resistance and raises a fault signal directly to the power module and controller upon an insulation fault.",
   "ports": [
    {
     "name": "faultToPower",
     "port_type": "FaultSignalPort",
     "direction": "out",
     "items": [
      "FaultSignal"
     ]
    },
    {
     "name": "faultToController",
     "port_type": "FaultSignalPort",
     "direction": "out",
     "items": [
      "FaultSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EnergyMeter",
   "usage_name": "energyMeter",
   "description": "MID class B compliant meter measuring energy delivered per session on the DC output.",
   "ports": [
    {
     "name": "meterOut",
     "port_type": "MeterDataPort",
     "direction": "out",
     "items": [
      "MeterValue"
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
   "name": "EnclosureThermal",
   "usage_name": "enclosureThermal",
   "description": "Enclosure and thermal management (heating/cooling) keeping the station operable from -25 to 45 degC ambient.",
   "ports": [],
   "attributes": [
    {
     "name": "minAmbientTemp",
     "type": "Real",
     "value": "-25",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
    {
     "name": "maxAmbientTemp",
     "type": "Real",
     "value": "45",
     "unit": "°C",
     "source_requirement": "EVC-011"
    }
   ],
   "external": false
  },
  {
   "name": "CpoBackend",
   "usage_name": "cpoBackend",
   "description": "External CPO back-end system.",
   "ports": [
    {
     "name": "stationLink",
     "port_type": "CpoLinkPort",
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
   "name": "ElectricVehicle",
   "usage_name": "electricVehicle",
   "description": "External vehicle being charged.",
   "ports": [
    {
     "name": "stationLink",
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
  }
 ],
 "port_types": [
  "AuthPort",
  "StopCommandPort",
  "SessionDataPort",
  "ChargeParamPort",
  "PowerControlPort",
  "MeterDataPort",
  "DisplayDataPort",
  "FaultSignalPort",
  "CpoLinkPort",
  "VehicleLinkPort",
  "DcPowerPort"
 ],
 "interfaces": [
  "AuthInterface",
  "StopCommandInterface",
  "SessionDataInterface",
  "ChargeParamInterface",
  "PowerControlInterface",
  "MeterDataInterface",
  "DisplayDataInterface",
  "FaultSignalInterface",
  "CpoLinkInterface",
  "VehicleLinkInterface",
  "DcPowerInterface"
 ],
 "connections": [
  {
   "name": "rfidToController",
   "source": "rfidReader.authOut",
   "target": "stationController.authIn",
   "interface": "AuthInterface",
   "description": "RFID authorisation and re-presentation events."
  },
  {
   "name": "stopButtonToController",
   "source": "stopButton.stopOut",
   "target": "stationController.stopIn",
   "interface": "StopCommandInterface",
   "description": "Stop button press."
  },
  {
   "name": "controllerToGateway",
   "source": "stationController.backendPort",
   "target": "backendGateway.controllerPort",
   "interface": "SessionDataInterface",
   "description": "Session events, meter values and remote start commands."
  },
  {
   "name": "gatewayToCpo",
   "source": "backendGateway.cpoLink",
   "target": "cpoBackend.stationLink",
   "interface": "CpoLinkInterface",
   "description": "OCPP 2.0.1 over mutual TLS."
  },
  {
   "name": "controllerToVehicleComm",
   "source": "stationController.vehiclePort",
   "target": "vehicleCommController.controllerPort",
   "interface": "ChargeParamInterface",
   "description": "Charging parameter negotiation results and vehicle status."
  },
  {
   "name": "vehicleCommToVehicle",
   "source": "vehicleCommController.vehicleLink",
   "target": "electricVehicle.stationLink",
   "interface": "VehicleLinkInterface",
   "description": "ISO 15118-2 communication."
  },
  {
   "name": "controllerToPower",
   "source": "stationController.powerCtrl",
   "target": "powerModule.ctrlIn",
   "interface": "PowerControlInterface",
   "description": "Power setpoints and contactor commands."
  },
  {
   "name": "powerToVehicle",
   "source": "powerModule.dcOut",
   "target": "electricVehicle.dcIn",
   "interface": "DcPowerInterface",
   "description": "DC power delivery."
  },
  {
   "name": "meterToController",
   "source": "energyMeter.meterOut",
   "target": "stationController.meterIn",
   "interface": "MeterDataInterface",
   "description": "Per-session energy readings."
  },
  {
   "name": "controllerToDisplay",
   "source": "stationController.displayOut",
   "target": "userDisplay.displayIn",
   "interface": "DisplayDataInterface",
   "description": "SoC, energy, elapsed time and instructions."
  },
  {
   "name": "faultToPowerModule",
   "source": "insulationMonitor.faultToPower",
   "target": "powerModule.faultCmdIn",
   "interface": "FaultSignalInterface",
   "description": "Hard-wired fault path for fast interruption."
  },
  {
   "name": "faultToStationController",
   "source": "insulationMonitor.faultToController",
   "target": "stationController.faultIn",
   "interface": "FaultSignalInterface",
   "description": "Fault notification for session handling."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EVC-001",
   "components": [
    "stationController",
    "rfidReader"
   ],
   "rationale": "RFID reader captures cards; controller decides authorisation, including remote start relayed from the gateway."
  },
  {
   "requirement_id": "EVC-002",
   "components": [
    "vehicleCommController"
   ],
   "rationale": "Implements the ISO 15118-2 stack and parameter negotiation."
  },
  {
   "requirement_id": "EVC-003",
   "components": [
    "powerModule"
   ],
   "rationale": "Power stage delivers up to 150 kW DC."
  },
  {
   "requirement_id": "EVC-004",
   "components": [
    "energyMeter"
   ],
   "rationale": "Meter measures energy per session."
  },
  {
   "requirement_id": "EVC-005",
   "components": [
    "userDisplay"
   ],
   "rationale": "Display renders SoC, energy and elapsed time supplied by the controller."
  },
  {
   "requirement_id": "EVC-006",
   "components": [
    "backendGateway"
   ],
   "rationale": "Gateway implements OCPP 2.0.1 reporting."
  },
  {
   "requirement_id": "EVC-007",
   "components": [
    "stationController",
    "stopButton"
   ],
   "rationale": "Stop button and RFID reader provide stop triggers; controller commands the power module to stop energy transfer."
  },
  {
   "requirement_id": "EVC-008",
   "components": [
    "insulationMonitor",
    "powerModule"
   ],
   "rationale": "Monitor detects the fault; power module interrupts via a hard-wired path within 100 ms."
  },
  {
   "requirement_id": "EVC-009",
   "components": [
    "energyMeter"
   ],
   "rationale": "Meter hardware must be MID class B certified."
  },
  {
   "requirement_id": "EVC-010",
   "components": [
    "stationController"
   ],
   "rationale": "Controller supervises station health and fault recovery to achieve availability; hardware reliability contributes (assumed)."
  },
  {
   "requirement_id": "EVC-011",
   "components": [
    "enclosureThermal"
   ],
   "rationale": "Enclosure and thermal management enable the ambient temperature range."
  },
  {
   "requirement_id": "EVC-012",
   "components": [
    "backendGateway"
   ],
   "rationale": "Gateway terminates TLS with client certificates."
  },
  {
   "requirement_id": "EVC-013",
   "components": [
    "userDisplay"
   ],
   "rationale": "Display provides English and German instructions."
  }
 ],
 "verifications": [
  {
   "name": "authorisationTest",
   "requirement_ids": [
    "EVC-001"
   ],
   "method": "test",
   "description": "Start sessions using an RFID card and using a remote start command from a simulated CPO back-end."
  },
  {
   "name": "iso15118Conformance",
   "requirement_ids": [
    "EVC-002"
   ],
   "method": "test",
   "description": "Run ISO 15118-2 conformance tests with a vehicle simulator, confirming negotiation precedes energy transfer."
  },
  {
   "name": "maxPowerTest",
   "requirement_ids": [
    "EVC-003"
   ],
   "method": "test",
   "description": "Measure DC output at full load with an electronic load and verify 150 kW is delivered and not exceeded."
  },
  {
   "name": "sessionEnergyMeasurementTest",
   "requirement_ids": [
    "EVC-004"
   ],
   "method": "test",
   "description": "Compare per-session energy against a reference meter."
  },
  {
   "name": "displayContentDemo",
   "requirement_ids": [
    "EVC-005",
    "EVC-013"
   ],
   "method": "demonstration",
   "description": "Demonstrate SoC, energy and elapsed time shown during a session, and instructions in English and German."
  },
  {
   "name": "ocppReportingTest",
   "requirement_ids": [
    "EVC-006"
   ],
   "method": "test",
   "description": "Verify session start, stop and meter value messages against an OCPP 2.0.1 test server."
  },
  {
   "name": "stopTriggerTest",
   "requirement_ids": [
    "EVC-007"
   ],
   "method": "test",
   "description": "Stop sessions by re-presenting the card and by pressing the stop button; verify energy transfer ends."
  },
  {
   "name": "insulationFaultResponseTest",
   "requirement_ids": [
    "EVC-008"
   ],
   "method": "test",
   "description": "Inject an insulation fault and measure time to interruption (<=100 ms)."
  },
  {
   "name": "meterCertificateInspection",
   "requirement_ids": [
    "EVC-009"
   ],
   "method": "inspection",
   "description": "Inspect MID class B conformity certificate and meter markings."
  },
  {
   "name": "availabilityAnalysis",
   "requirement_ids": [
    "EVC-010"
   ],
   "method": "analysis",
   "description": "Reliability and MTBF/MTTR analysis showing at least 97 % annual availability, backed by field data."
  },
  {
   "name": "climateChamberTest",
   "requirement_ids": [
    "EVC-011"
   ],
   "method": "test",
   "description": "Operate the station in a climatic chamber from -25 to 45 degC."
  },
  {
   "name": "tlsSecurityTest",
   "requirement_ids": [
    "EVC-012"
   ],
   "method": "test",
   "description": "Verify the TLS handshake requires client certificates and rejects connections without valid ones."
  }
 ],
 "assumptions": [
  "Insulation monitor signals the power module over a dedicated hard-wired path, independent of the controller software, to meet the 100 ms limit.",
  "The stop-by-card function uses the same RFID reader; the controller matches the presented card to the session's authorising card.",
  "The energy meter sits on the DC output and is read by the controller; the meter is the metrological reference for reported values.",
  "State of charge is obtained from the vehicle through ISO 15118-2 and passed by the controller to the display.",
  "Remote start commands are received by the gateway as OCPP messages and forwarded to the controller, which performs the authorisation.",
  "Availability (EVC-010) is achieved by hardware reliability plus controller supervision and automatic recovery; no redundancy is assumed.",
  "Thermal management is a single logical component; its realisation (passive or active) is left to detailed design.",
  "Local authorisation lists, payment, and the AC grid connection are out of scope since no requirement demands them.",
  "The vehicle is assumed to support ISO 15118-2 and to provide a DC charging connector; connector hardware is part of the power module."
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

