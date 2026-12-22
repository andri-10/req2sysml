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
  "normalized_text": "The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "regulated bus voltage",
    "operator": "=",
    "value": "3.3",
    "unit": "V",
    "source_quote": "regulated 3.3 V and 5 V buses",
    "verified_in_source": true
   },
   {
    "parameter": "regulated bus voltage",
    "operator": "=",
    "value": "5",
    "unit": "V",
    "source_quote": "regulated 3.3 V and 5 V buses",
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
  "normalized_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-060",
  "original_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
  "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage is below 6.4 V.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery voltage",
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
  "normalized_text": "The EPS shall heat the battery when the battery temperature is below 0 \u00b0C.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery temperature",
    "operator": "<",
    "value": "0",
    "unit": "\u00b0C",
    "source_quote": "its temperature falls below 0 \u00b0C",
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
    "source_quote": "orbit-average power of at least 6 W at end of life",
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
    "parameter": "total mass",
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
  "normalized_text": "The EPS shall withstand a total ionising dose of at least 10 krad.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "total ionising dose",
    "operator": ">=",
    "value": "10",
    "unit": "krad",
    "source_quote": "withstand a total ionising dose of 10 krad",
    "verified_in_source": true
   }
  ]
 }
]

## Proposed architecture (JSON)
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
   "ports": [
    {
     "name": "solarOut",
     "port_type": "ElectricalPowerPort",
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
   "name": "OnboardComputer",
   "usage_name": "onboardComputer",
   "description": "External OBC that requests EPS telemetry and issues EPS commands.",
   "ports": [
    {
     "name": "obcLink",
     "port_type": "TelemetryPort",
     "direction": "inout",
     "items": [
      "TelemetryFrame",
      "ControlCommand"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "MpptConverter",
   "usage_name": "mpptConverter",
   "description": "Maximum power point tracking converter that harvests solar array power and delivers it to the battery bus.",
   "ports": [
    {
     "name": "solarIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "harvestOut",
     "port_type": "ElectricalPowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "orbitAveragePowerMin",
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
   "description": "Lithium-ion battery pack that stores harvested energy for eclipse operation and provides the unregulated battery bus; includes cell voltage and temperature sensing.",
   "ports": [
    {
     "name": "batteryBus",
     "port_type": "ElectricalPowerPort",
     "direction": "inout",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "cellMeasurementOut",
     "port_type": "MeasurementPort",
     "direction": "out",
     "items": [
      "Measurement"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "BatteryHeater",
   "usage_name": "batteryHeater",
   "description": "Heater element on the battery pack, powered from the battery bus and enabled autonomously when battery temperature is below 0 °C.",
   "ports": [
    {
     "name": "heaterPower",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "tempIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "Measurement"
     ]
    }
   ],
   "attributes": [
    {
     "name": "heatEnableTemperature",
     "type": "Real",
     "value": "0",
     "unit": "°C",
     "source_requirement": "EPS-070"
    }
   ],
   "external": false
  },
  {
   "name": "PowerConditioner",
   "usage_name": "powerConditioner",
   "description": "DC/DC regulators producing the regulated 3.3 V and 5 V buses from the battery bus, with latch-up detection and automatic recovery.",
   "ports": [
    {
     "name": "batteryIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "regulated3v3Out",
     "port_type": "ElectricalPowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "regulated5vOut",
     "port_type": "ElectricalPowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "regulated3v3Voltage",
     "type": "Real",
     "value": "3.3",
     "unit": "V",
     "source_requirement": "EPS-030"
    },
    {
     "name": "regulated5vVoltage",
     "type": "Real",
     "value": "5",
     "unit": "V",
     "source_requirement": "EPS-030"
    },
    {
     "name": "totalIonisingDoseMin",
     "type": "Real",
     "value": "10",
     "unit": "krad",
     "source_requirement": "EPS-110"
    }
   ],
   "external": false
  },
  {
   "name": "PayloadPowerSwitch",
   "usage_name": "payloadPowerSwitch",
   "description": "Per-channel solid-state switches with current limiting that route the unregulated, 3.3 V and 5 V buses to payload outputs under EPS controller command.",
   "ports": [
    {
     "name": "unregulatedIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "regulated3v3In",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "regulated5vIn",
     "port_type": "ElectricalPowerPort",
     "direction": "in",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "payloadOut",
     "port_type": "ElectricalPowerPort",
     "direction": "out",
     "items": [
      "ElectricalPower"
     ]
    },
    {
     "name": "switchControl",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "ControlCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "EpsController",
   "usage_name": "epsController",
   "description": "Telemetry and command handler between the OBC and EPS hardware; samples bus and battery measurements, reports them on request, and sheds non-essential loads below 6.4 V battery voltage.",
   "ports": [
    {
     "name": "obcLink",
     "port_type": "TelemetryPort",
     "direction": "inout",
     "items": [
      "TelemetryFrame",
      "ControlCommand"
     ]
    },
    {
     "name": "measurementIn",
     "port_type": "MeasurementPort",
     "direction": "in",
     "items": [
      "Measurement"
     ]
    },
    {
     "name": "controlOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "ControlCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "undervoltageThreshold",
     "type": "Real",
     "value": "6.4",
     "unit": "V",
     "source_requirement": "EPS-060"
    },
    {
     "name": "totalMassLimit",
     "type": "Real",
     "value": "350",
     "unit": "g",
     "source_requirement": "EPS-090"
    }
   ],
   "external": false
  }
 ],
 "port_types": [
  "ElectricalPowerPort",
  "TelemetryPort",
  "ControlPort",
  "MeasurementPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "solarInput",
   "source": "bodyMountedSolarArrays.solarOut",
   "target": "mpptConverter.solarIn",
   "description": "Unregulated solar array power into the MPPT converter."
  },
  {
   "name": "harvestedPower",
   "source": "mpptConverter.harvestOut",
   "target": "batteryPack.batteryBus",
   "description": "Tracked solar power charges the battery pack and feeds the battery bus."
  },
  {
   "name": "batteryToConditioner",
   "source": "batteryPack.batteryBus",
   "target": "powerConditioner.batteryIn",
   "description": "Battery bus supplies the DC/DC regulators."
  },
  {
   "name": "batteryToSwitch",
   "source": "batteryPack.batteryBus",
   "target": "payloadPowerSwitch.unregulatedIn",
   "description": "Unregulated battery bus available to payload channels."
  },
  {
   "name": "regulated3v3ToSwitch",
   "source": "powerConditioner.regulated3v3Out",
   "target": "payloadPowerSwitch.regulated3v3In",
   "description": "Regulated 3.3 V bus available to payload channels."
  },
  {
   "name": "regulated5vToSwitch",
   "source": "powerConditioner.regulated5vOut",
   "target": "payloadPowerSwitch.regulated5vIn",
   "description": "Regulated 5 V bus available to payload channels."
  },
  {
   "name": "heaterSupply",
   "source": "batteryPack.batteryBus",
   "target": "batteryHeater.heaterPower",
   "description": "Battery bus powers the battery heater."
  },
  {
   "name": "cellMeasurementToHeater",
   "source": "batteryPack.cellMeasurementOut",
   "target": "batteryHeater.tempIn",
   "description": "Battery temperature sensed for autonomous heater control."
  },
  {
   "name": "cellMeasurementToController",
   "source": "batteryPack.cellMeasurementOut",
   "target": "epsController.measurementIn",
   "description": "Battery voltage and temperature measurements to the EPS controller."
  },
  {
   "name": "switchCommand",
   "source": "epsController.controlOut",
   "target": "payloadPowerSwitch.switchControl",
   "description": "Channel on/off commands and load shedding commands."
  },
  {
   "name": "obcTelemetryLink",
   "source": "onboardComputer.obcLink",
   "target": "epsController.obcLink",
   "description": "Telemetry requests and responses and EPS commands between OBC and EPS controller."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EPS-010",
   "components": [
    "mpptConverter"
   ],
   "rationale": "The MPPT converter performs maximum power point tracking on the solar array input."
  },
  {
   "requirement_id": "EPS-020",
   "components": [
    "batteryPack"
   ],
   "rationale": "The lithium-ion battery pack stores energy for eclipse operation."
  },
  {
   "requirement_id": "EPS-030",
   "components": [
    "powerConditioner"
   ],
   "rationale": "The power conditioner produces the regulated 3.3 V and 5 V buses; the unregulated bus is provided directly by the battery pack."
  },
  {
   "requirement_id": "EPS-040",
   "components": [
    "payloadPowerSwitch"
   ],
   "rationale": "Individually switchable, current-limited channels are realised by the payload power switch."
  },
  {
   "requirement_id": "EPS-050",
   "components": [
    "epsController"
   ],
   "rationale": "The EPS controller holds the telemetry interface to the OBC and reports on request."
  },
  {
   "requirement_id": "EPS-060",
   "components": [
    "epsController"
   ],
   "rationale": "The controller monitors battery voltage and commands the payload switch to shed non-essential loads below 6.4 V."
  },
  {
   "requirement_id": "EPS-070",
   "components": [
    "batteryHeater"
   ],
   "rationale": "The battery heater enables itself when battery temperature falls below 0 °C."
  },
  {
   "requirement_id": "EPS-080",
   "components": [
    "mpptConverter"
   ],
   "rationale": "Orbit-average power is determined by the harvest chain capacity, which is the MPPT converter's responsibility; battery sizing is assumed to be verified by analysis."
  },
  {
   "requirement_id": "EPS-090",
   "components": [
    "batteryPack",
    "batteryHeater",
    "mpptConverter",
    "powerConditioner",
    "payloadPowerSwitch",
    "epsController"
   ],
   "rationale": "The 350 g limit is a shared mass budget across all EPS boards and the battery, so it applies to every component within the boundary."
  },
  {
   "requirement_id": "EPS-100",
   "components": [
    "powerConditioner"
   ],
   "rationale": "Latch-up is most likely in the regulator ICs; the power conditioner provides detection and automatic power-cycle recovery."
  },
  {
   "requirement_id": "EPS-110",
   "components": [
    "mpptConverter",
    "powerConditioner",
    "payloadPowerSwitch",
    "epsController"
   ],
   "rationale": "The 10 krad TID tolerance is a shared environmental requirement applied to the electronic components; the battery pack and heater are assumed to be radiation-tolerant by material choice."
  }
 ],
 "verifications": [
  {
   "name": "mpptTrackingTest",
   "requirement_ids": [
    "EPS-010"
   ],
   "method": "test",
   "description": "Apply simulated solar array I-V curves under varying illumination and verify the converter operating point tracks the maximum power point."
  },
  {
   "name": "orbitAveragePowerAnalysis",
   "requirement_ids": [
    "EPS-080"
   ],
   "method": "analysis",
   "description": "Compute end-of-life orbit-average power from array output degradation, eclipse fraction and converter efficiency, and confirm it is at least 6 W."
  },
  {
   "name": "batteryEclipseTest",
   "requirement_ids": [
    "EPS-020"
   ],
   "method": "test",
   "description": "Run a charge/discharge cycle emulating an eclipse and confirm the battery pack sustains the EPS loads through the eclipse."
  },
  {
   "name": "regulatedBusTest",
   "requirement_ids": [
    "EPS-030"
   ],
   "method": "test",
   "description": "Measure the 3.3 V and 5 V buses and the unregulated battery bus across the input range and confirm regulation at the specified voltages."
  },
  {
   "name": "payloadChannelTest",
   "requirement_ids": [
    "EPS-040"
   ],
   "method": "test",
   "description": "Command each channel on and off individually and apply an overload to confirm current limiting per channel."
  },
  {
   "name": "telemetryReportTest",
   "requirement_ids": [
    "EPS-050"
   ],
   "method": "test",
   "description": "Issue telemetry requests from the OBC simulator and verify bus voltages, currents and battery temperature are returned."
  },
  {
   "name": "undervoltageSheddingTest",
   "requirement_ids": [
    "EPS-060"
   ],
   "method": "test",
   "description": "Lower battery voltage through 6.4 V and verify non-essential loads are switched off."
  },
  {
   "name": "batteryHeaterThermalTest",
   "requirement_ids": [
    "EPS-070"
   ],
   "method": "test",
   "description": "Cool the battery below 0 °C in thermal vacuum and verify the heater activates automatically."
  },
  {
   "name": "eepsMassInspection",
   "requirement_ids": [
    "EPS-090"
   ],
   "method": "inspection",
   "description": "Weigh the EPS boards and battery pack as integrated and confirm the total does not exceed 350 g."
  },
  {
   "name": "latchUpInjectionTest",
   "requirement_ids": [
    "EPS-100"
   ],
   "method": "test",
   "description": "Inject single-event latch-up conditions in the regulators and verify automatic recovery without manual intervention."
  },
  {
   "name": "totalIonisingDoseTest",
   "requirement_ids": [
    "EPS-110"
   ],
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

