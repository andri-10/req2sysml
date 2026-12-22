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
  "id": "BESS-01",
  "original_text": "The system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
  "normalized_text": "The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-02",
  "original_text": "The system shall discharge the battery to cover household consumption when PV production is insufficient.",
  "normalized_text": "The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-03",
  "original_text": "During a grid outage the system shall supply backup power to the essential-loads circuit.",
  "normalized_text": "During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-04",
  "original_text": "The owner shall be able to view state of charge and energy flows in the app.",
  "normalized_text": "The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "BESS-05",
  "original_text": "The usable battery capacity shall be at least 10 kWh.",
  "normalized_text": "The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh.",
  "type": "non-functional",
  "subtype": "other",
  "constraints": [
   {
    "parameter": "usable battery capacity",
    "operator": ">=",
    "value": "10",
    "unit": "kWh",
    "source_quote": "The usable battery capacity shall be at least 10 kWh.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-06",
  "original_text": "Switch-over to backup mode shall take less than 20 ms.",
  "normalized_text": "The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "switch-over time to backup mode",
    "operator": "<",
    "value": "20",
    "unit": "ms",
    "source_quote": "Switch-over to backup mode shall take less than 20 ms.",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "BESS-07",
  "original_text": "The BMS shall disconnect the battery if any cell temperature exceeds 60 \u00b0C.",
  "normalized_text": "The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 \u00b0C.",
  "type": "non-functional",
  "subtype": "safety",
  "constraints": [
   {
    "parameter": "cell temperature",
    "operator": ">",
    "value": "60",
    "unit": "\u00b0C",
    "source_quote": "if any cell temperature exceeds 60 \u00b0C",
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
    "source_quote": "retain at least 70 % of its capacity after 6,000 full cycles",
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
  "normalized_text": "The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105.",
  "type": "non-functional",
  "subtype": "compliance",
  "constraints": []
 }
]

## Proposed architecture (JSON)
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
     "name": "telemetryPort",
     "port_type": "BatteryTelemetryPort",
     "direction": "inout",
     "items": [
      "CellTelemetry"
     ]
    },
    {
     "name": "contactorPort",
     "port_type": "ContactorControlPort",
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
     "value": "10",
     "unit": "kWh",
     "source_requirement": "BESS-05"
    },
    {
     "name": "cycleLifeTarget",
     "type": "Integer",
     "value": "6000",
     "unit": "cycles",
     "source_requirement": "BESS-08"
    },
    {
     "name": "minCapacityRetention",
     "type": "Real",
     "value": "70",
     "unit": "%",
     "source_requirement": "BESS-08"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryManagementSystem",
   "usage_name": "batteryManagementSystem",
   "description": "Monitors cell temperatures and voltages and opens the battery contactor when any cell temperature exceeds 60 °C.",
   "ports": [
    {
     "name": "packPort",
     "port_type": "BatteryTelemetryPort",
     "direction": "inout",
     "items": [
      "CellTelemetry"
     ]
    },
    {
     "name": "contactorPort",
     "port_type": "ContactorControlPort",
     "direction": "out",
     "items": [
      "ContactorCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "cellTempDisconnectLimit",
     "type": "Real",
     "value": "60",
     "unit": "°C",
     "source_requirement": "BESS-07"
    }
   ],
   "external": false
  },
  {
   "name": "HybridInverter",
   "usage_name": "hybridInverter",
   "description": "Bidirectional DC/AC converter that charges and discharges the battery, feeds household loads from PV and battery, and forms a backup island supply for the essential-loads circuit.",
   "ports": [
    {
     "name": "pvPort",
     "port_type": "DcPowerPort",
     "direction": "in",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "dcPort",
     "port_type": "DcPowerPort",
     "direction": "inout",
     "items": [
      "DcPower"
     ]
    },
    {
     "name": "acGridPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "acLoadPort",
     "port_type": "AcPowerPort",
     "direction": "out",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "commandPort",
     "port_type": "InverterCommandPort",
     "direction": "in",
     "items": [
      "InverterCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EnergyManagementController",
   "usage_name": "energyManagementController",
   "description": "Reads PV, grid exchange and household meter values, computes charge and discharge set-points so that PV surplus charges the battery and deficits are covered from the battery, and publishes energy-flow and state-of-charge data to the app.",
   "ports": [
    {
     "name": "meterPort",
     "port_type": "MeterReadingPort",
     "direction": "in",
     "items": [
      "MeterReading"
     ]
    },
    {
     "name": "inverterCommandPort",
     "port_type": "InverterCommandPort",
     "direction": "out",
     "items": [
      "InverterCommand"
     ]
    },
    {
     "name": "appPort",
     "port_type": "AppLinkPort",
     "direction": "inout",
     "items": [
      "EnergyFlowData",
      "StateOfChargeData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BackupPowerSwitch",
   "usage_name": "backupPowerSwitch",
   "description": "Transfers the essential-loads circuit from the grid to the inverter island supply when a grid outage is detected, completing switch-over in less than 20 ms.",
   "ports": [
    {
     "name": "gridPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "inverterPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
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
    }
   ],
   "attributes": [
    {
     "name": "switchOverTimeLimit",
     "type": "DurationValue",
     "value": "20",
     "unit": "ms",
     "source_requirement": "BESS-06"
    }
   ],
   "external": false
  },
  {
   "name": "GridInterfaceUnit",
   "usage_name": "gridInterfaceUnit",
   "description": "Grid connection point and protection interface implementing the VDE-AR-N 4105 requirements for a generating/storage unit connected to the low-voltage network, including metering for the controller.",
   "ports": [
    {
     "name": "publicGridPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "inverterPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "switchPort",
     "port_type": "AcPowerPort",
     "direction": "inout",
     "items": [
      "AcPower"
     ]
    },
    {
     "name": "meterPort",
     "port_type": "MeterReadingPort",
     "direction": "out",
     "items": [
      "MeterReading"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "OwnerMonitoringApp",
   "usage_name": "ownerMonitoringApp",
   "description": "Mobile application presenting state of charge and energy flows to the owner.",
   "ports": [
    {
     "name": "appPort",
     "port_type": "AppLinkPort",
     "direction": "inout",
     "items": [
      "EnergyFlowData",
      "StateOfChargeData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PublicGrid",
   "usage_name": "publicGrid",
   "description": "External low-voltage AC distribution network.",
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
   "name": "PvArray",
   "usage_name": "pvArray",
   "description": "External photovoltaic generator supplying DC energy to the hybrid inverter.",
   "ports": [
    {
     "name": "pvPort",
     "port_type": "DcPowerPort",
     "direction": "out",
     "items": [
      "DcPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "EssentialLoadsCircuit",
   "usage_name": "essentialLoadsCircuit",
   "description": "External household circuit of essential loads that receives backup power during a grid outage.",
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
  {
   "name": "pvToInverter",
   "source": "pvArray.pvPort",
   "target": "hybridInverter.pvPort",
   "description": "DC energy from the PV array to the hybrid inverter."
  },
  {
   "name": "batteryDcLink",
   "source": "hybridInverter.dcPort",
   "target": "batteryPack.dcPort",
   "description": "Bidirectional DC energy flow for charging and discharging the battery."
  },
  {
   "name": "batteryTelemetry",
   "source": "batteryManagementSystem.packPort",
   "target": "batteryPack.telemetryPort",
   "description": "Cell temperature and voltage telemetry from the pack to the BMS."
  },
  {
   "name": "batteryContactorControl",
   "source": "batteryManagementSystem.contactorPort",
   "target": "batteryPack.contactorPort",
   "description": "Disconnect command from the BMS to the battery contactor."
  },
  {
   "name": "inverterCommand",
   "source": "energyManagementController.inverterCommandPort",
   "target": "hybridInverter.commandPort",
   "description": "Charge and discharge set-points from the controller to the inverter."
  },
  {
   "name": "gridMeterFeed",
   "source": "gridInterfaceUnit.meterPort",
   "target": "energyManagementController.meterPort",
   "description": "Grid exchange meter readings to the controller."
  },
  {
   "name": "gridAcConnection",
   "source": "publicGrid.gridPort",
   "target": "gridInterfaceUnit.publicGridPort",
   "description": "AC connection between the public grid and the grid interface unit."
  },
  {
   "name": "inverterToGrid",
   "source": "hybridInverter.acGridPort",
   "target": "gridInterfaceUnit.inverterPort",
   "description": "AC energy exchange between the inverter and the grid connection point."
  },
  {
   "name": "gridToBackupSwitch",
   "source": "gridInterfaceUnit.switchPort",
   "target": "backupPowerSwitch.gridPort",
   "description": "Grid supply to the backup power switch."
  },
  {
   "name": "inverterToBackupSwitch",
   "source": "hybridInverter.acLoadPort",
   "target": "backupPowerSwitch.inverterPort",
   "description": "Island supply from the inverter to the backup power switch."
  },
  {
   "name": "backupSwitchToEssentialLoads",
   "source": "backupPowerSwitch.essentialLoadsPort",
   "target": "essentialLoadsCircuit.supplyPort",
   "description": "Switched supply to the essential-loads circuit."
  },
  {
   "name": "controllerAppLink",
   "source": "energyManagementController.appPort",
   "target": "ownerMonitoringApp.appPort",
   "description": "Energy-flow and state-of-charge data from the controller to the owner app."
  }
 ],
 "allocations": [
  {
   "requirement_id": "BESS-01",
   "components": [
    "energyManagementController"
   ],
   "rationale": "The controller determines when PV surplus exists and sets the charge set-point so surplus is stored rather than exported; the inverter executes the set-point."
  },
  {
   "requirement_id": "BESS-02",
   "components": [
    "energyManagementController"
   ],
   "rationale": "The controller detects PV deficit from meter readings and commands battery discharge to cover household consumption."
  },
  {
   "requirement_id": "BESS-03",
   "components": [
    "hybridInverter"
   ],
   "rationale": "The inverter forms the island AC supply that powers the essential-loads circuit during a grid outage."
  },
  {
   "requirement_id": "BESS-04",
   "components": [
    "ownerMonitoringApp"
   ],
   "rationale": "The app presents state of charge and energy flows received from the controller."
  },
  {
   "requirement_id": "BESS-05",
   "components": [
    "batteryPack"
   ],
   "rationale": "Usable capacity is a property of the battery pack's cell configuration."
  },
  {
   "requirement_id": "BESS-06",
   "components": [
    "backupPowerSwitch"
   ],
   "rationale": "The transfer switch is the element whose operating time determines switch-over to backup mode."
  },
  {
   "requirement_id": "BESS-07",
   "components": [
    "batteryManagementSystem"
   ],
   "rationale": "The BMS monitors cell temperature and opens the contactor when the 60 °C limit is exceeded."
  },
  {
   "requirement_id": "BESS-08",
   "components": [
    "batteryPack"
   ],
   "rationale": "Cycle life and capacity retention are determined by the cell chemistry and pack design."
  },
  {
   "requirement_id": "BESS-09",
   "components": [
    "gridInterfaceUnit"
   ],
   "rationale": "The grid interface unit is the grid connection point and carries the protection and grid-code functions of VDE-AR-N 4105."
  }
 ],
 "verifications": [
  {
   "name": "pvSurplusChargingTest",
   "requirement_ids": [
    "BESS-01"
   ],
   "method": "test",
   "description": "Hardware-in-the-loop test with simulated PV surplus and grid export measurement; confirm surplus is directed to the battery and export is reduced accordingly."
  },
  {
   "name": "pvDeficitDischargeTest",
   "requirement_ids": [
    "BESS-02"
   ],
   "method": "test",
   "description": "Simulated PV deficit at constant household load; confirm battery discharge covers the consumption shortfall."
  },
  {
   "name": "backupOperationTest",
   "requirement_ids": [
    "BESS-03"
   ],
   "method": "demonstration",
   "description": "Simulated grid outage on the test installation; confirm the essential-loads circuit is energised from the battery for the specified duration."
  },
  {
   "name": "appDataInspection",
   "requirement_ids": [
    "BESS-04"
   ],
   "method": "demonstration",
   "description": "Operate the system and confirm state of charge and energy flows are displayed correctly in the app."
  },
  {
   "name": "usableCapacityTest",
   "requirement_ids": [
    "BESS-05"
   ],
   "method": "test",
   "description": "Full charge-discharge cycle at rated conditions measuring usable energy; confirm at least 10 kWh."
  },
  {
   "name": "switchOverTimingTest",
   "requirement_ids": [
    "BESS-06"
   ],
   "method": "test",
   "description": "Measure time from grid loss to backup-mode output on the essential-loads circuit with a high-resolution recorder; confirm less than 20 ms."
  },
  {
   "name": "overTemperatureDisconnectTest",
   "requirement_ids": [
    "BESS-07"
   ],
   "method": "test",
   "description": "Inject a simulated cell temperature above 60 °C and confirm the BMS opens the battery contactor."
  },
  {
   "name": "cycleLifeAnalysis",
   "requirement_ids": [
    "BESS-08"
   ],
   "method": "analysis",
   "description": "Accelerated cycle-ageing test data extrapolated to 6,000 full cycles, combined with cell datasheet evidence, to confirm at least 70 % capacity retention."
  },
  {
   "name": "vdeComplianceInspection",
   "requirement_ids": [
    "BESS-09"
   ],
   "method": "inspection",
   "description": "Review of the grid interface unit against VDE-AR-N 4105 requirements and certification documentation."
  }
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

