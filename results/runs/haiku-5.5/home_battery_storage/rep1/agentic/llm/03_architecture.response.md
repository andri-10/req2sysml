```json
{
  "system_name": "ResidentialBatteryEnergyStorageSystem",
  "description": "A residential battery energy storage system (BESS) that stores photovoltaic surplus energy in a battery pack, supplies household consumption when PV production is insufficient, and provides backup power to an essential-loads circuit during grid outages. A hybrid inverter performs bidirectional DC/AC conversion under dispatch commands from an energy management controller. A battery management system protects the pack, a backup power switch transfers the essential-loads circuit to the inverter within 20 ms, a grid interface unit provides the VDE-AR-N 4105 grid connection, and a monitoring app gives the owner visibility of state of charge and energy flows.",
  "boundary": [
    "Inside: BatteryPack, BatteryManagementSystem, HybridInverter, EnergyManagementController, BackupPowerSwitch, GridInterfaceUnit, OwnerMonitoringApp",
    "Outside: PV array (external source of DC energy), public grid (external AC network), essential-loads circuit (external load fed by the system during outages), and the owner (external actor who views the app)",
    "Outside: the household's non-essential loads, the PV generator's own inverter-independent components, and any cloud service used to relay app data (assumed out of scope)"
  ],
  "components": [
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Electrochemical storage pack providing a usable capacity of at least 10 kWh, rated for at least 6,000 full cycles with at least 70 % capacity retention.",
      "parent": null,
      "ports": [
        {"name": "dcPort", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "telemetryPort", "port_type": "BatteryTelemetryPort", "direction": "inout", "items": ["CellTelemetry"]},
        {"name": "contactorPort", "port_type": "ContactorControlPort", "direction": "in", "items": ["ContactorCommand"]}
      ],
      "attributes": [
        {"name": "usableCapacity", "type": "Real", "value": 10, "unit": "kWh", "source_requirement": "BESS-05"},
        {"name": "cycleLifeTarget", "type": "Integer", "value": 6000, "unit": "cycles", "source_requirement": "BESS-08"},
        {"name": "minCapacityRetention", "type": "Real", "value": 70, "unit": "%", "source_requirement": "BESS-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryManagementSystem",
      "usage_name": "batteryManagementSystem",
      "description": "Monitors cell temperatures and voltages and opens the battery contactor when any cell temperature exceeds 60 °C.",
      "parent": null,
      "ports": [
        {"name": "packPort", "port_type": "BatteryTelemetryPort", "direction": "inout", "items": ["CellTelemetry"]},
        {"name": "contactorPort", "port_type": "ContactorControlPort", "direction": "out", "items": ["ContactorCommand"]}
      ],
      "attributes": [
        {"name": "cellTempDisconnectLimit", "type": "Real", "value": 60, "unit": "°C", "source_requirement": "BESS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HybridInverter",
      "usage_name": "hybridInverter",
      "description": "Bidirectional DC/AC converter that charges and discharges the battery, feeds household loads from PV and battery, and forms a backup island supply for the essential-loads circuit.",
      "parent": null,
      "ports": [
        {"name": "pvPort", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "dcPort", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "acGridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "acLoadPort", "port_type": "AcPowerPort", "direction": "out", "items": ["AcPower"]},
        {"name": "commandPort", "port_type": "InverterCommandPort", "direction": "in", "items": ["InverterCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyManagementController",
      "usage_name": "energyManagementController",
      "description": "Reads PV, grid exchange and household meter values, computes charge and discharge set-points so that PV surplus charges the battery and deficits are covered from the battery, and publishes energy-flow and state-of-charge data to the app.",
      "parent": null,
      "ports": [
        {"name": "meterPort", "port_type": "MeterReadingPort", "direction": "in", "items": ["MeterReading"]},
        {"name": "inverterCommandPort", "port_type": "InverterCommandPort", "direction": "out", "items": ["InverterCommand"]},
        {"name": "appPort", "port_type": "AppLinkPort", "direction": "inout", "items": ["EnergyFlowData", "StateOfChargeData"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BackupPowerSwitch",
      "usage_name": "backupPowerSwitch",
      "description": "Transfers the essential-loads circuit from the grid to the inverter island supply when a grid outage is detected, completing switch-over in less than 20 ms.",
      "parent": null,
      "ports": [
        {"name": "gridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "inverterPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "essentialLoadsPort", "port_type": "AcPowerPort", "direction": "out", "items": ["AcPower"]}
      ],
      "attributes": [
        {"name": "switchOverTimeLimit", "type": "DurationValue", "value": 20, "unit": "ms", "source_requirement": "BESS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GridInterfaceUnit",
      "usage_name": "gridInterfaceUnit",
      "description": "Grid connection point and protection interface implementing the VDE-AR-N 4105 requirements for a generating/storage unit connected to the low-voltage network, including metering for the controller.",
      "parent": null,
      "ports": [
        {"name": "publicGridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "inverterPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "switchPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "meterPort", "port_type": "MeterReadingPort", "direction": "out", "items": ["MeterReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OwnerMonitoringApp",
      "usage_name": "ownerMonitoringApp",
      "description": "Mobile application presenting state of charge and energy flows to the owner.",
      "parent": null,
      "ports": [
        {"name": "appPort", "port_type": "AppLinkPort", "direction": "inout", "items": ["EnergyFlowData", "StateOfChargeData"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PublicGrid",
      "usage_name": "publicGrid",
      "description": "External low-voltage AC distribution network.",
      "parent": null,
      "ports": [
        {"name": "gridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PvArray",
      "usage_name": "pvArray",
      "description": "External photovoltaic generator supplying DC energy to the hybrid inverter.",
      "parent": null,
      "ports": [
        {"name": "pvPort", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EssentialLoadsCircuit",
      "usage_name": "essentialLoadsCircuit",
      "description": "External household circuit of essential loads that receives backup power during a grid outage.",
      "parent": null,
      "ports": [
        {"name": "supplyPort", "port_type": "AcPowerPort", "direction": "in", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "DcPowerPort",
    "AcPowerPort",
    "BatteryTelemetryPort",
    "ContactorControlPort",
    "InverterCommandPort",
    "MeterReadingPort",
    "AppLinkPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "pvToInverter", "source": "pvArray.pvPort", "target": "hybridInverter.pvPort", "interface": null, "description": "DC energy from the PV array to the hybrid inverter."},
    {"name": "batteryDcLink", "source": "hybridInverter.dcPort", "target": "batteryPack.dcPort", "interface": null, "description": "Bidirectional DC energy flow for charging and discharging the battery."},
    {"name": "batteryTelemetry", "source": "batteryManagementSystem.packPort", "target": "batteryPack.telemetryPort", "interface": null, "description": "Cell temperature and voltage telemetry from the pack to the BMS."},
    {"name": "batteryContactorControl", "source": "batteryManagementSystem.contactorPort", "target": "batteryPack.contactorPort", "interface": null, "description": "Disconnect command from the BMS to the battery contactor."},
    {"name": "inverterCommand", "source": "energyManagementController.inverterCommandPort", "target": "hybridInverter.commandPort", "interface": null, "description": "Charge and discharge set-points from the controller to the inverter."},
    {"name": "gridMeterFeed", "source": "gridInterfaceUnit.meterPort", "target": "energyManagementController.meterPort", "interface": null, "description": "Grid exchange meter readings to the controller."},
    {"name": "gridAcConnection", "source": "publicGrid.gridPort", "target": "gridInterfaceUnit.publicGridPort", "interface": null, "description": "AC connection between the public grid and the grid interface unit."},
    {"name": "inverterToGrid", "source": "hybridInverter.acGridPort", "target": "gridInterfaceUnit.inverterPort", "interface": null, "description": "AC energy exchange between the inverter and the grid connection point."},
    {"name": "gridToBackupSwitch", "source": "gridInterfaceUnit.switchPort", "target": "backupPowerSwitch.gridPort", "interface": null, "description": "Grid supply to the backup power switch."},
    {"name": "inverterToBackupSwitch", "source": "hybridInverter.acLoadPort", "target": "backupPowerSwitch.inverterPort", "interface": null, "description": "Island supply from the inverter to the backup power switch."},
    {"name": "backupSwitchToEssentialLoads", "source": "backupPowerSwitch.essentialLoadsPort", "target": "essentialLoadsCircuit.supplyPort", "interface": null, "description": "Switched supply to the essential-loads circuit."},
    {"name": "controllerAppLink", "source": "energyManagementController.appPort", "target": "ownerMonitoringApp.appPort", "interface": null, "description": "Energy-flow and state-of-charge data from the controller to the owner app."}
  ],
  "allocations": [
    {"requirement_id": "BESS-01", "components": ["energyManagementController"], "rationale": "The controller determines when PV surplus exists and sets the charge set-point so surplus is stored rather than exported; the inverter executes the set-point."},
    {"requirement_id": "BESS-02", "components": ["energyManagementController"], "rationale": "The controller detects PV deficit from meter readings and commands battery discharge to cover household consumption."},
    {"requirement_id": "BESS-03", "components": ["hybridInverter"], "rationale": "The inverter forms the island AC supply that powers the essential-loads circuit during a grid outage."},
    {"requirement_id": "BESS-04", "components": ["ownerMonitoringApp"], "rationale": "The app presents state of charge and energy flows received from the controller."},
    {"requirement_id": "BESS-05", "components": ["batteryPack"], "rationale": "Usable capacity is a property of the battery pack's cell configuration."},
    {"requirement_id": "BESS-06", "components": ["backupPowerSwitch"], "rationale": "The transfer switch is the element whose operating time determines switch-over to backup mode."},
    {"requirement_id": "BESS-07", "components": ["batteryManagementSystem"], "rationale": "The BMS monitors cell temperature and opens the contactor when the 60 °C limit is exceeded."},
    {"requirement_id": "BESS-08", "components": ["batteryPack"], "rationale": "Cycle life and capacity retention are determined by the cell chemistry and pack design."},
    {"requirement_id": "BESS-09", "components": ["gridInterfaceUnit"], "rationale": "The grid interface unit is the grid connection point and carries the protection and grid-code functions of VDE-AR-N 4105."}
  ],
  "verifications": [
    {"name": "pvSurplusChargingTest", "requirement_ids": ["BESS-01"], "method": "test", "description": "Hardware-in-the-loop test with simulated PV surplus and grid export measurement; confirm surplus is directed to the battery and export is reduced accordingly."},
    {"name": "pvDeficitDischargeTest", "requirement_ids": ["BESS-02"], "method": "test", "description": "Simulated PV deficit at constant household load; confirm battery discharge covers the consumption shortfall."},
    {"name": "backupOperationTest", "requirement_ids": ["BESS-03"], "method": "demonstration", "description": "Simulated grid outage on the test installation; confirm the essential-loads circuit is energised from the battery for the specified duration."},
    {"name": "appDataInspection", "requirement_ids": ["BESS-04"], "method": "demonstration", "description": "Operate the system and confirm state of charge and energy flows are displayed correctly in the app."},
    {"name": "usableCapacityTest", "requirement_ids": ["BESS-05"], "method": "test", "description": "Full charge-discharge cycle at rated conditions measuring usable energy; confirm at least 10 kWh."},
    {"name": "switchOverTimingTest", "requirement_ids": ["BESS-06"], "method": "test", "description": "Measure time from grid loss to backup-mode output on the essential-loads circuit with a high-resolution recorder; confirm less than 20 ms."},
    {"name": "overTemperatureDisconnectTest", "requirement_ids": ["BESS-07"], "method": "test", "description": "Inject a simulated cell temperature above 60 °C and confirm the BMS opens the battery contactor."},
    {"name": "cycleLifeAnalysis", "requirement_ids": ["BESS-08"], "method": "analysis", "description": "Accelerated cycle-ageing test data extrapolated to 6,000 full cycles, combined with cell datasheet evidence, to confirm at least 70 % capacity retention."},
    {"name": "vdeComplianceInspection", "requirement_ids": ["BESS-09"], "method": "inspection", "description": "Review of the grid interface unit against VDE-AR-N 4105 requirements and certification documentation."}
  ],
  "assumptions": [
    "Battery chemistry is not specified; a lithium-based chemistry is assumed for the 6,000-cycle and 70 % retention targets.",
    "BESS-08 is interpreted as end-of-life capacity retention after 6,000 full cycles, verified by analysis supported by accelerated testing.",
    "A full cycle is taken as one full discharge equivalent to the usable capacity.",
    "The hybrid inverter is assumed to be DC-coupled to the battery and to the PV array, with the PV array connected through the inverter's DC input.",
    "Single-phase AC connection is assumed for the essential-loads circuit and the grid connection; three-phase operation is not addressed by the requirements.",
    "The BMS controls a battery contactor; the contactor is assumed to be part of the battery pack assembly and to be opened on over-temperature without relying on the controller.",
    "The backup power switch is assumed to be a separate transfer element between the grid interface and the essential-loads circuit, so that switch-over time is measured at this element.",
    "The energy management controller is assumed to receive grid exchange and PV metering from the grid interface unit, which provides the meter.",
    "Grid outage detection is assumed to be performed by the grid interface unit or the inverter as part of the anti-islanding function required by VDE-AR-N 4105.",
    "Owner app connectivity is assumed to be routed through the energy management controller; any cloud relay is outside the system boundary.",
    "Essential-loads circuit capacity and backup duration are not specified and are not allocated to a requirement."
  ]
}
```