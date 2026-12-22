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
    "source_quote": "DC charging power of up to 150 kW",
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
    "source_quote": "interrupt charging within 100 ms when an insulation fault is detected",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EVC-009",
  "original_text": "The energy meter shall be calibration-law compliant (MID class B).",
  "normalized_text": "The energy meter shall be calibration-law compliant with MID class B.",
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
    "parameter": "availability per calendar year",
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
    "parameter": "ambient temperature (lower limit)",
    "operator": ">=",
    "value": "-25",
    "unit": "\u00b0C",
    "source_quote": "ambient temperatures from -25 \u00b0C",
    "verified_in_source": true
   },
   {
    "parameter": "ambient temperature (upper limit)",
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
  "normalized_text": "Communication between the station and the CPO back-end shall use TLS with client certificates.",
  "type": "non-functional",
  "subtype": "security",
  "constraints": []
 },
 {
  "id": "EVC-013",
  "original_text": "User instructions on the display shall be available in at least English and German.",
  "normalized_text": "User instructions on the display shall be available in at least English and German.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "EvDcChargingStation",
 "description": "A DC fast charging station that authorises charging sessions via RFID card or CPO remote start, negotiates charging parameters with the electric vehicle under ISO 15118-2, delivers DC power up to 150 kW, meters delivered energy under MID class B, and reports session and meter data to the CPO back-end over OCPP 2.0.1 on a TLS channel with client certificates. The station monitors insulation and hardwires an interruption path that stops power within 100 ms of a fault, and it shows session status and instructions to the user in English and German. The station as a whole is rated for an ambient range of -25 °C to 45 °C and an annual availability of at least 97 %. The EV, the CPO back-end, the user and the grid supply are outside the boundary.",
 "boundary": [
  "Inside: RFID card reader and authorisation logic, remote start acceptance, ISO 15118-2 negotiation, DC power conversion and output, insulation monitoring and interruption path, energy metering, user display, stop button, OCPP 2.0.1 gateway with TLS client-certificate handling, session control, station enclosure.",
  "Outside: electric vehicle and its ISO 15118-2 communication stack, CPO back-end (OCPP 2.0.1 server and remote start originator), end user holding the RFID card and pressing the stop button, AC grid supply feeding the station, MID notified body and calibration authorities."
 ],
 "components": [
  {
   "name": "EvDcChargingStation",
   "usage_name": "evDcChargingStation",
   "description": "Root logical system of interest. Owns system-level properties: ambient operating range, annual availability target, and the enclosure that houses all subsystems.",
   "ports": [],
   "attributes": [
    {
     "name": "ambientTempMin",
     "type": "Real",
     "value": "-25",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
    {
     "name": "ambientTempMax",
     "type": "Real",
     "value": "45",
     "unit": "°C",
     "source_requirement": "EVC-011"
    },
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
   "name": "AuthorisationManager",
   "usage_name": "authorisationManager",
   "description": "Accepts authorisation requests from the RFID card reader and from CPO remote start commands, and grants or refuses charging sessions.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "cardIn",
     "port_type": "CardReaderPort",
     "direction": "in",
     "items": [
      "AuthorisationToken"
     ]
    },
    {
     "name": "remoteIn",
     "port_type": "RemoteCommandPort",
     "direction": "in",
     "items": [
      "RemoteStartCommand"
     ]
    },
    {
     "name": "grantOut",
     "port_type": "AuthorisationPort",
     "direction": "out",
     "items": [
      "AuthorisationGrant"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "SessionController",
   "usage_name": "sessionController",
   "description": "Orchestrates the charging session lifecycle: starts and stops energy transfer, handles card re-presentation and the stop button, coordinates the ISO 15118-2 negotiation, drives the power converter, forwards meter values and faults to the OCPP gateway, and updates the user display.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "authIn",
     "port_type": "AuthorisationPort",
     "direction": "in",
     "items": [
      "AuthorisationGrant"
     ]
    },
    {
     "name": "stopIn",
     "port_type": "StopRequestPort",
     "direction": "in",
     "items": [
      "StopRequest"
     ]
    },
    {
     "name": "isoLink",
     "port_type": "IsoSessionPort",
     "direction": "inout",
     "items": [
      "ChargingParameters"
     ]
    },
    {
     "name": "commandOut",
     "port_type": "SessionControlPort",
     "direction": "out",
     "items": [
      "SessionCommand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "DisplayPort",
     "direction": "out",
     "items": [
      "SessionStatus"
     ]
    },
    {
     "name": "ocppLink",
     "port_type": "SessionEventPort",
     "direction": "inout",
     "items": [
      "SessionEvent",
      "MeterValue"
     ]
    },
    {
     "name": "meterIn",
     "port_type": "MeterPort",
     "direction": "in",
     "items": [
      "MeterValue"
     ]
    },
    {
     "name": "faultIn",
     "port_type": "InsulationFaultPort",
     "direction": "in",
     "items": [
      "InsulationFault"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Iso15118Negotiator",
   "usage_name": "iso15118Negotiator",
   "description": "Runs the ISO 15118-2 communication with the vehicle over the DC connector communication lines and produces the agreed charging parameters before energy transfer starts.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "sessionLink",
     "port_type": "IsoSessionPort",
     "direction": "inout",
     "items": [
      "ChargingParameters"
     ]
    },
    {
     "name": "vehicleComm",
     "port_type": "VehicleConnectorPort",
     "direction": "inout",
     "items": [
      "IsoMessage"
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
   "description": "Converts and delivers DC power to the vehicle through the DC connector, enabling or disabling energy transfer on command and immediately on an interrupt request.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "SessionControlPort",
     "direction": "in",
     "items": [
      "SessionCommand"
     ]
    },
    {
     "name": "interruptIn",
     "port_type": "InterruptPort",
     "direction": "in",
     "items": [
      "InterruptRequest"
     ]
    },
    {
     "name": "vehicleConnector",
     "port_type": "VehicleConnectorPort",
     "direction": "inout",
     "items": [
      "DcPowerFlow",
      "IsoMessage"
     ]
    },
    {
     "name": "dcOut",
     "port_type": "DcPowerPort",
     "direction": "out",
     "items": [
      "DcPowerFlow"
     ]
    }
   ],
   "attributes": [
    {
     "name": "ratedPowerMax",
     "type": "Real",
     "value": "150",
     "unit": "kW",
     "source_requirement": "EVC-003"
    }
   ],
   "external": false
  },
  {
   "name": "InsulationMonitor",
   "usage_name": "insulationMonitor",
   "description": "Continuously monitors the insulation of the DC output, reports faults to the session controller, and drives a hardwired interrupt to the power converter so that charging stops within 100 ms of detection.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "railIn",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPowerFlow"
     ]
    },
    {
     "name": "reportOut",
     "port_type": "InsulationFaultPort",
     "direction": "out",
     "items": [
      "InsulationFault"
     ]
    },
    {
     "name": "interruptOut",
     "port_type": "InterruptPort",
     "direction": "out",
     "items": [
      "InterruptRequest"
     ]
    }
   ],
   "attributes": [
    {
     "name": "interruptTimeMax",
     "type": "DurationValue",
     "value": "100",
     "unit": "ms",
     "source_requirement": "EVC-008"
    }
   ],
   "external": false
  },
  {
   "name": "EnergyMeter",
   "usage_name": "energyMeter",
   "description": "Senses the DC output and accumulates delivered energy per session. Designed for MID class B calibration law compliance.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "dcSense",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPowerFlow"
     ]
    },
    {
     "name": "meterOut",
     "port_type": "MeterPort",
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
   "name": "UserDisplay",
   "usage_name": "userDisplay",
   "description": "Shows state of charge, delivered energy, elapsed time and user instructions during charging, in English and German.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "statusIn",
     "port_type": "DisplayPort",
     "direction": "in",
     "items": [
      "SessionStatus",
      "UserMessage"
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
   "name": "OcppGateway",
   "usage_name": "ocppGateway",
   "description": "Implements the OCPP 2.0.1 client towards the CPO back-end, reporting session start, session stop and meter values, receiving remote start commands, and securing the link with TLS using client certificates.",
   "parent": "evDcChargingStation",
   "ports": [
    {
     "name": "sessionIn",
     "port_type": "SessionEventPort",
     "direction": "inout",
     "items": [
      "SessionEvent",
      "MeterValue"
     ]
    },
    {
     "name": "remoteOut",
     "port_type": "RemoteCommandPort",
     "direction": "out",
     "items": [
      "RemoteStartCommand"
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
   "attributes": [
    {
     "name": "ocppVersion",
     "type": "String",
     "value": "2.0.1",
     "source_requirement": "EVC-006"
    },
    {
     "name": "tlsClientCertificates",
     "type": "Boolean",
     "value": "true",
     "source_requirement": "EVC-012"
    }
   ],
   "external": false
  }
 ],
 "port_types": [
  "CardReaderPort",
  "RemoteCommandPort",
  "AuthorisationPort",
  "StopRequestPort",
  "SessionControlPort",
  "IsoSessionPort",
  "VehicleConnectorPort",
  "DcPowerPort",
  "MeterPort",
  "InsulationFaultPort",
  "InterruptPort",
  "DisplayPort",
  "SessionEventPort",
  "CpoLinkPort"
 ],
 "interfaces": [
  "SessionControlInterface"
 ],
 "connections": [
  {
   "name": "authGrant",
   "source": "authorisationManager.grantOut",
   "target": "sessionController.authIn",
   "description": "Grant of a charging session from either RFID or remote start, and revocation on card re-presentation."
  },
  {
   "name": "remoteStart",
   "source": "ocppGateway.remoteOut",
   "target": "authorisationManager.remoteIn",
   "description": "CPO remote start command forwarded to authorisation (EVC-001)."
  },
  {
   "name": "isoSession",
   "source": "iso15118Negotiator.sessionLink",
   "target": "sessionController.isoLink",
   "description": "Negotiated charging parameters handed to the session controller before energy transfer."
  },
  {
   "name": "isoVehicle",
   "source": "iso15118Negotiator.vehicleComm",
   "target": "powerConverter.vehicleConnector",
   "description": "ISO 15118-2 messages routed over the DC connector communication lines to the vehicle."
  },
  {
   "name": "sessionCommand",
   "source": "sessionController.commandOut",
   "target": "powerConverter.commandIn",
   "interface": "SessionControlInterface",
   "description": "Start and stop energy transfer commands."
  },
  {
   "name": "dcSenseToMeter",
   "source": "powerConverter.dcOut",
   "target": "energyMeter.dcSense",
   "description": "DC output sensed by the energy meter for metering."
  },
  {
   "name": "dcSenseToInsulation",
   "source": "powerConverter.dcOut",
   "target": "insulationMonitor.railIn",
   "description": "DC output sensed by the insulation monitor."
  },
  {
   "name": "insulationInterrupt",
   "source": "insulationMonitor.interruptOut",
   "target": "powerConverter.interruptIn",
   "description": "Hardwired interrupt path to stop energy transfer within 100 ms of insulation fault detection."
  },
  {
   "name": "insulationReport",
   "source": "insulationMonitor.reportOut",
   "target": "sessionController.faultIn",
   "description": "Insulation fault reported to the session controller for session stop and OCPP event reporting."
  },
  {
   "name": "meterValues",
   "source": "energyMeter.meterOut",
   "target": "sessionController.meterIn",
   "description": "Delivered energy readings for display and OCPP meter value reporting."
  },
  {
   "name": "sessionEvents",
   "source": "sessionController.ocppLink",
   "target": "ocppGateway.sessionIn",
   "description": "Session start, session stop and meter values forwarded to the OCPP gateway."
  },
  {
   "name": "displayStatus",
   "source": "sessionController.statusOut",
   "target": "userDisplay.statusIn",
   "description": "Session status and user instructions shown on the display."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EVC-001",
   "components": [
    "authorisationManager"
   ],
   "rationale": "Authorisation of sessions from RFID card and from CPO remote start is the single responsibility of the AuthorisationManager."
  },
  {
   "requirement_id": "EVC-002",
   "components": [
    "iso15118Negotiator"
   ],
   "rationale": "ISO 15118-2 parameter negotiation is performed exclusively by the negotiator before energy transfer."
  },
  {
   "requirement_id": "EVC-003",
   "components": [
    "powerConverter"
   ],
   "rationale": "The power converter is the element that delivers DC power and therefore determines the 150 kW rating."
  },
  {
   "requirement_id": "EVC-004",
   "components": [
    "energyMeter"
   ],
   "rationale": "Energy delivered per session is measured by the energy meter."
  },
  {
   "requirement_id": "EVC-005",
   "components": [
    "userDisplay"
   ],
   "rationale": "The display presents state of charge, delivered energy and elapsed time, fed by session status."
  },
  {
   "requirement_id": "EVC-006",
   "components": [
    "ocppGateway"
   ],
   "rationale": "OCPP 2.0.1 reporting to the CPO back-end is the gateway's role."
  },
  {
   "requirement_id": "EVC-007",
   "components": [
    "sessionController"
   ],
   "rationale": "Stopping energy transfer on card re-presentation or stop button is session lifecycle control."
  },
  {
   "requirement_id": "EVC-008",
   "components": [
    "insulationMonitor"
   ],
   "rationale": "The insulation monitor detects faults and drives the hardwired interrupt that meets the 100 ms limit."
  },
  {
   "requirement_id": "EVC-009",
   "components": [
    "energyMeter"
   ],
   "rationale": "MID class B compliance is a property of the energy meter."
  },
  {
   "requirement_id": "EVC-010",
   "components": [
    "evDcChargingStation"
   ],
   "rationale": "Annual availability is an emergent property of the complete station, so it is allocated to the root system."
  },
  {
   "requirement_id": "EVC-011",
   "components": [
    "evDcChargingStation"
   ],
   "rationale": "The operating temperature range applies to the whole station enclosure and all subsystems."
  },
  {
   "requirement_id": "EVC-012",
   "components": [
    "ocppGateway"
   ],
   "rationale": "TLS with client certificates is applied on the CPO link managed by the OCPP gateway."
  },
  {
   "requirement_id": "EVC-013",
   "components": [
    "userDisplay"
   ],
   "rationale": "User instructions are rendered by the display in the supported languages."
  }
 ],
 "verifications": [
  {
   "name": "authorisationAcceptanceTest",
   "requirement_ids": [
    "EVC-001"
   ],
   "method": "test",
   "description": "Present valid and invalid RFID cards and issue remote start commands from a CPO test server; confirm sessions are granted only for valid authorisation."
  },
  {
   "name": "isoNegotiationConformanceTest",
   "requirement_ids": [
    "EVC-002"
   ],
   "method": "test",
   "description": "Run an ISO 15118-2 conformance test suite against a vehicle simulator; confirm parameter negotiation completes before any energy transfer."
  },
  {
   "name": "powerRatingLoadTest",
   "requirement_ids": [
    "EVC-003"
   ],
   "method": "test",
   "description": "Load the station with an electronic DC load at maximum rating and confirm output power does not exceed 150 kW."
  },
  {
   "name": "energyMeasurementTest",
   "requirement_ids": [
    "EVC-004"
   ],
   "method": "test",
   "description": "Compare session energy reported by the station with a reference meter over several sessions."
  },
  {
   "name": "displayContentInspection",
   "requirement_ids": [
    "EVC-005"
   ],
   "method": "demonstration",
   "description": "During a simulated charging session, confirm the display shows state of charge, delivered energy and elapsed time."
  },
  {
   "name": "ocppConformanceTest",
   "requirement_ids": [
    "EVC-006"
   ],
   "method": "test",
   "description": "Run an OCPP 2.0.1 conformance test against a CPO test server and verify session start, session stop and meter value messages."
  },
  {
   "name": "sessionStopTest",
   "requirement_ids": [
    "EVC-007"
   ],
   "method": "test",
   "description": "During charging, re-present the authorising card and press the stop button separately; confirm energy transfer stops in each case."
  },
  {
   "name": "insulationFaultInterruptionTest",
   "requirement_ids": [
    "EVC-008"
   ],
   "method": "test",
   "description": "Inject an insulation fault during charging and measure the time from fault to cessation of DC output; confirm it is at most 100 ms."
  },
  {
   "name": "midCertificationInspection",
   "requirement_ids": [
    "EVC-009"
   ],
   "method": "inspection",
   "description": "Inspect the MID class B type-approval certificate of the energy meter and confirm the installed meter variant matches it."
  },
  {
   "name": "availabilityAnalysis",
   "requirement_ids": [
    "EVC-010"
   ],
   "method": "analysis",
   "description": "Derive availability from component MTBF and MTTR values and the planned maintenance model; confirm at least 97 % per calendar year."
  },
  {
   "name": "environmentalChamberTest",
   "requirement_ids": [
    "EVC-011"
   ],
   "method": "test",
   "description": "Operate the station in an environmental chamber at -25 °C and at 45 °C and confirm nominal function at both limits."
  },
  {
   "name": "tlsClientCertificateInspection",
   "requirement_ids": [
    "EVC-012"
   ],
   "method": "inspection",
   "description": "Inspect the OCPP gateway configuration and capture the TLS handshake to confirm the CPO link requires a client certificate."
  },
  {
   "name": "displayLanguageInspection",
   "requirement_ids": [
    "EVC-013"
   ],
   "method": "inspection",
   "description": "Inspect the display text resources and confirm user instructions are available in English and German."
  }
 ],
 "assumptions": [
  "The station has a single DC connector and one charging session at a time.",
  "RFID authorisation and CPO remote start share one authorisation path, and both produce a grant consumed by the session controller.",
  "Card re-presentation is detected by the AuthorisationManager and forwarded to the SessionController as a revocation within the same AuthorisationPort.",
  "The insulation interrupt is a hardwired path that does not depend on software scheduling, so the 100 ms limit is met independently of the OCPP gateway and session controller.",
  "ISO 15118-2 messages are carried over the DC connector communication lines, and the vehicle side is outside the boundary.",
  "Plug and Charge or other ISO 15118 parts beyond -2 are not required and are not modelled.",
  "The OCPP gateway is the only component that communicates with the CPO back-end, and TLS is terminated inside the station.",
  "MID class B is treated as a type-approval property of the energy meter hardware and its firmware, not as a runtime function.",
  "Availability of 97 % per calendar year is a design target verified by analysis, and it includes planned maintenance.",
  "The ambient temperature range applies to continuous operation of the station as a whole, and no derating requirement is stated.",
  "Display languages are implemented as translated resource sets and do not require a runtime language selection beyond English and German.",
  "The stop button is a hardwired input to the SessionController and does not pass through the OCPP gateway.",
  "No AC/DC conversion stage or grid-side component is included in the logical architecture, because no requirement allocates behaviour to it.",
  "Thermal management and enclosure design are not separately modelled, because no requirement allocates a distinct behaviour beyond the ambient range."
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

