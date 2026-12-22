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
    "parameter": "predicted rainfall",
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
  "normalized_text": "The system shall allow the farmer to view moisture levels and water consumption on a web dashboard.",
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
  "subtype": "other",
  "constraints": [
   {
    "parameter": "battery life",
    "operator": ">=",
    "value": "two",
    "unit": "years",
    "source_quote": "at least two years",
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
 "description": "A zone-based automatic irrigation system. Battery-powered soil moisture sensor nodes report per-zone moisture to an irrigation controller. The controller opens a zone valve when moisture falls below a configured threshold, skips scheduled irrigation when the external weather forecast predicts more than 5 mm of rain within 24 hours, and runs the pump only while at least one valve is open. Per-zone flow meters feed burst-pipe detection and water-volume accounting. A data store keeps daily per-zone water volumes and moisture readings. A web dashboard shows moisture and consumption to the farmer, shows alarms, and lets the farmer set thresholds.",
 "boundary": [
  "Inside: soil moisture sensor nodes, zone valves, pump, flow meters, irrigation controller, data store, web dashboard.",
  "Outside: the farmer (user), the external weather forecast service, and the physical soil, water source and piping network.",
  "The weather forecast service and the farmer are external actors and are not allocated any requirements."
 ],
 "components": [
  {
   "name": "SoilMoistureSensorNode",
   "usage_name": "sensorNode",
   "description": "Battery-powered node that measures soil moisture in one zone and transmits readings to the controller.",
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
     "name": "batteryLife",
     "type": "DurationValue",
     "value": "2",
     "unit": "year",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "ZoneValve",
   "usage_name": "zoneValve",
   "description": "Actuated valve that admits water to one irrigation zone on command from the controller.",
   "ports": [
    {
     "name": "cmdIn",
     "port_type": "ValveCommandPort",
     "direction": "in",
     "items": [
      "ValveCommand"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "Pump",
   "usage_name": "pump",
   "description": "Water pump that supplies all zones and is switched on or off by the controller.",
   "ports": [
    {
     "name": "cmdIn",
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
   "description": "Measures water flow on one zone branch. The readings feed volume accounting and burst-pipe detection.",
   "ports": [
    {
     "name": "flowOut",
     "port_type": "FlowReportPort",
     "direction": "out",
     "items": [
      "FlowReading"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "1..*",
   "external": false
  },
  {
   "name": "IrrigationController",
   "usage_name": "controller",
   "description": "Decision logic. It compares moisture with the threshold and commands valves, applies the rain-forecast skip rule to scheduled irrigation, and commands the pump only while a valve is open. It detects a burst pipe from flow readings, stops the pump and raises an alarm, and publishes per-zone volume records.",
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
     "name": "flowIn",
     "port_type": "FlowReportPort",
     "direction": "in",
     "items": [
      "FlowReading"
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
     "name": "configIn",
     "port_type": "ConfigPort",
     "direction": "in",
     "items": [
      "ConfigurationSetting"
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
     "name": "pumpCmdOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "recordOut",
     "port_type": "RecordPort",
     "direction": "out",
     "items": [
      "MoistureReading",
      "WaterVolumeRecord"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "BurstPipeAlarm"
     ]
    }
   ],
   "attributes": [
    {
     "name": "moistureThreshold",
     "type": "Real",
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
     "type": "DurationValue",
     "value": "24",
     "unit": "hour",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "IrrigationDataStore",
   "usage_name": "dataStore",
   "description": "Persists moisture readings and water volume per zone and per day, and serves them to the dashboard.",
   "ports": [
    {
     "name": "recordIn",
     "port_type": "RecordPort",
     "direction": "in",
     "items": [
      "MoistureReading",
      "WaterVolumeRecord"
     ]
    },
    {
     "name": "queryPort",
     "port_type": "DataQueryPort",
     "direction": "inout",
     "items": [
      "DataQuery",
      "HistoryData"
     ]
    }
   ],
   "attributes": [
    {
     "name": "volumeAggregationPeriod",
     "type": "DurationValue",
     "value": "1",
     "unit": "day",
     "source_requirement": "R-005"
    }
   ],
   "external": false
  },
  {
   "name": "WebDashboard",
   "usage_name": "dashboard",
   "description": "Web application that shows moisture levels, water consumption and alarms to the farmer and accepts configuration input. It uses a simple, low-complexity interface.",
   "ports": [
    {
     "name": "dataPort",
     "port_type": "DataQueryPort",
     "direction": "inout",
     "items": [
      "DataQuery",
      "HistoryData"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "BurstPipeAlarm"
     ]
    },
    {
     "name": "configOut",
     "port_type": "ConfigPort",
     "direction": "out",
     "items": [
      "ConfigurationSetting"
     ]
    },
    {
     "name": "uiPort",
     "port_type": "UserInterfacePort",
     "direction": "inout",
     "items": [
      "DisplayContent",
      "UserInput"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WeatherForecastService",
   "usage_name": "weatherService",
   "description": "External service providing the predicted rainfall for the next 24 hours.",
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
  },
  {
   "name": "Farmer",
   "usage_name": "farmer",
   "description": "Human user who views the dashboard and sets configuration.",
   "ports": [
    {
     "name": "uiPort",
     "port_type": "UserInterfacePort",
     "direction": "inout",
     "items": [
      "DisplayContent",
      "UserInput"
     ]
    }
   ],
   "attributes": [],
   "external": true
  }
 ],
 "port_types": [
  "MoistureReportPort",
  "ValveCommandPort",
  "PumpCommandPort",
  "FlowReportPort",
  "ForecastPort",
  "ConfigPort",
  "RecordPort",
  "AlarmPort",
  "DataQueryPort",
  "UserInterfacePort"
 ],
 "interfaces": [
  "MoistureReportInterface",
  "ValveCommandInterface",
  "PumpCommandInterface",
  "FlowReportInterface",
  "ForecastInterface",
  "ConfigInterface",
  "RecordInterface",
  "AlarmInterface",
  "DataQueryInterface",
  "UserInterface"
 ],
 "connections": [
  {
   "name": "moistureLink",
   "source": "sensorNode.moistureOut",
   "target": "controller.moistureIn",
   "interface": "MoistureReportInterface",
   "description": "Per-zone soil moisture readings to the controller."
  },
  {
   "name": "valveCmdLink",
   "source": "controller.valveCmdOut",
   "target": "zoneValve.cmdIn",
   "interface": "ValveCommandInterface",
   "description": "Open and close commands for zone valves."
  },
  {
   "name": "pumpCmdLink",
   "source": "controller.pumpCmdOut",
   "target": "pump.cmdIn",
   "interface": "PumpCommandInterface",
   "description": "Pump start and stop commands."
  },
  {
   "name": "flowLink",
   "source": "flowMeter.flowOut",
   "target": "controller.flowIn",
   "interface": "FlowReportInterface",
   "description": "Per-zone flow readings to the controller."
  },
  {
   "name": "forecastLink",
   "source": "weatherService.forecastOut",
   "target": "controller.forecastIn",
   "interface": "ForecastInterface",
   "description": "24-hour rain forecast from the external service."
  },
  {
   "name": "configLink",
   "source": "dashboard.configOut",
   "target": "controller.configIn",
   "interface": "ConfigInterface",
   "description": "Thresholds and schedule entered by the farmer."
  },
  {
   "name": "recordLink",
   "source": "controller.recordOut",
   "target": "dataStore.recordIn",
   "interface": "RecordInterface",
   "description": "Moisture readings and per-zone water volume records for persistence."
  },
  {
   "name": "alarmLink",
   "source": "controller.alarmOut",
   "target": "dashboard.alarmIn",
   "interface": "AlarmInterface",
   "description": "Burst-pipe alarm shown to the farmer."
  },
  {
   "name": "dataQueryLink",
   "source": "dashboard.dataPort",
   "target": "dataStore.queryPort",
   "interface": "DataQueryInterface",
   "description": "Dashboard queries for moisture and consumption history."
  },
  {
   "name": "farmerUiLink",
   "source": "farmer.uiPort",
   "target": "dashboard.uiPort",
   "interface": "UserInterface",
   "description": "Farmer interaction with the web dashboard."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "sensorNode"
   ],
   "rationale": "The sensor node performs the soil moisture measurement for its zone."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "controller"
   ],
   "rationale": "The controller compares moisture with the threshold and commands the valve."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "controller"
   ],
   "rationale": "The controller owns the schedule and applies the forecast skip rule."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "controller"
   ],
   "rationale": "The controller issues pump commands based on the state of all zone valves."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "dataStore"
   ],
   "rationale": "The data store records and aggregates water volume per zone and per day, using volumes supplied by the controller."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "dashboard"
   ],
   "rationale": "The web dashboard presents moisture and consumption to the farmer."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "controller"
   ],
   "rationale": "The controller evaluates flow readings, stops the pump and raises the alarm."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "sensorNode"
   ],
   "rationale": "Battery life is a property of the battery-powered sensor node."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "dashboard"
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
   "description": "Place a sensor node in soil of known moisture and check that the reported value matches a reference within the sensor tolerance."
  },
  {
   "name": "verifyThresholdValveOpening",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Simulate moisture dropping below the threshold in one zone and check that only that zone's valve opens."
  },
  {
   "name": "verifyRainSkip",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Inject forecasts of 4.9 mm, 5 mm and 5.1 mm over 24 hours and check that scheduled irrigation is skipped only above 5 mm."
  },
  {
   "name": "verifyPumpInterlock",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Check that the pump runs only while at least one valve is open, and stops when the last valve closes."
  },
  {
   "name": "verifyWaterVolumeRecording",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Run a known flow in each zone over a day and compare the recorded per-zone daily volume with the reference."
  },
  {
   "name": "verifyDashboardContent",
   "requirement_ids": [
    "R-006"
   ],
   "method": "demonstration",
   "description": "Show moisture levels and water consumption per zone on the web dashboard."
  },
  {
   "name": "verifyBurstPipeResponse",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Inject a flow profile that indicates a burst and check that the pump stops and the alarm is raised."
  },
  {
   "name": "verifyBatteryLife",
   "requirement_ids": [
    "R-008"
   ],
   "method": "analysis",
   "description": "Compute the energy budget from duty cycle and measured current draw, and show that battery life is at least two years. Optionally confirm with an accelerated test."
  },
  {
   "name": "verifyDashboardUsability",
   "requirement_ids": [
    "R-009"
   ],
   "method": "demonstration",
   "description": "Have representative farmers with little computer experience complete the core tasks and record success rate and feedback."
  }
 ],
 "assumptions": [
  "The weather forecast service is external. Its provider, protocol and update rate are not specified.",
  "The controller is a single logical component. It could be deployed as an edge device, a cloud service or both.",
  "Sensor nodes communicate wirelessly with the controller. The radio technology is left open and must be consistent with the two-year battery life.",
  "One flow meter is installed per zone branch, so per-zone volume is measured directly and a burst can be localised.",
  "The burst-pipe criterion (for example flow exceeding the expected value for the open valves, or flow with no valve open) is not given and must be defined.",
  "'Scheduled irrigation' means a farmer-configured schedule held by the controller. The schedule format is not specified.",
  "Moisture-triggered irrigation under R-002 is not subject to the rain-skip rule, since R-003 refers only to scheduled irrigation.",
  "The moisture threshold is configurable per zone through the dashboard. Its default value is not given.",
  "Moisture history is persisted in the data store as well as water volumes so the dashboard can show moisture levels over time.",
  "The alarm is delivered through the dashboard. Other channels such as SMS or email are not included because no requirement asks for them.",
  "The pump and valves are controlled by the controller. No manual override is modelled.",
  "Authentication, user management and security are not modelled because no requirement asks for them.",
  "A battery set means the batteries of one sensor node. Battery life is checked by analysis, assuming the node's typical duty cycle and operating temperature range.",
  "The simplicity of the dashboard (R-009) is verified through a usability demonstration with representative users, since no quantitative criterion is given.",
  "[consistency] component zoneValve satisfies no requirement (possibly unnecessary)",
  "[consistency] component pump satisfies no requirement (possibly unnecessary)",
  "[consistency] component flowMeter satisfies no requirement (possibly unnecessary)"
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

