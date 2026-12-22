```json
{
  "system_name": "ElectricalPowerSystem",
  "description": "The EPS is a small-satellite power subsystem. A maximum power point tracking (MPPT) converter harvests power from the body-mounted solar arrays and charges a lithium-ion battery pack. A power regulation unit derives the regulated 3.3 V and 5 V buses and exposes the unregulated battery bus. A payload switch bank supplies each payload output through an individually switchable, current-limited channel. A thermostat-controlled heater keeps the battery above 0 °C. An EPS controller implements the housekeeping logic: telemetry to the OBC on request, load shedding below 6.4 V, battery heater control and latch-up recovery. The architecture has six internal components and three external actors, and every component is needed by at least one requirement.",
  "boundary": [
    "Inside: MPPT converter, battery pack with temperature sensing, battery heater, power regulation unit, payload switch bank, EPS controller (the EPS boards and battery)",
    "Outside (external): body-mounted solar arrays (the EPS only harvests their power), the On-Board Computer (OBC) as telemetry and command client, and the payload units that consume the switched outputs",
    "Outside: the structure, thermal environment and radiation environment, which are treated as conditions rather than modelled components"
  ],
  "components": [
    {
      "name": "SolarArrays",
      "usage_name": "solarArrays",
      "description": "External body-mounted solar arrays that deliver raw photovoltaic power to the EPS.",
      "parent": null,
      "ports": [
        {"name": "arrayOut", "port_type": "PowerPort", "direction": "out", "items": ["SolarPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "Obc",
      "usage_name": "obc",
      "description": "External on-board computer that requests EPS telemetry and may send commands.",
      "parent": null,
      "ports": [
        {"name": "epsLink", "port_type": "DataPort", "direction": "inout", "items": ["TelemetryRequest", "EpsTelemetry"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "PayloadUnit",
      "usage_name": "payloadUnits",
      "description": "External payload loads, each fed by one switched EPS output channel.",
      "parent": null,
      "ports": [
        {"name": "powerIn", "port_type": "PowerPort", "direction": "in", "items": ["RegulatedPower", "BatteryPower"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": true
    },
    {
      "name": "MpptConverter",
      "usage_name": "mpptConverter",
      "description": "Power converter that tracks the maximum power point of the solar arrays and delivers the harvested power to the battery and bus.",
      "parent": null,
      "ports": [
        {"name": "arrayIn", "port_type": "PowerPort", "direction": "in", "items": ["SolarPower"]},
        {"name": "chargeOut", "port_type": "PowerPort", "direction": "out", "items": ["BatteryPower"]}
      ],
      "attributes": [
        {"name": "minOrbitAveragePowerEol", "type": "Real", "value": "6", "unit": "W", "source_requirement": "EPS-080"},
        {"name": "totalIonisingDoseTolerance", "type": "Real", "value": "10", "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Lithium-ion battery pack that stores energy for eclipse operation and provides the unregulated battery bus. It includes cell voltage and temperature sensing.",
      "parent": null,
      "ports": [
        {"name": "chargeIn", "port_type": "PowerPort", "direction": "in", "items": ["BatteryPower"]},
        {"name": "busOut", "port_type": "PowerPort", "direction": "out", "items": ["BatteryPower"]},
        {"name": "heaterPowerOut", "port_type": "PowerPort", "direction": "out", "items": ["BatteryPower"]},
        {"name": "heatIn", "port_type": "HeatPort", "direction": "in", "items": ["HeatFlow"]},
        {"name": "senseOut", "port_type": "SensePort", "direction": "out", "items": ["BatterySenseData"]}
      ],
      "attributes": [
        {"name": "epsTotalMassLimit", "type": "Real", "value": "350", "unit": "g", "source_requirement": "EPS-090"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryHeater",
      "usage_name": "batteryHeater",
      "description": "Resistive heater that warms the battery when commanded by the EPS controller.",
      "parent": null,
      "ports": [
        {"name": "powerIn", "port_type": "PowerPort", "direction": "in", "items": ["BatteryPower"]},
        {"name": "controlIn", "port_type": "ControlPort", "direction": "in", "items": ["HeaterCommand"]},
        {"name": "heatOut", "port_type": "HeatPort", "direction": "out", "items": ["HeatFlow"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerRegulationUnit",
      "usage_name": "powerRegulationUnit",
      "description": "Regulators that provide the regulated 3.3 V and 5 V buses and pass through the unregulated battery bus. It also senses bus voltages and currents.",
      "parent": null,
      "ports": [
        {"name": "batteryBusIn", "port_type": "PowerPort", "direction": "in", "items": ["BatteryPower"]},
        {"name": "busOut", "port_type": "PowerPort", "direction": "out", "items": ["RegulatedPower", "BatteryPower"]},
        {"name": "senseOut", "port_type": "SensePort", "direction": "out", "items": ["BusSenseData"]}
      ],
      "attributes": [
        {"name": "regulatedBus1Voltage", "type": "Real", "value": "3.3", "unit": "V", "source_requirement": "EPS-030"},
        {"name": "regulatedBus2Voltage", "type": "Real", "value": "5", "unit": "V", "source_requirement": "EPS-030"},
        {"name": "totalIonisingDoseTolerance", "type": "Real", "value": "10", "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PayloadSwitchBank",
      "usage_name": "payloadSwitchBank",
      "description": "One switchable, current-limited channel per payload output. It sheds non-essential channels on command and supports latch-up recovery by power-cycling channels.",
      "parent": null,
      "ports": [
        {"name": "powerIn", "port_type": "PowerPort", "direction": "in", "items": ["RegulatedPower", "BatteryPower"]},
        {"name": "payloadOut", "port_type": "PowerPort", "direction": "out", "items": ["RegulatedPower", "BatteryPower"]},
        {"name": "controlIn", "port_type": "ControlPort", "direction": "in", "items": ["ChannelCommand"]},
        {"name": "senseOut", "port_type": "SensePort", "direction": "out", "items": ["ChannelSenseData"]}
      ],
      "attributes": [
        {"name": "totalIonisingDoseTolerance", "type": "Real", "value": "10", "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EpsController",
      "usage_name": "epsController",
      "description": "Microcontroller board that collects measurements and serves telemetry to the OBC on request. It sheds non-essential loads when the battery voltage is below threshold, runs the battery heater thermostat, and detects and recovers from single-event latch-up using a watchdog and power cycling.",
      "parent": null,
      "ports": [
        {"name": "obcLink", "port_type": "DataPort", "direction": "inout", "items": ["TelemetryRequest", "EpsTelemetry"]},
        {"name": "batterySenseIn", "port_type": "SensePort", "direction": "in", "items": ["BatterySenseData"]},
        {"name": "busSenseIn", "port_type": "SensePort", "direction": "in", "items": ["BusSenseData"]},
        {"name": "channelSenseIn", "port_type": "SensePort", "direction": "in", "items": ["ChannelSenseData"]},
        {"name": "switchControlOut", "port_type": "ControlPort", "direction": "out", "items": ["ChannelCommand"]},
        {"name": "heaterControlOut", "port_type": "ControlPort", "direction": "out", "items": ["HeaterCommand"]}
      ],
      "attributes": [
        {"name": "loadSheddingVoltageThreshold", "type": "Real", "value": "6.4", "unit": "V", "source_requirement": "EPS-060"},
        {"name": "heaterOnTemperatureThreshold", "type": "Real", "value": "0", "unit": "°C", "source_requirement": "EPS-070"},
        {"name": "totalIonisingDoseTolerance", "type": "Real", "value": "10", "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": ["PowerPort", "DataPort", "ControlPort", "SensePort", "HeatPort"],
  "interfaces": ["PowerInterface", "DataInterface", "ControlInterface", "SenseInterface", "HeatInterface"],
  "connections": [
    {"name": "arrayToMppt", "source": "solarArrays.arrayOut", "target": "mpptConverter.arrayIn", "interface": "PowerInterface", "description": "Raw solar power into the MPPT converter."},
    {"name": "mpptToBattery", "source": "mpptConverter.chargeOut", "target": "batteryPack.chargeIn", "interface": "PowerInterface", "description": "Harvested power charges the battery and feeds the battery bus."},
    {"name": "batteryToRegulation", "source": "batteryPack.busOut", "target": "powerRegulationUnit.batteryBusIn", "interface": "PowerInterface", "description": "Unregulated battery bus feeds the regulators."},
    {"name": "batteryToHeater", "source": "batteryPack.heaterPowerOut", "target": "batteryHeater.powerIn", "interface": "PowerInterface", "description": "Battery bus powers the heater."},
    {"name": "heaterToBattery", "source": "batteryHeater.heatOut", "target": "batteryPack.heatIn", "interface": "HeatInterface", "description": "Heater warms the battery."},
    {"name": "regulationToSwitchBank", "source": "powerRegulationUnit.busOut", "target": "payloadSwitchBank.powerIn", "interface": "PowerInterface", "description": "3.3 V, 5 V and battery buses feed the payload switch bank."},
    {"name": "switchBankToPayloads", "source": "payloadSwitchBank.payloadOut", "target": "payloadUnits.powerIn", "interface": "PowerInterface", "description": "Switched, current-limited power to each payload."},
    {"name": "batterySenseToController", "source": "batteryPack.senseOut", "target": "epsController.batterySenseIn", "interface": "SenseInterface", "description": "Battery voltage and temperature."},
    {"name": "busSenseToController", "source": "powerRegulationUnit.senseOut", "target": "epsController.busSenseIn", "interface": "SenseInterface", "description": "Bus voltages and currents."},
    {"name": "channelSenseToController", "source": "payloadSwitchBank.senseOut", "target": "epsController.channelSenseIn", "interface": "SenseInterface", "description": "Channel currents and latch-up or trip status."},
    {"name": "controllerToSwitchBank", "source": "epsController.switchControlOut", "target": "payloadSwitchBank.controlIn", "interface": "ControlInterface", "description": "Channel on/off, load shedding and power-cycle commands."},
    {"name": "controllerToHeater", "source": "epsController.heaterControlOut", "target": "batteryHeater.controlIn", "interface": "ControlInterface", "description": "Heater on/off command."},
    {"name": "controllerToObc", "source": "epsController.obcLink", "target": "obc.epsLink", "interface": "DataInterface", "description": "Telemetry requests and responses."}
  ],
  "allocations": [
    {"requirement_id": "EPS-010", "components": ["mpptConverter"], "rationale": "The MPPT converter harvests solar array power."},
    {"requirement_id": "EPS-020", "components": ["batteryPack"], "rationale": "The battery pack stores energy for eclipse."},
    {"requirement_id": "EPS-030", "components": ["powerRegulationUnit"], "rationale": "The regulators generate the 3.3 V and 5 V buses and expose the battery bus."},
    {"requirement_id": "EPS-040", "components": ["payloadSwitchBank"], "rationale": "The switch bank provides one switchable, current-limited channel per payload."},
    {"requirement_id": "EPS-050", "components": ["epsController"], "rationale": "The controller gathers measurements and answers OBC requests."},
    {"requirement_id": "EPS-060", "components": ["epsController", "payloadSwitchBank"], "rationale": "The controller decides to shed loads and the switch bank executes it."},
    {"requirement_id": "EPS-070", "components": ["epsController", "batteryHeater"], "rationale": "The controller runs the thermostat and the heater warms the battery."},
    {"requirement_id": "EPS-080", "components": ["mpptConverter", "batteryPack"], "rationale": "Orbit-average power depends on harvest efficiency and battery storage and charge/discharge efficiency."},
    {"requirement_id": "EPS-090", "components": ["mpptConverter", "batteryPack", "batteryHeater", "powerRegulationUnit", "payloadSwitchBank", "epsController"], "rationale": "The mass budget is shared by all EPS boards and the battery."},
    {"requirement_id": "EPS-100", "components": ["epsController", "payloadSwitchBank"], "rationale": "The controller detects latch-up and the switch bank channels isolate and power-cycle the affected load."},
    {"requirement_id": "EPS-110", "components": ["mpptConverter", "powerRegulationUnit", "payloadSwitchBank", "epsController"], "rationale": "These are the electronics boards that must tolerate the dose."}
  ],
  "verifications": [
    {"name": "verifyMpptHarvest", "requirement_ids": ["EPS-010"], "method": "test", "description": "Test the MPPT converter with a solar array simulator and check tracking of the maximum power point over varying I-V curves."},
    {"name": "verifyBatteryStorage", "requirement_ids": ["EPS-020"], "method": "test", "description": "Run charge/discharge cycles with an eclipse load profile and check that the battery supplies the load."},
    {"name": "verifyBusVoltages", "requirement_ids": ["EPS-030"], "method": "test", "description": "Measure the 3.3 V and 5 V bus regulation and the battery bus presence across load and input range."},
    {"name": "verifyPayloadChannels", "requirement_ids": ["EPS-040"], "method": "test", "description": "Switch each channel on and off individually and inject overload to check current limiting."},
    {"name": "verifyTelemetry", "requirement_ids": ["EPS-050"], "method": "test", "description": "Send telemetry requests from an OBC simulator and compare reported bus voltages, currents and battery temperature with reference measurements."},
    {"name": "verifyLoadShedding", "requirement_ids": ["EPS-060"], "method": "test", "description": "Ramp the battery simulator voltage below 6.4 V and check that non-essential channels switch off."},
    {"name": "verifyBatteryHeating", "requirement_ids": ["EPS-070"], "method": "test", "description": "Thermal-chamber test that the heater turns on below 0 °C."},
    {"name": "verifyOrbitAveragePower", "requirement_ids": ["EPS-080"], "method": "analysis", "description": "Orbit power budget with end-of-life array degradation, converter and battery efficiencies, and eclipse duration, showing at least 6 W orbit-average."},
    {"name": "verifyMass", "requirement_ids": ["EPS-090"], "method": "inspection", "description": "Weigh the flight boards and battery and check that the total is at most 350 g."},
    {"name": "verifyLatchupRecovery", "requirement_ids": ["EPS-100"], "method": "test", "description": "Inject an emulated latch-up current on a protected channel and check automatic detection and recovery without ground intervention."},
    {"name": "verifyRadiationTolerance", "requirement_ids": ["EPS-110"], "method": "analysis", "description": "Review component TID ratings and radiation test data, with design margin, against 10 krad."}
  ],
  "assumptions": [
    "The solar arrays, OBC and payloads are external to the EPS. The OBC-EPS link is modelled as a generic data port, and its physical protocol is not decided.",
    "Payload channels can be supplied from any of the three buses. The 3.3 V, 5 V and battery buses are carried on a single bus power port, and channel-to-bus assignment is not defined.",
    "The battery bus is the battery pack output, and the MPPT converter charges the battery directly. Whether this is a direct-energy-transfer or a regulated-bus topology is a detailed design choice.",
    "Battery temperature and voltage sensing are part of the battery pack. Bus voltage and current sensing are part of the regulation unit, and channel current sensing is part of the switch bank. All are read by the EPS controller.",
    "The load-shedding and heater thermostat logic run in the EPS controller. Which loads count as non-essential is configured in the controller and is not defined by the requirements.",
    "The heater is powered from the battery bus and is not itself shed. Heater hysteresis and the turn-off temperature are not specified.",
    "Latch-up recovery is realised by current sensing with power-cycling of channels in the switch bank plus a controller watchdog. Latch-up protection of the controller itself is assumed to be part of its design.",
    "The 350 g mass limit and the 10 krad dose are tracked at EPS level. The mass limit is carried as an attribute of the battery pack for convenience, and the dose tolerance is applied to the electronic boards only, not to the battery cells or heater.",
    "The 6 W orbit-average power is a system-level result and is allocated to the MPPT converter and battery pack as the main contributors. The array contribution is assumed to be provided by the external solar arrays.",
    "Orbit and eclipse profile, array size and end-of-life degradation are not given. They are inputs to the power-budget analysis.",
    "The 6.4 V battery threshold implies a 2-series lithium-ion pack (nominal about 7.4 V). This is assumed and is not stated.",
    "The controller responds to telemetry requests and may also accept commands from the OBC, such as channel switching. This is assumed because EPS-040 implies individually switchable channels but names no commander."
  ]
}
```