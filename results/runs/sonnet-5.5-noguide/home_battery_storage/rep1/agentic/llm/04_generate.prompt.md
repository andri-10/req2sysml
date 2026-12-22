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
  "id": "BESS-01",
  "original_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
  "normalized_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-02",
  "original_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
  "normalized_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-03",
  "original_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
  "normalized_text": "During a grid outage, the system shall supply backup power to the essential-loads circuit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-04",
  "original_text": "The owner shall be able to view state of charge and energy flows in the app.",
  "normalized_text": "The system shall allow the owner to view the state of charge and energy flows in the app.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-05",
  "original_text": "The usable battery capacity shall be at least 10 kWh.",
  "normalized_text": "The battery shall have a usable capacity of at least 10 kWh.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "usable battery capacity",
    "operator": ">=",
    "value": "10",
    "unit": "kWh",
    "source_quote": "at least 10 kWh",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-06",
  "original_text": "Switch-over to backup mode shall take less than 20 ms.",
  "normalized_text": "The system shall switch over to backup mode in less than 20 ms.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "switch-over time to backup mode",
    "operator": "<",
    "value": "20",
    "unit": "ms",
    "source_quote": "less than 20 ms",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-07",
  "original_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 \u00b0C.",
  "normalized_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 \u00b0C.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "cell temperature (disconnect threshold)",
    "operator": ">",
    "value": "60",
    "unit": "\u00b0C",
    "source_quote": "exceeds 60 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-08",
  "original_text": "The battery shall retain at least 70 % of its capacity after 6,000 full cycles.",
  "normalized_text": "The battery shall retain at least 70 % of its capacity after 6,000 full cycles.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": [
   {
    "parameter": "capacity retention",
    "operator": ">=",
    "value": "70",
    "unit": "%",
    "source_quote": "at least 70 %",
    "verified_in_source": true
   },
   {
    "parameter": "full cycles",
    "operator": "=",
    "value": "6,000",
    "unit": "cycles",
    "source_quote": "after 6,000 full cycles",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-09",
  "original_text": "Grid connection shall comply with VDE-AR-N 4105.",
  "normalized_text": "The system's grid connection shall comply with VDE-AR-N 4105.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "HomeBatteryEnergyStorageSystem",
 "description": "A residential battery energy storage system coupled to an existing PV installation and the public grid. A battery pack with an integrated BMS stores PV surplus and discharges it to household loads. A hybrid power conversion unit performs DC/AC conversion and grid-side power exchange. A backup transfer switch isolates the essential-loads circuit from the grid during an outage and supplies it from the battery. A grid protection unit provides the VDE-AR-N 4105 grid-connection function. An energy management controller decides charge/discharge/backup modes from measured flows, and a connectivity gateway exposes state of charge and energy flows to the owner's app.",
 "boundary": [
  "Inside: BatteryPack, BatteryManagementSystem, PowerConversionUnit, GridProtectionUnit, BackupTransferSwitch, EnergyMeter, EnergyManagementController, ConnectivityGateway.",
  "Outside (external): PvGenerator, PublicGrid, HouseholdLoads, EssentialLoadsCircuit, OwnerApp, Owner.",
  "The PV generator, its inverter/DC input, the household wiring and the mobile app software are outside; only their interfaces to the system are modelled."
 ],
 "components": [
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Electrochemical cells and the pack-level contactor; stores energy.",
   "ports": [
    {
     "name": "dcPort",
     "port_type": "DcPowerPort",
     "direction": "inout",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "sensePort",
     "port_type": "BatterySensePort",
     "direction": "out",
     "items": [
      "CellMeasurement"
     ]
    },
    {
     "name": "contactorCmdPort",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "ContactorCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "usableCapacity",
     "type": "Real",
     "value": ">= 10",
     "unit": "kWh",
     "source_requirement": "BESS-05"
    },
    {
     "name": "minCapacityRetention",
     "type": "Real",
     "value": ">= 70",
     "unit": "%",
     "source_requirement": "BESS-08"
    },
    {
     "name": "retentionCycleCount",
     "type": "Integer",
     "value": "6000",
     "unit": "cycles",
     "source_requirement": "BESS-08"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryManagementSystem",
   "usage_name": "bms",
   "description": "Monitors cell voltage and temperature, and opens the battery contactor on over-temperature; reports state of charge and limits.",
   "ports": [
    {
     "name": "sensePort",
     "port_type": "BatterySensePort",
     "direction": "in",
     "items": [
      "CellMeasurement"
     ]
    },
    {
     "name": "contactorCmdPort",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "ContactorCommand"
     ]
    },
    {
     "name": "statusPort",
     "port_type": "DataPort",
     "direction": "out",
     "items": [
      "BatteryStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "cellOverTemperatureThreshold",
     "type": "Real",
     "value": "60",
     "unit": "°C",
     "source_requirement": "BESS-07"
    }
   ],
   "external": false
  },
  {
   "name": "PowerConversionUnit",
   "usage_name": "powerConversionUnit",
   "description": "Bidirectional hybrid inverter/charger converting between battery DC, PV DC/AC and the AC household bus; follows power setpoints from the controller.",
   "ports": [
    {
     "name": "batteryDcPort",
     "port_type": "DcPowerPort",
     "direction": "inout",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "pvPort",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "acBusPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "setpointPort",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "PowerSetpoint"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "GridProtectionUnit",
   "usage_name": "gridProtectionUnit",
   "description": "Grid-interconnection protection and monitoring (voltage/frequency, anti-islanding) providing VDE-AR-N 4105 compliance; detects grid loss and signals the transfer switch.",
   "ports": [
    {
     "name": "gridSidePort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "houseSidePort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "gridStatePort",
     "port_type": "DataPort",
     "direction": "out",
     "items": [
      "GridState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "applicableGridCode",
     "type": "String",
     "value": "VDE-AR-N 4105",
     "source_requirement": "BESS-09"
    }
   ],
   "external": false
  },
  {
   "name": "BackupTransferSwitch",
   "usage_name": "backupTransferSwitch",
   "description": "Automatic changeover that disconnects the essential-loads circuit from the grid and connects it to the inverter backup output during an outage.",
   "ports": [
    {
     "name": "houseBusPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "backupSourcePort",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "essentialLoadsPort",
     "port_type": "AcPowerPort",
     "direction": "out",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "gridStatePort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "GridState"
     ]
    }
   ],
   "attributes": [
    {
     "name": "maxSwitchOverTime",
     "type": "DurationValue",
     "value": "< 20",
     "unit": "ms",
     "source_requirement": "BESS-06"
    }
   ],
   "external": false
  },
  {
   "name": "EnergyMeter",
   "usage_name": "energyMeter",
   "description": "Measures PV, grid, battery and household power flows at the connection point.",
   "ports": [
    {
     "name": "acMeasurePort",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "flowDataPort",
     "port_type": "DataPort",
     "direction": "out",
     "items": [
      "EnergyFlowData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EnergyManagementController",
   "usage_name": "energyController",
   "description": "Selects charge, discharge or backup operating mode: charges from PV surplus, discharges to cover deficit, and issues power setpoints within BMS limits.",
   "ports": [
    {
     "name": "flowDataPort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "EnergyFlowData"
     ]
    },
    {
     "name": "batteryStatusPort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "BatteryStatus"
     ]
    },
    {
     "name": "gridStatePort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "GridState"
     ]
    },
    {
     "name": "setpointPort",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "PowerSetpoint"
     ]
    },
    {
     "name": "telemetryPort",
     "port_type": "DataPort",
     "direction": "out",
     "items": [
      "Telemetry"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "ConnectivityGateway",
   "usage_name": "connectivityGateway",
   "description": "Provides the owner app with state of charge and energy-flow data.",
   "ports": [
    {
     "name": "telemetryPort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "Telemetry"
     ]
    },
    {
     "name": "appPort",
     "port_type": "DataPort",
     "direction": "out",
     "items": [
      "Telemetry"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PvGenerator",
   "usage_name": "pvGenerator",
   "description": "Existing PV installation (external).",
   "ports": [
    {
     "name": "outPort",
     "port_type": "AcPowerPort",
     "direction": "out",
     "items": [
      "AcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PublicGrid",
   "usage_name": "publicGrid",
   "description": "Public low-voltage distribution grid (external).",
   "ports": [
    {
     "name": "gridPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "HouseholdLoads",
   "usage_name": "householdLoads",
   "description": "Non-essential household consumers (external).",
   "ports": [
    {
     "name": "supplyPort",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "EssentialLoadsCircuit",
   "usage_name": "essentialLoads",
   "description": "Circuit of critical loads kept supplied during outages (external).",
   "ports": [
    {
     "name": "supplyPort",
     "port_type": "AcPowerPort",
     "direction": "in",
     "items": [
      "AcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "OwnerApp",
   "usage_name": "ownerApp",
   "description": "Owner's mobile/web application (external).",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "DataPort",
     "direction": "in",
     "items": [
      "Telemetry"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "DcPowerPort",
  "AcPowerPort",
  "DataPort",
  "ControlPort",
  "BatterySensePort"
 ],
 "interfaces": [
  "DcPowerInterface",
  "AcPowerInterface",
  "DataInterface",
  "ControlInterface"
 ],
 "connections": [
  {
   "name": "batteryToPcu",
   "source": "batteryPack.dcPort",
   "target": "powerConversionUnit.batteryDcPort",
   "interface": "DcPowerInterface",
   "description": "Battery DC power exchange."
  },
  {
   "name": "batteryToBms",
   "source": "batteryPack.sensePort",
   "target": "bms.sensePort",
   "interface": "DataInterface",
   "description": "Cell voltage and temperature measurements."
  },
  {
   "name": "bmsToContactor",
   "source": "bms.contactorCmdPort",
   "target": "batteryPack.contactorCmdPort",
   "interface": "ControlInterface",
   "description": "Disconnect command on over-temperature."
  },
  {
   "name": "pvToPcu",
   "source": "pvGenerator.outPort",
   "target": "powerConversionUnit.pvPort",
   "interface": "AcPowerInterface",
   "description": "PV power input."
  },
  {
   "name": "pcuToProtection",
   "source": "powerConversionUnit.acBusPort",
   "target": "gridProtectionUnit.houseSidePort",
   "interface": "AcPowerInterface",
   "description": "Inverter AC output to the grid-protected house bus."
  },
  {
   "name": "gridToProtection",
   "source": "publicGrid.gridPort",
   "target": "gridProtectionUnit.gridSidePort",
   "interface": "AcPowerInterface",
   "description": "Grid connection point."
  },
  {
   "name": "protectionToSwitch",
   "source": "gridProtectionUnit.houseSidePort",
   "target": "backupTransferSwitch.houseBusPort",
   "interface": "AcPowerInterface",
   "description": "House bus feeds the transfer switch."
  },
  {
   "name": "pcuBackupToSwitch",
   "source": "powerConversionUnit.acBusPort",
   "target": "backupTransferSwitch.backupSourcePort",
   "interface": "AcPowerInterface",
   "description": "Inverter backup output."
  },
  {
   "name": "switchToEssential",
   "source": "backupTransferSwitch.essentialLoadsPort",
   "target": "essentialLoads.supplyPort",
   "interface": "AcPowerInterface",
   "description": "Supply to essential loads."
  },
  {
   "name": "protectionToHousehold",
   "source": "gridProtectionUnit.houseSidePort",
   "target": "householdLoads.supplyPort",
   "interface": "AcPowerInterface",
   "description": "Supply to non-essential loads."
  },
  {
   "name": "protectionToMeter",
   "source": "gridProtectionUnit.houseSidePort",
   "target": "energyMeter.acMeasurePort",
   "interface": "AcPowerInterface",
   "description": "Metering tap."
  },
  {
   "name": "gridStateToSwitch",
   "source": "gridProtectionUnit.gridStatePort",
   "target": "backupTransferSwitch.gridStatePort",
   "interface": "DataInterface",
   "description": "Outage detection signal."
  },
  {
   "name": "gridStateToController",
   "source": "gridProtectionUnit.gridStatePort",
   "target": "energyController.gridStatePort",
   "interface": "DataInterface",
   "description": "Grid state for mode selection."
  },
  {
   "name": "meterToController",
   "source": "energyMeter.flowDataPort",
   "target": "energyController.flowDataPort",
   "interface": "DataInterface",
   "description": "Measured energy flows."
  },
  {
   "name": "bmsToController",
   "source": "bms.statusPort",
   "target": "energyController.batteryStatusPort",
   "interface": "DataInterface",
   "description": "State of charge and limits."
  },
  {
   "name": "controllerToPcu",
   "source": "energyController.setpointPort",
   "target": "powerConversionUnit.setpointPort",
   "interface": "ControlInterface",
   "description": "Charge/discharge setpoints."
  },
  {
   "name": "controllerToGateway",
   "source": "energyController.telemetryPort",
   "target": "connectivityGateway.telemetryPort",
   "interface": "DataInterface",
   "description": "SoC and energy-flow telemetry."
  },
  {
   "name": "gatewayToApp",
   "source": "connectivityGateway.appPort",
   "target": "ownerApp.dataPort",
   "interface": "DataInterface",
   "description": "Data delivery to the app."
  }
 ],
 "allocations": [
  {
   "requirement_id": "BESS-01",
   "components": [
    "energyController",
    "powerConversionUnit"
   ],
   "rationale": "Controller detects PV surplus and commands charging; the conversion unit executes it."
  },
  {
   "requirement_id": "BESS-02",
   "components": [
    "energyController",
    "powerConversionUnit"
   ],
   "rationale": "Controller detects deficit and commands discharge; the conversion unit executes it."
  },
  {
   "requirement_id": "BESS-03",
   "components": [
    "backupTransferSwitch",
    "powerConversionUnit"
   ],
   "rationale": "Switch isolates and reconnects the essential loads; the conversion unit forms the backup supply."
  },
  {
   "requirement_id": "BESS-04",
   "components": [
    "connectivityGateway"
   ],
   "rationale": "Gateway exposes SoC and flow telemetry to the app."
  },
  {
   "requirement_id": "BESS-05",
   "components": [
    "batteryPack"
   ],
   "rationale": "Capacity is a property of the battery pack."
  },
  {
   "requirement_id": "BESS-06",
   "components": [
    "backupTransferSwitch"
   ],
   "rationale": "Switch-over time is dominated by the transfer switch."
  },
  {
   "requirement_id": "BESS-07",
   "components": [
    "bms"
   ],
   "rationale": "BMS monitors cell temperature and commands disconnect."
  },
  {
   "requirement_id": "BESS-08",
   "components": [
    "batteryPack"
   ],
   "rationale": "Cycle life is a property of the cells/pack."
  },
  {
   "requirement_id": "BESS-09",
   "components": [
    "gridProtectionUnit"
   ],
   "rationale": "Grid protection unit realises the grid-code compliant connection."
  }
 ],
 "verifications": [
  {
   "name": "pvSurplusChargingTest",
   "requirement_ids": [
    "BESS-01"
   ],
   "method": "test",
   "description": "Simulate PV surplus and verify battery charging instead of export."
  },
  {
   "name": "deficitDischargeTest",
   "requirement_ids": [
    "BESS-02"
   ],
   "method": "test",
   "description": "Apply load above PV production and verify battery discharge covers the deficit."
  },
  {
   "name": "outageBackupTest",
   "requirement_ids": [
    "BESS-03",
    "BESS-06"
   ],
   "method": "test",
   "description": "Open the grid supply and verify essential loads stay powered; measure switch-over time is below 20 ms."
  },
  {
   "name": "appDisplayDemonstration",
   "requirement_ids": [
    "BESS-04"
   ],
   "method": "demonstration",
   "description": "Show SoC and energy flows in the app."
  },
  {
   "name": "capacityTest",
   "requirement_ids": [
    "BESS-05"
   ],
   "method": "test",
   "description": "Full discharge test to measure usable capacity of at least 10 kWh."
  },
  {
   "name": "overTemperatureDisconnectTest",
   "requirement_ids": [
    "BESS-07"
   ],
   "method": "test",
   "description": "Inject cell temperature above 60 °C and verify the battery is disconnected."
  },
  {
   "name": "cycleLifeAnalysis",
   "requirement_ids": [
    "BESS-08"
   ],
   "method": "analysis",
   "description": "Evaluate cell cycling data to show at least 70 % retention after 6,000 full cycles."
  },
  {
   "name": "gridCodeCompliance",
   "requirement_ids": [
    "BESS-09"
   ],
   "method": "test",
   "description": "Certified test per VDE-AR-N 4105 with a conformity certificate review."
  }
 ],
 "assumptions": [
  "The system is AC-coupled to an existing PV installation, and the PV inverter is outside the boundary.",
  "A single-phase vs. three-phase configuration is not specified and is left open.",
  "The essential-loads circuit is a separate, pre-wired circuit that the system can isolate from the household bus.",
  "The 20 ms switch-over is measured from grid loss to restored supply on the essential loads and is mainly achieved by the transfer switch with the inverter in a hot-standby state.",
  "The BMS disconnect is implemented via a pack contactor that opens when any cell temperature exceeds 60 °C, independent of the controller.",
  "The app is a third-party or separate product; only the gateway interface is in scope.",
  "Remote connectivity (cloud or local network) is not specified; the gateway abstracts it.",
  "Grid protection functions (anti-islanding, voltage/frequency monitoring) are assumed to be centralised in a separate protection unit rather than inside the inverter.",
  "Capacity retention is defined at the end of 6,000 full cycles under nominal conditions, which are not given in the requirements.",
  "Energy metering is performed at the house connection point.",
  "[consistency] component energyMeter satisfies no requirement (possibly unnecessary)"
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

