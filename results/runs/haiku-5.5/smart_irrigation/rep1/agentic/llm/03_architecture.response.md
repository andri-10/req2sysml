```json
{
  "system_name": "IrrigationSystem",
  "description": "IrrigationSystem is a zoned, sensor-driven irrigation controller. Wireless soil moisture sensor nodes report moisture per zone to an IrrigationController, which opens a zone's ZoneValve when moisture falls below a configured threshold, skips scheduled irrigation when the WeatherForecastProvider predicts more than 5 mm of rain within 24 hours, and runs the PumpUnit only while at least one valve is open. A FlowMeter measures delivered flow, which the WaterUsageLogger records as volume per zone per day and which the IrrigationController also uses to detect a burst pipe, in which case it stops the pump and raises an alarm on the AlarmIndicator. A FarmerDashboard presents moisture levels, water consumption and alarms to the farmer through a simple web interface.",
  "boundary": [
    "Inside: IrrigationController, SoilMoistureSensorNode, ZoneValve, PumpUnit, FlowMeter, WaterUsageLogger, AlarmIndicator, FarmerDashboard",
    "Outside: Farmer (user of the dashboard), WeatherForecastProvider (external forecast service), water source, field plumbing and crops, electrical mains supply"
  ],
  "components": [
    {
      "name": "IrrigationController",
      "usage_name": "irrigationController",
      "description": "Central control logic: evaluates moisture thresholds, applies the forecast-based skip rule, opens and closes zone valves, commands the pump, detects burst pipes from flow data and forwards volume and status data.",
      "parent": null,
      "ports": [
        {"name": "moistureIn", "port_type": "MoistureReadingPort", "direction": "in", "items": ["MoistureReading"]},
        {"name": "flowIn", "port_type": "FlowReadingPort", "direction": "in", "items": ["FlowReading"]},
        {"name": "forecastIn", "port_type": "ForecastPort", "direction": "in", "items": ["RainForecast"]},
        {"name": "valveOut", "port_type": "ValveCommandPort", "direction": "out", "items": ["ValveCommand"]},
        {"name": "pumpOut", "port_type": "PumpCommandPort", "direction": "out", "items": ["PumpCommand"]},
        {"name": "volumeOut", "port_type": "VolumeRecordPort", "direction": "out", "items": ["WaterVolumeRecord"]},
        {"name": "alarmOut", "port_type": "AlarmPort", "direction": "out", "items": ["AlarmSignal"]},
        {"name": "dashboardOut", "port_type": "DashboardDataPort", "direction": "out", "items": ["MoistureReading", "AlarmSignal"]}
      ],
      "attributes": [
        {"name": "moistureThreshold", "type": "Real", "value": null, "unit": "%", "source_requirement": "R-002"},
        {"name": "rainForecastLimit", "type": "Real", "value": 5, "unit": "mm", "source_requirement": "R-003"},
        {"name": "forecastLookAhead", "type": "DurationValue", "value": 24, "unit": "hours", "source_requirement": "R-003"}
      ],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "SoilMoistureSensorNode",
      "usage_name": "soilMoistureSensorNode",
      "description": "Battery-powered wireless node that measures soil moisture in one zone and reports readings to the IrrigationController.",
      "parent": null,
      "ports": [
        {"name": "moistureOut", "port_type": "MoistureReadingPort", "direction": "out", "items": ["MoistureReading"]}
      ],
      "attributes": [
        {"name": "batteryLifetime", "type": "DurationValue", "value": 2, "unit": "years", "source_requirement": "R-008"}
      ],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "ZoneValve",
      "usage_name": "zoneValve",
      "description": "Motorised valve that controls water supply to one irrigation zone.",
      "parent": null,
      "ports": [
        {"name": "valveIn", "port_type": "ValveCommandPort", "direction": "in", "items": ["ValveCommand"]}
      ],
      "attributes": [],
      "multiplicity": "1..*",
      "external": false
    },
    {
      "name": "PumpUnit",
      "usage_name": "pumpUnit",
      "description": "Pump that supplies water to the zone valves; runs only when commanded by the IrrigationController and is stopped on burst detection.",
      "parent": null,
      "ports": [
        {"name": "pumpIn", "port_type": "PumpCommandPort", "direction": "in", "items": ["PumpCommand"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FlowMeter",
      "usage_name": "flowMeter",
      "description": "Inline flow sensor on the supply main that measures delivered water flow.",
      "parent": null,
      "ports": [
        {"name": "flowOut", "port_type": "FlowReadingPort", "direction": "out", "items": ["FlowReading"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "WaterUsageLogger",
      "usage_name": "waterUsageLogger",
      "description": "Stores water volume per zone per day and provides consumption data to the dashboard.",
      "parent": null,
      "ports": [
        {"name": "volumeIn", "port_type": "VolumeRecordPort", "direction": "in", "items": ["WaterVolumeRecord"]},
        {"name": "dashboardOut", "port_type": "DashboardDataPort", "direction": "out", "items": ["WaterVolumeRecord"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "AlarmIndicator",
      "usage_name": "alarmIndicator",
      "description": "Local audible and visual alarm that signals a burst-pipe condition.",
      "parent": null,
      "ports": [
        {"name": "alarmIn", "port_type": "AlarmPort", "direction": "in", "items": ["AlarmSignal"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "FarmerDashboard",
      "usage_name": "farmerDashboard",
      "description": "Web dashboard showing soil moisture, water consumption and alarms, designed for low computer experience.",
      "parent": null,
      "ports": [
        {"name": "controllerDataIn", "port_type": "DashboardDataPort", "direction": "in", "items": ["MoistureReading", "AlarmSignal"]},
        {"name": "loggerDataIn", "port_type": "DashboardDataPort", "direction": "in", "items": ["WaterVolumeRecord"]},
        {"name": "farmerPort", "port_type": "FarmerInteractionPort", "direction": "inout", "items": ["DashboardView"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": false
    },
    {
      "name": "Farmer",
      "usage_name": "farmer",
      "description": "External actor who views the dashboard.",
      "parent": null,
      "ports": [
        {"name": "dashboardPort", "port_type": "FarmerInteractionPort", "direction": "inout", "items": ["DashboardView"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    },
    {
      "name": "WeatherForecastProvider",
      "usage_name": "weatherForecastProvider",
      "description": "External weather forecast service supplying rainfall predictions.",
      "parent": null,
      "ports": [
        {"name": "forecastOut", "port_type": "ForecastPort", "direction": "out", "items": ["RainForecast"]}
      ],
      "attributes": [],
      "multiplicity": null,
      "external": true
    }
  ],
  "port_types": [
    "MoistureReadingPort",
    "FlowReadingPort",
    "ForecastPort",
    "ValveCommandPort",
    "PumpCommandPort",
    "VolumeRecordPort",
    "AlarmPort",
    "DashboardDataPort",
    "FarmerInteractionPort"
  ],
  "interfaces": [],
  "connections": [
    {"name": "moistureToController", "source": "soilMoistureSensorNode.moistureOut", "target": "irrigationController.moistureIn", "interface": null, "description": "Wireless moisture readings per zone."},
    {"name": "forecastToController", "source": "weatherForecastProvider.forecastOut", "target": "irrigationController.forecastIn", "interface": null, "description": "Rainfall forecast used for the skip rule."},
    {"name": "flowToController", "source": "flowMeter.flowOut", "target": "irrigationController.flowIn", "interface": null, "description": "Measured flow for volume accounting and burst detection."},
    {"name": "valveCommands", "source": "irrigationController.valveOut", "target": "zoneValve.valveIn", "interface": null, "description": "Open and close commands per zone."},
    {"name": "pumpCommands", "source": "irrigationController.pumpOut", "target": "pumpUnit.pumpIn", "interface": null, "description": "Run and stop commands for the pump."},
    {"name": "volumeToLogger", "source": "irrigationController.volumeOut", "target": "waterUsageLogger.volumeIn", "interface": null, "description": "Per-zone water volume records."},
    {"name": "alarmToIndicator", "source": "irrigationController.alarmOut", "target": "alarmIndicator.alarmIn", "interface": null, "description": "Burst-pipe alarm signal."},
    {"name": "controllerToDashboard", "source": "irrigationController.dashboardOut", "target": "farmerDashboard.controllerDataIn", "interface": null, "description": "Moisture levels and alarms for display."},
    {"name": "loggerToDashboard", "source": "waterUsageLogger.dashboardOut", "target": "farmerDashboard.loggerDataIn", "interface": null, "description": "Water consumption data for display."},
    {"name": "farmerToDashboard", "source": "farmer.dashboardPort", "target": "farmerDashboard.farmerPort", "interface": null, "description": "Farmer's interaction with the web dashboard."}
  ],
  "allocations": [
    {"requirement_id": "R-001", "components": ["soilMoistureSensorNode"], "rationale": "Sensor nodes perform the soil moisture measurement in each zone."},
    {"requirement_id": "R-002", "components": ["irrigationController", "zoneValve"], "rationale": "The controller decides on threshold breach and the zone valve executes the opening."},
    {"requirement_id": "R-003", "components": ["irrigationController"], "rationale": "The controller holds the forecast rule and gates scheduled irrigation."},
    {"requirement_id": "R-004", "components": ["irrigationController", "pumpUnit"], "rationale": "The controller issues pump commands only while a valve is open; the pump runs on those commands."},
    {"requirement_id": "R-005", "components": ["waterUsageLogger", "flowMeter"], "rationale": "The flow meter measures flow and the logger accumulates volume per zone per day."},
    {"requirement_id": "R-006", "components": ["farmerDashboard"], "rationale": "The web dashboard provides the farmer's view of moisture and consumption."},
    {"requirement_id": "R-007", "components": ["irrigationController", "flowMeter", "pumpUnit", "alarmIndicator"], "rationale": "The flow meter supplies the measurement, the controller detects the burst, the pump is stopped and the alarm is raised."},
    {"requirement_id": "R-008", "components": ["soilMoistureSensorNode"], "rationale": "Battery life is a property of the sensor node power design."},
    {"requirement_id": "R-009", "components": ["farmerDashboard"], "rationale": "Dashboard usability is a property of the dashboard user interface."}
  ],
  "verifications": [
    {"name": "moistureMeasurementTest", "requirement_ids": ["R-001"], "method": "test", "description": "Compare node readings against calibrated reference soil samples in each zone."},
    {"name": "valveOpenThresholdTest", "requirement_ids": ["R-002"], "method": "test", "description": "Hardware-in-the-loop test: drop simulated moisture below threshold and confirm the correct zone valve opens."},
    {"name": "forecastSkipTest", "requirement_ids": ["R-003"], "method": "test", "description": "Inject forecasts of 4 mm and 6 mm within 24 hours and confirm scheduled irrigation is skipped only for the 6 mm case."},
    {"name": "pumpInterlockTest", "requirement_ids": ["R-004"], "method": "test", "description": "Verify the pump is never energised while all zone valves are closed, across all command sequences."},
    {"name": "waterVolumeLoggingTest", "requirement_ids": ["R-005"], "method": "test", "description": "Run known flow profiles across zones and days and compare logged volumes to the reference volume."},
    {"name": "dashboardViewDemo", "requirement_ids": ["R-006"], "method": "demonstration", "description": "Show moisture levels and water consumption on the web dashboard against live system data."},
    {"name": "burstPipeResponseTest", "requirement_ids": ["R-007"], "method": "test", "description": "Simulate a burst-pipe flow profile and confirm the pump stops and the alarm is raised within the specified time."},
    {"name": "batteryLifeAnalysis", "requirement_ids": ["R-008"], "method": "analysis", "description": "Estimate battery consumption from the node duty cycle and radio and sensor current profiles, and confirm at least two years of operation."},
    {"name": "dashboardUsabilityDemo", "requirement_ids": ["R-009"], "method": "demonstration", "description": "Have farmers with little computer experience complete core tasks on the dashboard unaided and record success and time."}
  ],
  "assumptions": [
    "Soil moisture is expressed as volumetric percent; the moisture threshold is configured per zone, and its value is not given in the source.",
    "Scheduled irrigation is driven by a schedule held in the IrrigationController; scheduling itself is not a stated requirement.",
    "The WeatherForecastProvider is an external service reached over the internet; forecast retrieval is assumed to be done by the controller.",
    "Sensor nodes communicate with the IrrigationController over a wireless link; the protocol is not specified.",
    "Zone valves are normally closed and the pump is a single shared pump supplying all zones.",
    "The FlowMeter sits on the common supply main, so per-zone volume is attributed by the controller from the open valve state.",
    "A burst pipe is detected from a flow reading that exceeds an expected limit; the limit value is not given in the source and is assumed to be configured.",
    "Alarms are delivered both locally by the AlarmIndicator and on the FarmerDashboard.",
    "The 24-hour look-ahead and 5 mm rain limit are taken directly from R-003 and are configured parameters.",
    "Battery life of two years (R-008) is taken from the requirement text; the constraint is marked as not verified in the source and should be confirmed.",
    "Multiplicity 1..* for SoilMoistureSensorNode and ZoneValve means one instance per irrigation zone, with the number of zones not fixed by the requirements.",
    "The IrrigationController and WaterUsageLogger are assumed to run on mains power, so battery constraints apply only to the sensor nodes.",
    "The WaterUsageLogger keeps data locally so consumption history is available to the dashboard; retention period is not specified."
  ]
}
```