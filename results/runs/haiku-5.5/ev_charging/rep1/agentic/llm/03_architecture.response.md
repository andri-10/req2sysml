```json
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
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "availabilityTarget", "type": "Real", "value": 97, "unit": "%", "source_requirement": "EVC-010"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "ChargingController",
      "usage_name": "chargingController",
      "description": "Session state machine. Authorises sessions from RFID or remote start, stops sessions on card re-presentation or stop button, and coordinates session status and events.",
      "parent": "chargingStation",
      "ports": [
        {"name": "userCommand", "port_type": "UserIoPort", "direction": "in", "items": ["SessionCommand"]},
        {"name": "remoteCommand", "port_type": "BackendLinkPort", "direction": "in", "items": ["SessionCommand"]},
        {"name": "sessionStatus", "port_type": "UserIoPort", "direction": "out", "items": ["SessionStatus"]},
        {"name": "sessionEvents", "port_type": "BackendLinkPort", "direction": "out", "items": ["SessionEvent"]},
        {"name": "meterValues", "port_type": "MeterPort", "direction": "in", "items": ["MeterReading"]},
        {"name": "safetyEvent", "port_type": "SafetyPort", "direction": "in", "items": ["SafetyEvent"]},
        {"name": "vehicleSession", "port_type": "SessionPort", "direction": "inout", "items": ["SessionState"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "VehicleCommModule",
      "usage_name": "vehicleCommModule",
      "description": "Implements ISO 15118-2 communication with the vehicle and negotiates charging parameters before energy transfer.",
      "parent": "chargingStation",
      "ports": [
        {"name": "sessionControl", "port_type": "SessionPort", "direction": "in", "items": ["SessionState"]},
        {"name": "vehicleLink", "port_type": "VehicleLinkPort", "direction": "inout", "items": ["VehicleMessage"]},
        {"name": "powerRequest", "port_type": "PowerPort", "direction": "out", "items": ["PowerRequest"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerConversionUnit",
      "usage_name": "powerConversionUnit",
      "description": "Converts grid power to DC and delivers it to the vehicle at up to 150 kW. Opens the power path on a safety trip.",
      "parent": "chargingStation",
      "ports": [
        {"name": "powerRequest", "port_type": "PowerPort", "direction": "in", "items": ["PowerRequest"]},
        {"name": "dcOutput", "port_type": "PowerPort", "direction": "out", "items": ["DcPower"]},
        {"name": "safetyTrip", "port_type": "SafetyPort", "direction": "in", "items": ["SafetyTrip"]}
      ],
      "attributes": [
        {"name": "maxDcPower", "type": "Real", "value": 150, "unit": "kW", "source_requirement": "EVC-003"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyMeter",
      "usage_name": "energyMeter",
      "description": "Measures energy delivered in each session with MID class B calibration-law compliance.",
      "parent": "chargingStation",
      "ports": [
        {"name": "powerInlet", "port_type": "PowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "powerOutlet", "port_type": "PowerPort", "direction": "out", "items": ["DcPower"]},
        {"name": "meterValues", "port_type": "MeterPort", "direction": "out", "items": ["MeterReading"]}
      ],
      "attributes": [
        {"name": "meterClass", "type": "String", "value": "B", "unit": null, "source_requirement": "EVC-009"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "InsulationMonitor",
      "usage_name": "insulationMonitor",
      "description": "Detects insulation faults on the DC output and triggers immediate interruption of charging.",
      "parent": "chargingStation",
      "ports": [
        {"name": "safetyTrip", "port_type": "SafetyPort", "direction": "out", "items": ["SafetyTrip"]},
        {"name": "faultNotice", "port_type": "SafetyPort", "direction": "out", "items": ["SafetyEvent"]}
      ],
      "attributes": [
        {"name": "interruptionTimeLimit", "type": "Real", "value": 100, "unit": "ms", "source_requirement": "EVC-008"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "UserInterface",
      "usage_name": "userInterface",
      "description": "Provides the RFID reader, stop button, session display (state of charge, delivered energy, elapsed time) and bilingual instructions.",
      "parent": "chargingStation",
      "ports": [
        {"name": "driverIo", "port_type": "UserIoPort", "direction": "inout", "items": ["SessionCommand", "UserMessage"]},
        {"name": "statusIn", "port_type": "UserIoPort", "direction": "in", "items": ["SessionStatus"]},
        {"name": "commandOut", "port_type": "UserIoPort", "direction": "out", "items": ["SessionCommand"]}
      ],
      "attributes": [
        {"name": "instructionLanguages", "type": "String", "value": "English, German", "unit": null, "source_requirement": "EVC-013"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OcppGateway",
      "usage_name": "ocppGateway",
      "description": "Reports session start, session stop and meter values to the CPO back-end using OCPP 2.0.1 over TLS with client certificates, and relays remote start commands.",
      "parent": "chargingStation",
      "ports": [
        {"name": "backendLink", "port_type": "BackendLinkPort", "direction": "inout", "items": ["SessionCommand", "SessionEvent", "MeterReading"]},
        {"name": "commandOut", "port_type": "BackendLinkPort", "direction": "out", "items": ["SessionCommand"]},
        {"name": "sessionEventsIn", "port_type": "BackendLinkPort", "direction": "in", "items": ["SessionEvent"]},
        {"name": "meterValuesIn", "port_type": "MeterPort", "direction": "in", "items": ["MeterReading"]}
      ],
      "attributes": [
        {"name": "ocppVersion", "type": "String", "value": "2.0.1", "unit": null, "source_requirement": "EVC-006"},
        {"name": "transportSecurity", "type": "String", "value": "TLS with client certificates", "unit": null, "source_requirement": "EVC-012"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Enclosure",
      "usage_name": "enclosure",
      "description": "Physical housing and thermal management that keeps all parts within the rated ambient range.",
      "parent": "chargingStation",
      "ports": [],
      "attributes": [
        {"name": "ambientTemperatureMin", "type": "Real", "value": -25, "unit": "°C", "source_requirement": "EVC-011"},
        {"name": "ambientTemperatureMax", "type": "Real", "value": 45, "unit": "°C", "source_requirement": "EVC-011"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EvDriver",
      "usage_name": "evDriver",
      "description": "External actor: user presenting RFID card or pressing stop button.",
      "parent": null,
      "ports": [
        {"name": "userIo", "port_type": "UserIoPort", "direction": "inout", "items": ["SessionCommand", "UserMessage"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EvVehicle",
      "usage_name": "evVehicle",
      "description": "External actor: electric vehicle negotiating via ISO 15118-2 and receiving DC energy.",
      "parent": null,
      "ports": [
        {"name": "vehicleLink", "port_type": "VehicleLinkPort", "direction": "inout", "items": ["VehicleMessage"]},
        {"name": "dcInput", "port_type": "PowerPort", "direction": "in", "items": ["DcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "CpoBackend",
      "usage_name": "cpoBackend",
      "description": "External actor: CPO back-end issuing remote start and receiving OCPP 2.0.1 reports.",
      "parent": null,
      "ports": [
        {"name": "backendLink", "port_type": "BackendLinkPort", "direction": "inout", "items": ["SessionCommand", "SessionEvent", "MeterReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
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
    {"name": "driverToUserInterface", "source": "evDriver.userIo", "target": "userInterface.driverIo", "interface": null, "description": "RFID presentation and stop button input from the driver."},
    {"name": "userCommandToController", "source": "userInterface.commandOut", "target": "chargingController.userCommand", "interface": null, "description": "Authorisation and stop commands from the user interface."},
    {"name": "statusToUserInterface", "source": "chargingController.sessionStatus", "target": "userInterface.statusIn", "interface": null, "description": "State of charge, delivered energy and elapsed time for display."},
    {"name": "backendToOcppGateway", "source": "cpoBackend.backendLink", "target": "ocppGateway.backendLink", "interface": "Ocpp201Interface", "description": "OCPP 2.0.1 link to the CPO back-end over TLS."},
    {"name": "remoteCommandToController", "source": "ocppGateway.commandOut", "target": "chargingController.remoteCommand", "interface": null, "description": "Remote start command relayed from the CPO back-end."},
    {"name": "sessionEventsToOcppGateway", "source": "chargingController.sessionEvents", "target": "ocppGateway.sessionEventsIn", "interface": null, "description": "Session start and stop events for reporting."},
    {"name": "meterValuesToOcppGateway", "source": "energyMeter.meterValues", "target": "ocppGateway.meterValuesIn", "interface": null, "description": "Meter values for OCPP reporting."},
    {"name": "meterValuesToController", "source": "energyMeter.meterValues", "target": "chargingController.meterValues", "interface": null, "description": "Meter values used for session energy and status."},
    {"name": "sessionControlToVehicleComm", "source": "chargingController.vehicleSession", "target": "vehicleCommModule.sessionControl", "interface": null, "description": "Session state controlling ISO 15118-2 negotiation."},
    {"name": "vehicleLink", "source": "evVehicle.vehicleLink", "target": "vehicleCommModule.vehicleLink", "interface": "Iso15118Iso15118Interface", "description": "ISO 15118-2 communication with the vehicle."},
    {"name": "powerRequestToConversionUnit", "source": "vehicleCommModule.powerRequest", "target": "powerConversionUnit.powerRequest", "interface": null, "description": "Negotiated charging parameters applied to the power unit."},
    {"name": "dcOutputToEnergyMeter", "source": "powerConversionUnit.dcOutput", "target": "energyMeter.powerInlet", "interface": null, "description": "DC energy path through the meter."},
    {"name": "dcOutputToVehicle", "source": "energyMeter.powerOutlet", "target": "evVehicle.dcInput", "interface": null, "description": "Metered DC energy delivered to the vehicle."},
    {"name": "insulationTrip", "source": "insulationMonitor.safetyTrip", "target": "powerConversionUnit.safetyTrip", "interface": null, "description": "Immediate interruption of the DC power path on insulation fault."},
    {"name": "insulationNotice", "source": "insulationMonitor.faultNotice", "target": "chargingController.safetyEvent", "interface": null, "description": "Insulation fault notification to the session controller."}
  ],
  "allocations": [
    {"requirement_id": "EVC-001", "components": ["chargingController"], "rationale": "Session authorisation logic for RFID and remote start resides in the session state machine."},
    {"requirement_id": "EVC-002", "components": ["vehicleCommModule"], "rationale": "ISO 15118-2 parameter negotiation is a vehicle communication function."},
    {"requirement_id": "EVC-003", "components": ["powerConversionUnit"], "rationale": "DC power conversion and delivery determines the 150 kW capability."},
    {"requirement_id": "EVC-004", "components": ["energyMeter"], "rationale": "Energy measurement per session is the meter's function."},
    {"requirement_id": "EVC-005", "components": ["userInterface"], "rationale": "Display of session status is a user interface function."},
    {"requirement_id": "EVC-006", "components": ["ocppGateway"], "rationale": "OCPP 2.0.1 reporting is handled by the gateway."},
    {"requirement_id": "EVC-007", "components": ["chargingController"], "rationale": "Stop decision on card re-presentation or stop button belongs to the session state machine."},
    {"requirement_id": "EVC-008", "components": ["insulationMonitor", "powerConversionUnit"], "rationale": "The monitor detects the fault and the power unit opens the DC path; both are needed to interrupt within 100 ms."},
    {"requirement_id": "EVC-009", "components": ["energyMeter"], "rationale": "MID class B compliance applies to the meter itself."},
    {"requirement_id": "EVC-010", "components": ["chargingStation"], "rationale": "Availability is a property of the station as a whole."},
    {"requirement_id": "EVC-011", "components": ["enclosure"], "rationale": "Ambient operating range is provided by the housing and thermal management."},
    {"requirement_id": "EVC-012", "components": ["ocppGateway"], "rationale": "TLS with client certificates is the transport security of the CPO link."},
    {"requirement_id": "EVC-013", "components": ["userInterface"], "rationale": "Bilingual user instructions are presented by the user interface."}
  ],
  "verifications": [
    {"name": "verifySessionAuthorisation", "requirement_ids": ["EVC-001"], "method": "test", "description": "Authorise sessions via RFID and via remote start from a simulated CPO back-end and confirm session start."},
    {"name": "verifyIso15118Negotiation", "requirement_ids": ["EVC-002"], "method": "test", "description": "Run ISO 15118-2 conformance test cases against a reference vehicle and confirm parameter negotiation precedes energy transfer."},
    {"name": "verifyDcPowerRating", "requirement_ids": ["EVC-003"], "method": "test", "description": "Measure delivered DC power under maximum load and confirm it does not exceed 150 kW."},
    {"name": "verifyEnergyMeasurement", "requirement_ids": ["EVC-004"], "method": "test", "description": "Compare per-session energy reported by the meter against a reference meter."},
    {"name": "verifyDisplayContent", "requirement_ids": ["EVC-005"], "method": "demonstration", "description": "During a charging session, confirm the display shows state of charge, delivered energy and elapsed time."},
    {"name": "verifyOcppReporting", "requirement_ids": ["EVC-006"], "method": "test", "description": "Confirm OCPP 2.0.1 conformance for session start, session stop and meter value messages against the CPO test system."},
    {"name": "verifySessionStop", "requirement_ids": ["EVC-007"], "method": "test", "description": "Stop sessions by re-presenting the RFID card and by pressing the stop button; confirm energy transfer ends."},
    {"name": "verifyInsulationInterruptTime", "requirement_ids": ["EVC-008"], "method": "test", "description": "Inject an insulation fault and measure the time from fault to DC power interruption; confirm it is 100 ms or less."},
    {"name": "verifyMidClassB", "requirement_ids": ["EVC-009"], "method": "inspection", "description": "Inspect the meter type approval and MID class B certificate and confirm accuracy class."},
    {"name": "analyseAvailability", "requirement_ids": ["EVC-010"], "method": "analysis", "description": "Model failure rates and repair times from component reliability data and confirm predicted availability is at least 97 % per calendar year."},
    {"name": "testAmbientRange", "requirement_ids": ["EVC-011"], "method": "test", "description": "Operate the station in an environmental chamber at -25 °C and 45 °C and confirm functional operation."},
    {"name": "verifyTlsClientCertificates", "requirement_ids": ["EVC-012"], "method": "test", "description": "Attempt connections without a client certificate and with an invalid one; confirm rejection, and confirm a valid certificate establishes TLS."},
    {"name": "inspectBilingualInstructions", "requirement_ids": ["EVC-013"], "method": "inspection", "description": "Inspect the user interface software and labels to confirm instructions are available in English and German."}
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
```