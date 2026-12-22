```sysml
package GreenhouseClimateControl {
    import ScalarValues::*;

    // ---------- Port definitions ----------
    port def MeasurementPort { attribute value : Real; }
    port def CommandPort { attribute command : Real; }
    port def SetpointPort { attribute daySetpoint : Real; attribute nightSetpoint : Real; }
    port def HeatPort { attribute heatPower : Real; }

    // ---------- Part definitions ----------
    part def TemperatureSensor { port measurement : MeasurementPort; }
    part def HumiditySensor { port measurement : MeasurementPort; }
    part def LightSensor { port measurement : MeasurementPort; }

    part def RoofVent {
        attribute position : Real;
        attribute safePosition : Real;
        port cmdIn : ~CommandPort;
    }
    part def EnergyScreen {
        attribute closedFraction : Real;
        port cmdIn : ~CommandPort;
    }
    part def CO2Doser {
        attribute doseRate : Real;
        port cmdIn : ~CommandPort;
    }
    part def HeatingValve {
        port cmdIn : ~CommandPort;
        port heatOut : HeatPort;
    }

    part def ClimateComputer {
        attribute daySetpoint : Real;
        attribute nightSetpoint : Real;
        attribute humidityLimit : Real;
        attribute failed : Boolean;
        port tempIn : ~MeasurementPort;
        port humidityIn : ~MeasurementPort;
        port lightIn : ~MeasurementPort;
        port setpointIn : ~SetpointPort;
        port ventCmd : CommandPort;
        port screenCmd : CommandPort;
        port co2Cmd : CommandPort;
        port heatCmd : CommandPort;
    }

    part def OfficePC {
        port setpointOut : SetpointPort;
    }
    part def Grower;
    part def DistrictHeatingNetwork { port heatIn : ~HeatPort; }

    part def Greenhouse {
        attribute areaHectares : Real;
        attribute airTemperature : Real;
        attribute relativeHumidity : Real;
        attribute isDaylight : Boolean;
        attribute isNight : Boolean;
        attribute cropIsTomato : Boolean;
        attribute growingYearRound : Boolean;
    }

    part def ClimateControlSystem {
        part temperatureSensor : TemperatureSensor;
        part humiditySensor : HumiditySensor;
        part lightSensor : LightSensor;
        part climateComputer : ClimateComputer;
        part roofVent : RoofVent;
        part energyScreen : EnergyScreen;
        part co2Doser : CO2Doser;
        part heatingValve : HeatingValve;
        part officePC : OfficePC;

        connection tempLink connect temperatureSensor.measurement to climateComputer.tempIn;
        connection humidityLink connect humiditySensor.measurement to climateComputer.humidityIn;
        connection lightLink connect lightSensor.measurement to climateComputer.lightIn;
        connection setpointLink connect officePC.setpointOut to climateComputer.setpointIn;
        connection ventLink connect climateComputer.ventCmd to roofVent.cmdIn;
        connection screenLink connect climateComputer.screenCmd to energyScreen.cmdIn;
        connection co2Link connect climateComputer.co2Cmd to co2Doser.cmdIn;
        connection heatLink connect climateComputer.heatCmd to heatingValve.cmdIn;
    }

    // ---------- System context ----------
    part greenhouseSite : Greenhouse;
    part grower : Grower;
    part districtHeating : DistrictHeatingNetwork;
    part climateControl : ClimateControlSystem;

    connection heatSupply connect climateControl.heatingValve.heatOut to districtHeating.heatIn;

    // ---------- Requirements ----------
    requirement <'R-001'> airTemperatureSetpoint {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
        attribute airTemp : Real;
        attribute activeSetpoint : Real;
        attribute tolerance : Real = 1.0;
        require constraint {
            airTemp >= activeSetpoint - tolerance and airTemp <= activeSetpoint + tolerance
        }
    }

    requirement <'R-002'> greenhouseArea {
        doc /* The greenhouse covers 2 hectares. */
        attribute areaHectares : Real;
        require constraint { areaHectares == 2.0 }
    }

    requirement <'R-003'> ventsOpenOnHighHumidity {
        doc /* The roof vents shall open when the humidity is too high. */
        attribute humidity : Real;
        attribute humidityLimit : Real;
        attribute ventsOpen : Boolean;
        require constraint { humidity > humidityLimit implies ventsOpen }
    }

    requirement <'R-004'> energyScreenClosesAtNight {
        doc /* The energy screen shall close at night to reduce heat loss. */
        attribute isNight : Boolean;
        attribute screenClosed : Boolean;
        require constraint { isNight implies screenClosed }
    }

    requirement <'R-005'> co2DosingInDaylight {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
        attribute isDaylight : Boolean;
        attribute ventsClosed : Boolean;
        attribute co2Dosing : Boolean;
        require constraint { (isDaylight and ventsClosed) implies co2Dosing }
    }

    requirement <'R-006'> yearRoundTomatoes {
        doc /* Tomatoes are grown year-round. */
        attribute cropIsTomato : Boolean;
        attribute growingYearRound : Boolean;
        require constraint { cropIsTomato and growingYearRound }
    }

    requirement <'R-007'> setpointChangeFromOfficePC {
        doc /* The grower shall be able to change setpoints from the office PC. */
        attribute setpointsChangeableFromOfficePC : Boolean;
        require constraint { setpointsChangeableFromOfficePC }
    }

    requirement <'R-008'> minimiseEnergyUse {
        doc /* The system should use as little energy as possible. */
        attribute energyUse : Real;
        attribute energyBudget : Real;
        require constraint { energyUse <= energyBudget }
    }

    requirement <'R-009'> ventsSafeOnComputerFailure {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
        attribute computerFailed : Boolean;
        attribute ventPosition : Real;
        attribute safePosition : Real;
        require constraint { computerFailed implies ventPosition == safePosition }
    }

    requirement <'R-010'> clearUncluttereScreens {
        doc /* The screens of the software should be clear and not overloaded. */
        attribute itemsPerScreen : Real;
        attribute maxItemsPerScreen : Real;
        require constraint { itemsPerScreen <= maxItemsPerScreen }
    }

    // ---------- Satisfaction ----------
    satisfy airTemperatureSetpoint by climateControl.climateComputer;
    satisfy greenhouseArea by greenhouseSite;
    satisfy ventsOpenOnHighHumidity by climateControl.roofVent;
    satisfy energyScreenClosesAtNight by climateControl.energyScreen;
    satisfy co2DosingInDaylight by climateControl.co2Doser;
    satisfy yearRoundTomatoes by greenhouseSite;
    satisfy setpointChangeFromOfficePC by climateControl.officePC;
    satisfy minimiseEnergyUse by climateControl;
    satisfy ventsSafeOnComputerFailure by climateControl.roofVent;
    satisfy clearUncluttereScreens by climateControl.officePC;

    // ---------- Verification cases ----------
    verification def VerifyAirTemperatureSetpoint {
        objective { verify airTemperatureSetpoint; }
    }
    verification def VerifyGreenhouseArea {
        objective { verify greenhouseArea; }
    }
    verification def VerifyVentsOpenOnHighHumidity {
        objective { verify ventsOpenOnHighHumidity; }
    }
    verification def VerifyEnergyScreenClosesAtNight {
        objective { verify energyScreenClosesAtNight; }
    }
    verification def VerifyCo2DosingInDaylight {
        objective { verify co2DosingInDaylight; }
    }
    verification def VerifyYearRoundTomatoes {
        objective { verify yearRoundTomatoes; }
    }
    verification def VerifySetpointChangeFromOfficePC {
        objective { verify setpointChangeFromOfficePC; }
    }
    verification def VerifyMinimiseEnergyUse {
        objective { verify minimiseEnergyUse; }
    }
    verification def VerifyVentsSafeOnComputerFailure {
        objective { verify ventsSafeOnComputerFailure; }
    }
    verification def VerifyClearUncluttereScreens {
        objective { verify clearUncluttereScreens; }
    }
}
```