```sysml
package SmartIrrigationOrchard {

    private import ScalarValues::*;

    // ---------------- Items ----------------

    item def MoistureReading {
        attribute zoneId : Integer;
        attribute moisturePct : Real;
    }

    item def ValveCommand {
        attribute zoneId : Integer;
        attribute isOpen : Boolean;
    }

    item def PumpCommand {
        attribute isEnabled : Boolean;
    }

    item def WaterFlow {
        attribute flowRateLPerMin : Real;
    }

    item def RainForecast {
        attribute rainMm : Real;
        attribute windowHours : Real = 24.0;
    }

    item def AlarmSignal {
        attribute burstPipe : Boolean;
    }

    item def ConsumptionRecord {
        attribute zoneId : Integer;
        attribute day : String;
        attribute volumeL : Real;
    }

    // ---------------- Port definitions ----------------

    port def MoisturePort {
        out item reading : MoistureReading;
    }

    port def ValveCommandPort {
        out item command : ValveCommand;
    }

    port def PumpCommandPort {
        out item command : PumpCommand;
    }

    port def FlowPort {
        out item flow : WaterFlow;
    }

    port def ForecastPort {
        out item forecast : RainForecast;
    }

    port def AlarmPort {
        out item alarm : AlarmSignal;
    }

    port def TelemetryPort {
        out item reading : MoistureReading;
        out item consumption : ConsumptionRecord;
    }

    port def WaterPort {
    }

    // ---------------- Part definitions ----------------

    part def Orchard {
        doc /* 12 ha apple orchard divided into six zones. Soil is mostly sandy loam. */
        attribute areaHa : Real = 12.0;
        attribute zoneCount : Integer = 6;
        attribute soilType : String = "sandy loam";
    }

    part def WaterWell {
        doc /* Water source for the orchard. */
        port waterOut : WaterPort;
    }

    part def ElectricPump {
        doc /* Electric pump drawing water from the well. */
        attribute isRunning : Boolean;
        port waterIn : ~WaterPort;
        port cmdIn : ~PumpCommandPort;
        port flowOut : FlowPort;
    }

    part def FlowMeter {
        doc /* Measures flow in the supply line, used for burst-pipe detection. */
        port flowIn : ~FlowPort;
        port flowOut : FlowPort;
    }

    part def SensorNode {
        doc /* Battery-powered soil moisture sensor node in a zone. */
        attribute batteryLifeYears : Real;
        port moistureOut : MoisturePort;
    }

    part def ZoneUnit {
        doc /* One irrigation zone with its sensor node and valve. */
        attribute zoneId : Integer;
        attribute moisturePct : Real;
        attribute thresholdPct : Real;
        attribute valveOpen : Boolean;
        part sensorNode : SensorNode;
        port valveCmdIn : ~ValveCommandPort;
    }

    part def IrrigationController {
        doc /* Central controller that owns scheduling, valve and pump control, logging and alarms. */
        attribute zoneCount : Integer = 6;
        attribute measuredZoneCount : Integer;
        attribute rainThresholdMm : Real = 5.0;
        attribute rainForecastMm : Real;
        attribute irrigationSkipped : Boolean;
        attribute anyValveOpen : Boolean;
        attribute pumpRunning : Boolean;
        attribute burstPipeDetected : Boolean;
        attribute alarmRaised : Boolean;
        attribute volumeRecordedPerZonePerDay : Boolean;
        port sensorBus : ~MoisturePort;
        port valveBus : ValveCommandPort;
        port pumpCmd : PumpCommandPort;
        port flowIn : ~FlowPort;
        port forecastIn : ~ForecastPort;
        port alarmOut : AlarmPort;
        port telemetryOut : TelemetryPort;
    }

    part def AlarmIndicator {
        doc /* Raises the alarm for a suspected burst pipe. */
        attribute isActive : Boolean;
        port alarmIn : ~AlarmPort;
    }

    part def WebDashboard {
        doc /* Web dashboard used by the farmer. */
        attribute showsMoisture : Boolean;
        attribute showsConsumption : Boolean;
        attribute usabilityReviewPassed : Boolean;
        port telemetryIn : ~TelemetryPort;
    }

    part def WeatherService {
        doc /* External regional weather service providing rain forecasts. */
        port forecastOut : ForecastPort;
    }

    part def SmartIrrigationSystem {
        doc /* Smart irrigation controller for the apple orchard. */
        part orchard : Orchard;
        part controller : IrrigationController;
        part well : WaterWell;
        part pump : ElectricPump;
        part flowMeter : FlowMeter;
        part zone1 : ZoneUnit { :>> zoneId = 1; }
        part zone2 : ZoneUnit { :>> zoneId = 2; }
        part zone3 : ZoneUnit { :>> zoneId = 3; }
        part zone4 : ZoneUnit { :>> zoneId = 4; }
        part zone5 : ZoneUnit { :>> zoneId = 5; }
        part zone6 : ZoneUnit { :>> zoneId = 6; }
        part alarm : AlarmIndicator;
        part dashboard : WebDashboard;
        part weatherService : WeatherService;

        // Water and pump path
        connect well.waterOut to pump.waterIn;
        connect pump.flowOut to flowMeter.flowIn;
        connect flowMeter.flowOut to controller.flowIn;
        connect controller.pumpCmd to pump.cmdIn;

        // Alarm, telemetry and external forecast
        connect controller.alarmOut to alarm.alarmIn;
        connect controller.telemetryOut to dashboard.telemetryIn;
        connect weatherService.forecastOut to controller.forecastIn;

        // Zone sensing and valve control
        connect zone1.sensorNode.moistureOut to controller.sensorBus;
        connect zone2.sensorNode.moistureOut to controller.sensorBus;
        connect zone3.sensorNode.moistureOut to controller.sensorBus;
        connect zone4.sensorNode.moistureOut to controller.sensorBus;
        connect zone5.sensorNode.moistureOut to controller.sensorBus;
        connect zone6.sensorNode.moistureOut to controller.sensorBus;

        connect controller.valveBus to zone1.valveCmdIn;
        connect controller.valveBus to zone2.valveCmdIn;
        connect controller.valveBus to zone3.valveCmdIn;
        connect controller.valveBus to zone4.valveCmdIn;
        connect controller.valveBus to zone5.valveCmdIn;
        connect controller.valveBus to zone6.valveCmdIn;

        // Requirement satisfaction
        satisfy requirement MeasureSoilMoisture by controller;
        satisfy requirement OpenValveBelowThreshold by zone1;
        satisfy requirement OpenValveBelowThreshold by zone2;
        satisfy requirement OpenValveBelowThreshold by zone3;
        satisfy requirement OpenValveBelowThreshold by zone4;
        satisfy requirement OpenValveBelowThreshold by zone5;
        satisfy requirement OpenValveBelowThreshold by zone6;
        satisfy requirement SkipIrrigationOnRainForecast by controller;
        satisfy requirement PumpOnlyWithOpenValve by controller;
        satisfy requirement RecordWaterVolumePerZonePerDay by controller;
        satisfy requirement ViewDataOnWebDashboard by dashboard;
        satisfy requirement StopPumpAndAlarmOnBurstPipe by controller;
        satisfy requirement SensorNodeBatteryLife by zone1.sensorNode;
        satisfy requirement SensorNodeBatteryLife by zone2.sensorNode;
        satisfy requirement SensorNodeBatteryLife by zone3.sensorNode;
        satisfy requirement SensorNodeBatteryLife by zone4.sensorNode;
        satisfy requirement SensorNodeBatteryLife by zone5.sensorNode;
        satisfy requirement Sera by dashboard;
    }

    // ---------------- Requirements ----------------

    requirement <'R-001'> MeasureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
        subject controller : IrrigationController;
        require constraint {
            controller.measuredZoneCount == controller.zoneCount
        }
    }

    requirement <'R-002'> OpenValveBelowThreshold {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
        subject zone : ZoneUnit;
        require constraint {
            zone.moisturePct < zone.thresholdPct implies zone.valveOpen
        }
    }

    requirement <'R-003'> SkipIrrigationOnRainForecast {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : IrrigationController;
        require constraint {
            controller.rainForecastMm > controller.rainThresholdMm implies controller.irrigationSkipped
        }
    }

    requirement <'R-004'> PumpOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
        subject controller : IrrigationController;
        require constraint {
            controller.pumpRunning implies controller.anyValveOpen
        }
    }

    requirement <'R-005'> RecordWaterVolumePerZonePerDay {
        doc /* The system shall record the water volume used per zone and per day. */
        subject controller : IrrigationController;
        require constraint {
            controller.volumeRecordedPerZonePerDay
        }
    }

    requirement <'R-006'> ViewDataOnWebDashboard {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
        subject dashboard : WebDashboard;
        require constraint {
            dashboard.showsMoisture and dashboard.showsConsumption
        }
    }

    requirement <'R-007'> StopPumpAndAlarmOnBurstPipe {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
        subject controller : IrrigationController;
        require constraint {
            controller.burstPipeDetected implies (not controller.pumpRunning and controller.alarmRaised)
        }
    }

    requirement <'R-008'> SensorNodeBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sensorNode : SensorNode;
        require constraint {
            sensorNode.batteryLifeYears >= 2.0
        }
    }

    requirement <'R-009'> SimpleDashboardForFarmers {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
        subject dashboard : WebDashboard;
        require constraint {
            dashboard.usabilityReviewPassed
        }
    }

    // ---------------- Verification cases ----------------

    verification def VerifyMeasureSoilMoisture {
        subject controller : IrrigationController;
        objective {
            doc /* Inspect sensor readings from all six zones and compare against the zone count. */
            verify requirement MeasureSoilMoisture;
        }
    }

    verification def VerifyOpenValveBelowThreshold {
        subject zone : ZoneUnit;
        objective {
            doc /* Lower zone moisture below threshold in a test zone and confirm the valve opens. */
            verify requirement OpenValveBelowThreshold;
        }
    }

    verification def VerifySkipIrrigationOnRainForecast {
        subject controller : IrrigationController;
        objective {
            doc /* Inject a forecast above 5 mm in 24 h and confirm scheduled irrigation is skipped. */
            verify requirement SkipIrrigationOnRainForecast;
        }
    }

    verification def VerifyPumpOnlyWithOpenValve {
        subject controller : IrrigationController;
        objective {
            doc /* Run the schedule with all valves closed and confirm the pump does not start. */
            verify requirement PumpOnlyWithOpenValve;
        }
    }

    verification def VerifyRecordWaterVolumePerZonePerDay {
        subject controller : IrrigationController;
        objective {
            doc /* Irrigate several zones over a day and confirm per-zone, per-day volume records. */
            verify requirement RecordWaterVolumePerZonePerDay;
        }
    }

    verification def VerifyViewDataOnWebDashboard {
        subject dashboard : WebDashboard;
        objective {
            doc /* Log in to the dashboard and confirm moisture and consumption are displayed. */
            verify requirement ViewDataOnWebDashboard;
        }
    }

    verification def VerifyStopPumpAndAlarmOnBurstPipe {
        subject controller : IrrigationController;
        objective {
            doc /* Simulate a burst-pipe flow signature and confirm the pump stops and the alarm is raised. */
            verify requirement StopPumpAndAlarmOnBurstPipe;
        }
    }

    verification def VerifySensorNodeBatteryLife {
        subject sensorNode : SensorNode;
        objective {
            doc /* Measure battery drain under the operating duty cycle and confirm at least two years of life. */
            verify requirement SensorNodeBatteryLife;
        }
    }

    verification def VerifySimpleDashboardForFarmers {
        subject dashboard : WebDashboard;
        objective {
            doc /* Conduct a usability review with farmers who have little computer experience. */
            verify requirement SimpleDashboardForFarmers;
        }
    }
}
```