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
  "original_text": "EPS-010 The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
  "normalized_text": "The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-020",
  "original_text": "EPS-020 The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
  "normalized_text": "The EPS shall store energy in a lithium-ion battery pack for eclipse operation.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-030",
  "original_text": "EPS-030 The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus.",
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
  "original_text": "EPS-040 Each payload output shall have an individually switchable, current-limited channel.",
  "normalized_text": "The EPS shall provide each payload output with an individually switchable, current-limited channel.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-050",
  "original_text": "EPS-050 The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
  "normalized_text": "The EPS shall report bus voltages, currents and battery temperature to the OBC on request.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "EPS-060",
  "original_text": "EPS-060 The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
  "normalized_text": "The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery voltage threshold for load shedding",
    "operator": "<",
    "value": "6.4",
    "unit": "V",
    "source_quote": "below 6.4 V",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-070",
  "original_text": "EPS-070 The EPS shall heat the battery when its temperature falls below 0 \u00b0C.",
  "normalized_text": "The EPS shall heat the battery when the battery temperature falls below 0 \u00b0C.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "battery temperature threshold for heating",
    "operator": "<",
    "value": "0",
    "unit": "\u00b0C",
    "source_quote": "below 0 \u00b0C",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-080",
  "original_text": "EPS-080 The EPS shall provide an orbit-average power of at least 6 W at end of life.",
  "normalized_text": "The EPS shall provide an orbit-average power of at least 6 W at end of life.",
  "type": "non-functional",
  "subtype": "performance",
  "constraints": [
   {
    "parameter": "orbit-average power",
    "operator": ">=",
    "value": "6",
    "unit": "W",
    "source_quote": "at least 6 W",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-090",
  "original_text": "EPS-090 The EPS boards and battery shall have a total mass not exceeding 350 g.",
  "normalized_text": "The EPS boards and battery shall have a total mass not exceeding 350 g.",
  "type": "non-functional",
  "subtype": "physical",
  "constraints": [
   {
    "parameter": "total mass of EPS boards and battery",
    "operator": "<=",
    "value": "350",
    "unit": "g",
    "source_quote": "not exceeding 350 g",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "EPS-100",
  "original_text": "EPS-100 The EPS shall recover automatically from a single-event latch-up.",
  "normalized_text": "The EPS shall recover automatically from a single-event latch-up.",
  "type": "non-functional",
  "subtype": "reliability",
  "constraints": []
 },
 {
  "id": "EPS-110",
  "original_text": "EPS-110 The EPS shall withstand a total ionising dose of 10 krad.",
  "normalized_text": "The EPS shall withstand a total ionising dose of 10 krad.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "total ionising dose",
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
   "ports": [
    {
     "name": "arrayOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "SolarPower"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "Obc",
   "usage_name": "obc",
   "description": "External on-board computer that requests EPS telemetry and may send commands.",
   "ports": [
    {
     "name": "epsLink",
     "port_type": "DataPort",
     "direction": "inout",
     "items": [
      "TelemetryRequest",
      "EpsTelemetry"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "PayloadUnit",
   "usage_name": "payloadUnits",
   "description": "External payload loads, each fed by one switched EPS output channel.",
   "ports": [
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "RegulatedPower",
      "BatteryPower"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": true
  },
  {
   "name": "MpptConverter",
   "usage_name": "mpptConverter",
   "description": "Power converter that tracks the maximum power point of the solar arrays and delivers the harvested power to the battery and bus.",
   "ports": [
    {
     "name": "arrayIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "SolarPower"
     ]
    },
    {
     "name": "chargeOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "BatteryPower"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minOrbitAveragePowerEol",
     "type": "Real",
     "value": "6",
     "unit": "W",
     "source_requirement": "EPS-080"
    },
    {
     "name": "totalIonisingDoseTolerance",
     "type": "Real",
     "value": "10",
     "unit": "krad",
     "source_requirement": "EPS-110"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryPack",
   "usage_name": "batteryPack",
   "description": "Lithium-ion battery pack that stores energy for eclipse operation and provides the unregulated battery bus. It includes cell voltage and temperature sensing.",
   "ports": [
    {
     "name": "chargeIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "BatteryPower"
     ]
    },
    {
     "name": "busOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "BatteryPower"
     ]
    },
    {
     "name": "heaterPowerOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "BatteryPower"
     ]
    },
    {
     "name": "heatIn",
     "port_type": "HeatPort",
     "direction": "in",
     "items": [
      "HeatFlow"
     ]
    },
    {
     "name": "senseOut",
     "port_type": "SensePort",
     "direction": "out",
     "items": [
      "BatterySenseData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "epsTotalMassLimit",
     "type": "Real",
     "value": "350",
     "unit": "g",
     "source_requirement": "EPS-090"
    }
   ],
   "external": false
  },
  {
   "name": "BatteryHeater",
   "usage_name": "batteryHeater",
   "description": "Resistive heater that warms the battery when commanded by the EPS controller.",
   "ports": [
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "BatteryPower"
     ]
    },
    {
     "name": "controlIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "HeaterCommand"
     ]
    },
    {
     "name": "heatOut",
     "port_type": "HeatPort",
     "direction": "out",
     "items": [
      "HeatFlow"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "PowerRegulationUnit",
   "usage_name": "powerRegulationUnit",
   "description": "Regulators that provide the regulated 3.3 V and 5 V buses and pass through the unregulated battery bus. It also senses bus voltages and currents.",
   "ports": [
    {
     "name": "batteryBusIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "BatteryPower"
     ]
    },
    {
     "name": "busOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "RegulatedPower",
      "BatteryPower"
     ]
    },
    {
     "name": "senseOut",
     "port_type": "SensePort",
     "direction": "out",
     "items": [
      "BusSenseData"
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
    },
    {
     "name": "totalIonisingDoseTolerance",
     "type": "Real",
     "value": "10",
     "unit": "krad",
     "source_requirement": "EPS-110"
    }
   ],
   "external": false
  },
  {
   "name": "PayloadSwitchBank",
   "usage_name": "payloadSwitchBank",
   "description": "One switchable, current-limited channel per payload output. It sheds non-essential channels on command and supports latch-up recovery by power-cycling channels.",
   "ports": [
    {
     "name": "powerIn",
     "port_type": "PowerPort",
     "direction": "in",
     "items": [
      "RegulatedPower",
      "BatteryPower"
     ]
    },
    {
     "name": "payloadOut",
     "port_type": "PowerPort",
     "direction": "out",
     "items": [
      "RegulatedPower",
      "BatteryPower"
     ]
    },
    {
     "name": "controlIn",
     "port_type": "ControlPort",
     "direction": "in",
     "items": [
      "ChannelCommand"
     ]
    },
    {
     "name": "senseOut",
     "port_type": "SensePort",
     "direction": "out",
     "items": [
      "ChannelSenseData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "totalIonisingDoseTolerance",
     "type": "Real",
     "value": "10",
     "unit": "krad",
     "source_requirement": "EPS-110"
    }
   ],
   "external": false
  },
  {
   "name": "EpsController",
   "usage_name": "epsController",
   "description": "Microcontroller board that collects measurements and serves telemetry to the OBC on request. It sheds non-essential loads when the battery voltage is below threshold, runs the battery heater thermostat, and detects and recovers from single-event latch-up using a watchdog and power cycling.",
   "ports": [
    {
     "name": "obcLink",
     "port_type": "DataPort",
     "direction": "inout",
     "items": [
      "TelemetryRequest",
      "EpsTelemetry"
     ]
    },
    {
     "name": "batterySenseIn",
     "port_type": "SensePort",
     "direction": "in",
     "items": [
      "BatterySenseData"
     ]
    },
    {
     "name": "busSenseIn",
     "port_type": "SensePort",
     "direction": "in",
     "items": [
      "BusSenseData"
     ]
    },
    {
     "name": "channelSenseIn",
     "port_type": "SensePort",
     "direction": "in",
     "items": [
      "ChannelSenseData"
     ]
    },
    {
     "name": "switchControlOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "ChannelCommand"
     ]
    },
    {
     "name": "heaterControlOut",
     "port_type": "ControlPort",
     "direction": "out",
     "items": [
      "HeaterCommand"
     ]
    }
   ],
   "attributes": [
    {
     "name": "loadSheddingVoltageThreshold",
     "type": "Real",
     "value": "6.4",
     "unit": "V",
     "source_requirement": "EPS-060"
    },
    {
     "name": "heaterOnTemperatureThreshold",
     "type": "Real",
     "value": "0",
     "unit": "°C",
     "source_requirement": "EPS-070"
    },
    {
     "name": "totalIonisingDoseTolerance",
     "type": "Real",
     "value": "10",
     "unit": "krad",
     "source_requirement": "EPS-110"
    }
   ],
   "external": false
  }
 ],
 "port_types": [
  "PowerPort",
  "DataPort",
  "ControlPort",
  "SensePort",
  "HeatPort"
 ],
 "interfaces": [
  "PowerInterface",
  "DataInterface",
  "ControlInterface",
  "SenseInterface",
  "HeatInterface"
 ],
 "connections": [
  {
   "name": "arrayToMppt",
   "source": "solarArrays.arrayOut",
   "target": "mpptConverter.arrayIn",
   "interface": "PowerInterface",
   "description": "Raw solar power into the MPPT converter."
  },
  {
   "name": "mpptToBattery",
   "source": "mpptConverter.chargeOut",
   "target": "batteryPack.chargeIn",
   "interface": "PowerInterface",
   "description": "Harvested power charges the battery and feeds the battery bus."
  },
  {
   "name": "batteryToRegulation",
   "source": "batteryPack.busOut",
   "target": "powerRegulationUnit.batteryBusIn",
   "interface": "PowerInterface",
   "description": "Unregulated battery bus feeds the regulators."
  },
  {
   "name": "batteryToHeater",
   "source": "batteryPack.heaterPowerOut",
   "target": "batteryHeater.powerIn",
   "interface": "PowerInterface",
   "description": "Battery bus powers the heater."
  },
  {
   "name": "heaterToBattery",
   "source": "batteryHeater.heatOut",
   "target": "batteryPack.heatIn",
   "interface": "HeatInterface",
   "description": "Heater warms the battery."
  },
  {
   "name": "regulationToSwitchBank",
   "source": "powerRegulationUnit.busOut",
   "target": "payloadSwitchBank.powerIn",
   "interface": "PowerInterface",
   "description": "3.3 V, 5 V and battery buses feed the payload switch bank."
  },
  {
   "name": "switchBankToPayloads",
   "source": "payloadSwitchBank.payloadOut",
   "target": "payloadUnits.powerIn",
   "interface": "PowerInterface",
   "description": "Switched, current-limited power to each payload."
  },
  {
   "name": "batterySenseToController",
   "source": "batteryPack.senseOut",
   "target": "epsController.batterySenseIn",
   "interface": "SenseInterface",
   "description": "Battery voltage and temperature."
  },
  {
   "name": "busSenseToController",
   "source": "powerRegulationUnit.senseOut",
   "target": "epsController.busSenseIn",
   "interface": "SenseInterface",
   "description": "Bus voltages and currents."
  },
  {
   "name": "channelSenseToController",
   "source": "payloadSwitchBank.senseOut",
   "target": "epsController.channelSenseIn",
   "interface": "SenseInterface",
   "description": "Channel currents and latch-up or trip status."
  },
  {
   "name": "controllerToSwitchBank",
   "source": "epsController.switchControlOut",
   "target": "payloadSwitchBank.controlIn",
   "interface": "ControlInterface",
   "description": "Channel on/off, load shedding and power-cycle commands."
  },
  {
   "name": "controllerToHeater",
   "source": "epsController.heaterControlOut",
   "target": "batteryHeater.controlIn",
   "interface": "ControlInterface",
   "description": "Heater on/off command."
  },
  {
   "name": "controllerToObc",
   "source": "epsController.obcLink",
   "target": "obc.epsLink",
   "interface": "DataInterface",
   "description": "Telemetry requests and responses."
  }
 ],
 "allocations": [
  {
   "requirement_id": "EPS-010",
   "components": [
    "mpptConverter"
   ],
   "rationale": "The MPPT converter harvests solar array power."
  },
  {
   "requirement_id": "EPS-020",
   "components": [
    "batteryPack"
   ],
   "rationale": "The battery pack stores energy for eclipse."
  },
  {
   "requirement_id": "EPS-030",
   "components": [
    "powerRegulationUnit"
   ],
   "rationale": "The regulators generate the 3.3 V and 5 V buses and expose the battery bus."
  },
  {
   "requirement_id": "EPS-040",
   "components": [
    "payloadSwitchBank"
   ],
   "rationale": "The switch bank provides one switchable, current-limited channel per payload."
  },
  {
   "requirement_id": "EPS-050",
   "components": [
    "epsController"
   ],
   "rationale": "The controller gathers measurements and answers OBC requests."
  },
  {
   "requirement_id": "EPS-060",
   "components": [
    "epsController",
    "payloadSwitchBank"
   ],
   "rationale": "The controller decides to shed loads and the switch bank executes it."
  },
  {
   "requirement_id": "EPS-070",
   "components": [
    "epsController",
    "batteryHeater"
   ],
   "rationale": "The controller runs the thermostat and the heater warms the battery."
  },
  {
   "requirement_id": "EPS-080",
   "components": [
    "mpptConverter",
    "batteryPack"
   ],
   "rationale": "Orbit-average power depends on harvest efficiency and battery storage and charge/discharge efficiency."
  },
  {
   "requirement_id": "EPS-090",
   "components": [
    "mpptConverter",
    "batteryPack",
    "batteryHeater",
    "powerRegulationUnit",
    "payloadSwitchBank",
    "epsController"
   ],
   "rationale": "The mass budget is shared by all EPS boards and the battery."
  },
  {
   "requirement_id": "EPS-100",
   "components": [
    "epsController",
    "payloadSwitchBank"
   ],
   "rationale": "The controller detects latch-up and the switch bank channels isolate and power-cycle the affected load."
  },
  {
   "requirement_id": "EPS-110",
   "components": [
    "mpptConverter",
    "powerRegulationUnit",
    "payloadSwitchBank",
    "epsController"
   ],
   "rationale": "These are the electronics boards that must tolerate the dose."
  }
 ],
 "verifications": [
  {
   "name": "verifyMpptHarvest",
   "requirement_ids": [
    "EPS-010"
   ],
   "method": "test",
   "description": "Test the MPPT converter with a solar array simulator and check tracking of the maximum power point over varying I-V curves."
  },
  {
   "name": "verifyBatteryStorage",
   "requirement_ids": [
    "EPS-020"
   ],
   "method": "test",
   "description": "Run charge/discharge cycles with an eclipse load profile and check that the battery supplies the load."
  },
  {
   "name": "verifyBusVoltages",
   "requirement_ids": [
    "EPS-030"
   ],
   "method": "test",
   "description": "Measure the 3.3 V and 5 V bus regulation and the battery bus presence across load and input range."
  },
  {
   "name": "verifyPayloadChannels",
   "requirement_ids": [
    "EPS-040"
   ],
   "method": "test",
   "description": "Switch each channel on and off individually and inject overload to check current limiting."
  },
  {
   "name": "verifyTelemetry",
   "requirement_ids": [
    "EPS-050"
   ],
   "method": "test",
   "description": "Send telemetry requests from an OBC simulator and compare reported bus voltages, currents and battery temperature with reference measurements."
  },
  {
   "name": "verifyLoadShedding",
   "requirement_ids": [
    "EPS-060"
   ],
   "method": "test",
   "description": "Ramp the battery simulator voltage below 6.4 V and check that non-essential channels switch off."
  },
  {
   "name": "verifyBatteryHeating",
   "requirement_ids": [
    "EPS-070"
   ],
   "method": "test",
   "description": "Thermal-chamber test that the heater turns on below 0 °C."
  },
  {
   "name": "verifyOrbitAveragePower",
   "requirement_ids": [
    "EPS-080"
   ],
   "method": "analysis",
   "description": "Orbit power budget with end-of-life array degradation, converter and battery efficiencies, and eclipse duration, showing at least 6 W orbit-average."
  },
  {
   "name": "verifyMass",
   "requirement_ids": [
    "EPS-090"
   ],
   "method": "inspection",
   "description": "Weigh the flight boards and battery and check that the total is at most 350 g."
  },
  {
   "name": "verifyLatchupRecovery",
   "requirement_ids": [
    "EPS-100"
   ],
   "method": "test",
   "description": "Inject an emulated latch-up current on a protected channel and check automatic detection and recovery without ground intervention."
  },
  {
   "name": "verifyRadiationTolerance",
   "requirement_ids": [
    "EPS-110"
   ],
   "method": "analysis",
   "description": "Review component TID ratings and radiation test data, with design margin, against 10 krad."
  }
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

