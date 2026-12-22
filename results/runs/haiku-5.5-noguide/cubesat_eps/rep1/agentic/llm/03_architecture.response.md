```json
{
  "system_name": "EpsSubsystem",
  "description": "The EpsSubsystem is the electrical power subsystem of the spacecraft. A maximum-power-point-tracking harvester draws power from the body-mounted solar arrays and charges a lithium-ion battery pack, which supplies eclipse operation. A bus regulator produces the regulated 3.3 V and 5 V buses and passes the unregulated battery bus through. A payload switch array gives each payload output an individually switchable, current-limited channel. A load-shed controller disconnects non-essential loads when battery voltage falls below 6.4 V, and a battery heater warms the pack below 0 °C. A housekeeping telemetry component reports bus voltages, bus currents and battery temperature to the OBC on request. The electronics assembly hosts the harvester, regulator, switch, load-shed and telemetry functions. The battery pack and heater sit outside that assembly. The solar arrays, OBC and payloads are external actors.",
  "boundary": [
    "Inside: mpptHarvester, batteryPack, batteryHeater, busRegulator, payloadSwitchArray, loadShedController, housekeepingTelemetry and the epsBoardAssembly that groups the electronics",
    "Outside: solar arrays (power source), OBC (telemetry requester and command source), payloads (power consumers)",
    "Outside: the ObcDataInterface protocol and the spacecraft structure, thermal environment and orbit"
  ],
  "components": [
    {
      "name": "EpsBoardAssembly",
      "usage_name": "epsBoardAssembly",
      "description": "Electronics assembly that groups the EPS boards. It carries the total mass budget for boards and battery, and the total ionising dose tolerance for the electronics.",
      "parent": null,
      "ports": [],
      "attributes": [
        {"name": "totalMassLimit", "type": "Real", "value": 350, "unit": "g", "source_requirement": "EPS-090"},
        {"name": "totalIonisingDoseTolerance", "type": "Real", "value": 10, "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "MpptHarvester",
      "usage_name": "mpptHarvester",
      "description": "Maximum-power-point-tracking converter that harvests power from the solar arrays and charges the battery pack.",
      "parent": "epsBoardAssembly",
      "ports": [
        {"name": "solarIn", "port_type": "SolarPowerPort", "direction": "in", "items": ["PowerFlow"]},
        {"name": "batteryOut", "port_type": "BatteryPowerPort", "direction": "out", "items": ["PowerFlow"]}
      ],
      "attributes": [
        {"name": "orbitAveragePowerEol", "type": "Real", "value": 6, "unit": "W", "source_requirement": "EPS-080"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Lithium-ion battery pack that stores energy for eclipse operation and reports its voltage and temperature.",
      "parent": null,
      "ports": [
        {"name": "chargeIn", "port_type": "BatteryPowerPort", "direction": "in", "items": ["PowerFlow"]},
        {"name": "powerOut", "port_type": "BatteryPowerPort", "direction": "out", "items": ["PowerFlow"]},
        {"name": "heatIn", "port_type": "ThermalPort", "direction": "in", "items": ["HeatFlow"]},
        {"name": "statusOut", "port_type": "StatusPort", "direction": "out", "items": ["BatteryStatus"]}
      ],
      "attributes": [
        {"name": "chemistry", "type": "String", "value": "lithium-ion", "unit": null, "source_requirement": "EPS-020"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryHeater",
      "usage_name": "batteryHeater",
      "description": "Heater that warms the battery pack when its temperature falls below 0 °C.",
      "parent": null,
      "ports": [
        {"name": "powerIn", "port_type": "BatteryPowerPort", "direction": "in", "items": ["PowerFlow"]},
        {"name": "heatOut", "port_type": "ThermalPort", "direction": "out", "items": ["HeatFlow"]}
      ],
      "attributes": [
        {"name": "heatOnTemperature", "type": "Real", "value": 0, "unit": "°C", "source_requirement": "EPS-070"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BusRegulator",
      "usage_name": "busRegulator",
      "description": "Produces the regulated 3.3 V and 5 V buses and passes the unregulated battery bus through. It also detects and recovers from single-event latch-up and reports bus status.",
      "parent": "epsBoardAssembly",
      "ports": [
        {"name": "batteryIn", "port_type": "BatteryPowerPort", "direction": "in", "items": ["PowerFlow"]},
        {"name": "regulated3v3Out", "port_type": "BusPowerPort", "direction": "out", "items": ["PowerFlow"]},
        {"name": "regulated5vOut", "port_type": "BusPowerPort", "direction": "out", "items": ["PowerFlow"]},
        {"name": "batteryBusOut", "port_type": "BatteryPowerPort", "direction": "out", "items": ["PowerFlow"]},
        {"name": "statusOut", "port_type": "StatusPort", "direction": "out", "items": ["BusStatus"]}
      ],
      "attributes": [
        {"name": "regulated3v3Voltage", "type": "Real", "value": 3.3, "unit": "V", "source_requirement": "EPS-030"},
        {"name": "regulated5vVoltage", "type": "Real", "value": 5, "unit": "V", "source_requirement": "EPS-030"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PayloadSwitchArray",
      "usage_name": "payloadSwitchArray",
      "description": "Provides each payload output with an individually switchable, current-limited channel.",
      "parent": "epsBoardAssembly",
      "ports": [
        {"name": "busIn", "port_type": "BusPowerPort", "direction": "in", "items": ["PowerFlow"]},
        {"name": "payloadOut", "port_type": "PayloadPowerPort", "direction": "out", "items": ["PowerFlow"]},
        {"name": "commandIn", "port_type": "SwitchControlPort", "direction": "in", "items": ["SwitchCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "LoadShedController",
      "usage_name": "loadShedController",
      "description": "Monitors battery voltage and commands the payload switch channels off when the voltage falls below 6.4 V.",
      "parent": "epsBoardAssembly",
      "ports": [
        {"name": "batteryStatusIn", "port_type": "StatusPort", "direction": "in", "items": ["BatteryStatus"]},
        {"name": "switchCmdOut", "port_type": "SwitchControlPort", "direction": "out", "items": ["SwitchCommand"]}
      ],
      "attributes": [
        {"name": "undervoltageThreshold", "type": "Real", "value": 6.4, "unit": "V", "source_requirement": "EPS-060"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "HousekeepingTelemetry",
      "usage_name": "housekeepingTelemetry",
      "description": "Collects bus voltages, bus currents and battery temperature and returns them to the OBC when requested.",
      "parent": "epsBoardAssembly",
      "ports": [
        {"name": "busStatusIn", "port_type": "StatusPort", "direction": "in", "items": ["BusStatus"]},
        {"name": "batteryStatusIn", "port_type": "StatusPort", "direction": "in", "items": ["BatteryStatus"]},
        {"name": "requestIn", "port_type": "CommandPort", "direction": "in", "items": ["TelemetryRequest"]},
        {"name": "telemetryOut", "port_type": "TelemetryPort", "direction": "out", "items": ["TelemetryFrame"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SolarArrays",
      "usage_name": "solarArrays",
      "description": "External body-mounted solar arrays supplying power to the harvester.",
      "parent": null,
      "ports": [
        {"name": "powerOut", "port_type": "SolarPowerPort", "direction": "out", "items": ["PowerFlow"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Obc",
      "usage_name": "obc",
      "description": "External on-board computer that requests telemetry and may command payload switch channels.",
      "parent": null,
      "ports": [
        {"name": "requestOut", "port_type": "CommandPort", "direction": "out", "items": ["TelemetryRequest"]},
        {"name": "telemetryIn", "port_type": "TelemetryPort", "direction": "in", "items": ["TelemetryFrame"]},
        {"name": "switchCmdOut", "port_type": "SwitchControlPort", "direction": "out", "items": ["SwitchCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Payloads",
      "usage_name": "payloads",
      "description": "External payloads consuming power through the switched channels.",
      "parent": null,
      "ports": [
        {"name": "powerIn", "port_type": "PayloadPowerPort", "direction": "in", "items": ["PowerFlow"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "SolarPowerPort",
    "BatteryPowerPort",
    "BusPowerPort",
    "PayloadPowerPort",
    "ThermalPort",
    "StatusPort",
    "SwitchControlPort",
    "CommandPort",
    "TelemetryPort"
  ],
  "interfaces": ["ObcDataInterface"],
  "connections": [
    {"name": "solarHarvest", "source": "solarArrays.powerOut", "target": "mpptHarvester.solarIn", "interface": null, "description": "Solar array power to the MPPT harvester (EPS-010)"},
    {"name": "batteryCharge", "source": "mpptHarvester.batteryOut", "target": "batteryPack.chargeIn", "interface": null, "description": "Harvested power charges the battery pack (EPS-010, EPS-020)"},
    {"name": "batteryToRegulator", "source": "batteryPack.powerOut", "target": "busRegulator.batteryIn", "interface": null, "description": "Battery supplies the regulator for eclipse operation (EPS-020, EPS-030)"},
    {"name": "regulated5vToSwitch", "source": "busRegulator.regulated5vOut", "target": "payloadSwitchArray.busIn", "interface": null, "description": "Regulated 5 V bus feeds the payload channels (EPS-030, EPS-040)"},
    {"name": "payloadFeed", "source": "payloadSwitchArray.payloadOut", "target": "payloads.powerIn", "interface": null, "description": "Switched, current-limited channels to payloads (EPS-040)"},
    {"name": "heaterPower", "source": "busRegulator.batteryBusOut", "target": "batteryHeater.powerIn", "interface": null, "description": "Unregulated battery bus powers the heater (EPS-030, EPS-070)"},
    {"name": "heatToBattery", "source": "batteryHeater.heatOut", "target": "batteryPack.heatIn", "interface": null, "description": "Heater warms the battery pack below 0 °C (EPS-070)"},
    {"name": "batteryStatusToLoadShed", "source": "batteryPack.statusOut", "target": "loadShedController.batteryStatusIn", "interface": null, "description": "Battery voltage monitored for undervoltage shedding (EPS-060)"},
    {"name": "loadShedCommand", "source": "loadShedController.switchCmdOut", "target": "payloadSwitchArray.commandIn", "interface": null, "description": "Load-shed controller switches off non-essential channels (EPS-040, EPS-060)"},
    {"name": "obcSwitchCommand", "source": "obc.switchCmdOut", "target": "payloadSwitchArray.commandIn", "interface": null, "description": "OBC commands individual payload channels on or off (EPS-040)"},
    {"name": "batteryStatusToTelemetry", "source": "batteryPack.statusOut", "target": "housekeepingTelemetry.batteryStatusIn", "interface": null, "description": "Battery voltage and temperature for telemetry (EPS-050)"},
    {"name": "busStatusToTelemetry", "source": "busRegulator.statusOut", "target": "housekeepingTelemetry.busStatusIn", "interface": null, "description": "Bus voltages and currents for telemetry (EPS-050)"},
    {"name": "telemetryRequest", "source": "obc.requestOut", "target": "housekeepingTelemetry.requestIn", "interface": "ObcDataInterface", "description": "OBC requests housekeeping data (EPS-050)"},
    {"name": "telemetryReport", "source": "housekeepingTelemetry.telemetryOut", "target": "obc.telemetryIn", "interface": "ObcDataInterface", "description": "EPS returns housekeeping telemetry to the OBC (EPS-050)"}
  ],
  "allocations": [
    {"requirement_id": "EPS-010", "components": ["mpptHarvester"], "rationale": "The MPPT converter performs power point tracking on the solar input."},
    {"requirement_id": "EPS-020", "components": ["batteryPack"], "rationale": "The lithium-ion pack stores energy for eclipse."},
    {"requirement_id": "EPS-030", "components": ["busRegulator"], "rationale": "The regulator produces the 3.3 V, 5 V and unregulated battery buses."},
    {"requirement_id": "EPS-040", "components": ["payloadSwitchArray"], "rationale": "Per-channel switches and current limiting sit in the payload switch array."},
    {"requirement_id": "EPS-050", "components": ["housekeepingTelemetry"], "rationale": "Telemetry collects and reports bus and battery data on request."},
    {"requirement_id": "EPS-060", "components": ["loadShedController"], "rationale": "The controller monitors battery voltage against the 6.4 V threshold and sheds loads."},
    {"requirement_id": "EPS-070", "components": ["batteryHeater"], "rationale": "The heater warms the pack when temperature falls below 0 °C."},
    {"requirement_id": "EPS-080", "components": ["mpptHarvester"], "rationale": "The orbit-average power is set by the solar harvesting chain, of which the harvester is the most specific realising component."},
    {"requirement_id": "EPS-090", "components": ["epsBoardAssembly", "batteryPack"], "rationale": "The mass budget is shared between the electronics assembly and the battery pack."},
    {"requirement_id": "EPS-100", "components": ["busRegulator"], "rationale": "Latch-up detection and power-cycling recovery act on the regulated rails."},
    {"requirement_id": "EPS-110", "components": ["epsBoardAssembly", "batteryPack"], "rationale": "Radiation tolerance applies to the electronics and to the battery cells."}
  ],
  "verifications": [
    {"name": "verifyMpptTracking", "requirement_ids": ["EPS-010"], "method": "test", "description": "Sweep the solar array simulator I-V curve and confirm the harvester operates at maximum power point."},
    {"name": "verifyEclipseStorage", "requirement_ids": ["EPS-020"], "method": "demonstration", "description": "Run a simulated eclipse discharge cycle on the battery pack and confirm energy supply to the bus."},
    {"name": "verifyBusRegulation", "requirement_ids": ["EPS-030"], "method": "test", "description": "Measure the 3.3 V and 5 V outputs across input range and load, and confirm the unregulated battery bus is present."},
    {"name": "verifyChannelSwitching", "requirement_ids": ["EPS-040"], "method": "test", "description": "Switch each channel on and off individually and confirm current limiting at the set limit."},
    {"name": "verifyHousekeepingReport", "requirement_ids": ["EPS-050"], "method": "test", "description": "Request telemetry from the OBC and compare the reported bus voltages, currents and battery temperature with reference measurements."},
    {"name": "verifyLoadShedding", "requirement_ids": ["EPS-060"], "method": "test", "description": "Lower the battery voltage in a test fixture and confirm non-essential loads switch off below 6.4 V."},
    {"name": "verifyBatteryHeating", "requirement_ids": ["EPS-070"], "method": "test", "description": "Cool the battery pack in a thermal chamber below 0 °C and confirm the heater activates."},
    {"name": "verifyOrbitAveragePower", "requirement_ids": ["EPS-080"], "method": "analysis", "description": "Compute end-of-life orbit-average power from array degradation and eclipse profile, and confirm at least 6 W."},
    {"name": "verifyMassBudget", "requirement_ids": ["EPS-090"], "method": "inspection", "description": "Weigh the EPS boards and battery pack and confirm the total does not exceed 350 g."},
    {"name": "verifyLatchUpRecovery", "requirement_ids": ["EPS-100"], "method": "test", "description": "Inject a latch-up event with a heavy-ion or pulsed-laser source and confirm automatic recovery."},
    {"name": "verifyTidTolerance", "requirement_ids": ["EPS-110"], "method": "test", "description": "Irradiate representative electronics and battery samples to 10 krad and confirm functional performance afterwards."}
  ],
  "assumptions": [
    "The 6.4 V threshold applies to battery pack terminal voltage.",
    "The non-essential load set is the payload channels; the essential set is not defined in the requirements.",
    "Current limit values per channel and the number of payload channels are not specified.",
    "Heater power is drawn from the unregulated battery bus.",
    "Latch-up recovery is implemented by monitoring and power-cycling the regulated rails in the bus regulator.",
    "The total ionising dose requirement applies to both the electronics and the battery pack.",
    "The 350 g mass limit covers the EPS boards and the battery pack together.",
    "The OBC may command payload channels in addition to the autonomous load-shed function; the OBC command path is not specified in the requirements.",
    "The ObcDataInterface protocol, data rates and message formats are not specified.",
    "The orbit-average power requirement is assessed at the harvester output, with eclipse losses included in the analysis.",
    "Solar arrays, OBC and payloads are treated as external actors outside the system boundary."
  ]
}
```