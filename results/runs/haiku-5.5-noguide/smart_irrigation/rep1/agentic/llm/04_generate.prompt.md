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
  "normalized_text": "The system shall measure the soil moisture in each of the six orchard zones.",
  "type": "functional",
  "subtype": null,
  "constraints": []
 },
 {
  "id": "R-002",
  "original_text": "The system shall open the valve of a zone when its soil moisture falls below the configured threshold.",
  "normalized_text": "The system shall open the valve of a zone when the measured soil moisture of that zone falls below the configured threshold.",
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
    "parameter": "forecast predicted rainfall",
    "operator": ">",
    "value": "5",
    "unit": "mm",
    "source_quote": "predicts more than 5 mm of rain",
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
  "normalized_text": "The system shall allow the farmer to view soil moisture levels and water consumption on a web dashboard.",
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
  "subtype": "reliability",
  "constraints": []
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
 "system_name": "SmartOrchardIrrigation",
 "description": "A logical architecture for an automated six-zone orchard irrigation system. Soil moisture sensor nodes measure each zone and report to an irrigation controller, which opens zone valves when moisture falls below the configured threshold and suppresses scheduled irrigation when the forecast predicts more than 5 mm of rain within 24 hours. A pump controller runs the pump only while at least one valve is open and stops it on a burst-pipe indication from the flow monitor, which also raises an alarm. A water usage ledger records per-zone, per-day volume, and a web dashboard lets the farmer view moisture and consumption. The farmer and the weather forecast service are external actors.",
 "boundary": [
  "Inside: soilMoistureSensorNode (one per zone), irrigationController, zoneValveActuator (one per zone), pumpController, flowMonitor, waterUsageLedger, farmerDashboard",
  "Outside: farmer (external user who operates and views the dashboard), weatherForecastService (external source of rain forecasts), water supply and physical pipework/pump hardware, and the orchard zones themselves"
 ],
 "components": [
  {
   "name": "SoilMoistureSensorNode",
   "usage_name": "soilMoistureSensorNode",
   "description": "Battery-powered sensor node that measures soil moisture in one orchard zone and reports readings to the irrigation controller and dashboard.",
   "ports": [
    {
     "name": "moistureOut",
     "port_type": "MoistureReadingPort",
     "direction": "out",
     "items": [
      "SoilMoistureReading"
     ]
    }
   ],
   "attributes": [
    {
     "name": "batteryLifeYears",
     "type": "Real",
     "unit": "years",
     "source_requirement": "R-008"
    }
   ],
   "multiplicity": "6",
   "external": false
  },
  {
   "name": "IrrigationController",
   "usage_name": "irrigationController",
   "description": "Holds the moisture threshold and irrigation schedule. Compares readings against the threshold, opens or closes zone valves, requests pump operation, and skips scheduled irrigation when the forecast predicts more than 5 mm of rain in the next 24 hours.",
   "ports": [
    {
     "name": "moistureIn",
     "port_type": "MoistureReadingPort",
     "direction": "in",
     "items": [
      "SoilMoistureReading"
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
     "name": "valveCommandOut",
     "port_type": "ValveCommandPort",
     "direction": "out",
     "items": [
      "ValveCommand"
     ]
    },
    {
     "name": "pumpCommandOut",
     "port_type": "PumpCommandPort",
     "direction": "out",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "statusOut",
     "port_type": "DashboardPort",
     "direction": "out",
     "items": [
      "IrrigationStatus"
     ]
    }
   ],
   "attributes": [
    {
     "name": "moistureThreshold",
     "type": "Real",
     "unit": "%",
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
     "unit": "hours",
     "source_requirement": "R-003"
    }
   ],
   "external": false
  },
  {
   "name": "ZoneValveActuator",
   "usage_name": "zoneValveActuator",
   "description": "Electrically actuated valve that opens or closes the water supply to one orchard zone on command.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "ValveCommandPort",
     "direction": "in",
     "items": [
      "ValveCommand"
     ]
    },
    {
     "name": "flowOut",
     "port_type": "FlowReadingPort",
     "direction": "out",
     "items": [
      "FlowReading"
     ]
    }
   ],
   "attributes": [],
   "multiplicity": "6",
   "external": false
  },
  {
   "name": "PumpController",
   "usage_name": "pumpController",
   "description": "Drives the pump. Runs the pump only while at least one zone valve is open, and stops the pump and raises an alarm when the flow indicates a burst pipe.",
   "ports": [
    {
     "name": "commandIn",
     "port_type": "PumpCommandPort",
     "direction": "in",
     "items": [
      "PumpCommand"
     ]
    },
    {
     "name": "flowIn",
     "port_type": "FlowReadingPort",
     "direction": "in",
     "items": [
      "FlowReading"
     ]
    },
    {
     "name": "alarmOut",
     "port_type": "AlarmPort",
     "direction": "out",
     "items": [
      "Alarm"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FlowMonitor",
   "usage_name": "flowMonitor",
   "description": "Measures water flow in the supply line, detects burst-pipe flow patterns, and forwards volume readings for usage recording.",
   "ports": [
    {
     "name": "flowIn",
     "port_type": "FlowReadingPort",
     "direction": "in",
     "items": [
      "FlowReading"
     ]
    },
    {
     "name": "flowOut",
     "port_type": "FlowReadingPort",
     "direction": "out",
     "items": [
      "FlowReading"
     ]
    },
    {
     "name": "usageOut",
     "port_type": "UsagePort",
     "direction": "out",
     "items": [
      "WaterUsageRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "WaterUsageLedger",
   "usage_name": "waterUsageLedger",
   "description": "Accumulates metered volume per zone and per day and stores the daily totals for dashboard retrieval.",
   "ports": [
    {
     "name": "usageIn",
     "port_type": "UsagePort",
     "direction": "in",
     "items": [
      "WaterUsageRecord"
     ]
    },
    {
     "name": "usageOut",
     "port_type": "UsagePort",
     "direction": "out",
     "items": [
      "WaterUsageRecord"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "FarmerDashboard",
   "usage_name": "farmerDashboard",
   "description": "Web interface showing soil moisture levels, water consumption, irrigation status, and alarms, designed for farmers with limited computer experience.",
   "ports": [
    {
     "name": "moistureIn",
     "port_type": "MoistureReadingPort",
     "direction": "in",
     "items": [
      "SoilMoistureReading"
     ]
    },
    {
     "name": "usageIn",
     "port_type": "UsagePort",
     "direction": "in",
     "items": [
      "WaterUsageRecord"
     ]
    },
    {
     "name": "statusIn",
     "port_type": "DashboardPort",
     "direction": "in",
     "items": [
      "IrrigationStatus"
     ]
    },
    {
     "name": "alarmIn",
     "port_type": "AlarmPort",
     "direction": "in",
     "items": [
      "Alarm"
     ]
    },
    {
     "name": "userPort",
     "port_type": "DashboardPort",
     "direction": "inout",
     "items": [
      "IrrigationStatus"
     ]
    }
   ],
   "attributes": [],
   "external": false
  },
  {
   "name": "Farmer",
   "usage_name": "farmer",
   "description": "External user who views the dashboard and receives alarms.",
   "ports": [
    {
     "name": "dashboardPort",
     "port_type": "DashboardPort",
     "direction": "inout",
     "items": [
      "IrrigationStatus"
     ]
    }
   ],
   "attributes": [],
   "external": true
  },
  {
   "name": "WeatherForecastService",
   "usage_name": "weatherForecastService",
   "description": "External service that publishes rainfall forecasts for the orchard location.",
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
  "MoistureReadingPort",
  "ForecastPort",
  "ValveCommandPort",
  "PumpCommandPort",
  "FlowReadingPort",
  "UsagePort",
  "AlarmPort",
  "DashboardPort"
 ],
 "interfaces": [],
 "connections": [
  {
   "name": "moistureToController",
   "source": "soilMoistureSensorNode.moistureOut",
   "target": "irrigationController.moistureIn",
   "description": "Per-zone moisture readings delivered to the controller for threshold comparison."
  },
  {
   "name": "moistureToDashboard",
   "source": "soilMoistureSensorNode.moistureOut",
   "target": "farmerDashboard.moistureIn",
   "description": "Per-zone moisture readings shown to the farmer."
  },
  {
   "name": "forecastToController",
   "source": "weatherForecastService.forecastOut",
   "target": "irrigationController.forecastIn",
   "description": "Rainfall forecast used to skip scheduled irrigation."
  },
  {
   "name": "valveCommands",
   "source": "irrigationController.valveCommandOut",
   "target": "zoneValveActuator.commandIn",
   "description": "Open and close commands for each zone valve."
  },
  {
   "name": "pumpCommands",
   "source": "irrigationController.pumpCommandOut",
   "target": "pumpController.commandIn",
   "description": "Pump run requests, derived from valve states."
  },
  {
   "name": "flowToPumpController",
   "source": "flowMonitor.flowOut",
   "target": "pumpController.flowIn",
   "description": "Flow measurements used for burst-pipe detection."
  },
  {
   "name": "valveFlowToMonitor",
   "source": "zoneValveActuator.flowOut",
   "target": "flowMonitor.flowIn",
   "description": "Flow from zone outlets into the flow monitor."
  },
  {
   "name": "usageToLedger",
   "source": "flowMonitor.usageOut",
   "target": "waterUsageLedger.usageIn",
   "description": "Metered volume per zone passed to the ledger."
  },
  {
   "name": "usageToDashboard",
   "source": "waterUsageLedger.usageOut",
   "target": "farmerDashboard.usageIn",
   "description": "Daily per-zone water consumption shown to the farmer."
  },
  {
   "name": "statusToDashboard",
   "source": "irrigationController.statusOut",
   "target": "farmerDashboard.statusIn",
   "description": "Irrigation status (including rain-skip decisions) shown to the farmer."
  },
  {
   "name": "alarmToDashboard",
   "source": "pumpController.alarmOut",
   "target": "farmerDashboard.alarmIn",
   "description": "Burst-pipe alarm displayed to the farmer."
  },
  {
   "name": "farmerAccess",
   "source": "farmer.dashboardPort",
   "target": "farmerDashboard.userPort",
   "description": "Farmer interaction with the web dashboard."
  }
 ],
 "allocations": [
  {
   "requirement_id": "R-001",
   "components": [
    "soilMoistureSensorNode"
   ],
   "rationale": "The sensor node is the element that physically measures soil moisture in each zone."
  },
  {
   "requirement_id": "R-002",
   "components": [
    "irrigationController",
    "zoneValveActuator"
   ],
   "rationale": "The controller decides, based on the configured threshold, that a zone needs water; the zone valve actuator physically opens the valve. Both are genuinely needed."
  },
  {
   "requirement_id": "R-003",
   "components": [
    "irrigationController"
   ],
   "rationale": "The controller owns the irrigation schedule and receives the forecast, so it is the component that skips scheduled irrigation."
  },
  {
   "requirement_id": "R-004",
   "components": [
    "pumpController"
   ],
   "rationale": "The pump controller is the only component that switches the pump, so it enforces the run-only-while-a-valve-is-open condition."
  },
  {
   "requirement_id": "R-005",
   "components": [
    "waterUsageLedger"
   ],
   "rationale": "The ledger aggregates metered volume per zone and per day and stores the records."
  },
  {
   "requirement_id": "R-006",
   "components": [
    "farmerDashboard"
   ],
   "rationale": "The web dashboard is the farmer's view of moisture levels and water consumption."
  },
  {
   "requirement_id": "R-007",
   "components": [
    "pumpController",
    "flowMonitor"
   ],
   "rationale": "The flow monitor detects the burst-pipe flow signature from measured flow; the pump controller stops the pump and raises the alarm. Both are genuinely needed."
  },
  {
   "requirement_id": "R-008",
   "components": [
    "soilMoistureSensorNode"
   ],
   "rationale": "Battery life is a property of the battery-powered sensor node, driven by its measurement and transmission duty cycle."
  },
  {
   "requirement_id": "R-009",
   "components": [
    "farmerDashboard"
   ],
   "rationale": "Usability of the farmer-facing interface is determined by the dashboard design."
  }
 ],
 "verifications": [
  {
   "name": "moistureMeasurementTest",
   "requirement_ids": [
    "R-001"
   ],
   "method": "test",
   "description": "Apply known moisture reference conditions to each of the six sensor nodes and confirm each reports the correct zone reading."
  },
  {
   "name": "valveOpenThresholdTest",
   "requirement_ids": [
    "R-002"
   ],
   "method": "test",
   "description": "Simulate moisture readings above and below the configured threshold for each zone and confirm the valve opens only when the reading is below threshold."
  },
  {
   "name": "rainSkipForecastTest",
   "requirement_ids": [
    "R-003"
   ],
   "method": "test",
   "description": "Inject forecasts with rainfall of 4 mm, 5 mm, and 6 mm within 24 hours and confirm scheduled irrigation is skipped only for forecasts above 5 mm."
  },
  {
   "name": "pumpInterlockTest",
   "requirement_ids": [
    "R-004"
   ],
   "method": "test",
   "description": "Run irrigation cycles with all valves closed and with at least one open, and confirm the pump runs only in the latter case."
  },
  {
   "name": "dailyUsageRecordTest",
   "requirement_ids": [
    "R-005"
   ],
   "method": "test",
   "description": "Run a known volume through each zone over a simulated day and confirm the ledger records the correct per-zone and per-day totals."
  },
  {
   "name": "dashboardViewDemonstration",
   "requirement_ids": [
    "R-006"
   ],
   "method": "demonstration",
   "description": "Demonstrate that the dashboard displays current soil moisture levels and water consumption per zone."
  },
  {
   "name": "burstPipeResponseTest",
   "requirement_ids": [
    "R-007"
   ],
   "method": "test",
   "description": "Inject a burst-pipe flow profile during pump operation and confirm the pump stops and an alarm appears on the dashboard."
  },
  {
   "name": "sensorBatteryLifeAnalysis",
   "requirement_ids": [
    "R-008"
   ],
   "method": "analysis",
   "description": "Estimate battery life from the sensor's current draw profile, measurement interval, and battery capacity, and confirm at least two years."
  },
  {
   "name": "dashboardUsabilityDemonstration",
   "requirement_ids": [
    "R-009"
   ],
   "method": "demonstration",
   "description": "Have target farmers with little computer experience complete standard tasks (view moisture, view usage, read an alarm) on the dashboard and record success and time."
  }
 ],
 "assumptions": [
  "Soil moisture is expressed as a percentage volumetric water content; the threshold unit and value are configured per zone and not given in the source.",
  "Each zone has one sensor node and one valve, giving six of each.",
  "The pump supplies all six zones through a shared supply line, and a single flow monitor sits on that line.",
  "Zone-level water volume is derived from valve state and flow measurement, which assumes zones can be distinguished by their open valve during flow.",
  "The weather forecast is obtained from an external service over a network connection that the system polls or subscribes to; the polling interval is not specified.",
  "Alarms are delivered through the farmer dashboard only; no SMS, email, or audible alarm is required by the source.",
  "Sensor nodes communicate wirelessly with the irrigation controller; the communication protocol is not specified.",
  "The two-year battery requirement (R-008) assumes a standard battery set and a moderate reporting interval, which are not specified in the source.",
  "The irrigation controller holds the schedule, threshold, and rain-skip configuration, and configuration is set through the dashboard; the source does not specify how configuration is entered.",
  "The dashboard is a single-farm web application with no multi-user or role-based access requirement stated.",
  "Burst-pipe detection uses a flow-rate threshold or pattern defined during commissioning; the detection criterion is not specified in the source."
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

