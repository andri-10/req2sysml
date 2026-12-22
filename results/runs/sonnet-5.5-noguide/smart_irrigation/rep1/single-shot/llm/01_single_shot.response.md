```sysml
package SmartIrrigationOrchard {
    private import ScalarValues::*;

    /* ---------- Port definitions ---------- */
    port def MoistureData  { out attribute moisturePct : Real; }
    port def ValveCmd      { attribute openCmd : Boolean; }
    port def FlowData      { out attribute flowLpm : Real; }
    port def PumpCmd       { attribute runCmd : Boolean; }
    port def ForecastData  { out attribute rainMm24h : Real; }
    port def DashboardData {
        attribute moisturePct : Real;
        attribute dailyVolumeL : Real;
    }
    port def AlarmSignal   { attribute active : Boolean; }

    /* ---------- Part definitions ---------- */
    part def Battery {
        attribute capacityAh : Real;
    }

    part def SoilMoistureSensorNode {
        attribute batteryLifeYears : Real;
        port dataOut : MoistureData;
        part battery : Battery;
    }

    part def Valve {
        attribute isOpen : Boolean;
        port cmdIn : ValveCmd;
    }

    part def FlowSensor {
        port flowOut : FlowData;
    }

    part def Pump {
        attribute running : Boolean;
        port cmdIn : PumpCmd;
    }

    part def Well;

    part def Alarm {
        attribute active : Boolean;
        port signalIn : AlarmSignal;
    }

    part def WeatherService {
        port forecastOut : ForecastData;
    }

    part def WebDashboard {
        attribute showsMoisture : Boolean;
        attribute showsConsumption : Boolean;
        attribute stepsToViewData : Integer;
        port dataIn : DashboardData;
    }

    part def Zone {
        attribute zoneId : Integer;
        attribute areaHa : Real;
        attribute soilMoisturePct : Real;
        attribute dailyVolumeL : Real;
        part sensor : SoilMoistureSensorNode;
        part valve : Valve;
        part flowMeter : FlowSensor;
    }

    part def IrrigationController {
        attribute moistureThresholdPct : Real;
        attribute rainLimitMm : Real = 5.0;
        attribute forecastHorizonH : Real = 24.0;
        attribute burstFlowLimitLpm : Real;
        attribute forecastRainMm : Real;
        attribute irrigationScheduled : Boolean;
        attribute irrigationSkipped : Boolean;
        attribute openValveCount : Integer;
        attribute burstDetected : Boolean;
        attribute measuredFlowLpm : Real;
        attribute volumeRecordedPerZonePerDay : Boolean;
        port moistureIn : MoistureData;
        port valveCmdOut : ValveCmd;
        port flowIn : FlowData;
        port forecastIn : ForecastData;
        port pumpCmdOut : PumpCmd;
        port dashboardOut : DashboardData;
        port alarmOut : AlarmSignal;
    }

    part def Orchard {
        attribute totalAreaHa : Real = 12.0;
        attribute zoneCount : Integer = 6;

        part controller : IrrigationController;
        part zones : Zone[6];
        part pump : Pump;
        part well : Well;
        part alarm : Alarm;
        part dashboard : WebDashboard;
        part weather : WeatherService;
        part mainFlowSensor : FlowSensor;

        connect zones.sensor.dataOut to controller.moistureIn;
        connect controller.valveCmdOut to zones.valve.cmdIn;
        connect mainFlowSensor.flowOut to controller.flowIn;
        connect weather.forecastOut to controller.forecastIn;
        connect controller.pumpCmdOut to pump.cmdIn;
        connect controller.dashboardOut to dashboard.dataIn;
        connect controller.alarmOut to alarm.signalIn;
    }

    /* ---------- System usage ---------- */
    part orchard : Orchard;

    /* ---------- Requirements ---------- */
    requirement <'R-001'> measureSoilMoisture {
        doc /* The system shall measure the soil moisture in each zone. */
        subject sys : Orchard;
        require constraint { sys.zones.sensor.dataOut.moisturePct >= 0.0 }
    }

    requirement <'R-002'> openValveBelowThreshold {
        doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
        subject sys : Orchard;
        require constraint {
            sys.zones.soilMoisturePct < sys.controller.moistureThresholdPct
                implies sys.zones.valve.isOpen
        }
    }

    requirement <'R-003'> skipIrrigationOnRain {
        doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
        subject sys : Orchard;
        require constraint {
            (sys.controller.irrigationScheduled and
             sys.controller.forecastRainMm > sys.controller.rainLimitMm)
                implies sys.controller.irrigationSkipped
        }
    }

    requirement <'R-004'> pumpOnlyWithOpenValve {
        doc /* The pump shall only run while at least one zone valve is open. */
        subject sys : Orchard;
        require constraint {
            sys.pump.running implies sys.controller.openValveCount >= 1
        }
    }

    requirement <'R-005'> recordWaterVolume {
        doc /* The system shall record the water volume used per zone and per day. */
        subject sys : Orchard;
        require constraint { sys.controller.volumeRecordedPerZonePerDay }
    }

    requirement <'R-006'> dashboardViewData {
        doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
        subject sys : Orchard;
        require constraint {
            sys.dashboard.showsMoisture and sys.dashboard.showsConsumption
        }
    }

    requirement <'R-007'> burstPipeResponse {
        doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
        subject sys : Orchard;
        require constraint {
            (sys.controller.measuredFlowLpm > sys.controller.burstFlowLimitLpm
                or sys.controller.burstDetected)
                implies (not sys.pump.running and sys.alarm.active)
        }
    }

    requirement <'R-008'> sensorBatteryLife {
        doc /* Sensor nodes shall operate for at least two years on one battery set. */
        subject sys : Orchard;
        require constraint { sys.zones.sensor.batteryLifeYears >= 2.0 }
    }

    requirement <'R-009'> dashboardSimplicity {
        doc /* The dashboard should be simple enough for farmers with little computer experience.
             Assumed measurable proxy: any data view is reachable in at most 3 steps. */
        subject sys : Orchard;
        require constraint { sys.dashboard.stepsToViewData <= 3 }
    }

    /* ---------- Satisfaction relationships ---------- */
    satisfy 'R-001' by orchard.zones;
    satisfy 'R-002' by orchard.controller;
    satisfy 'R-003' by orchard.controller;
    satisfy 'R-004' by orchard.controller;
    satisfy 'R-005' by orchard.controller;
    satisfy 'R-006' by orchard.dashboard;
    satisfy 'R-007' by orchard.controller;
    satisfy 'R-008' by orchard.zones;
    satisfy 'R-009' by orchard.dashboard;

    /* ---------- Verification cases ---------- */
    private import VerificationCases::*;

    verification def VerifyR001 {
        subject sys : Orchard;
        objective { verify 'R-001'; }
    }
    verification def VerifyR002 {
        subject sys : Orchard;
        objective { verify 'R-002'; }
    }
    verification def VerifyR003 {
        subject sys : Orchard;
        objective { verify 'R-003'; }
    }
    verification def VerifyR004 {
        subject sys : Orchard;
        objective { verify 'R-004'; }
    }
    verification def VerifyR005 {
        subject sys : Orchard;
        objective { verify 'R-005'; }
    }
    verification def VerifyR006 {
        subject sys : Orchard;
        objective { verify 'R-006'; }
    }
    verification def VerifyR007 {
        subject sys : Orchard;
        objective { verify 'R-007'; }
    }
    verification def VerifyR008 {
        subject sys : Orchard;
        objective { verify 'R-008'; }
    }
    verification def VerifyR009 {
        subject sys : Orchard;
        objective { verify 'R-009'; }
    }
}
```