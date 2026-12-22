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
  "id": "R-001",
  "original_text": "The system shall measure the soil moisture in each zone.",
  "normalized_text": "The system shall measure the soil moisture in each zone.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall open the valve of a zone when its soil moisture falls below the configured threshold.",
  "normalized_text": "The system shall open the valve of a zone when the soil moisture of that zone falls below the configured threshold.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-003",
  "original_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
  "normalized_text": "The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours.",
  "type": "functional",
  "subtype": null,
  "constraints": [
   {
    "parameter": "forecast rain",
    "operator": ">",
    "value": "5",
    "unit": "mm",
    "source_quote": "more than 5 mm of rain",
    "verified_in_source": true
   },
   {
    "parameter": "forecast horizon",
    "operator": "=",
    "value": "24",
    "unit": "hours",
    "source_quote": "in the next 24 hours",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-004",
  "original_text": "The pump shall only run while at least one zone valve is open.",
  "normalized_text": "The system shall run the pump only while at least one zone valve is open.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-005",
  "original_text": "The system shall record the water volume used per zone and per day.",
  "normalized_text": "The system shall record the water volume used per zone and per day.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-006",
  "original_text": "The farmer shall be able to view moisture levels and water consumption on a web dashboard.",
  "normalized_text": "The system shall provide a web dashboard on which the farmer can view moisture levels and water consumption.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-007",
  "original_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
  "normalized_text": "The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-008",
  "original_text": "Sensor nodes shall operate for at least two years on one battery set.",
  "normalized_text": "The sensor nodes shall operate for at least two years on one battery set.",
  "type": "non-functional",
  "subtype": "environmental",
  "constraints": [
   {
    "parameter": "battery operating life",
    "operator": ">=",
    "value": "two",
    "unit": "years",
    "source_quote": "at least two years on one battery set",
    "verified_in_source": true
   }
  ]
 },
 {
  "id": "R-009",
  "original_text": "The dashboard should be simple enough for farmers with little computer experience.",
  "normalized_text": "The dashboard should be simple enough for farmers with little computer experience to use.",
  "type": "non-functional",
  "subtype": "usability",
  "constraints": []
 }
]

## Proposed architecture (JSON)
{
 "system_name": "SmartIrrigationSystem",
 "description": "A zone-based irrigation system. Battery-powered soil moisture sensor nodes report moisture per zone to a central irrigation controller. The controller opens a zone valve when that zone's moisture falls below its configured threshold. It suppresses scheduled irrigation when the weather service forecasts more than 5 mm of rain in the next 24 hours. It runs the pump only while at least one valve is open, and stops the pump and raises an alarm when the measured flow indicates a burst pipe. A main flow meter feeds a water usage log that records volume per zone and per day. A web dashboard shows moisture levels, water consumption and alarms to the farmer.",
 "boundary": [
  "Inside: soil moisture sensor nodes, irrigation controller, zone valves, pump, flow meter, water usage log, web dashboard.",
  "Outside: the farmer (dashboard user), the external weather forecast service, the water supply and pipe network, and the field and soil.",
  "The weather forecast service is an external system. The system consumes its forecast but does not produce it."
 ],
 "components": [
  {
   "name": "SoilMoistureSensorNode",
   "usage_name": "soilMoistureSensor",
   "description": "Battery-powered node that measures soil moisture in one zone and reports it wirelessly to the controller.",
   "ports": [
    {
     "name": "moistureOut",
     "port_type": "MoistureReportPort",
     "direction": "out",
     "items": [
      "MoistureReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "minBatteryLife",
     "type": "Real",
     "value": "2",
     "unit": "years",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "IrrigationController",
   "usage_name": "irrigationController",
   "description": "Central logic. Compares moisture with the per-zone threshold, applies the rain-forecast skip rule to scheduled irrigation, commands valves and pump, enforces pump-only-with-open-valve, detects a burst pipe from flow, stops the pump and raises the alarm, and forwards flow-based usage to the log.",
   "ports": [
    {
     "name": "moistureIn",
     "port_type": "MoistureReportPort",
     "direction": "in",
     "items": [
      "MoistureReading"
     ]
    },
    {
     "name": "forecastIn",
     "port_type": "ForecastPort",
     "direction": "in",
     "items": [
      "WeatherForecast"
     ]
    },
    {
     "name": "valveCmdOut",
     "port_type": "ValveCommandPort",
     "direction": "out",
     "items": [
      "ValveCommand"
     ]
    },
    {
     "name": "valveStatusIn",
     "port_type": "ValveStatusPort",
     "direction": "in",
     "items": [
      "ValveStatus"
     ]
    },
    {
     "name": "pumpCmdOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "flowIn",
     "port_type": "FlowPort",
     "direction": "in",
     "items": [
      "FlowMeasurement"
     ]
    },
    {
     "name": "usageOut",
     "port_type": "UsagePort",
     "direction": "out",
     "items": [
      "UsageRecord"
     ]
    },
    {
     "name": "dashboardLink",
     "port_type": "DashboardLinkPort",
     "direction": "inout",
     "items": [
      "MoistureReading",
      "AlarmNotification",
      "ConfigurationData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "moistureThreshold",
     "type": "Real",
     "unit": "percent",
     "source_requirement": "R-002"
    },
    {
     "name": "rainSkipThreshold",
     "type": "Real",
     "value": "5",
     "unit": "mm",
     "source_requirement": "R-003"
    },
    {
     "name": "forecastHorizon",
     "type": "Real",
     "value": "24",
     "unit": "hours",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "ZoneValve",
   "usage_name": "zoneValve",
   "description": "Electrically actuated valve for one zone. Opens or closes on command and reports its state.",
   "ports": [
    {
     "name": "valveCmdIn",
     "port_type": "ValveCommandPort",
     "direction": "in",
     "items": [
      "ValveCommand"
     ]
    },
    {
     "name": "valveStatusOut",
     "port_type": "ValveStatusPort",
     "direction": "out",
     "items": [
      "ValveStatus"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "IrrigationPump",
   "usage_name": "pump",
   "description": "Pump supplying water to the zone valves. Starts and stops on controller command.",
   "ports": [
    {
     "name": "pumpCmdIn",
     "port_type": "PumpCommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FlowMeter",
   "usage_name": "flowMeter",
   "description": "Main flow meter on the pump outlet. Provides the flow measurement used for volume accounting and burst-pipe detection.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "FlowPort",
     "direction": "out",
     "items": [
      "FlowMeasurement"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WaterUsageLog",
   "usage_name": "waterUsageLog",
   "description": "Persistent store that accumulates water volume per zone and per day and serves the totals to the dashboard.",
   "ports": [
    {
     "name": "usageIn",
     "port_type": "UsagePort",
     "direction": "in",
     "items": [
      "UsageRecord"
     ]
    },
    {
     "name": "usageQueryOut",
     "port_type": "UsageQueryPort",
     "direction": "out",
     "items": [
      "UsageSummary"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WebDashboard",
   "usage_name": "webDashboard",
   "description": "Web application showing moisture levels, daily water consumption per zone and alarms. Also accepts configuration such as moisture thresholds. Designed for users with little computer experience.",
   "ports": [
    {
     "name": "controllerLink",
     "port_type": "DashboardLinkPort",
     "direction": "inout",
     "items": [
      "MoistureReading",
      "AlarmNotification",
      "ConfigurationData"
     ]
    },
    {
     "name": "usageIn",
     "port_type": "UsageQueryPort",
     "direction": "in",
     "items": [
      "UsageSummary"
     ]
    },
    {
     "name": "farmerAccess",
     "port_type": "FarmerInterfacePort",
     "direction": "inout",
     "items": [
      "DashboardData",
      "ConfigurationData"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Farmer",
   "usage_name": "farmer",
   "description": "External actor who views the dashboard, receives alarms and sets thresholds.",
   "ports": [
    {
     "name": "dashboardAccess",
     "port_type": "FarmerInterfacePort",
     "direction": "inout",
     "items": [
      "DashboardData",
      "ConfigurationData"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "WeatherForecastService",
   "usage_name": "weatherService",
   "description": "External service providing the rain forecast for the next 24 hours.",
   "ports": [
    {
     "name": "forecastOut",
     "port_type": "ForecastPort",
     "direction": "out",
     "items": [
      "WeatherForecast"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "MoistureReportPort",
  "ForecastPort",
  "ValveCommandPort",
  "ValveStatusPort",
  "PumpCommandPort",
  "FlowPort",
  "UsagePort",
  "UsageQueryPort",
  "DashboardLinkPort",
  "FarmerInterfacePort"
 ],
 "interfaces": [
  "MoistureReportInterface",
  "ForecastInterface",
  "ValveCommandInterface",
  "ValveStatusInterface",
  "PumpCommandInterface",
  "FlowInterface",
  "UsageInterface",
  "UsageQueryInterface",
  "DashboardLinkInterface",
  "FarmerInterface"
 ],
 "connections": [
  {
   "name": "moistureReporting",
   "source": "soilMoistureSensor.moistureOut",
   "target": "irrigationController.moistureIn",
   "interface": "MoistureReportInterface",
   "description": "Sensor nodes report per-zone moisture readings to the controller."
  },
  {
   "name": "forecastFeed",
   "source": "weatherService.forecastOut",
   "target": "irrigationController.forecastIn",
   "interface": "ForecastInterface",
   "description": "Forecast of rain amount over the next 24 hours."
  },
  {
   "name": "valveCommanding",
   "source": "irrigationController.valveCmdOut",
   "target": "zoneValve.valveCmdIn",
   "interface": "ValveCommandInterface",
   "description": "Open and close commands addressed per zone."
  },
  {
   "name": "valveStatusReporting",
   "source": "zoneValve.valveStatusOut",
   "target": "irrigationController.valveStatusIn",
   "interface": "ValveStatusInterface",
   "description": "Valve open and closed state, used to enforce pump-only-with-open-valve."
  },
  {
   "name": "pumpCommanding",
   "source": "irrigationController.pumpCmdOut",
   "target": "pump.pumpCmdIn",
   "interface": "PumpCommandInterface",
   "description": "Start and stop commands to the pump."
  },
  {
   "name": "flowMeasurementFeed",
   "source": "flowMeter.flowOut",
   "target": "irrigationController.flowIn",
   "interface": "FlowInterface",
   "description": "Measured flow for volume accounting and burst detection."
  },
  {
   "name": "usageRecording",
   "source": "irrigationController.usageOut",
   "target": "waterUsageLog.usageIn",
   "interface": "UsageInterface",
   "description": "Water volume attributed to the active zone, with timestamp."
  },
  {
   "name": "usageQuery",
   "source": "waterUsageLog.usageQueryOut",
   "target": "webDashboard.usageIn",
   "interface": "UsageQueryInterface",
   "description": "Per-zone, per-day consumption totals for display."
  },
  {
   "name": "dashboardData",
   "source": "irrigationController.dashboardLink",
   "target": "webDashboard.controllerLink",
   "interface": "DashboardLinkInterface",
   "description": "Moisture levels and alarms go to the dashboard. Configuration such as thresholds comes back."
  },
  {
   "name": "farmerUi",
   "source": "webDashboard.farmerAccess",
   "target": "farmer.dashboardAccess",
   "interface": "FarmerInterface",
   "description": "Farmer views data and alarms and enters configuration."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "soilMoistureSensor"
   ],
   "rationale": "The sensor node performs the per-zone moisture measurement."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "irrigationController",
    "zoneValve"
   ],
   "rationale": "The controller evaluates moisture against the threshold and commands the valve. The valve actuates."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "irrigationController"
   ],
   "rationale": "The controller holds the schedule and applies the forecast skip rule (more than 5 mm in 24 h)."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "irrigationController"
   ],
   "rationale": "The controller commands the pump and only permits it to run while a valve status reports open."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "waterUsageLog"
   ],
   "rationale": "The log persists the per-zone, per-day volume. The controller supplies the volume attribution as an input."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "webDashboard"
   ],
   "rationale": "The dashboard presents moisture and consumption to the farmer."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "irrigationController",
    "flowMeter"
   ],
   "rationale": "The flow meter provides the flow measurement. The controller detects the burst, stops the pump and raises the alarm."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "soilMoistureSensor"
   ],
   "rationale": "Battery life is a property of the sensor node."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "webDashboard"
   ],
   "rationale": "Usability is a property of the dashboard user interface."
  }
 ],
 "verifications": [
  {
   "name": "verifyMoistureMeasurement",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Place sensor nodes in soil at known moisture levels in several zones and check that each zone's reported reading matches a reference measurement."
  },
  {
   "name": "verifyThresholdValveOpening",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Inject moisture readings above and below the configured threshold for a zone and check that only that zone's valve opens when the reading falls below the threshold."
  },
  {
   "name": "verifyRainForecastSkip",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Feed forecasts of 4.9, 5.0 and 5.1 mm within 24 h during a scheduled run and check that irrigation is skipped only for forecasts above 5 mm."
  },
  {
   "name": "verifyPumpOnlyWithOpenValve",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Exercise all valve open and closed combinations and check that the pump runs only when at least one valve reports open."
  },
  {
   "name": "verifyUsageRecording",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Run known flow volumes through several zones across a day boundary and check that the stored per-zone, per-day totals match."
  },
  {
   "name": "verifyDashboardContent",
   "requirement_ids": [
    "R-006"
   ],
   "method": "demonstration",
   "description": "Show on the web dashboard the current moisture per zone and the water consumption per zone and day."
  },
  {
   "name": "verifyBurstPipeResponse",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Simulate a flow profile indicating a burst pipe while the pump runs and check that the pump stops and an alarm reaches the dashboard."
  },
  {
   "name": "verifyBatteryLife",
   "requirement_ids": [
    "R-008"
   ],
   "method": "analysis",
   "description": "Compute the sensor node energy budget from measured current draw per duty-cycle state and battery capacity, with margin, and show a life of at least two years."
  },
  {
   "name": "verifyDashboardUsability",
   "requirement_ids": [
    "R-009"
   ],
   "method": "demonstration",
   "description": "Have representative farmers with little computer experience complete the tasks of viewing moisture and consumption, and evaluate success rate and feedback."
  }
 ],
 "assumptions": [
  "The controller is one central unit. Sensor nodes communicate with it wirelessly. The communication technology is not chosen at the logical level.",
  "One soil moisture sensor node and one zone valve exist per zone. Both are therefore modelled with multiplicity 1..*.",
  "A single main flow meter on the pump outlet is used. Zones are irrigated one at a time, so measured flow can be attributed to the zone whose valve is open for R-005.",
  "A burst pipe is detected from the flow measurement, for example flow above an expected maximum or flow while no valve is open. The exact criterion and limit are not given and are left to detailed design.",
  "Scheduled irrigation is defined in the controller. The schedule format and its configuration are not specified.",
  "The moisture-triggered opening of R-002 is not treated as scheduled irrigation. The rain-forecast skip of R-003 applies only to scheduled irrigation, as stated.",
  "The moisture threshold is configured per zone by the farmer through the dashboard and stored in the controller. The threshold value is not given.",
  "The alarm of R-007 is delivered to the farmer through the web dashboard. No separate alarm device or notification channel is added.",
  "Water volume per day is derived from flow integration in the controller. The log stores and aggregates the volumes.",
  "The weather forecast is obtained from an external service that provides forecast rain amount for the next 24 hours. The controller has connectivity to it.",
  "R-008 is allocated only to the sensor node. Valves, pump and controller are assumed to be mains-powered, because the requirement concerns only the sensor nodes.",
  "R-009 is a 'should' requirement and is verified by a demonstration with representative users. No quantitative usability criterion is given.",
  "R-004 is realised in the controller, with the pump as a pure actuator. The pump is allocated no requirement of its own.",
  "[consistency] component pump satisfies no requirement (possibly unnecessary)"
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

