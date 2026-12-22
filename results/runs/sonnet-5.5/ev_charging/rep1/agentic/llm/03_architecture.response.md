```json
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
      "name": "DcChargingStation", "usage_name": "dcChargingStation",
      "description": "System of interest; top-level container of all station parts. Carries system-level environmental and availability attributes.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "minAmbientTemperature", "type": "Real", "value": "-25", "unit": "°C", "source_requirement": "EVC-011"},
        {"name": "maxAmbientTemperature", "type": "Real", "value": "45", "unit": "°C", "source_requirement": "EVC-011"},
        {"name": "minAnnualAvailability", "type": "Real", "value": "97", "unit": "%", "source_requirement": "EVC-010"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "StationController", "usage_name": "stationController",
      "description": "Orchestrates the charging session: authorisation decision, session state machine, start/stop handling, and reaction to faults.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "authIn", "port_type": "AuthPort", "direction": "in", "items": ["AuthorisationRequest"]},
        {"name": "remoteCmdIn", "port_type": "BackendCtrlPort", "direction": "in", "items": ["RemoteStartCommand"]},
        {"name": "sessionEventOut", "port_type": "BackendCtrlPort", "direction": "out", "items": ["SessionEvent", "MeterValues"]},
        {"name": "vehicleCtrl", "port_type": "VehicleCtrlPort", "direction": "inout", "items": ["ChargingParameters", "VehicleStatus"]},
        {"name": "powerCtrl", "port_type": "PowerCtrlPort", "direction": "out", "items": ["PowerSetpoint"]},
        {"name": "contactorCtrl", "port_type": "SwitchCtrlPort", "direction": "out", "items": ["ContactorCommand"]},
        {"name": "meterIn", "port_type": "MeterDataPort", "direction": "in", "items": ["MeterValues"]},
        {"name": "faultIn", "port_type": "FaultPort", "direction": "in", "items": ["InsulationFaultSignal"]},
        {"name": "uiOut", "port_type": "DisplayPort", "direction": "out", "items": ["SessionDisplayData"]},
        {"name": "stopIn", "port_type": "StopPort", "direction": "in", "items": ["StopRequest"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "RfidReader", "usage_name": "rfidReader",
      "description": "Reads RFID cards for session authorisation and for stop by re-presenting the same card.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "cardIn", "port_type": "CardPort", "direction": "in", "items": ["RfidCardId"]},
        {"name": "authOut", "port_type": "AuthPort", "direction": "out", "items": ["AuthorisationRequest"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "VehicleCommunicationController", "usage_name": "vehicleComm",
      "description": "Implements the ISO 15118-2 stack (SECC) for parameter negotiation and charge-loop communication with the vehicle.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "ctrlPort", "port_type": "VehicleCtrlPort", "direction": "inout", "items": ["ChargingParameters", "VehicleStatus"]},
        {"name": "evLink", "port_type": "VehicleLinkPort", "direction": "inout", "items": ["Iso15118Message"]}
      ],
      "attributes": [
        {"name": "protocolStandard", "type": "String", "value": "ISO 15118-2", "unit": null, "source_requirement": "EVC-002"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "PowerConverter", "usage_name": "powerConverter",
      "description": "AC/DC power stage delivering regulated DC output up to 150 kW to the vehicle.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "gridIn", "port_type": "AcPowerPort", "direction": "in", "items": ["AcPower"]},
        {"name": "ctrlIn", "port_type": "PowerCtrlPort", "direction": "in", "items": ["PowerSetpoint"]},
        {"name": "dcOut", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]}
      ],
      "attributes": [
        {"name": "maxDcPower", "type": "Real", "value": "150", "unit": "kW", "source_requirement": "EVC-003"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "EnergyMeter", "usage_name": "energyMeter",
      "description": "MID class B compliant DC energy meter measuring energy delivered per session.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "dcIn", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "dcOut", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]},
        {"name": "dataOut", "port_type": "MeterDataPort", "direction": "out", "items": ["MeterValues"]}
      ],
      "attributes": [
        {"name": "accuracyClass", "type": "String", "value": "MID class B", "unit": null, "source_requirement": "EVC-009"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "InsulationMonitor", "usage_name": "insulationMonitor",
      "description": "Monitors DC insulation resistance and raises a fault signal directly to the contactor unit and controller.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "dcSense", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "faultToContactor", "port_type": "FaultPort", "direction": "out", "items": ["InsulationFaultSignal"]},
        {"name": "faultToController", "port_type": "FaultPort", "direction": "out", "items": ["InsulationFaultSignal"]}
      ],
      "attributes": [
        {"name": "maxInterruptionTime", "type": "DurationValue", "value": "100", "unit": "ms", "source_requirement": "EVC-008"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "ContactorUnit", "usage_name": "contactorUnit",
      "description": "DC output switching device that opens on controller command or directly on insulation fault, interrupting energy transfer.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "dcIn", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "dcOut", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]},
        {"name": "cmdIn", "port_type": "SwitchCtrlPort", "direction": "in", "items": ["ContactorCommand"]},
        {"name": "faultIn", "port_type": "FaultPort", "direction": "in", "items": ["InsulationFaultSignal"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": false
    },
    {
      "name": "BackendCommunicationUnit", "usage_name": "backendComm",
      "description": "OCPP 2.0.1 client over TLS with client certificates; handles remote start and reports session events and meter values.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "ctrlPort", "port_type": "BackendCtrlPort", "direction": "inout", "items": ["RemoteStartCommand", "SessionEvent", "MeterValues"]},
        {"name": "cpoLink", "port_type": "BackendLinkPort", "direction": "inout", "items": ["OcppMessage"]}
      ],
      "attributes": [
        {"name": "protocolStandard", "type": "String", "value": "OCPP 2.0.1", "unit": null, "source_requirement": "EVC-006"},
        {"name": "transportSecurity", "type": "String", "value": "TLS with client certificates", "unit": null, "source_requirement": "EVC-012"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "UserInterface", "usage_name": "userInterface",
      "description": "Display and stop button; shows state of charge, delivered energy, elapsed time and instructions in English and German.",
      "parent": "DcChargingStation",
      "ports": [
        {"name": "displayIn", "port_type": "DisplayPort", "direction": "in", "items": ["SessionDisplayData"]},
        {"name": "stopOut", "port_type": "StopPort", "direction": "out", "items": ["StopRequest"]},
        {"name": "userIo", "port_type": "UserIoPort", "direction": "inout", "items": ["UserInformation", "ButtonPress"]}
      ],
      "attributes": [
        {"name": "supportedLanguages", "type": "String", "value": "English, German", "unit": null, "source_requirement": "EVC-013"}
      ],
      "multiplicity": null, "external": false
    },
    {
      "name": "Driver", "usage_name": "driver",
      "description": "Person presenting RFID card, pressing stop and reading the display.",
      "parent": null,
      "ports": [
        {"name": "cardOut", "port_type": "CardPort", "direction": "out", "items": ["RfidCardId"]},
        {"name": "userIo", "port_type": "UserIoPort", "direction": "inout", "items": ["UserInformation", "ButtonPress"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "ElectricVehicle", "usage_name": "electricVehicle",
      "description": "Vehicle being charged; ISO 15118-2 peer and DC power sink.",
      "parent": null,
      "ports": [
        {"name": "commLink", "port_type": "VehicleLinkPort", "direction": "inout", "items": ["Iso15118Message"]},
        {"name": "dcIn", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "CpoBackend", "usage_name": "cpoBackend",
      "description": "Charge point operator central system.",
      "parent": null,
      "ports": [
        {"name": "stationLink", "port_type": "BackendLinkPort", "direction": "inout", "items": ["OcppMessage"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    },
    {
      "name": "GridSupply", "usage_name": "gridSupply",
      "description": "Upstream AC grid connection.",
      "parent": null,
      "ports": [
        {"name": "acOut", "port_type": "AcPowerPort", "direction": "out", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null, "external": true
    }
  ],
  "port_types": ["AuthPort", "BackendCtrlPort", "VehicleCtrlPort", "PowerCtrlPort", "SwitchCtrlPort", "MeterDataPort", "FaultPort", "DisplayPort", "StopPort", "CardPort", "VehicleLinkPort", "AcPowerPort", "DcPowerPort", "BackendLinkPort", "UserIoPort"],
  "interfaces": ["AuthInterface", "BackendCtrlInterface", "VehicleCtrlInterface", "PowerCtrlInterface", "SwitchCtrlInterface", "MeterDataInterface", "FaultInterface", "DisplayInterface", "StopInterface", "CardInterface", "VehicleLinkInterface", "AcPowerInterface", "DcPowerInterface", "BackendLinkInterface", "UserIoInterface"],
  "connections": [
    {"name": "cardToReader", "source": "driver.cardOut", "target": "rfidReader.cardIn", "interface": "CardInterface", "description": "Driver presents RFID card."},
    {"name": "readerToController", "source": "rfidReader.authOut", "target": "stationController.authIn", "interface": "AuthInterface", "description": "Card identifier forwarded for authorisation and stop."},
    {"name": "backendToController", "source": "backendComm.ctrlPort", "target": "stationController.remoteCmdIn", "interface": "BackendCtrlInterface", "description": "Remote start commands from the CPO."},
    {"name": "controllerToBackend", "source": "stationController.sessionEventOut", "target": "backendComm.ctrlPort", "interface": "BackendCtrlInterface", "description": "Session start/stop events and meter values for OCPP reporting."},
    {"name": "cpoToStation", "source": "backendComm.cpoLink", "target": "cpoBackend.stationLink", "interface": "BackendLinkInterface", "description": "OCPP 2.0.1 over mutual TLS."},
    {"name": "controllerToVehicleComm", "source": "stationController.vehicleCtrl", "target": "vehicleComm.ctrlPort", "interface": "VehicleCtrlInterface", "description": "Charging parameter negotiation and status exchange."},
    {"name": "vehicleCommToEv", "source": "vehicleComm.evLink", "target": "electricVehicle.commLink", "interface": "VehicleLinkInterface", "description": "ISO 15118-2 communication."},
    {"name": "controllerToConverter", "source": "stationController.powerCtrl", "target": "powerConverter.ctrlIn", "interface": "PowerCtrlInterface", "description": "Power setpoint."},
    {"name": "gridToConverter", "source": "gridSupply.acOut", "target": "powerConverter.gridIn", "interface": "AcPowerInterface", "description": "AC input power."},
    {"name": "converterToMeter", "source": "powerConverter.dcOut", "target": "energyMeter.dcIn", "interface": "DcPowerInterface", "description": "DC power through meter."},
    {"name": "meterToContactor", "source": "energyMeter.dcOut", "target": "contactorUnit.dcIn", "interface": "DcPowerInterface", "description": "Metered DC power to the contactor."},
    {"name": "contactorToEv", "source": "contactorUnit.dcOut", "target": "electricVehicle.dcIn", "interface": "DcPowerInterface", "description": "DC charging power to vehicle."},
    {"name": "meterToController", "source": "energyMeter.dataOut", "target": "stationController.meterIn", "interface": "MeterDataInterface", "description": "Session energy and meter values."},
    {"name": "controllerToContactor", "source": "stationController.contactorCtrl", "target": "contactorUnit.cmdIn", "interface": "SwitchCtrlInterface", "description": "Normal open/close commands."},
    {"name": "faultToContactorLink", "source": "insulationMonitor.faultToContactor", "target": "contactorUnit.faultIn", "interface": "FaultInterface", "description": "Direct hard-wired fault path to meet 100 ms."},
    {"name": "faultToControllerLink", "source": "insulationMonitor.faultToController", "target": "stationController.faultIn", "interface": "FaultInterface", "description": "Fault notification for session termination and reporting."},
    {"name": "controllerToDisplay", "source": "stationController.uiOut", "target": "userInterface.displayIn", "interface": "DisplayInterface", "description": "SoC, energy, elapsed time and prompts."},
    {"name": "stopButtonToController", "source": "userInterface.stopOut", "target": "stationController.stopIn", "interface": "StopInterface", "description": "Stop button request."},
    {"name": "driverToUi", "source": "driver.userIo", "target": "userInterface.userIo", "interface": "UserIoInterface", "description": "Display output and button input."}
  ],
  "allocations": [
    {"requirement_id": "EVC-001", "components": ["stationController", "rfidReader"], "rationale": "RfidReader acquires the card; StationController decides authorisation for RFID and remote start (remote command arrives through backendComm)."},
    {"requirement_id": "EVC-002", "components": ["vehicleComm"], "rationale": "The ISO 15118-2 stack negotiates parameters with the vehicle."},
    {"requirement_id": "EVC-003", "components": ["powerConverter"], "rationale": "The power stage determines maximum DC output power."},
    {"requirement_id": "EVC-004", "components": ["energyMeter"], "rationale": "The meter measures session energy."},
    {"requirement_id": "EVC-005", "components": ["userInterface"], "rationale": "The display presents SoC, energy and elapsed time supplied by the controller."},
    {"requirement_id": "EVC-006", "components": ["backendComm"], "rationale": "OCPP 2.0.1 client reports start, stop and meter values."},
    {"requirement_id": "EVC-007", "components": ["stationController"], "rationale": "Controller handles stop triggers (same card or stop button) and commands the contactor and converter."},
    {"requirement_id": "EVC-008", "components": ["insulationMonitor", "contactorUnit"], "rationale": "Detection and switching-off together determine the 100 ms interruption time via the direct fault path."},
    {"requirement_id": "EVC-009", "components": ["energyMeter"], "rationale": "The meter itself must be MID class B."},
    {"requirement_id": "EVC-010", "components": ["dcChargingStation"], "rationale": "Availability is a system-level property."},
    {"requirement_id": "EVC-011", "components": ["dcChargingStation"], "rationale": "Ambient range applies to the whole station."},
    {"requirement_id": "EVC-012", "components": ["backendComm"], "rationale": "The back-end communication unit terminates the TLS connection with client certificates."},
    {"requirement_id": "EVC-013", "components": ["userInterface"], "rationale": "The display provides bilingual instructions."}
  ],
  "verifications": [
    {"name": "verifyAuthorisation", "requirement_ids": ["EVC-001"], "method": "test", "description": "Start sessions with a valid RFID card and with a remote start command from a CPO simulator; verify invalid cards are rejected."},
    {"name": "verifyIso15118Negotiation", "requirement_ids": ["EVC-002"], "method": "test", "description": "Conformance test against an ISO 15118-2 vehicle simulator; verify no energy transfer before negotiation completes."},
    {"name": "verifyMaxPower", "requirement_ids": ["EVC-003"], "method": "test", "description": "Load-bank test delivering 150 kW DC and checking output does not exceed the limit."},
    {"name": "verifyEnergyMeasurement", "requirement_ids": ["EVC-004", "EVC-009"], "method": "test", "description": "Compare metered energy with a reference meter; check MID class B conformity certificate (inspection of documentation)."},
    {"name": "verifyDisplayContent", "requirement_ids": ["EVC-005", "EVC-013"], "method": "demonstration", "description": "Run a session and check displayed SoC, energy, elapsed time and instructions in English and German."},
    {"name": "verifyOcppReporting", "requirement_ids": ["EVC-006"], "method": "test", "description": "Check StartTransaction/stop and meter value messages against an OCPP 2.0.1 test server."},
    {"name": "verifyStopTriggers", "requirement_ids": ["EVC-007"], "method": "test", "description": "Stop the session by re-presenting the card and by the stop button; verify energy transfer ceases."},
    {"name": "verifyInsulationFaultResponse", "requirement_ids": ["EVC-008"], "method": "test", "description": "Inject an insulation fault and measure time from detection to current interruption (<= 100 ms)."},
    {"name": "verifyAvailability", "requirement_ids": ["EVC-010"], "method": "analysis", "description": "Reliability and availability analysis (FMEA, MTBF/MTTR) showing >= 97 % per year; confirmed with field data."},
    {"name": "verifyTemperatureRange", "requirement_ids": ["EVC-011"], "method": "test", "description": "Climatic chamber test at -25 °C and 45 °C with functional charging checks."},
    {"name": "verifyTlsSecurity", "requirement_ids": ["EVC-012"], "method": "test", "description": "Verify the connection is refused without a valid client certificate and that TLS is established with one."}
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
    "The ISO 15118-2 session also requires start of charge permission; the ISO 15118 SoC value is assumed to be available from VehicleStatus."
  ]
}
```