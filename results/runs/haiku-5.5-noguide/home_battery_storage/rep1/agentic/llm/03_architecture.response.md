```json
{
  "system_name": "HomeEnergyStorageSystem",
  "description": "A residential battery energy storage system (BESS) that stores photovoltaic surplus that would otherwise be exported, discharges to cover household consumption when PV production is insufficient, and supplies an essential-loads circuit during grid outages. It comprises a battery pack with a battery management system, a hybrid inverter that interfaces PV, battery and grid, a backup transfer switch that performs the switch-over to islanded backup mode, an energy management controller that dispatches charge and discharge, and an owner monitoring app. The system must be grid-connected in compliance with VDE-AR-N 4105.",
  "boundary": [
    "Inside: batteryPack, batteryManagementSystem, hybridInverter, backupTransferSwitch, energyManagementController, ownerApp",
    "Outside: pvArray (PV generator), publicGrid (utility distribution grid), essentialLoads (backup circuit loads), householdLoads (household consumption), homeOwner (user of the app)"
  ],
  "components": [
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Lithium-based battery modules providing usable energy storage, with a DC port to the inverter, a cell temperature sensing output, and a disconnect input from the BMS.",
      "parent": null,
      "ports": [
        {"name": "dcPort", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "cellSense", "port_type": "CellSensePort", "direction": "out", "items": ["TemperatureReading"]},
        {"name": "disconnectIn", "port_type": "DisconnectPort", "direction": "in", "items": ["DisconnectCommand"]}
      ],
      "attributes": [
        {"name": "usableCapacity", "type": "Real", "value": 10, "unit": "kWh", "source_requirement": "BESS-05"},
        {"name": "capacityRetentionAt6000Cycles", "type": "Real", "value": 70, "unit": "%", "source_requirement": "BESS-08"},
        {"name": "ratedCycleLife", "type": "Integer", "value": 6000, "unit": "full cycles", "source_requirement": "BESS-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryManagementSystem",
      "usage_name": "batteryManagementSystem",
      "description": "Monitors cell temperatures and state of charge and opens the battery disconnect when any cell temperature exceeds the threshold.",
      "parent": null,
      "ports": [
        {"name": "cellSense", "port_type": "CellSensePort", "direction": "in", "items": ["TemperatureReading"]},
        {"name": "disconnectOut", "port_type": "DisconnectPort", "direction": "out", "items": ["DisconnectCommand"]},
        {"name": "telemetryOut", "port_type": "TelemetryPort", "direction": "out", "items": ["StateOfCharge"]}
      ],
      "attributes": [
        {"name": "cellTempDisconnectThreshold", "type": "Real", "value": 60, "unit": "°C", "source_requirement": "BESS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HybridInverter",
      "usage_name": "hybridInverter",
      "description": "Bidirectional power conversion between PV, battery and the AC side; executes charge and discharge setpoints and provides grid-side interface behaviour compliant with VDE-AR-N 4105.",
      "parent": null,
      "ports": [
        {"name": "pvDc", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "batteryDc", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "acPort", "port_type": "AcGridPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "controlIn", "port_type": "ControlPort", "direction": "in", "items": ["ControlCommand"]},
        {"name": "telemetryOut", "port_type": "TelemetryPort", "direction": "out", "items": ["EnergyFlow"]}
      ],
      "attributes": [
        {"name": "gridStandard", "type": "String", "value": "VDE-AR-N 4105", "unit": null, "source_requirement": "BESS-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BackupTransferSwitch",
      "usage_name": "backupTransferSwitch",
      "description": "Switches the essential-loads circuit between grid supply and islanded inverter supply, completing switch-over within the specified time.",
      "parent": null,
      "ports": [
        {"name": "gridSide", "port_type": "AcGridPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "inverterSide", "port_type": "AcGridPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "essentialSide", "port_type": "BackupLoadPort", "direction": "out", "items": ["AcPower"]},
        {"name": "controlIn", "port_type": "ControlPort", "direction": "in", "items": ["ControlCommand"]}
      ],
      "attributes": [
        {"name": "switchOverTimeLimit", "type": "DurationValue", "value": 20, "unit": "ms", "source_requirement": "BESS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyManagementController",
      "usage_name": "energyManagementController",
      "description": "Determines charge and discharge setpoints from PV surplus and household demand, commands the inverter and transfer switch, and aggregates energy-flow and state-of-charge data for the app.",
      "parent": null,
      "ports": [
        {"name": "inverterControlOut", "port_type": "ControlPort", "direction": "out", "items": ["ControlCommand"]},
        {"name": "switchControlOut", "port_type": "ControlPort", "direction": "out", "items": ["ControlCommand"]},
        {"name": "inverterTelemetryIn", "port_type": "TelemetryPort", "direction": "in", "items": ["EnergyFlow"]},
        {"name": "bmsTelemetryIn", "port_type": "TelemetryPort", "direction": "in", "items": ["StateOfCharge"]},
        {"name": "appTelemetryOut", "port_type": "TelemetryPort", "direction": "out", "items": ["EnergyFlow", "StateOfCharge"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OwnerApp",
      "usage_name": "ownerApp",
      "description": "Owner-facing application that displays state of charge and energy flows received from the energy management controller.",
      "parent": null,
      "ports": [
        {"name": "telemetryIn", "port_type": "TelemetryPort", "direction": "in", "items": ["EnergyFlow", "StateOfCharge"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PvArray",
      "usage_name": "pvArray",
      "description": "External photovoltaic generator supplying DC power to the hybrid inverter.",
      "parent": null,
      "ports": [
        {"name": "pvDc", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PublicGrid",
      "usage_name": "publicGrid",
      "description": "External utility distribution grid to which the system is connected.",
      "parent": null,
      "ports": [
        {"name": "gridAc", "port_type": "AcGridPort", "direction": "inout", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EssentialLoads",
      "usage_name": "essentialLoads",
      "description": "External essential-loads circuit that receives backup power during a grid outage.",
      "parent": null,
      "ports": [
        {"name": "backupIn", "port_type": "BackupLoadPort", "direction": "in", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "HouseholdLoads",
      "usage_name": "householdLoads",
      "description": "External household consumption that the battery discharges to cover when PV production is insufficient.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "HomeOwner",
      "usage_name": "homeOwner",
      "description": "External actor (system owner) who views state of charge and energy flows through the app.",
      "parent": null,
      "ports": [],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "DcPowerPort",
    "AcGridPort",
    "BackupLoadPort",
    "ControlPort",
    "TelemetryPort",
    "CellSensePort",
    "DisconnectPort"
  ],
  "interfaces": [],
  "connections": [
    {
      "name": "pvToInverter",
      "source": "pvArray.pvDc",
      "target": "hybridInverter.pvDc",
      "interface": null,
      "description": "PV DC power supplied to the hybrid inverter; the source of surplus for charging (BESS-01)."
    },
    {
      "name": "batteryToInverter",
      "source": "batteryPack.dcPort",
      "target": "hybridInverter.batteryDc",
      "interface": null,
      "description": "Bidirectional DC link for battery charge and discharge (BESS-01, BESS-02)."
    },
    {
      "name": "inverterToSwitch",
      "source": "hybridInverter.acPort",
      "target": "backupTransferSwitch.inverterSide",
      "interface": null,
      "description": "Inverter AC output, which supplies the islanded backup circuit during outage (BESS-03)."
    },
    {
      "name": "switchToGrid",
      "source": "backupTransferSwitch.gridSide",
      "target": "publicGrid.gridAc",
      "interface": null,
      "description": "Grid connection through the transfer switch (BESS-09)."
    },
    {
      "name": "switchToEssentialLoads",
      "source": "backupTransferSwitch.essentialSide",
      "target": "essentialLoads.backupIn",
      "interface": null,
      "description": "Essential-loads circuit fed from grid or inverter depending on mode (BESS-03, BESS-06)."
    },
    {
      "name": "cellTempSense",
      "source": "batteryPack.cellSense",
      "target": "batteryManagementSystem.cellSense",
      "interface": null,
      "description": "Cell temperature readings to the BMS (BESS-07)."
    },
    {
      "name": "batteryDisconnect",
      "source": "batteryManagementSystem.disconnectOut",
      "target": "batteryPack.disconnectIn",
      "interface": null,
      "description": "BMS command to disconnect the battery when a cell exceeds 60 °C (BESS-07)."
    },
    {
      "name": "bmsStateToController",
      "source": "batteryManagementSystem.telemetryOut",
      "target": "energyManagementController.bmsTelemetryIn",
      "interface": null,
      "description": "State of charge reported to the energy management controller (BESS-04)."
    },
    {
      "name": "inverterTelemetryToController",
      "source": "hybridInverter.telemetryOut",
      "target": "energyManagementController.inverterTelemetryIn",
      "interface": null,
      "description": "Measured energy flows reported to the controller (BESS-04)."
    },
    {
      "name": "inverterControl",
      "source": "energyManagementController.inverterControlOut",
      "target": "hybridInverter.controlIn",
      "interface": null,
      "description": "Charge and discharge setpoints from the controller (BESS-01, BESS-02)."
    },
    {
      "name": "switchControl",
      "source": "energyManagementController.switchControlOut",
      "target": "backupTransferSwitch.controlIn",
      "interface": null,
      "description": "Commands to switch between grid-connected and backup mode (BESS-03)."
    },
    {
      "name": "telemetryToApp",
      "source": "energyManagementController.appTelemetryOut",
      "target": "ownerApp.telemetryIn",
      "interface": null,
      "description": "Energy flow and state of charge data for display in the app (BESS-04)."
    }
  ],
  "allocations": [
    {
      "requirement_id": "BESS-01",
      "components": ["energyManagementController", "hybridInverter"],
      "rationale": "The controller determines charge setpoints from PV surplus; the inverter converts and routes PV power into the battery."
    },
    {
      "requirement_id": "BESS-02",
      "components": ["energyManagementController", "hybridInverter"],
      "rationale": "The controller dispatches discharge when PV is insufficient; the inverter delivers battery power to household consumption."
    },
    {
      "requirement_id": "BESS-03",
      "components": ["backupTransferSwitch", "hybridInverter"],
      "rationale": "The transfer switch isolates the essential-loads circuit from the grid; the inverter forms the islanded supply."
    },
    {
      "requirement_id": "BESS-04",
      "components": ["ownerApp", "energyManagementController"],
      "rationale": "The app presents the data; the controller aggregates state of charge and energy flows from the BMS and inverter."
    },
    {
      "requirement_id": "BESS-05",
      "components": ["batteryPack"],
      "rationale": "Usable capacity is a property of the battery pack cells and modules."
    },
    {
      "requirement_id": "BESS-06",
      "components": ["backupTransferSwitch"],
      "rationale": "Switch-over time is determined by the transfer switch actuation."
    },
    {
      "requirement_id": "BESS-07",
      "components": ["batteryManagementSystem", "batteryPack"],
      "rationale": "The BMS monitors cell temperature and commands the disconnect; the battery pack provides the disconnect device and temperature sensing."
    },
    {
      "requirement_id": "BESS-08",
      "components": ["batteryPack"],
      "rationale": "Cycle life and capacity retention are intrinsic properties of the cell chemistry and pack design."
    },
    {
      "requirement_id": "BESS-09",
      "components": ["hybridInverter"],
      "rationale": "Grid-connection behaviour (protection, power quality, interface) is implemented by the inverter's grid interface."
    }
  ],
  "verifications": [
    {
      "name": "verifyPvSurplusCharging",
      "requirement_ids": ["BESS-01"],
      "method": "demonstration",
      "description": "Operate the system with PV generation exceeding household demand and confirm that surplus power charges the battery and export is reduced accordingly."
    },
    {
      "name": "verifyHouseholdDischarge",
      "requirement_ids": ["BESS-02"],
      "method": "demonstration",
      "description": "Operate the system with PV generation below household demand and confirm that the battery discharges to cover the shortfall."
    },
    {
      "name": "verifyBackupSupply",
      "requirement_ids": ["BESS-03"],
      "method": "test",
      "description": "Simulate a grid outage and confirm that the essential-loads circuit is energised from the battery through the inverter."
    },
    {
      "name": "verifyOwnerAppDisplay",
      "requirement_ids": ["BESS-04"],
      "method": "demonstration",
      "description": "Confirm that the app displays current state of charge and energy flows matching measured values."
    },
    {
      "name": "verifyUsableCapacity",
      "requirement_ids": ["BESS-05"],
      "method": "test",
      "description": "Perform a full charge/discharge capacity measurement between BMS limits and confirm usable energy is at least 10 kWh."
    },
    {
      "name": "verifySwitchOverTime",
      "requirement_ids": ["BESS-06"],
      "method": "test",
      "description": "Measure the time from grid-loss detection to backup-mode energisation of the essential-loads circuit and confirm it is less than 20 ms."
    },
    {
      "name": "verifyCellTemperatureDisconnect",
      "requirement_ids": ["BESS-07"],
      "method": "test",
      "description": "Inject a cell temperature above 60 °C in a hardware-in-the-loop setup and confirm the BMS opens the battery disconnect."
    },
    {
      "name": "verifyCycleLife",
      "requirement_ids": ["BESS-08"],
      "method": "test",
      "description": "Run accelerated cycle testing to 6,000 full cycles and confirm remaining capacity is at least 70 % of initial capacity; supplemented by cell-level analysis."
    },
    {
      "name": "verifyVdeArN4105Compliance",
      "requirement_ids": ["BESS-09"],
      "method": "test",
      "description": "Conduct conformity testing of the grid interface against VDE-AR-N 4105 requirements, including protection and power quality tests, by an accredited test body."
    }
  ],
  "assumptions": [
    "The system uses a single hybrid inverter that handles PV, battery and AC conversion; no separate PV string inverter is modelled.",
    "The battery chemistry (lithium-based) is assumed; cell-level details are not specified in the requirements.",
    "Grid-outage detection and the trigger for switch-over are performed by the hybrid inverter and transfer switch; the detection method is not specified.",
    "The 20 ms switch-over limit is treated as a maximum; the attribute value records the bound, not a design target.",
    "The 60 °C disconnect threshold applies to any cell; the requirement does not specify sensing density, so one or more temperature sensors per cell group is assumed.",
    "The 10 kWh usable capacity is a minimum; nominal capacity and depth-of-discharge limits are not specified and are assumed to be handled within the battery pack.",
    "The essential-loads circuit is assumed to be a subset of household loads, supplied via the backup transfer switch.",
    "The owner app receives data via the energy management controller over a local or cloud connection; the communication medium is not specified.",
    "The energy management controller is assumed to be a logical function that may be co-located with the inverter firmware; physical packaging is not specified.",
    "Export limiting and grid feed-in regulation beyond VDE-AR-N 4105 are not required by the stated requirements and are not modelled.",
    "The household loads are assumed to be connected to the inverter-side AC bus, so discharge reaches them without a separate port in this model."
  ]
}
```