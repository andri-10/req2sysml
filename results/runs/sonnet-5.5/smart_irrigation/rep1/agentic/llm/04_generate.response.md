```sysml
package SmartIrrigationSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def MoistureReading;
    item def WeatherForecast;
    item def ValveCommand;
    item def ValveStatus;
    item def PumpCommand;
    item def FlowMeasurement;
    item def UsageRecord;
    item def UsageSummary;
    item def AlarmNotification;
    item def ConfigurationData;
    item def DashboardData;

    // ---------------- Port definitions ----------------
    port def MoistureReportPort {
        out item moistureReading : MoistureReading;
    }
    port def ForecastPort {
        out item weatherForecast : WeatherForecast;
    }
    port def ValveCommandPort {
        out item valveCommand : ValveCommand;
    }
    port def ValveStatusPort {
        out item valveStatus : ValveStatus;
    }
    port def PumpCommandPort {
        out item pumpCommand : PumpCommand;
    }
    port def FlowPort {
        out item flowMeasurement : FlowMeasurement;
    }
    port def UsagePort {
        out item usageRecord : UsageRecord;
    }
    port def UsageQueryPort {
        out item usageSummary : UsageSummary;
    }
    port def DashboardLinkPort {
        inout item moistureReading : MoistureReading;
        inout item alarmNotification : AlarmNotification;
        inout item configurationData : ConfigurationData;
    }
    port def FarmerInterfacePort {
        inout item dashboardData : DashboardData;
        inout item configurationData : ConfigurationData;
    }

    // ---------------- Interface definitions ----------------
    interface def MoistureReportInterface {
        end sourceEnd : MoistureReportPort;
        end targetEnd : ~MoistureReportPort;
    }
    interface def ForecastInterface {
        end sourceEnd : ForecastPort;
        end targetEnd : ~ForecastPort;
    }
    interface def ValveCommandInterface {
        end sourceEnd : ValveCommandPort;
        end targetEnd : ~ValveCommandPort;
    }
    interface def ValveStatusInterface {
        end sourceEnd : ValveStatusPort;
        end targetEnd : ~ValveStatusPort;
    }
    interface def PumpCommandInterface {
        end sourceEnd : PumpCommandPort;
        end targetEnd : ~PumpCommandPort;
    }
    interface def FlowInterface {
        end sourceEnd : FlowPort;
        end targetEnd : ~FlowPort;
    }
    interface def UsageInterface {
        end sourceEnd : UsagePort;
        end targetEnd : ~UsagePort;
    }
    interface def UsageQueryInterface {
        end sourceEnd : UsageQueryPort;
        end targetEnd : ~UsageQueryPort;
    }
    interface def DashboardLinkInterface {
        end sourceEnd : DashboardLinkPort;
        end targetEnd : ~DashboardLinkPort;
    }
    interface def FarmerInterface {
        end sourceEnd : FarmerInterfacePort;
        end targetEnd : ~FarmerInterfacePort;
    }

    // ---------------- Component definitions ----------------
    part def SoilMoistureSensorNode {
        port moistureOut : MoistureReportPort;
        attribute minBatteryLifeYears : Real = 2;
    }

    part def IrrigationController {
        port moistureIn : ~MoistureReportPort;
        port forecastIn : ~ForecastPort;
        port valveCmdOut : ValveCommandPort;
        port valveStatusIn : ~ValveStatusPort;
        port pumpCmdOut : PumpCommandPort;
        port flowIn : ~FlowPort;
        port usageOut : UsagePort;
        port dashboardLink : DashboardLinkPort;
        attribute moistureThreshold : Real;
        attribute rainSkipThreshold : LengthValue = 0.005 [m];
        attribute forecastHorizon : DurationValue = 24 [h];
        attribute forecastRain : LengthValue;
        attribute irrigationSkipped : Boolean;
    }

    part def ZoneValve {
        port valveCmdIn : ~ValveCommandPort;
        port valveStatusOut : ValveStatusPort;
    }

    part def IrrigationPump {
        port pumpCmdIn : ~PumpCommandPort;
    }

    part def FlowMeter {
        port flowOut : FlowPort;
    }

    part def WaterUsageLog {
        port usageIn : ~UsagePort;
        port usageQueryOut : UsageQueryPort;
    }

    part def WebDashboard {
        port controllerLink : ~DashboardLinkPort;
        port usageIn : ~UsageQueryPort;
        port farmerAccess : FarmerInterfacePort;
    }

    part def Farmer {
        port dashboardAccess : ~FarmerInterfacePort;
    }

    part def WeatherForecastService {
        port forecastOut : ForecastPort;
    }

    // ---------------- System ----------------
    part def SmartIrrigationSystem {
        part soilMoistureSensor : SoilMoistureSensorNode[1..*];
        part irrigationController : IrrigationController;
        part zoneValve : ZoneValve[1..*];
        part pump : IrrigationPump;
        part flowMeter : FlowMeter;
        part waterUsageLog : WaterUsageLog;
        part webDashboard : WebDashboard;

        // External actors / systems (outside the system boundary)
        part farmer : Farmer;
        part weatherService : WeatherForecastService;

        interface moistureReporting : MoistureReportInterface connect
            sourceEnd ::> soilMoistureSensor.moistureOut to targetEnd ::> irrigationController.moistureIn;
        interface forecastFeed : ForecastInterface connect
            sourceEnd ::> weatherService.forecastOut to targetEnd ::> irrigationController.forecastIn;
        interface valveCommanding : ValveCommandInterface connect
            sourceEnd ::> irrigationController.valveCmdOut to targetEnd ::> zoneValve.valveCmdIn;
        interface valveStatusReporting : ValveStatusInterface connect
            sourceEnd ::> zoneValve.valveStatusOut to targetEnd ::> irrigationController.valveStatusIn;
        interface pumpCommanding : PumpCommandInterface connect
            sourceEnd ::> irrigationController.pumpCmdOut to targetEnd ::> pump.pumpCmdIn;
        interface flowMeasurementFeed : FlowInterface connect
            sourceEnd ::> flowMeter.flowOut to targetEnd ::> irrigationController.flowIn;
        interface usageRecording : UsageInterface connect
            sourceEnd ::> irrigationController.usageOut to targetEnd ::> waterUsageLog.usageIn;
        interface usageQuery : UsageQueryInterface connect
            sourceEnd ::> waterUsageLog.usageQueryOut to targetEnd ::> webDashboard.usageIn;
        interface dashboardData : DashboardLinkInterface connect
            sourceEnd ::> irrigationController.dashboardLink to targetEnd ::> webDashboard.controllerLink;
        interface farmerUi : FarmerInterface connect
            sourceEnd ::> webDashboard.farmerAccess to targetEnd ::> farmer.dashboardAccess;
    }

    part smartIrrigationSystem : SmartIrrigationSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openValveBelowThreshold {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
    }

    requirement <'R-003'> skipIrrigationOnRainForecast {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : IrrigationController;
        attribute rainLimit : LengthValue = 0.005 [m];
        attribute horizon : DurationValue = 24 [h];
        require constraint { controller.forecastHorizon == horizon }
        require constraint { controller.forecastRain > rainLimit implies controller.irrigationSkipped }
    }

    requirement <'R-004'> pumpOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
    }

    requirement <'R-005'> recordWaterUsage {
        doc /* The system shall record the water volume used per zone and per day. */
    }

    requirement <'R-006'> webDashboardView {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
    }

    requirement <'R-007'> burstPipeResponse {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
    }

    requirement <'R-008'> sensorBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sensor : SoilMoistureSensorNode;
        attribute requiredLifeYears : Real = 2;
        require constraint { sensor.minBatteryLifeYears >= requiredLifeYears }
    }

    requirement <'R-009'> dashboardSimplicity {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureSoilMoisture by smartIrrigationSystem.soilMoistureSensor;
    satisfy openValveBelowThreshold by smartIrrigationSystem.irrigationController;
    satisfy openValveBelowThreshold by smartIrrigationSystem.zoneValve;
    satisfy skipIrrigationOnRainForecast by smartIrrigationSystem.irrigationController;
    satisfy pumpOnlyWithOpenValve by smartIrrigationSystem.irrigationController;
    satisfy recordWaterUsage by smartIrrigationSystem.waterUsageLog;
    satisfy webDashboardView by smartIrrigationSystem.webDashboard;
    satisfy burstPipeResponse by smartIrrigationSystem.irrigationController;
    satisfy burstPipeResponse by smartIrrigationSystem.flowMeter;
    satisfy sensorBatteryLife by smartIrrigationSystem.soilMoistureSensor;
    satisfy dashboardSimplicity by smartIrrigationSystem.webDashboard;

    // ---------------- Verification ----------------
    verification verifyMoistureMeasurement {
        doc /* Test: place sensor nodes in soil at known moisture levels in several zones and compare reported readings with a reference measurement. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify measureSoilMoisture;
        }
    }

    verification verifyThresholdValveOpening {
        doc /* Test: inject moisture readings above and below the configured threshold and check that only that zone's valve opens. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify openValveBelowThreshold;
        }
    }

    verification verifyRainForecastSkip {
        doc /* Test: feed forecasts of 4.9, 5.0 and 5.1 mm within 24 h during a scheduled run and check that irrigation is skipped only above 5 mm. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify skipIrrigationOnRainForecast;
        }
    }

    verification verifyPumpOnlyWithOpenValve {
        doc /* Test: exercise all valve open and closed combinations and check that the pump runs only when at least one valve is open. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify pumpOnlyWithOpenValve;
        }
    }

    verification verifyUsageRecording {
        doc /* Test: run known flow volumes through several zones across a day boundary and check the stored per-zone, per-day totals. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify recordWaterUsage;
        }
    }

    verification verifyDashboardContent {
        doc /* Demonstration: show current moisture per zone and water consumption per zone and day on the web dashboard. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify webDashboardView;
        }
    }

    verification verifyBurstPipeResponse {
        doc /* Test: simulate a flow profile indicating a burst pipe while the pump runs and check that the pump stops and an alarm reaches the dashboard. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify burstPipeResponse;
        }
    }

    verification verifyBatteryLife {
        doc /* Analysis: compute the sensor node energy budget from current draw per duty-cycle state and battery capacity and show a life of at least two years. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify sensorBatteryLife;
        }
    }

    verification verifyDashboardUsability {
        doc /* Demonstration: representative farmers with little computer experience complete the tasks of viewing moisture and consumption. */
        subject testSubject : SmartIrrigationSystem;
        objective {
            verify dashboardSimplicity;
        }
    }
}
```