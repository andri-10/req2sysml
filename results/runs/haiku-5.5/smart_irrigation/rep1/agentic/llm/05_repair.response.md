```sysml
package IrrigationSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def MoistureReading;
    item def FlowReading;
    item def RainForecast;
    item def ValveCommand;
    item def PumpCommand;
    item def WaterVolumeRecord;
    item def AlarmSignal;
    item def DashboardView;

    // ---------------- Ports ----------------
    port def MoistureReadingPort {
        out item reading : MoistureReading;
    }
    port def FlowReadingPort {
        out item reading : FlowReading;
    }
    port def ForecastPort {
        out item forecast : RainForecast;
    }
    port def ValveCommandPort {
        out item command : ValveCommand;
    }
    port def PumpCommandPort {
        out item command : PumpCommand;
    }
    port def VolumeRecordPort {
        out item record : WaterVolumeRecord;
    }
    port def AlarmPort {
        out item alarm : AlarmSignal;
    }
    port def DashboardDataPort {
        out item data : MoistureReading;
        out item alarmData : AlarmSignal;
        out item volumeData : WaterVolumeRecord;
    }
    port def FarmerInteractionPort {
        inout item dashboardView : DashboardView;
    }

    // ---------------- Part definitions ----------------
    part def IrrigationController {
        port moistureIn : ~MoistureReadingPort;
        port flowIn : ~FlowReadingPort;
        port forecastIn : ~ForecastPort;
        port valveOut : ValveCommandPort;
        port pumpOut : PumpCommandPort;
        port volumeOut : VolumeRecordPort;
        port alarmOut : AlarmPort;
        port dashboardOut : DashboardDataPort;

        attribute moistureThreshold : Real;
        attribute rainForecastLimit : Real = 5;
        attribute forecastLookAhead : DurationValue = 24 [h];
    }

    part def SoilMoistureSensorNode {
        port moistureOut : MoistureReadingPort;

        attribute batteryLifetime : DurationValue = 17520 [h];
    }

    part def ZoneValve {
        port valveIn : ~ValveCommandPort;
    }

    part def PumpUnit {
        port pumpIn : ~PumpCommandPort;
    }

    part def FlowMeter {
        port flowOut : FlowReadingPort;
    }

    part def WaterUsageLogger {
        port volumeIn : ~VolumeRecordPort;
        port dashboardOut : DashboardDataPort;
    }

    part def AlarmIndicator {
        port alarmIn : ~AlarmPort;
    }

    part def FarmerDashboard {
        port controllerDataIn : ~DashboardDataPort;
        port loggerDataIn : ~DashboardDataPort;
        port farmerPort : FarmerInteractionPort;
    }

    part def Farmer {
        port dashboardPort : FarmerInteractionPort;
    }

    part def WeatherForecastProvider {
        port forecastOut : ForecastPort;
    }

    // ---------------- System ----------------
    part def IrrigationSystem {
        part irrigationController : IrrigationController;
        part soilMoistureSensorNode : SoilMoistureSensorNode [1..*];
        part zoneValve : ZoneValve [1..*];
        part pumpUnit : PumpUnit;
        part flowMeter : FlowMeter;
        part waterUsageLogger : WaterUsageLogger;
        part alarmIndicator : AlarmIndicator;
        part farmerDashboard : FarmerDashboard;
        part weatherForecastProvider : WeatherForecastProvider;

        connect soilMoistureSensorNode.moistureOut to irrigationController.moistureIn;
        connect weatherForecastProvider.forecastOut to irrigationController.forecastIn;
        connect flowMeter.flowOut to irrigationController.flowIn;
        connect irrigationController.valveOut to zoneValve.valveIn;
        connect irrigationController.pumpOut to pumpUnit.pumpIn;
        connect irrigationController.volumeOut to waterUsageLogger.volumeIn;
        connect irrigationController.alarmOut to alarmIndicator.alarmIn;
        connect irrigationController.dashboardOut to farmerDashboard.controllerDataIn;
        connect waterUsageLogger.dashboardOut to farmerDashboard.loggerDataIn;
    }

    part irrigationSystem : IrrigationSystem;
    part farmer : Farmer;
    part weatherForecastProvider : WeatherForecastProvider;

    // ---------------- Requirements ----------------
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openZoneValveOnDryZone {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
    }

    requirement <'R-003'> skipIrrigationOnForecastRain {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : IrrigationController;
        attribute forecastRainfall : Real = 5;
        attribute lookAhead : DurationValue = 24 [h];
        require constraint { controller.rainForecastLimit >= forecastRainfall }
        require constraint { controller.forecastLookAhead == lookAhead }
    }

    requirement <'R-004'> runPumpOnlyWhenValveOpen {
        doc /* The pump shall only run while at least one zone valve is open. */
    }

    requirement <'R-005'> recordWaterVolumePerZonePerDay {
        doc /* The system shall record the water volume used per zone and per day. */
    }

    requirement <'R-006'> farmerViewsDashboard {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
    }

    requirement <'R-007'> stopPumpOnBurstPipe {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
    }

    requirement <'R-008'> sensorNodeBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sensorNode : SoilMoistureSensorNode;
        attribute minBatteryLife : DurationValue = 17520 [h];
        require constraint { sensorNode.batteryLifetime >= minBatteryLife }
    }

    requirement <'R-009'> dashboardSimplicity {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureSoilMoisture by irrigationSystem.soilMoistureSensorNode;

    satisfy openZoneValveOnDryZone by irrigationSystem.irrigationController;
    satisfy openZoneValveOnDryZone by irrigationSystem.zoneValve;

    satisfy skipIrrigationOnForecastRain by irrigationSystem.irrigationController;

    satisfy runPumpOnlyWhenValveOpen by irrigationSystem.irrigationController;
    satisfy runPumpOnlyWhenValveOpen by irrigationSystem.pumpUnit;

    satisfy recordWaterVolumePerZonePerDay by irrigationSystem.waterUsageLogger;
    satisfy recordWaterVolumePerZonePerDay by irrigationSystem.flowMeter;

    satisfy farmerViewsDashboard by irrigationSystem.farmerDashboard;

    satisfy stopPumpOnBurstPipe by irrigationSystem.irrigationController;
    satisfy stopPumpOnBurstPipe by irrigationSystem.flowMeter;
    satisfy stopPumpOnBurstPipe by irrigationSystem.pumpUnit;
    satisfy stopPumpOnBurstPipe by irrigationSystem.alarmIndicator;

    satisfy sensorNodeBatteryLife by irrigationSystem.soilMoistureSensorNode;

    satisfy dashboardSimplicity by irrigationSystem.farmerDashboard;

    // ---------------- Verification ----------------
    verification moistureMeasurementTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify measureSoilMoisture;
        }
    }

    verification valveOpenThresholdTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify openZoneValveOnDryZone;
        }
    }

    verification forecastSkipTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify skipIrrigationOnForecastRain;
        }
    }

    verification pumpInterlockTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify runPumpOnlyWhenValveOpen;
        }
    }

    verification waterVolumeLoggingTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify recordWaterVolumePerZonePerDay;
        }
    }

    verification dashboardViewDemo {
        subject testSubject : IrrigationSystem;
        objective {
            verify farmerViewsDashboard;
        }
    }

    verification burstPipeResponseTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify stopPumpOnBurstPipe;
        }
    }

    verification batteryLifeAnalysis {
        subject testSubject : SoilMoistureSensorNode;
        objective {
            verify sensorNodeBatteryLife;
        }
    }

    verification dashboardUsabilityDemo {
        subject testSubject : IrrigationSystem;
        objective {
            verify dashboardSimplicity;
        }
    }
}
```