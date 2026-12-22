```sysml
package SmartIrrigationModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def MoistureReading;
    item def ValveCommand;
    item def PumpCommand;
    item def FlowReading;
    item def ForecastData;
    item def WaterVolumeRecord;

    // ---------------- Ports ----------------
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
        out item flow : FlowReading;
    }
    port def ForecastPort {
        out item forecast : ForecastData;
    }
    port def DataPort {
        out item record : WaterVolumeRecord;
    }

    // ---------------- Structure ----------------
    part def SoilMoistureSensor {
        port readingOut : MoisturePort;
        attribute moistureLevel : Real;
        attribute batteryLife : DurationValue;
    }

    part def ZoneValve {
        port commandIn : ~ValveCommandPort;
        attribute isOpen : Boolean;
    }

    part def IrrigationZone {
        part moistureSensor : SoilMoistureSensor;
        part valve : ZoneValve;
    }

    part def IrrigationPump {
        port commandIn : ~PumpCommandPort;
        attribute isRunning : Boolean;
    }

    part def FlowSensor {
        port flowOut : FlowPort;
    }

    // External data source: regional weather service
    part def WeatherService {
        port forecastOut : ForecastPort;
    }

    part def ControlUnit {
        port weatherIn : ~ForecastPort;
        port flowIn : ~FlowPort;
        port pumpOut : PumpCommandPort;
        attribute forecastRain : LengthValue;
        attribute irrigationSkipped : Boolean;
        attribute alarmActive : Boolean;
    }

    part def DataLogger {
        port dataOut : DataPort;
        attribute recordedVolume : Real;
    }

    part def Dashboard {
        port dataIn : ~DataPort;
        attribute showsMoisture : Boolean;
        attribute showsConsumption : Boolean;
    }

    part def IrrigationSystem {
        part zone1 : IrrigationZone;
        part zone2 : IrrigationZone;
        part zone3 : IrrigationZone;
        part zone4 : IrrigationZone;
        part zone5 : IrrigationZone;
        part zone6 : IrrigationZone;
        part pump : IrrigationPump;
        part flowSensor : FlowSensor;
        part weather : WeatherService;
        part control : ControlUnit;
        part logger : DataLogger;
        part dashboard : Dashboard;

        connect control.pumpOut to pump.commandIn;
        connect weather.forecastOut to control.weatherIn;
        connect flowSensor.flowOut to control.flowIn;
        connect logger.dataOut to dashboard.dataIn;
    }

    part orchardIrrigation : IrrigationSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openValveOnDryness {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
    }

    requirement <'R-003'> skipIrrigationOnRainForecast {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : ControlUnit;
        attribute rainLimit : LengthValue = 0.005 [m];
        require constraint {
            controller.forecastRain <= rainLimit or controller.irrigationSkipped
        }
    }

    requirement <'R-004'> pumpOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
    }

    requirement <'R-005'> recordWaterVolume {
        doc /* The system shall record the water volume used per zone and per day. */
    }

    requirement <'R-006'> dashboardViewing {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
    }

    requirement <'R-007'> burstPipeDetection {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
    }

    requirement <'R-008'> sensorBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sensor : SoilMoistureSensor;
        attribute minBatteryLife : DurationValue = 17520 [h];
        require constraint {
            sensor.batteryLife >= minBatteryLife
        }
    }

    requirement <'R-009'> dashboardUsability {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureSoilMoisture by orchardIrrigation.zone1.moistureSensor;
    satisfy measureSoilMoisture by orchardIrrigation.zone2.moistureSensor;
    satisfy measureSoilMoisture by orchardIrrigation.zone3.moistureSensor;
    satisfy measureSoilMoisture by orchardIrrigation.zone4.moistureSensor;
    satisfy measureSoilMoisture by orchardIrrigation.zone5.moistureSensor;
    satisfy measureSoilMoisture by orchardIrrigation.zone6.moistureSensor;

    satisfy openValveOnDryness by orchardIrrigation.control;
    satisfy openValveOnDryness by orchardIrrigation.zone1.valve;
    satisfy openValveOnDryness by orchardIrrigation.zone2.valve;
    satisfy openValveOnDryness by orchardIrrigation.zone3.valve;
    satisfy openValveOnDryness by orchardIrrigation.zone4.valve;
    satisfy openValveOnDryness by orchardIrrigation.zone5.valve;
    satisfy openValveOnDryness by orchardIrrigation.zone6.valve;

    satisfy skipIrrigationOnRainForecast by orchardIrrigation.control;
    satisfy skipIrrigationOnRainForecast by orchardIrrigation.weather;

    satisfy pumpOnlyWithOpenValve by orchardIrrigation.pump;
    satisfy pumpOnlyWithOpenValve by orchardIrrigation.control;

    satisfy recordWaterVolume by orchardIrrigation.logger;

    satisfy dashboardViewing by orchardIrrigation.dashboard;
    satisfy dashboardViewing by orchardIrrigation.logger;

    satisfy burstPipeDetection by orchardIrrigation.flowSensor;
    satisfy burstPipeDetection by orchardIrrigation.pump;
    satisfy burstPipeDetection by orchardIrrigation.control;

    satisfy sensorBatteryLife by orchardIrrigation.zone1.moistureSensor;
    satisfy sensorBatteryLife by orchardIrrigation.zone2.moistureSensor;
    satisfy sensorBatteryLife by orchardIrrigation.zone3.moistureSensor;
    satisfy sensorBatteryLife by orchardIrrigation.zone4.moistureSensor;
    satisfy sensorBatteryLife by orchardIrrigation.zone5.moistureSensor;
    satisfy sensorBatteryLife by orchardIrrigation.zone6.moistureSensor;

    satisfy dashboardUsability by orchardIrrigation.dashboard;

    // ---------------- Verification ----------------
    verification moistureAndValveTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify measureSoilMoisture;
            verify openValveOnDryness;
        }
    }

    verification irrigationScheduleTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify skipIrrigationOnRainForecast;
            verify pumpOnlyWithOpenValve;
        }
    }

    verification consumptionRecordTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify recordWaterVolume;
        }
    }

    verification dashboardTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify dashboardViewing;
            verify dashboardUsability;
        }
    }

    verification burstAlarmTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify burstPipeDetection;
        }
    }

    verification batteryEnduranceTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify sensorBatteryLife;
        }
    }
}
```