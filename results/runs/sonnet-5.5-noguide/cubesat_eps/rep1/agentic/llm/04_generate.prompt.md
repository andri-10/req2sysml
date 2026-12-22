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
  "id": "EPS-010",
  "original_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
  "normalized_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-020",
  "original_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
  "normalized_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-030",
  "original_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
  "normalized_text": "The EPS shall provide a regulated 3.3 V bus, a regulated 5 V bus and an unregulated battery bus.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "regulated bus voltage",
    "operator": "=",
    "value": "3.3",
    "unit": "V",
    "source_quote": "regulated 3.3 V",
    "verified_in_source": true
   },
   {
    "parameter": "regulated bus voltage",
    "operator": "=",
    "value": "5",
    "unit": "V",
    "source_quote": "5 V buses",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-040",
  "original_text": "Each payload output shall have an individually switchable, current-limited channel.",
  "normalized_text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-050",
  "original_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
  "normalized_text": "The EPS shall report bus voltages, bus currents and battery temperature to the OBC on request.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-060",
  "original_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
  "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery voltage threshold for load shedding",
    "operator": "<",
    "value": "6.4",
    "unit": "V",
    "source_quote": "battery voltage drops below 6.4 V",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-070",
  "original_text": "The EPS shall heat the battery when its temperature falls below 0 \u00b0C.",
  "normalized_text": "The EPS shall heat the battery when the battery temperature falls below 0 \u00b0C.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery temperature threshold for heating",
    "operator": "<",
    "value": "0",
    "unit": "\u00b0C",
    "source_quote": "temperature falls below 0 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-080",
  "original_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
  "normalized_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "orbit-average power",
    "operator": ">=",
    "value": "6",
    "unit": "W",
    "source_quote": "orbit-average power of at least 6 W",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-090",
  "original_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
  "normalized_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
  "type": "non-functional",
  "subtype": "physical",
  "constraints": [
   {
    "parameter": "total mass of EPS boards and battery",
    "operator": "<=",
    "value": "350",
    "unit": "g",
    "source_quote": "total mass not exceeding 350 g",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-100",
  "original_text": "The EPS shall recover automatically from a single-event latch-up.",
  "normalized_text": "The EPS shall recover automatically from a single-event latch-up.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "EPS-110",
  "original_text": "The EPS shall withstand a total ionising dose of 10 krad.",
  "normalized_text": "The EPS shall withstand a total ionising dose of 10 krad.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "total ionising dose withstood",
    "operator": ">=",
    "value": "10",
    "unit": "krad",
    "source_quote": "total ionising dose of 10 krad",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
{
 "system_name": "ElectricalPowerSystem",
 "description": "Logical architecture of a small-satellite Electrical Power System (EPS). Power is harvested from body-mounted solar arrays by an MPPT stage, stored in a lithium-ion battery pack, and distributed through a regulated 3.3 V bus, a regulated 5 V bus and an unregulated battery bus. Payload outputs are provided by individually switchable, current-limited channels. A supervisory controller performs housekeeping telemetry reporting to the OBC, undervoltage load shedding, and battery heater control. Latch-up protection is realised at the distribution channels and converters. The architecture contains only the elements required by EPS-010 to EPS-110.",
 "boundary": [
  "Inside: MPPT power conditioning, battery pack, battery heater, bus regulation (3.3 V, 5 V), unregulated battery bus, payload switch channels, EPS supervisory controller, sensing (voltage, current, temperature).",
  "Outside (external): body-mounted solar arrays, on-board computer (OBC), payload loads and other platform loads connected to the buses, battery temperature environment (thermal), space radiation environment."
 ],
 "components": [
  {
   "name": "SolarArray",
   "usage_name": "solarArray",
   "description": "External body-mounted solar arrays supplying raw photovoltaic power.",
   "ports": [
    {
     "name": "pvPowerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "ObcInterface",
   "usage_name": "obc",
   "description": "External on-board computer that requests housekeeping data from the EPS.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "DataPort",
     "direction": "inout",
     "items": [
      "TelemetryRequest",
      "HousekeepingData"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PayloadLoad",
   "usage_name": "payloadLoad",
   "description": "External payload and platform loads supplied by the EPS output channels and buses.",
   "ports": [
    {
     "name": "loadPowerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "MpptConverter",
   "usage_name": "mpptConverter",
   "description": "Harvests power from the solar arrays using maximum power point tracking and delivers it to the battery/main power node.",
   "ports": [
    {
     "name": "pvIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "chargeOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "orbitAveragePowerEol",
     "type": "Real",
     "value": "6",
     "unit": "W",
     "source_requirement": "EPS-080"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Lithium-ion battery pack storing energy for eclipse operation; includes temperature sensing.",
   "ports": [
    {
     "name": "chargePort",
     "port_type": "PowerPort",
     "direction": "inout",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "tempSensePort",
     "port_type": "SensePort",
     "direction": "out",
     "items": [
      "MeasurementSignal"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BatteryHeater",
   "usage_name": "batteryHeater",
   "description": "Heater thermally coupled to the battery, enabled when battery temperature is below 0 °C.",
   "ports": [
    {
     "name": "heaterPowerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "heaterCmdIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "SwitchCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "heatingThreshold",
     "type": "Real",
     "value": "0",
     "unit": "°C",
     "source_requirement": "EPS-070"
    }
   ],
   "external": false
  },
  {
   "name": "BusRegulator",
   "usage_name": "busRegulator",
   "description": "DC/DC conversion producing the regulated 3.3 V and 5 V buses from the battery bus, and exposing the unregulated battery bus.",
   "ports": [
    {
     "name": "batteryBusIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "bus3v3Out",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "bus5vOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "batteryBusOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "regulatedBus1Voltage",
     "type": "Real",
     "value": "3.3",
     "unit": "V",
     "source_requirement": "EPS-030"
    },
    {
     "name": "regulatedBus2Voltage",
     "type": "Real",
     "value": "5",
     "unit": "V",
     "source_requirement": "EPS-030"
    }
   ],
   "external": false
  },
  {
   "name": "PayloadSwitchChannel",
   "usage_name": "payloadSwitchChannel",
   "description": "Individually switchable, current-limited output channel per payload, with latch-up detection and power-cycle recovery.",
   "ports": [
    {
     "name": "busIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "loadOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "switchCmdIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "SwitchCommand"
     ]
    },
    {
     "name": "currentSenseOut",
     "port_type": "SensePort",
     "direction": "out",
     "items": [
      "MeasurementSignal"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "EpsController",
   "usage_name": "epsController",
   "description": "Supervisory controller: collects bus voltage, current and battery temperature measurements, answers OBC requests, sheds non-essential loads below 6.4 V battery voltage, commands the battery heater, and drives latch-up recovery.",
   "ports": [
    {
     "name": "obcDataPort",
     "port_type": "DataPort",
     "direction": "inout",
     "items": [
      "TelemetryRequest",
      "HousekeepingData"
     ]
    },
    {
     "name": "senseIn",
     "port_type": "SensePort",
     "direction": "in",
     "items": [
      "MeasurementSignal"
     ]
    },
    {
     "name": "heaterCmdOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "SwitchCommand"
     ]
    },
    {
     "name": "loadCmdOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "SwitchCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "loadShedVoltageThreshold",
     "type": "Real",
     "value": "6.4",
     "unit": "V",
     "source_requirement": "EPS-060"
    }
   ],
   "external": false
  }
 ],
 "port_types": [
  "PowerPort",
  "DataPort",
  "SensePort",
  "ControlPort"
 ],
 "interfaces": [
  "PowerInterface",
  "DataInterface",
  "SenseInterface",
  "ControlInterface"
 ],
 "connections": [
  {
   "name": "solarToMppt",
   "source": "solarArray.pvPowerOut",
   "target": "mpptConverter.pvIn",
   "interface": "PowerInterface",
   "description": "Raw PV power into the MPPT stage."
  },
  {
   "name": "mpptToBattery",
   "source": "mpptConverter.chargeOut",
   "target": "batteryPack.chargePort",
   "interface": "PowerInterface",
   "description": "Harvested power charges the battery and feeds the battery bus."
  },
  {
   "name": "batteryToRegulator",
   "source": "batteryPack.chargePort",
   "target": "busRegulator.batteryBusIn",
   "interface": "PowerInterface",
   "description": "Battery bus feeds the regulators."
  },
  {
   "name": "batteryToHeater",
   "source": "batteryPack.chargePort",
   "target": "batteryHeater.heaterPowerIn",
   "interface": "PowerInterface",
   "description": "Heater power drawn from battery bus."
  },
  {
   "name": "regulatorToChannel",
   "source": "busRegulator.bus5vOut",
   "target": "payloadSwitchChannel.busIn",
   "interface": "PowerInterface",
   "description": "Regulated bus (3.3 V, 5 V or battery bus per payload) feeds the switch channels; 5 V shown representatively."
  },
  {
   "name": "channelToPayload",
   "source": "payloadSwitchChannel.loadOut",
   "target": "payloadLoad.loadPowerIn",
   "interface": "PowerInterface",
   "description": "Protected, switched power to payloads."
  },
  {
   "name": "batteryTempToController",
   "source": "batteryPack.tempSensePort",
   "target": "epsController.senseIn",
   "interface": "SenseInterface",
   "description": "Battery temperature measurement."
  },
  {
   "name": "channelCurrentToController",
   "source": "payloadSwitchChannel.currentSenseOut",
   "target": "epsController.senseIn",
   "interface": "SenseInterface",
   "description": "Channel current measurements and latch-up indication."
  },
  {
   "name": "controllerToHeater",
   "source": "epsController.heaterCmdOut",
   "target": "batteryHeater.heaterCmdIn",
   "interface": "ControlInterface",
   "description": "Heater enable/disable command."
  },
  {
   "name": "controllerToChannel",
   "source": "epsController.loadCmdOut",
   "target": "payloadSwitchChannel.switchCmdIn",
   "interface": "ControlInterface",
   "description": "Channel on/off commands including load shedding and latch-up recovery."
  },
  {
   "name": "controllerToObc",
   "source": "epsController.obcDataPort",
   "target": "obc.dataPort",
   "interface": "DataInterface",
   "description": "Housekeeping telemetry on request."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EPS-010",
   "components": [
    "mpptConverter"
   ],
   "rationale": "MPPT stage harvests solar array power."
  },
  {
   "requirement_id": "EPS-020",
   "components": [
    "batteryPack"
   ],
   "rationale": "Battery pack stores energy for eclipse."
  },
  {
   "requirement_id": "EPS-030",
   "components": [
    "busRegulator"
   ],
   "rationale": "Regulators generate 3.3 V and 5 V buses and pass through the battery bus."
  },
  {
   "requirement_id": "EPS-040",
   "components": [
    "payloadSwitchChannel"
   ],
   "rationale": "Each channel is switchable and current-limited."
  },
  {
   "requirement_id": "EPS-050",
   "components": [
    "epsController"
   ],
   "rationale": "Controller measures and reports housekeeping to the OBC."
  },
  {
   "requirement_id": "EPS-060",
   "components": [
    "epsController"
   ],
   "rationale": "Controller monitors battery voltage and commands shedding of non-essential channels."
  },
  {
   "requirement_id": "EPS-070",
   "components": [
    "batteryHeater"
   ],
   "rationale": "Heater warms the battery; thermostatic enabling is commanded by the controller based on the 0 °C threshold."
  },
  {
   "requirement_id": "EPS-080",
   "components": [
    "mpptConverter",
    "batteryPack"
   ],
   "rationale": "Orbit-average power depends jointly on harvested power and storage efficiency."
  },
  {
   "requirement_id": "EPS-090",
   "components": [
    "mpptConverter",
    "batteryPack",
    "busRegulator",
    "payloadSwitchChannel",
    "epsController",
    "batteryHeater"
   ],
   "rationale": "Mass budget applies to all EPS boards and the battery."
  },
  {
   "requirement_id": "EPS-100",
   "components": [
    "payloadSwitchChannel"
   ],
   "rationale": "Latch-up detection and automatic power-cycle recovery are implemented at the switch channels (controller support assumed)."
  },
  {
   "requirement_id": "EPS-110",
   "components": [
    "mpptConverter",
    "busRegulator",
    "payloadSwitchChannel",
    "epsController"
   ],
   "rationale": "All EPS electronics must tolerate 10 krad TID."
  }
 ],
 "verifications": [
  {
   "name": "verifyMppt",
   "requirement_ids": [
    "EPS-010"
   ],
   "method": "test",
   "description": "Test MPPT efficiency/tracking with a solar array simulator."
  },
  {
   "name": "verifyBatteryStorage",
   "requirement_ids": [
    "EPS-020"
   ],
   "method": "test",
   "description": "Eclipse-profile discharge test of the battery pack."
  },
  {
   "name": "verifyBusVoltages",
   "requirement_ids": [
    "EPS-030"
   ],
   "method": "test",
   "description": "Measure 3.3 V, 5 V and battery bus voltages across load and input range."
  },
  {
   "name": "verifyPayloadChannels",
   "requirement_ids": [
    "EPS-040"
   ],
   "method": "test",
   "description": "Switch each channel and inject overload to confirm current limiting."
  },
  {
   "name": "verifyTelemetry",
   "requirement_ids": [
    "EPS-050"
   ],
   "method": "demonstration",
   "description": "Request housekeeping from an OBC simulator and check returned values."
  },
  {
   "name": "verifyLoadShedding",
   "requirement_ids": [
    "EPS-060"
   ],
   "method": "test",
   "description": "Ramp battery voltage down with a supply and verify non-essential loads switch off below 6.4 V."
  },
  {
   "name": "verifyBatteryHeating",
   "requirement_ids": [
    "EPS-070"
   ],
   "method": "test",
   "description": "Thermal-chamber test confirming heater activation below 0 °C."
  },
  {
   "name": "verifyPowerBudget",
   "requirement_ids": [
    "EPS-080"
   ],
   "method": "analysis",
   "description": "Orbit energy balance analysis at end-of-life array degradation showing at least 6 W orbit average."
  },
  {
   "name": "verifyMass",
   "requirement_ids": [
    "EPS-090"
   ],
   "method": "inspection",
   "description": "Weigh EPS boards and battery; total at most 350 g."
  },
  {
   "name": "verifyLatchupRecovery",
   "requirement_ids": [
    "EPS-100"
   ],
   "method": "test",
   "description": "Inject emulated latch-up current and verify automatic recovery."
  },
  {
   "name": "verifyTid",
   "requirement_ids": [
    "EPS-110"
   ],
   "method": "analysis",
   "description": "Component TID data review and radiation-tolerance analysis, supported by dose testing where data is lacking, to 10 krad."
  }
 ],
 "assumptions": [
  "The battery is a 2S lithium-ion pack (nominal about 7.4 V), inferred from the 6.4 V load-shed threshold; the unregulated battery bus therefore ranges about 6 to 8.4 V.",
  "The EpsController is a microcontroller or similar logic unit; it is also the point for load-shed decisions and heater thermostat logic.",
  "The BatteryHeater is a resistive heater controlled by the EpsController; its allocation of EPS-070 is to the heater as actuator, with the controller supplying the threshold logic.",
  "Non-essential loads are those payload channels configured as non-essential; essential loads are not shed. Classification is configurable.",
  "Latch-up detection is by overcurrent sensing at each switch channel, with recovery by automatic power cycling of the affected channel.",
  "Each payload output has one switch channel, modelled as a multiplicity 1..* part; the number of payload outputs is not specified.",
  "The regulated buses are derived from the battery bus by DC/DC conversion; the MPPT output is tied to the battery bus (direct energy transfer behind MPPT).",
  "The OBC interface is a digital serial bus (for example I2C); the protocol is not specified and is request/response.",
  "Bus voltages and currents are sensed within the regulator and channels; sense paths for bus measurements beyond those shown are abstracted into the controller's senseIn.",
  "The 350 g mass limit is allocated collectively to all internal components, with no per-component budgets; the 6 W orbit average is shared between MPPT and battery, with no per-component split.",
  "Requirement EPS-090 and EPS-110 are cross-cutting and are allocated to multiple components; the solar array and OBC are external and excluded from the mass and TID scope.",
  "The BatteryPack (cells, protection) is counted within the mass limit; the heater is considered part of the EPS boards/battery assembly.",
  "The allocation for EPS-100 is made to the switch channel; the controller may support recovery for converter-level latch-ups, which is not modelled separately.",
  "The connection regulatorToChannel is shown for the 5 V bus as a representative; in implementation channels draw from 3.3 V, 5 V or battery bus per payload.",
  "The external component named ObcInterface represents the OBC; the name is chosen to avoid ambiguity with the OBC as the whole subsystem."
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

