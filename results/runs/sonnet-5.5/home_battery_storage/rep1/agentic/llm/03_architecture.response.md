```json
{
  "system_name": "HomeBatteryEnergyStorageSystem",
  "description": "A residential battery energy storage system (BESS) coupled to a household PV installation and the public grid. A battery pack with its battery management system (BMS) stores PV surplus and releases it to household loads. A bidirectional hybrid inverter converts between the DC (PV, battery) and AC sides. A transfer switch isolates the house from the grid during an outage and feeds the essential-loads circuit from the inverter. An energy meter measures the grid exchange, and an energy management controller decides when to charge or discharge and aggregates data. An owner app shows state of charge and energy flows.",
  "boundary": [
    "Inside: BatteryPack, BatteryManagementSystem, HybridInverter, BackupTransferSwitch, GridEnergyMeter, EnergyManagementController, OwnerApp.",
    "Outside (external): PvArray, PublicGrid, EssentialLoadsCircuit, HouseholdLoads (non-essential), Owner (human user).",
    "The grid, PV generator and household wiring are treated as external. Their interfaces to the system are the ports listed in the connections."
  ],
  "components": [
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Battery cells, modules and the battery disconnect contactor. Provides the energy storage and cycle life.",
      "parent": null,
      "ports": [
        {"name": "dcPort", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "sensePort", "port_type": "BatteryControlPort", "direction": "inout", "items": ["CellMeasurement", "ContactorCommand"]}
      ],
      "attributes": [
        {"name": "usableCapacity", "type": "Real", "value": 10, "unit": "kWh", "source_requirement": "BESS-05"},
        {"name": "minCapacityRetention", "type": "Real", "value": 70, "unit": "%", "source_requirement": "BESS-08"},
        {"name": "retentionCycleCount", "type": "Integer", "value": 6000, "unit": "cycles", "source_requirement": "BESS-08"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryManagementSystem",
      "usage_name": "bms",
      "description": "Monitors cell voltages and temperatures, estimates state of charge, and opens the battery contactor if any cell temperature exceeds the limit.",
      "parent": null,
      "ports": [
        {"name": "batteryPort", "port_type": "BatteryControlPort", "direction": "inout", "items": ["CellMeasurement", "ContactorCommand"]},
        {"name": "statusOut", "port_type": "DataPort", "direction": "out", "items": ["BatteryStatus"]}
      ],
      "attributes": [
        {"name": "cellTemperatureLimit", "type": "Real", "value": 60, "unit": "°C", "source_requirement": "BESS-07"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HybridInverter",
      "usage_name": "hybridInverter",
      "description": "Bidirectional power conversion between the PV input, the battery DC bus and the AC side. Charges the battery from PV surplus, discharges it to the loads, and forms the backup AC supply in island mode. Provides the grid-code-compliant grid interface.",
      "parent": null,
      "ports": [
        {"name": "pvIn", "port_type": "DcPowerPort", "direction": "in", "items": ["DcPower"]},
        {"name": "batteryDc", "port_type": "DcPowerPort", "direction": "inout", "items": ["DcPower"]},
        {"name": "acPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "controlIn", "port_type": "DataPort", "direction": "in", "items": ["PowerSetpoint", "ModeCommand"]},
        {"name": "statusOut", "port_type": "DataPort", "direction": "out", "items": ["InverterStatus"]}
      ],
      "attributes": [
        {"name": "gridCodeStandard", "type": "String", "value": "VDE-AR-N 4105", "unit": null, "source_requirement": "BESS-09"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BackupTransferSwitch",
      "usage_name": "transferSwitch",
      "description": "Detects grid loss, disconnects the house from the grid and connects the inverter output to the essential-loads circuit. Reconnects to the grid when it is restored.",
      "parent": null,
      "ports": [
        {"name": "gridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "inverterPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]},
        {"name": "essentialPort", "port_type": "AcPowerPort", "direction": "out", "items": ["AcPower"]},
        {"name": "housePort", "port_type": "AcPowerPort", "direction": "out", "items": ["AcPower"]},
        {"name": "statusOut", "port_type": "DataPort", "direction": "out", "items": ["SwitchStatus"]}
      ],
      "attributes": [
        {"name": "maxSwitchOverTime", "type": "DurationValue", "value": 20, "unit": "ms", "source_requirement": "BESS-06"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "GridEnergyMeter",
      "usage_name": "energyMeter",
      "description": "Measures power exchanged with the grid at the connection point, which gives the PV surplus and household consumption.",
      "parent": null,
      "ports": [
        {"name": "measurementOut", "port_type": "DataPort", "direction": "out", "items": ["PowerMeasurement"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EnergyManagementController",
      "usage_name": "energyManager",
      "description": "Decides charge and discharge setpoints from the meter and battery status. Sends mode commands to the inverter and aggregates SoC and energy-flow data for the app.",
      "parent": null,
      "ports": [
        {"name": "meterIn", "port_type": "DataPort", "direction": "in", "items": ["PowerMeasurement"]},
        {"name": "batteryStatusIn", "port_type": "DataPort", "direction": "in", "items": ["BatteryStatus"]},
        {"name": "inverterStatusIn", "port_type": "DataPort", "direction": "in", "items": ["InverterStatus"]},
        {"name": "switchStatusIn", "port_type": "DataPort", "direction": "in", "items": ["SwitchStatus"]},
        {"name": "inverterControlOut", "port_type": "DataPort", "direction": "out", "items": ["PowerSetpoint", "ModeCommand"]},
        {"name": "appOut", "port_type": "DataPort", "direction": "out", "items": ["EnergyFlowData"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "OwnerApp",
      "usage_name": "ownerApp",
      "description": "Mobile application that displays the battery state of charge and the energy flows.",
      "parent": null,
      "ports": [
        {"name": "dataIn", "port_type": "DataPort", "direction": "in", "items": ["EnergyFlowData"]},
        {"name": "userDisplay", "port_type": "UserInterfacePort", "direction": "out", "items": ["DisplayInformation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PvArray",
      "usage_name": "pvArray",
      "description": "Existing photovoltaic generator (external).",
      "parent": null,
      "ports": [
        {"name": "dcOut", "port_type": "DcPowerPort", "direction": "out", "items": ["DcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PublicGrid",
      "usage_name": "publicGrid",
      "description": "Public low-voltage distribution grid (external).",
      "parent": null,
      "ports": [
        {"name": "gridPort", "port_type": "AcPowerPort", "direction": "inout", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "EssentialLoadsCircuit",
      "usage_name": "essentialLoads",
      "description": "Circuit of critical loads that stay supplied during a grid outage (external).",
      "parent": null,
      "ports": [
        {"name": "supplyIn", "port_type": "AcPowerPort", "direction": "in", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "HouseholdLoads",
      "usage_name": "householdLoads",
      "description": "Non-essential household consumers (external). They are supplied only while the grid is available.",
      "parent": null,
      "ports": [
        {"name": "supplyIn", "port_type": "AcPowerPort", "direction": "in", "items": ["AcPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Owner",
      "usage_name": "owner",
      "description": "Household owner who uses the app (external actor).",
      "parent": null,
      "ports": [
        {"name": "userInput", "port_type": "UserInterfacePort", "direction": "in", "items": ["DisplayInformation"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": ["DcPowerPort", "AcPowerPort", "DataPort", "BatteryControlPort", "UserInterfacePort"],
  "interfaces": ["DcPowerInterface", "AcPowerInterface", "DataInterface", "BatteryControlInterface", "UserInterface"],
  "connections": [
    {"name": "pvToInverter", "source": "pvArray.dcOut", "target": "hybridInverter.pvIn", "interface": "DcPowerInterface", "description": "PV DC power into the hybrid inverter."},
    {"name": "inverterToBattery", "source": "hybridInverter.batteryDc", "target": "batteryPack.dcPort", "interface": "DcPowerInterface", "description": "Bidirectional DC link for charging and discharging the battery."},
    {"name": "inverterToSwitch", "source": "hybridInverter.acPort", "target": "transferSwitch.inverterPort", "interface": "AcPowerInterface", "description": "Inverter AC output and input to the transfer switch."},
    {"name": "switchToGrid", "source": "transferSwitch.gridPort", "target": "publicGrid.gridPort", "interface": "AcPowerInterface", "description": "Grid connection point, which must comply with VDE-AR-N 4105."},
    {"name": "switchToEssentialLoads", "source": "transferSwitch.essentialPort", "target": "essentialLoads.supplyIn", "interface": "AcPowerInterface", "description": "Supply of the essential-loads circuit, including backup power during an outage."},
    {"name": "switchToHouseholdLoads", "source": "transferSwitch.housePort", "target": "householdLoads.supplyIn", "interface": "AcPowerInterface", "description": "Supply of non-essential loads while the grid is available."},
    {"name": "bmsToBattery", "source": "bms.batteryPort", "target": "batteryPack.sensePort", "interface": "BatteryControlInterface", "description": "Cell measurements to the BMS and contactor commands to the battery."},
    {"name": "bmsToManager", "source": "bms.statusOut", "target": "energyManager.batteryStatusIn", "interface": "DataInterface", "description": "State of charge, temperature and fault status."},
    {"name": "meterToManager", "source": "energyMeter.measurementOut", "target": "energyManager.meterIn", "interface": "DataInterface", "description": "Grid import/export measurement."},
    {"name": "inverterStatusToManager", "source": "hybridInverter.statusOut", "target": "energyManager.inverterStatusIn", "interface": "DataInterface", "description": "Inverter power and status."},
    {"name": "switchStatusToManager", "source": "transferSwitch.statusOut", "target": "energyManager.switchStatusIn", "interface": "DataInterface", "description": "Grid/backup mode status."},
    {"name": "managerToInverter", "source": "energyManager.inverterControlOut", "target": "hybridInverter.controlIn", "interface": "DataInterface", "description": "Charge/discharge setpoints and mode commands."},
    {"name": "managerToApp", "source": "energyManager.appOut", "target": "ownerApp.dataIn", "interface": "DataInterface", "description": "State of charge and energy-flow data."},
    {"name": "appToOwner", "source": "ownerApp.userDisplay", "target": "owner.userInput", "interface": "UserInterface", "description": "Display of state of charge and energy flows to the owner."}
  ],
  "allocations": [
    {"requirement_id": "BESS-01", "components": ["energyManager", "hybridInverter"], "rationale": "The controller detects PV surplus from the meter and commands charging. The inverter performs the charging power conversion."},
    {"requirement_id": "BESS-02", "components": ["energyManager", "hybridInverter"], "rationale": "The controller detects PV shortfall and commands discharge. The inverter delivers battery power to the loads."},
    {"requirement_id": "BESS-03", "components": ["transferSwitch", "hybridInverter"], "rationale": "The switch isolates the grid and routes the supply to the essential loads. The inverter forms the AC island from battery energy."},
    {"requirement_id": "BESS-04", "components": ["energyManager", "ownerApp"], "rationale": "The controller aggregates SoC and flow data. The app presents it to the owner."},
    {"requirement_id": "BESS-05", "components": ["batteryPack"], "rationale": "Usable capacity is a physical property of the battery pack."},
    {"requirement_id": "BESS-06", "components": ["transferSwitch", "hybridInverter"], "rationale": "The switch performs the transfer. The inverter must pick up the load within the time budget."},
    {"requirement_id": "BESS-07", "components": ["bms"], "rationale": "The BMS monitors cell temperature and commands the battery disconnect."},
    {"requirement_id": "BESS-08", "components": ["batteryPack"], "rationale": "Cycle life and capacity retention depend on the cell technology and pack design."},
    {"requirement_id": "BESS-09", "components": ["hybridInverter"], "rationale": "The inverter is the generating unit that connects to the grid, so it provides the VDE-AR-N 4105 behaviour."}
  ],
  "verifications": [
    {"name": "feedInSurplusChargeTest", "requirement_ids": ["BESS-01"], "method": "test", "description": "Create PV production above household load and verify that the surplus charges the battery instead of being exported."},
    {"name": "dischargeCoverageTest", "requirement_ids": ["BESS-02"], "method": "test", "description": "Reduce PV below household load and verify that the battery supplies the shortfall."},
    {"name": "gridOutageBackupTest", "requirement_ids": ["BESS-03"], "method": "demonstration", "description": "Open the grid supply and verify that the essential-loads circuit stays powered from the battery."},
    {"name": "appDisplayDemonstration", "requirement_ids": ["BESS-04"], "method": "demonstration", "description": "Verify that the app shows state of charge and energy flows consistent with measured values."},
    {"name": "usableCapacityTest", "requirement_ids": ["BESS-05"], "method": "test", "description": "Perform a full discharge at the rated power and measure the usable energy, which must be at least 10 kWh."},
    {"name": "switchOverTimeTest", "requirement_ids": ["BESS-06"], "method": "test", "description": "Measure the load-voltage interruption time on grid loss over repeated trials. It must be under 20 ms."},
    {"name": "overTemperatureDisconnectTest", "requirement_ids": ["BESS-07"], "method": "test", "description": "Inject simulated cell temperatures above 60 °C into the BMS and verify that the contactor opens."},
    {"name": "cycleLifeAnalysis", "requirement_ids": ["BESS-08"], "method": "analysis", "description": "Use cell cycle-life test data and an ageing model to show at least 70 % retention after 6,000 full cycles."},
    {"name": "gridCodeComplianceTest", "requirement_ids": ["BESS-09"], "method": "test", "description": "Obtain a VDE-AR-N 4105 conformity test report and certificate for the grid connection."}
  ],
  "assumptions": [
    "The system is a single-phase or three-phase AC-coupled-through-hybrid-inverter residential installation. The PV array connects to the DC input of the hybrid inverter.",
    "PV surplus and shortfall are detected with a grid-side energy meter, so no separate PV or load meters are modelled.",
    "The BMS contactor is part of the BatteryPack. The BMS commands it.",
    "The transfer switch detects grid loss and switches autonomously. The energy manager only monitors it, so the 20 ms budget does not depend on a data link.",
    "The inverter is able to form a stable grid in island mode (grid-forming) and ride through the transfer within the 20 ms budget.",
    "Non-essential household loads are shed during an outage. Only the essential-loads circuit is backed up.",
    "The app receives data from the energy manager over an unspecified link (local network or cloud). No cloud or gateway component is modelled because no requirement needs one.",
    "BESS-09 is allocated to the inverter, because the inverter is the generating unit. Grid-side protection (NA protection) is assumed to be integrated into the inverter and the transfer switch.",
    "Battery capacity is specified as usable capacity at beginning of life. 'Full cycle' is assumed to mean one 100 % depth-of-discharge cycle under rated conditions.",
    "The disconnect threshold for BESS-07 is evaluated per cell. The battery stays disconnected until it is reset after the fault clears."
  ]
}
```