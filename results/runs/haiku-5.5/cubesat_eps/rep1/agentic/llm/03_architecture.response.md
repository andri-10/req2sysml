```json
{
  "system_name": "ElectricalPowerSystem",
  "description": "The ElectricalPowerSystem (EPS) harvests energy from body-mounted solar arrays using maximum power point tracking, stores it in a lithium-ion battery pack for eclipse operation, and distributes it to regulated 3.3 V and 5 V buses, an unregulated battery bus, and individually switchable, current-limited payload channels. An EPS controller reports bus voltages, currents and battery temperature to the onboard computer (OBC) on request and sheds non-essential loads when battery voltage falls below 6.4 V. A battery heater keeps the pack above 0 °C. The architecture is deliberately minimal: each requirement is realised by one primary component, with shared budgets (mass, radiation tolerance) applied across the electronics they constrain.",
  "boundary": [
    "Inside: MPPT converter, battery pack, battery heater, power conditioner (regulated bus converters), payload power switch, EPS controller",
    "Outside: body-mounted solar arrays (power source), onboard computer (telemetry and command consumer), payloads (loads), spacecraft structure and thermal environment"
  ],
  "components": [
    {
      "name": "BodyMountedSolarArrays",
      "usage_name": "bodyMountedSolarArrays",
      "description": "External solar generator mounted on the spacecraft body; supplies unregulated input power to the MPPT converter.",
      "parent": null,
      "ports": [
        {"name": "solarOut", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "OnboardComputer",
      "usage_name": "onboardComputer",
      "description": "External OBC that requests EPS telemetry and issues EPS commands.",
      "parent": null,
      "ports": [
        {"name": "obcLink", "port_type": "TelemetryPort", "direction": "inout", "items": ["TelemetryFrame", "ControlCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "MpptConverter",
      "usage_name": "mpptConverter",
      "description": "Maximum power point tracking converter that harvests solar array power and delivers it to the battery bus.",
      "parent": null,
      "ports": [
        {"name": "solarIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "harvestOut", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "orbitAveragePowerMin", "type": "Real", "value": 6, "unit": "W", "source_requirement": "EPS-080"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryPack",
      "usage_name": "batteryPack",
      "description": "Lithium-ion battery pack that stores harvested energy for eclipse operation and provides the unregulated battery bus; includes cell voltage and temperature sensing.",
      "parent": null,
      "ports": [
        {"name": "batteryBus", "port_type": "ElectricalPowerPort", "direction": "inout", "items": ["ElectricalPower"]},
        {"name": "cellMeasurementOut", "port_type": "MeasurementPort", "direction": "out", "items": ["Measurement"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "BatteryHeater",
      "usage_name": "batteryHeater",
      "description": "Heater element on the battery pack, powered from the battery bus and enabled autonomously when battery temperature is below 0 °C.",
      "parent": null,
      "ports": [
        {"name": "heaterPower", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "tempIn", "port_type": "MeasurementPort", "direction": "in", "items": ["Measurement"]}
      ],
      "attributes": [
        {"name": "heatEnableTemperature", "type": "Real", "value": 0, "unit": "°C", "source_requirement": "EPS-070"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PowerConditioner",
      "usage_name": "powerConditioner",
      "description": "DC/DC regulators producing the regulated 3.3 V and 5 V buses from the battery bus, with latch-up detection and automatic recovery.",
      "parent": null,
      "ports": [
        {"name": "batteryIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "regulated3v3Out", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]},
        {"name": "regulated5vOut", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]}
      ],
      "attributes": [
        {"name": "regulated3v3Voltage", "type": "Real", "value": 3.3, "unit": "V", "source_requirement": "EPS-030"},
        {"name": "regulated5vVoltage", "type": "Real", "value": 5, "unit": "V", "source_requirement": "EPS-030"},
        {"name": "totalIonisingDoseMin", "type": "Real", "value": 10, "unit": "krad", "source_requirement": "EPS-110"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "PayloadPowerSwitch",
      "usage_name": "payloadPowerSwitch",
      "description": "Per-channel solid-state switches with current limiting that route the unregulated, 3.3 V and 5 V buses to payload outputs under EPS controller command.",
      "parent": null,
      "ports": [
        {"name": "unregulatedIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "regulated3v3In", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "regulated5vIn", "port_type": "ElectricalPowerPort", "direction": "in", "items": ["ElectricalPower"]},
        {"name": "payloadOut", "port_type": "ElectricalPowerPort", "direction": "out", "items": ["ElectricalPower"]},
        {"name": "switchControl", "port_type": "ControlPort", "direction": "in", "items": ["ControlCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "EpsController",
      "usage_name": "epsController",
      "description": "Telemetry and command handler between the OBC and EPS hardware; samples bus and battery measurements, reports them on request, and sheds non-essential loads below 6.4 V battery voltage.",
      "parent": null,
      "ports": [
        {"name": "obcLink", "port_type": "TelemetryPort", "direction": "inout", "items": ["TelemetryFrame", "ControlCommand"]},
        {"name": "measurementIn", "port_type": "MeasurementPort", "direction": "in", "items": ["Measurement"]},
        {"name": "controlOut", "port_type": "ControlPort", "direction": "out", "items": ["ControlCommand"]}
      ],
      "attributes": [
        {"name": "undervoltageThreshold", "type": "Real", "value": 6.4, "unit": "V", "source_requirement": "EPS-060"},
        {"name": "totalMassLimit", "type": "Real", "value": 350, "unit": "g", "source_requirement": "EPS-090"}
      ],
      "multiplicity": null,
      "external": false
    }
  ],
  "port_types": ["ElectricalPowerPort", "TelemetryPort", "ControlPort", "MeasurementPort"],
  "interfaces": [],
  "connections": [
    {
      "name": "solarInput",
      "source": "bodyMountedSolarArrays.solarOut",
      "target": "mpptConverter.solarIn",
      "interface": null,
      "description": "Unregulated solar array power into the MPPT converter."
    },
    {
      "name": "harvestedPower",
      "source": "mpptConverter.harvestOut",
      "target": "batteryPack.batteryBus",
      "interface": null,
      "description": "Tracked solar power charges the battery pack and feeds the battery bus."
    },
    {
      "name": "batteryToConditioner",
      "source": "batteryPack.batteryBus",
      "target": "powerConditioner.batteryIn",
      "interface": null,
      "description": "Battery bus supplies the DC/DC regulators."
    },
    {
      "name": "batteryToSwitch",
      "source": "batteryPack.batteryBus",
      "target": "payloadPowerSwitch.unregulatedIn",
      "interface": null,
      "description": "Unregulated battery bus available to payload channels."
    },
    {
      "name": "regulated3v3ToSwitch",
      "source": "powerConditioner.regulated3v3Out",
      "target": "payloadPowerSwitch.regulated3v3In",
      "interface": null,
      "description": "Regulated 3.3 V bus available to payload channels."
    },
    {
      "name": "regulated5vToSwitch",
      "source": "powerConditioner.regulated5vOut",
      "target": "payloadPowerSwitch.regulated5vIn",
      "interface": null,
      "description": "Regulated 5 V bus available to payload channels."
    },
    {
      "name": "heaterSupply",
      "source": "batteryPack.batteryBus",
      "target": "batteryHeater.heaterPower",
      "interface": null,
      "description": "Battery bus powers the battery heater."
    },
    {
      "name": "cellMeasurementToHeater",
      "source": "batteryPack.cellMeasurementOut",
      "target": "batteryHeater.tempIn",
      "interface": null,
      "description": "Battery temperature sensed for autonomous heater control."
    },
    {
      "name": "cellMeasurementToController",
      "source": "batteryPack.cellMeasurementOut",
      "target": "epsController.measurementIn",
      "interface": null,
      "description": "Battery voltage and temperature measurements to the EPS controller."
    },
    {
      "name": "switchCommand",
      "source": "epsController.controlOut",
      "target": "payloadPowerSwitch.switchControl",
      "interface": null,
      "description": "Channel on/off commands and load shedding commands."
    },
    {
      "name": "obcTelemetryLink",
      "source": "onboardComputer.obcLink",
      "target": "epsController.obcLink",
      "interface": null,
      "description": "Telemetry requests and responses and EPS commands between OBC and EPS controller."
    }
  ],
  "allocations": [
    {
      "requirement_id": "EPS-010",
      "components": ["mpptConverter"],
      "rationale": "The MPPT converter performs maximum power point tracking on the solar array input."
    },
    {
      "requirement_id": "EPS-020",
      "components": ["batteryPack"],
      "rationale": "The lithium-ion battery pack stores energy for eclipse operation."
    },
    {
      "requirement_id": "EPS-030",
      "components": ["powerConditioner"],
      "rationale": "The power conditioner produces the regulated 3.3 V and 5 V buses; the unregulated bus is provided directly by the battery pack."
    },
    {
      "requirement_id": "EPS-040",
      "components": ["payloadPowerSwitch"],
      "rationale": "Individually switchable, current-limited channels are realised by the payload power switch."
    },
    {
      "requirement_id": "EPS-050",
      "components": ["epsController"],
      "rationale": "The EPS controller holds the telemetry interface to the OBC and reports on request."
    },
    {
      "requirement_id": "EPS-060",
      "components": ["epsController"],
      "rationale": "The controller monitors battery voltage and commands the payload switch to shed non-essential loads below 6.4 V."
    },
    {
      "requirement_id": "EPS-070",
      "components": ["batteryHeater"],
      "rationale": "The battery heater enables itself when battery temperature falls below 0 °C."
    },
    {
      "requirement_id": "EPS-080",
      "components": ["mpptConverter"],
      "rationale": "Orbit-average power is determined by the harvest chain capacity, which is the MPPT converter's responsibility; battery sizing is assumed to be verified by analysis."
    },
    {
      "requirement_id": "EPS-090",
      "components": ["batteryPack", "batteryHeater", "mpptConverter", "powerConditioner", "payloadPowerSwitch", "epsController"],
      "rationale": "The 350 g limit is a shared mass budget across all EPS boards and the battery, so it applies to every component within the boundary."
    },
    {
      "requirement_id": "EPS-100",
      "components": ["powerConditioner"],
      "rationale": "Latch-up is most likely in the regulator ICs; the power conditioner provides detection and automatic power-cycle recovery."
    },
    {
      "requirement_id": "EPS-110",
      "components": ["mpptConverter", "powerConditioner", "payloadPowerSwitch", "epsController"],
      "rationale": "The 10 krad TID tolerance is a shared environmental requirement applied to the electronic components; the battery pack and heater are assumed to be radiation-tolerant by material choice."
    }
  ],
  "verifications": [
    {
      "name": "mpptTrackingTest",
      "requirement_ids": ["EPS-010"],
      "method": "test",
      "description": "Apply simulated solar array I-V curves under varying illumination and verify the converter operating point tracks the maximum power point."
    },
    {
      "name": "orbitAveragePowerAnalysis",
      "requirement_ids": ["EPS-080"],
      "method": "analysis",
      "description": "Compute end-of-life orbit-average power from array output degradation, eclipse fraction and converter efficiency, and confirm it is at least 6 W."
    },
    {
      "name": "batteryEclipseTest",
      "requirement_ids": ["EPS-020"],
      "method": "test",
      "description": "Run a charge/discharge cycle emulating an eclipse and confirm the battery pack sustains the EPS loads through the eclipse."
    },
    {
      "name": "regulatedBusTest",
      "requirement_ids": ["EPS-030"],
      "method": "test",
      "description": "Measure the 3.3 V and 5 V buses and the unregulated battery bus across the input range and confirm regulation at the specified voltages."
    },
    {
      "name": "payloadChannelTest",
      "requirement_ids": ["EPS-040"],
      "method": "test",
      "description": "Command each channel on and off individually and apply an overload to confirm current limiting per channel."
    },
    {
      "name": "telemetryReportTest",
      "requirement_ids": ["EPS-050"],
      "method": "test",
      "description": "Issue telemetry requests from the OBC simulator and verify bus voltages, currents and battery temperature are returned."
    },
    {
      "name": "undervoltageSheddingTest",
      "requirement_ids": ["EPS-060"],
      "method": "test",
      "description": "Lower battery voltage through 6.4 V and verify non-essential loads are switched off."
    },
    {
      "name": "batteryHeaterThermalTest",
      "requirement_ids": ["EPS-070"],
      "method": "test",
      "description": "Cool the battery below 0 °C in thermal vacuum and verify the heater activates automatically."
    },
    {
      "name": "eepsMassInspection",
      "requirement_ids": ["EPS-090"],
      "method": "inspection",
      "description": "Weigh the EPS boards and battery pack as integrated and confirm the total does not exceed 350 g."
    },
    {
      "name": "latchUpInjectionTest",
      "requirement_ids": ["EPS-100"],
      "method": "test",
      "description": "Inject single-event latch-up conditions in the regulators and verify automatic recovery without manual intervention."
    },
    {
      "name": "totalIonisingDoseTest",
      "requirement_ids": ["EPS-110"],
      "method": "test",
      "description": "Irradiate representative electronics to 10 krad TID and verify they remain functional within specification."
    }
  ],
  "assumptions": [
    "Body-mounted solar arrays, the onboard computer and payloads are external to the EPS and are not designed here.",
    "The battery pack is assumed to be a single lithium-ion string; cell count, capacity and chemistry are not specified in the requirements.",
    "The battery heater is assumed to be a resistive element on the pack, powered from the battery bus and self-controlled by a local temperature threshold.",
    "The battery heater is not shed during undervoltage load shedding because it is considered essential for battery survival.",
    "The unregulated battery bus is provided directly by the battery pack and is not regulated.",
    "The payload power switch is assumed to provide a configurable number of channels, shown as a single payloadOut port for brevity.",
    "The EPS controller is a single digital unit that handles telemetry and load shedding; no separate redundant controller is assumed.",
    "Non-essential loads are assumed to be all payload channels; the list of essential loads is not defined in the requirements.",
    "Bus currents required by EPS-050 are assumed to be measured by the power conditioner and payload switch and reported through the controller.",
    "Latch-up recovery is assumed to be a power-cycle of the affected regulator or channel under automatic control.",
    "Radiation tolerance (EPS-110) is assumed to be achieved by component selection and shielding; the battery pack and heater are not required to meet the TID figure separately.",
    "The EPS mass budget (EPS-090) is assumed to exclude the solar arrays, harnesses and mounting hardware, which are outside the boundary."
  ]
}
```