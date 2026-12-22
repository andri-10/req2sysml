```sysml
package SmartOrchardIrrigationModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def SoilMoistureReading;
    item def FlowReading;
    item def ValveCommand;
    item def PumpCommand;
    item def WeatherForecast {
        attribute predictedRainfallMm : Real;   // mm
    }
    item def WaterUsageRecord;
    item def IrrigationStatus;
    item def Alarm;

    // ---------- Port definitions ----------
    port def MoistureReadingPort { out item reading : SoilMoistureReading; }
    port def ForecastPort { out item forecast : WeatherForecast; }
    port def ValveCommandPort { out item command : ValveCommand; }
    port def PumpCommandPort { out item command : PumpCommand; }
    port def FlowReadingPort { out item reading : FlowReading; }
    port def UsagePort { out item usage : WaterUsageRecord; }
    port def AlarmPort { out item alarm : Alarm; }
    port def DashboardPort { inout item status : IrrigationStatus; }

    // ---------- Internal part definitions ----------
    part def SoilMoistureSensorNode {
        doc /* Battery-powered sensor node that measures soil moisture in one orchard zone and reports readings to the irrigation controller and dashboard. */
        attribute batteryLifeYears : Real;   // years
        port moistureOut : MoistureReadingPort;
    }

    part def IrrigationController {
        doc /* Holds the moisture threshold and irrigation schedule. Compares readings against the threshold, opens or closes zone valves, requests pump operation, and skips scheduled irrigation when the forecast predicts more than 5 mm of rain in the next 24 hours. */
        attribute moistureThreshold : Real;          // %, configured per zone (value not specified in source)
        attribute rainSkipThresholdMm : Real = 5;    // mm
        attribute forecastHorizonHours : Real = 24;  // hours
        attribute forecastRainfallMm : Real;         // mm, latest predicted rainfall
        port moistureIn : ~MoistureReadingPort [6];
        port forecastIn : ~ForecastPort;
        port valveCommandOut : ValveCommandPort [6];
        port pumpCommandOut : PumpCommandPort;
        port statusOut : DashboardPort;
    }

    part def ZoneValveActuator {
        doc /* Electrically actuated valve that opens or closes the water supply to one orchard zone on command. */
        port commandIn : ~ValveCommandPort;
        port flowOut : FlowReadingPort;
    }

    part def PumpController {
        doc /* Drives the pump. Runs the pump only while at least one zone valve is open, and stops the pump and raises an alarm when the flow indicates a burst pipe. */
        port commandIn : ~PumpCommandPort;
        port flowIn : ~FlowReadingPort;
        port alarmOut : AlarmPort;
    }

    part def FlowMonitor {
        doc /* Measures water flow in the supply line, detects burst-pipe flow patterns, and forwards volume readings for usage recording. */
        port flowIn : ~FlowReadingPort [6];
        port flowOut : FlowReadingPort;
        port usageOut : UsagePort;
    }

    part def WaterUsageLedger {
        doc /* Accumulates metered volume per zone and per day and stores the daily totals for dashboard retrieval. */
        port usageIn : ~UsagePort;
        port usageOut : UsagePort;
    }

    part def FarmerDashboard {
        doc /* Web interface showing soil moisture levels, water consumption, irrigation status, and alarms, designed for farmers with limited computer experience. */
        port moistureIn : ~MoistureReadingPort [6];
        port usageIn : ~UsagePort;
        port statusIn : ~DashboardPort;
        port alarmIn : ~AlarmPort;
        port userPort : DashboardPort;
    }

    // ---------- External part definitions ----------
    part def Farmer {
        doc /* External user who views the dashboard and receives alarms. */
        port dashboardPort : ~DashboardPort;
    }

    part def WeatherForecastService {
        doc /* External service that publishes rainfall forecasts for the orchard location. */
        port forecastOut : ForecastPort;
    }

    // ---------- System definition ----------
    part def SmartOrchardIrrigation {
        doc /* Logical architecture for an automated six-zone orchard irrigation system. */
        part soilMoistureSensorNodes : SoilMoistureSensorNode [6];
        part irrigationController : IrrigationController;
        part zoneValveActuators : ZoneValveActuator [6];
        part pumpController : PumpController;
        part flowMonitor : FlowMonitor;
        part waterUsageLedger : WaterUsageLedger;
        part farmerDashboard : FarmerDashboard;

        connection moistureToController connect soilMoistureSensorNodes.moistureOut to irrigationController.moistureIn;
        connection moistureToDashboard connect soilMoistureSensorNodes.moistureOut to farmerDashboard.moistureIn;
        connection valveCommands connect irrigationController.valveCommandOut to zoneValveActuators.commandIn;
        connection pumpCommands connect irrigationController.pumpCommandOut to pumpController.commandIn;
        connection flowToPumpController connect flowMonitor.flowOut to pumpController.flowIn;
        connection valveFlowToMonitor connect zoneValveActuators.flowOut to flowMonitor.flowIn;
        connection usageToLedger connect flowMonitor.usageOut to waterUsageLedger.usageIn;
        connection usageToDashboard connect waterUsageLedger.usageOut to farmerDashboard.usageIn;
        connection statusToDashboard connect irrigationController.statusOut to farmerDashboard.statusIn;
        connection alarmToDashboard connect pumpController.alarmOut to farmerDashboard.alarmIn;
    }

    // ---------- Context (system plus external actors) ----------
    part def OrchardIrrigationContext {
        part system : SmartOrchardIrrigation;
        part farmer : Farmer;
        part weatherForecastService : WeatherForecastService;

        connection forecastToController connect weatherForecastService.forecastOut to system.irrigationController.forecastIn;
        connection farmerAccess connect farmer.dashboardPort to system.farmerDashboard.userPort;
    }

    part orchardContext : OrchardIrrigationContext;

    // ---------- Requirements ----------
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openZoneValveBelowThreshold {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
    }

    requirement <'R-003'> skipIrrigationOnRainForecast {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : IrrigationController;
        require constraint rainSkipCondition {
            controller.forecastRainfallMm > controller.rainSkipThresholdMm
            and controller.forecastHorizonHours == 24
        }
    }

    requirement <'R-004'> pumpRunsOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
    }

    requirement <'R-005'> recordWaterUsagePerZoneDay {
        doc /* The system shall record the water volume used per zone and per day. */
    }

    requirement <'R-006'> farmerViewsDashboard {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
    }

    requirement <'R-007'> stopPumpOnBurstPipe {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
    }

    requirement <'R-008'> sensorBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sensorNode : SoilMoistureSensorNode;
        require constraint batteryLifeCondition {
            sensorNode.batteryLifeYears >= 2
        }
    }

    requirement <'R-009'> dashboardSimpleToUse {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
    }

    // ---------- Satisfy (allocations) ----------
    satisfy measureSoilMoisture by orchardContext.system.soilMoistureSensorNodes;

    satisfy openZoneValveBelowThreshold by orchardContext.system.irrigationController;
    satisfy openZoneValveBelowThreshold by orchardContext.system.zoneValveActuators;

    satisfy skipIrrigationOnRainForecast by orchardContext.system.irrigationController;

    satisfy pumpRunsOnlyWithOpenValve by orchardContext.system.pumpController;

    satisfy recordWaterUsagePerZoneDay by orchardContext.system.waterUsageLedger;

    satisfy farmerViewsDashboard by orchardContext.system.farmerDashboard;

    satisfy stopPumpOnBurstPipe by orchardContext.system.pumpController;
    satisfy stopPumpOnBurstPipe by orchardContext.system.flowMonitor;

    satisfy sensorBatteryLife by orchardContext.system.soilMoistureSensorNodes;

    satisfy dashboardSimpleToUse by orchardContext.system.farmerDashboard;

    // ---------- Verification cases ----------
    verification moistureMeasurementTest {
        doc /* Method: test. Apply known moisture reference conditions to each of the six sensor nodes and confirm each reports the correct zone reading. */
        subject sut : SmartOrchardIrrigation;
        objective { verify measureSoilMoisture; }
    }

    verification valveOpenThresholdTest {
        doc /* Method: test. Simulate moisture readings above and below the configured threshold for each zone and confirm the valve opens only when the reading is below threshold. */
        subject sut : SmartOrchardIrrigation;
        objective { verify openZoneValveBelowThreshold; }
    }

    verification rainSkipForecastTest {
        doc /* Method: test. Inject forecasts with rainfall of 4 mm, 5 mm, and 6 mm within 24 hours and confirm scheduled irrigation is skipped only for forecasts above 5 mm. */
        subject sut : SmartOrchardIrrigation;
        objective { verify skipIrrigationOnRainForecast; }
    }

    verification pumpInterlockTest {
        doc /* Method: test. Run irrigation cycles with all valves closed and with at least one open, and confirm the pump runs only in the latter case. */
        subject sut : SmartOrchardIrrigation;
        objective { verify pumpRunsOnlyWithOpenValve; }
    }

    verification dailyUsageRecordTest {
        doc /* Method: test. Run a known volume through each zone over a simulated day and confirm the ledger records the correct per-zone and per-day totals. */
        subject sut : SmartOrchardIrrigation;
        objective { verify recordWaterUsagePerZoneDay; }
    }

    verification dashboardViewDemonstration {
        doc /* Method: demonstration. Demonstrate that the dashboard displays current soil moisture levels and water consumption per zone. */
        subject sut : SmartOrchardIrrigation;
        objective { verify farmerViewsDashboard; }
    }

    verification burstPipeResponseTest {
        doc /* Method: test. Inject a burst-pipe flow profile during pump operation and confirm the pump stops and an alarm appears on the dashboard. */
        subject sut : SmartOrchardIrrigation;
        objective { verify stopPumpOnBurstPipe; }
    }

    verification sensorBatteryLifeAnalysis {
        doc /* Method: analysis. Estimate battery life from the sensor's current draw profile, measurement interval, and battery capacity, and confirm at least two years. */
        subject sut : SmartOrchardIrrigation;
        objective { verify sensorBatteryLife; }
    }

    verification dashboardUsabilityDemonstration {
        doc /* Method: demonstration. Have target farmers with little computer experience complete standard tasks (view moisture, view usage, read an alarm) on the dashboard and record success and time. */
        subject sut : SmartOrchardIrrigation;
        objective { verify dashboardSimpleToUse; }
    }
}
```