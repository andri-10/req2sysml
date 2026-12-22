```sysml
package SmartIrrigationControllerModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def MoistureReading;
    item def ValveCommand;
    item def PumpCommand;
    item def FlowReading;
    item def WeatherForecast;
    item def AlarmSignal;
    item def UsageRecord;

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
        out item reading : FlowReading;
    }
    port def ForecastPort {
        out item forecast : WeatherForecast;
    }
    port def AlarmPort {
        out item alarm : AlarmSignal;
    }
    port def UsagePort {
        out item record : UsageRecord;
    }

    // ---------------- Structure ----------------
    part def SoilMoistureSensorNode {
        port moistureOut : MoisturePort;
        attribute batteryLife : DurationValue;
    }

    part def Valve {
        port commandIn : ~ValveCommandPort;
    }

    part def IrrigationZone {
        part sensorNode : SoilMoistureSensorNode;
        part valve : Valve;
        attribute areaHectares : Real;
    }

    part def Pump {
        port commandIn : ~PumpCommandPort;
        attribute running : Boolean;
        attribute openValveCount : Integer;
    }

    part def FlowSensor {
        port flowOut : FlowPort;
    }

    part def WeatherService {
        port forecastOut : ForecastPort;
    }

    part def IrrigationController {
        port moistureIn : ~MoisturePort;
        port forecastIn : ~ForecastPort;
        port flowIn : ~FlowPort;
        port valveCommandOut : ValveCommandPort;
        port pumpCommandOut : PumpCommandPort;
        port alarmOut : AlarmPort;
        port usageOut : UsagePort;
        attribute soilMoisture : Real;
        attribute moistureThreshold : Real;
        attribute valveOpenCommanded : Boolean;
        attribute forecastRain : LengthValue;
        attribute irrigationSkipped : Boolean;
        attribute measuredFlow : Real;
        attribute burstFlowLimit : Real;
        attribute pumpStopped : Boolean;
        attribute alarmRaised : Boolean;
    }

    part def DataLogger {
        port usageIn : ~UsagePort;
        port usageOut : UsagePort;
        attribute recordsVolumePerZonePerDay : Boolean;
    }

    part def WebDashboard {
        port usageIn : ~UsagePort;
        attribute showsMoisture : Boolean;
        attribute showsConsumption : Boolean;
        attribute stepsToMainTask : Integer;
    }

    part def IrrigationSystem {
        part zones : IrrigationZone[6];
        part pump : Pump;
        part flowSensor : FlowSensor;
        part controller : IrrigationController;
        part dataLogger : DataLogger;
        part dashboard : WebDashboard;
        part weatherService : WeatherService;

        connect controller.pumpCommandOut to pump.commandIn;
        connect flowSensor.flowOut to controller.flowIn;
        connect weatherService.forecastOut to controller.forecastIn;
        connect controller.usageOut to dataLogger.usageIn;
        connect dataLogger.usageOut to dashboard.usageIn;
    }

    part irrigationSystem : IrrigationSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
    }

    requirement <'R-002'> openValveBelowThreshold {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
        subject controller : IrrigationController;
        require constraint { controller.soilMoisture < controller.moistureThreshold implies controller.valveOpenCommanded }
    }

    requirement <'R-003'> skipIrrigationOnRain {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject controller : IrrigationController;
        attribute rainLimit : LengthValue = 0.005 [m];
        require constraint { controller.forecastRain > rainLimit implies controller.irrigationSkipped }
    }

    requirement <'R-004'> pumpOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
        subject pump : Pump;
        attribute minOpenValves : Integer = 1;
        require constraint { pump.running implies pump.openValveCount >= minOpenValves }
    }

    requirement <'R-005'> recordWaterVolume {
        doc /* The system shall record the water volume used per zone and per day. */
        subject logger : DataLogger;
        require constraint { logger.recordsVolumePerZonePerDay }
    }

    requirement <'R-006'> dashboardViewData {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
        subject dashboard : WebDashboard;
        require constraint { dashboard.showsMoisture and dashboard.showsConsumption }
    }

    requirement <'R-007'> burstPipeProtection {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
        subject controller : IrrigationController;
        require constraint { controller.measuredFlow > controller.burstFlowLimit implies (controller.pumpStopped and controller.alarmRaised) }
    }

    requirement <'R-008'> sensorBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject node : SoilMoistureSensorNode;
        attribute minLife : DurationValue = 17520 [h];
        require constraint { node.batteryLife >= minLife }
    }

    requirement <'R-009'> dashboardSimplicity {
        doc /* The dashboard should be simple enough for farmers with little computer experience. */
        subject dashboard : WebDashboard;
        attribute maxSteps : Integer = 3;
        require constraint { dashboard.stepsToMainTask <= maxSteps }
    }

    // ---------------- Satisfaction ----------------
    satisfy measureSoilMoisture by irrigationSystem.zones;
    satisfy openValveBelowThreshold by irrigationSystem.controller;
    satisfy openValveBelowThreshold by irrigationSystem.zones;
    satisfy skipIrrigationOnRain by irrigationSystem.controller;
    satisfy skipIrrigationOnRain by irrigationSystem.weatherService;
    satisfy pumpOnlyWithOpenValve by irrigationSystem.pump;
    satisfy pumpOnlyWithOpenValve by irrigationSystem.controller;
    satisfy recordWaterVolume by irrigationSystem.dataLogger;
    satisfy dashboardViewData by irrigationSystem.dashboard;
    satisfy burstPipeProtection by irrigationSystem.controller;
    satisfy burstPipeProtection by irrigationSystem.flowSensor;
    satisfy burstPipeProtection by irrigationSystem.pump;
    satisfy sensorBatteryLife by irrigationSystem.zones;
    satisfy dashboardSimplicity by irrigationSystem.dashboard;

    // ---------------- Verification ----------------
    verification moistureMeasurementTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify measureSoilMoisture;
        }
    }

    verification valveControlTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify openValveBelowThreshold;
        }
    }

    verification rainSkipTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify skipIrrigationOnRain;
        }
    }

    verification pumpInterlockTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify pumpOnlyWithOpenValve;
        }
    }

    verification waterVolumeRecordTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify recordWaterVolume;
        }
    }

    verification dashboardContentTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify dashboardViewData;
        }
    }

    verification burstPipeTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify burstPipeProtection;
        }
    }

    verification batteryLifeTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify sensorBatteryLife;
        }
    }

    verification dashboardUsabilityTest {
        subject testSubject : IrrigationSystem;
        objective {
            verify dashboardSimplicity;
        }
    }
}
```