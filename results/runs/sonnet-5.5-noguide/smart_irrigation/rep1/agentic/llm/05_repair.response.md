```sysml
package SmartIrrigationSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------- Basic value types ----------
    attribute def DurationValue :> ScalarValues::Real;
    attribute def RainfallValue :> ScalarValues::Real;

    // ---------- Items ----------
    item def MoistureReading;
    item def ValveCommand;
    item def PumpCommand;
    item def FlowReading;
    item def WeatherForecast;
    item def ConfigurationSetting;
    item def WaterVolumeRecord;
    item def BurstPipeAlarm;
    item def DataQuery;
    item def HistoryData;
    item def DisplayContent;
    item def UserInput;

    // ---------- Port definitions ----------
    port def MoistureReportPort { out item moisture : MoistureReading; }
    port def ValveCommandPort { in item valveCommand : ValveCommand; }
    port def PumpCommandPort { in item pumpCommand : PumpCommand; }
    port def FlowReportPort { out item flowReading : FlowReading; }
    port def ForecastPort { out item forecast : WeatherForecast; }
    port def ConfigPort { out item setting : ConfigurationSetting; }
    port def RecordPort {
        out item moisture : MoistureReading;
        out item volume : WaterVolumeRecord;
    }
    port def AlarmPort { out item alarm : BurstPipeAlarm; }
    port def DataQueryPort {
        inout item query : DataQuery;
        inout item history : HistoryData;
    }
    port def UserInterfacePort {
        inout item content : DisplayContent;
        inout item input : UserInput;
    }

    // Conjugated usage helpers are used via ~ in part definitions.

    // ---------- Interface definitions ----------
    interface def MoistureReportInterface {
        end supplier : MoistureReportPort;
        end consumer : ~MoistureReportPort;
    }
    interface def ValveCommandInterface {
        end supplier : ~ValveCommandPort;
        end consumer : ValveCommandPort;
    }
    interface def PumpCommandInterface {
        end supplier : ~PumpCommandPort;
        end consumer : PumpCommandPort;
    }
    interface def FlowReportInterface {
        end supplier : FlowReportPort;
        end consumer : ~FlowReportPort;
    }
    interface def ForecastInterface {
        end supplier : ForecastPort;
        end consumer : ~ForecastPort;
    }
    interface def ConfigInterface {
        end supplier : ConfigPort;
        end consumer : ~ConfigPort;
    }
    interface def RecordInterface {
        end supplier : RecordPort;
        end consumer : ~RecordPort;
    }
    interface def AlarmInterface {
        end supplier : AlarmPort;
        end consumer : ~AlarmPort;
    }
    interface def DataQueryInterface {
        end requester : DataQueryPort;
        end provider : ~DataQueryPort;
    }
    interface def UserInterface {
        end user : UserInterfacePort;
        end device : ~UserInterfacePort;
    }

    // ---------- Part definitions ----------
    part def SoilMoistureSensorNode {
        attribute batteryLife : DurationValue;   // years
        port moistureOut : MoistureReportPort;
    }

    part def ZoneValve {
        port cmdIn : ValveCommandPort;
    }

    part def Pump {
        port cmdIn : PumpCommandPort;
    }

    part def FlowMeter {
        port flowOut : FlowReportPort;
    }

    part def IrrigationController {
        attribute moistureThreshold : ScalarValues::Real;
        attribute rainSkipThreshold : RainfallValue;  // mm
        attribute forecastHorizon : DurationValue;    // hours
        port moistureIn : ~MoistureReportPort;
        port flowIn : ~FlowReportPort;
        port forecastIn : ~ForecastPort;
        port configIn : ~ConfigPort;
        port valveCmdOut : ~ValveCommandPort;
        port pumpCmdOut : ~PumpCommandPort;
        port recordOut : RecordPort;
        port alarmOut : AlarmPort;
    }

    part def IrrigationDataStore {
        attribute volumeAggregationPeriod : DurationValue;  // days
        port recordIn : ~RecordPort;
        port queryPort : DataQueryPort;
    }

    part def WebDashboard {
        port dataPort : DataQueryPort;
        port alarmIn : ~AlarmPort;
        port configOut : ConfigPort;
        port uiPort : UserInterfacePort;
    }

    part def WeatherForecastService {
        port forecastOut : ForecastPort;
    }

    part def Farmer {
        port uiPort : ~UserInterfacePort;
    }

    // ---------- Requirements ----------
    requirement def IrrigationRequirement;

    requirement <'R-001'> measureSoilMoisture : IrrigationRequirement {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openValveBelowThreshold : IrrigationRequirement {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
    }

    requirement <'R-003'> skipIrrigationOnRain : IrrigationRequirement {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        attribute predictedRainfall : RainfallValue;   // mm
        attribute forecastHorizon : DurationValue;     // hours
        require constraint rainOverLimit { predictedRainfall > 5 }
        require constraint horizon24h { forecastHorizon == 24 }
    }

    requirement <'R-004'> pumpOnlyWithOpenValve : IrrigationRequirement {
        doc /* The pump shall only run while at least one zone valve is open. */
    }

    requirement <'R-005'> recordWaterVolume : IrrigationRequirement {
        doc /* The system shall record the water volume used per zone and per day. */
    }

    requirement <'R-006'> dashboardView : IrrigationRequirement {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
    }

    requirement <'R-007'> burstPipeResponse : IrrigationRequirement {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
    }

    requirement <'R-008'> sensorBatteryLife : IrrigationRequirement {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        attribute batteryLife : DurationValue;   // years
        require constraint minBatteryLife { batteryLife >= 2 }
    }

    requirement <'R-009'> dashboardUsability : IrrigationRequirement {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
    }

    // ---------- System ----------
    part smartIrrigationSystem : SmartIrrigationSystem;

    part def SmartIrrigationSystem {
        part sensorNode : SoilMoistureSensorNode[1..*] {
            attribute :>> batteryLife = 2;   // years
        }
        part zoneValve : ZoneValve[1..*];
        part pump : Pump;
        part flowMeter : FlowMeter[1..*];
        part controller : IrrigationController {
            attribute :>> rainSkipThreshold = 5;   // mm
            attribute :>> forecastHorizon = 24;    // hours
        }
        part dataStore : IrrigationDataStore {
            attribute :>> volumeAggregationPeriod = 1;   // day
        }
        part dashboard : WebDashboard;
        part weatherService : WeatherForecastService;   // external
        part farmer : Farmer;                           // external

        // ---------- Connections ----------
        interface moistureLink : MoistureReportInterface
            connect supplier ::> sensorNode.moistureOut to consumer ::> controller.moistureIn;
        interface valveCmdLink : ValveCommandInterface
            connect supplier ::> controller.valveCmdOut to consumer ::> zoneValve.cmdIn;
        interface pumpCmdLink : PumpCommandInterface
            connect supplier ::> controller.pumpCmdOut to consumer ::> pump.cmdIn;
        interface flowLink : FlowReportInterface
            connect supplier ::> flowMeter.flowOut to consumer ::> controller.flowIn;
        interface forecastLink : ForecastInterface
            connect supplier ::> weatherService.forecastOut to consumer ::> controller.forecastIn;
        interface configLink : ConfigInterface
            connect supplier ::> dashboard.configOut to consumer ::> controller.configIn;
        interface recordLink : RecordInterface
            connect supplier ::> controller.recordOut to consumer ::> dataStore.recordIn;
        interface alarmLink : AlarmInterface
            connect supplier ::> controller.alarmOut to consumer ::> dashboard.alarmIn;
        interface dataQueryLink : DataQueryInterface
            connect requester ::> dashboard.dataPort to provider ::> dataStore.queryPort;
        interface farmerUiLink : UserInterface
            connect user ::> farmer.uiPort to device ::> dashboard.uiPort;

        // ---------- Allocations (satisfy) ----------
        satisfy measureSoilMoisture by sensorNode;
        satisfy openValveBelowThreshold by controller;
        satisfy skipIrrigationOnRain by controller;
        satisfy pumpOnlyWithOpenValve by controller;
        satisfy recordWaterVolume by dataStore;
        satisfy dashboardView by dashboard;
        satisfy burstPipeResponse by controller;
        satisfy sensorBatteryLife by sensorNode;
        satisfy dashboardUsability by dashboard;
    }

    // ---------- Verification cases ----------
    verification def VerificationCase {
        subject systemUnderTest : SmartIrrigationSystem;
    }

    verification verifyMoistureMeasurement : VerificationCase {
        doc /* Test: place a sensor node in soil of known moisture and check that the reported value matches a reference within the sensor tolerance. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify measureSoilMoisture; }
    }

    verification verifyThresholdValveOpening : VerificationCase {
        doc /* Test: simulate moisture dropping below the threshold in one zone and check that only that zone's valve opens. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify openValveBelowThreshold; }
    }

    verification verifyRainSkip : VerificationCase {
        doc /* Test: inject forecasts of 4.9 mm, 5 mm and 5.1 mm over 24 hours and check that scheduled irrigation is skipped only above 5 mm. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify skipIrrigationOnRain; }
    }

    verification verifyPumpInterlock : VerificationCase {
        doc /* Test: check that the pump runs only while at least one valve is open, and stops when the last valve closes. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify pumpOnlyWithOpenValve; }
    }

    verification verifyWaterVolumeRecording : VerificationCase {
        doc /* Test: run a known flow in each zone over a day and compare the recorded per-zone daily volume with the reference. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify recordWaterVolume; }
    }

    verification verifyDashboardContent : VerificationCase {
        doc /* Demonstration: show moisture levels and water consumption per zone on the web dashboard. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify dashboardView; }
    }

    verification verifyBurstPipeResponse : VerificationCase {
        doc /* Test: inject a flow profile that indicates a burst and check that the pump stops and the alarm is raised. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify burstPipeResponse; }
    }

    verification verifyBatteryLife : VerificationCase {
        doc /* Analysis: compute the energy budget from duty cycle and measured current draw, and show that battery life is at least two years. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify sensorBatteryLife; }
    }

    verification verifyDashboardUsability : VerificationCase {
        doc /* Demonstration: have representative farmers with little computer experience complete the core tasks and record success rate and feedback. */
        subject systemUnderTest : SmartIrrigationSystem;
        objective { verify dashboardUsability; }
    }
}
```