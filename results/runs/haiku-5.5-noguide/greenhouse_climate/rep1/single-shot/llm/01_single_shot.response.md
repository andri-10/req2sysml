```sysml
package GreenhouseClimateControl {

    private import ScalarValues::*;

    // ---------------------------------------------------------------
    // Items and ports
    // ---------------------------------------------------------------

    item def Measurement {
        attribute value : Real;
    }

    item def Command {
        attribute value : Real;
    }

    item def HeatFlow {
        attribute powerKW : Real;
    }

    port def MeasurementPort {
        out item measurement : Measurement;
    }

    port def CommandPort {
        in item command : Command;
    }

    port def HeatPort {
        in item heatFlow : HeatFlow;
    }

    // ---------------------------------------------------------------
    // Greenhouse (physical context)
    // ---------------------------------------------------------------

    part def Greenhouse {
        doc /* Commercial tomato greenhouse covering 2 hectares. Tomatoes are grown year-round. */
        attribute floorAreaHa : Real = 2.0;
        attribute cropType : String = "tomato";
        attribute yearRoundCultivation : Boolean = true;
        attribute airTemperatureC : Real;
        attribute relativeHumidityPct : Real;
        attribute co2Ppm : Real;
        attribute isDaylight : Boolean;
    }

    part def DistrictHeatingNetwork {
        doc /* External heat supplier. Outside the system boundary. */
        port heatOut : ~HeatPort;
    }

    // ---------------------------------------------------------------
    // Sensors
    // ---------------------------------------------------------------

    part def AirTemperatureSensor {
        port measurementOut : MeasurementPort;
    }

    part def HumiditySensor {
        port measurementOut : MeasurementPort;
    }

    part def DaylightSensor {
        port measurementOut : MeasurementPort;
    }

    // ---------------------------------------------------------------
    // Actuators
    // ---------------------------------------------------------------

    part def RoofVents {
        attribute isOpen : Boolean;
        attribute safePositionOpen : Boolean;
        port commandIn : CommandPort;
    }

    part def EnergyScreen {
        attribute isClosed : Boolean;
        port commandIn : CommandPort;
    }

    part def CO2Doser {
        attribute isDosing : Boolean;
        port commandIn : CommandPort;
    }

    part def Heater {
        port heatIn : HeatPort;
        port commandIn : CommandPort;
    }

    // ---------------------------------------------------------------
    // Control computer and grower setpoints
    // ---------------------------------------------------------------

    part def ClimateSetpoints {
        attribute dayTemperatureC : Real;
        attribute nightTemperatureC : Real;
        attribute humidityHighPct : Real;
        attribute co2SetpointPpm : Real;
    }

    part def ClimateComputer {
        attribute failed : Boolean = false;
        attribute activeSetpointC : Real;
        attribute temperatureToleranceC : Real;
        part setpoints : ClimateSetpoints;

        port airTemperatureIn : ~MeasurementPort;
        port humidityIn : ~MeasurementPort;
        port daylightIn : ~MeasurementPort;
        port setpointIn : CommandPort;
        port ventCmdOut : ~CommandPort;
        port screenCmdOut : ~CommandPort;
        port co2CmdOut : ~CommandPort;
        port heatCmdOut : ~CommandPort;
    }

    // ---------------------------------------------------------------
    // Grower office PC (setpoint software)
    // ---------------------------------------------------------------

    part def GrowerOfficePC {
        doc /* Office PC from which the grower changes setpoints. */
        attribute setpointChangeEnabled : Boolean = true;
        attribute visibleElementCount : Integer;
        attribute maxElementsPerScreen : Integer;
        port setpointOut : ~CommandPort;
    }

    // ---------------------------------------------------------------
    // Greenhouse climate control system (system of interest)
    // ---------------------------------------------------------------

    part def GreenhouseClimateControlSystem {
        port heatIn : HeatPort;
        port setpointIn : CommandPort;

        part climateComputer : ClimateComputer;
        part airTemperatureSensor : AirTemperatureSensor;
        part humiditySensor : HumiditySensor;
        part daylightSensor : DaylightSensor;
        part roofVents : RoofVents;
        part energyScreen : EnergyScreen;
        part co2Doser : CO2Doser;
        part heater : Heater;

        connect airTemperatureSensor.measurementOut to climateComputer.airTemperatureIn;
        connect humiditySensor.measurementOut to climateComputer.humidityIn;
        connect daylightSensor.measurementOut to climateComputer.daylightIn;

        connect climateComputer.ventCmdOut to roofVents.commandIn;
        connect climateComputer.screenCmdOut to energyScreen.commandIn;
        connect climateComputer.co2CmdOut to co2Doser.commandIn;
        connect climateComputer.heatCmdOut to heater.commandIn;

        connect heatIn to heater.heatIn;
        connect setpointIn to climateComputer.setpointIn;
    }

    // ---------------------------------------------------------------
    // Context: greenhouse, external district heating, grower, system
    // ---------------------------------------------------------------

    part def GreenhouseClimateContext {
        part greenhouse : Greenhouse;
        part districtHeating : DistrictHeatingNetwork;
        part officePC : GrowerOfficePC;
        part climateControlSystem : GreenhouseClimateControlSystem;

        connect districtHeating.heatOut to climateControlSystem.heatIn;
        connect officePC.setpointOut to climateControlSystem.setpointIn;

        satisfy maintainAirTemperatureSetpoint by climateControlSystem;
        satisfy openRoofVentsOnHighHumidity by climateControlSystem;
        satisfy closeEnergyScreenAtNight by climateControlSystem;
        satisfy dosCO2InDaylightWhenVentsClosed by climateControlSystem;
        satisfy changeSetpointsFromOfficePC by officePC;
        satisfy minimiseEnergyUse by climateControlSystem;
        satisfy ventsSafeOnControllerFailure by climateControlSystem;
        satisfy clearUncluttedSoftwareScreens by officePC;
    }

    part climateControlContext : GreenhouseClimateContext;

    // ---------------------------------------------------------------
    // Requirements (IDs taken from source document order)
    // ---------------------------------------------------------------

    requirement <'R-001'> maintainAirTemperatureSetpoint {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            (ctx.greenhouse.airTemperatureC - ctx.climateControlSystem.climateComputer.activeSetpointC
                <= ctx.climateControlSystem.climateComputer.temperatureToleranceC)
            and
            (ctx.climateControlSystem.climateComputer.activeSetpointC - ctx.greenhouse.airTemperatureC
                <= ctx.climateControlSystem.climateComputer.temperatureToleranceC)
        }
    }

    requirement <'R-002'> openRoofVentsOnHighHumidity {
        doc /* The roof vents shall open when the humidity is too high. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            (ctx.greenhouse.relativeHumidityPct > ctx.climateControlSystem.climateComputer.setpoints.humidityHighPct)
                implies ctx.climateControlSystem.roofVents.isOpen
        }
    }

    requirement <'R-003'> closeEnergyScreenAtNight {
        doc /* The energy screen shall close at night to reduce heat loss. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            (not ctx.greenhouse.isDaylight) implies ctx.climateControlSystem.energyScreen.isClosed
        }
    }

    requirement <'R-004'> dosCO2InDaylightWhenVentsClosed {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            ctx.climateControlSystem.co2Doser.isDosing
                implies (ctx.greenhouse.isDaylight and not ctx.climateControlSystem.roofVents.isOpen)
        }
    }

    requirement <'R-005'> changeSetpointsFromOfficePC {
        doc /* The grower shall be able to change setpoints from the office PC. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            ctx.officePC.setpointChangeEnabled
        }
    }

    requirement <'R-006'> minimiseEnergyUse {
        doc /* The system should use as little energy as possible. */
        subject ctx : GreenhouseClimateContext;
    }

    requirement <'R-007'> ventsSafeOnControllerFailure {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            ctx.climateControlSystem.climateComputer.failed
                implies (ctx.climateControlSystem.roofVents.isOpen == ctx.climateControlSystem.roofVents.safePositionOpen)
        }
    }

    requirement <'R-008'> clearUncluttedSoftwareScreens {
        doc /* The screens of the software should be clear and not overloaded. */
        subject ctx : GreenhouseClimateContext;
        require constraint {
            ctx.officePC.visibleElementCount <= ctx.officePC.maxElementsPerScreen
        }
    }

    // ---------------------------------------------------------------
    // Verification cases (one per requirement)
    // ---------------------------------------------------------------

    verification case vcR001 {
        doc /* Test: step the outside climate and check air temperature tracks day/night setpoint within tolerance. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement maintainAirTemperatureSetpoint; }
    }

    verification case vcR002 {
        doc /* Test: raise humidity above the high threshold and check roof vents open. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement openRoofVentsOnHighHumidity; }
    }

    verification case vcR003 {
        doc /* Test: simulate night and check the energy screen closes. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement closeEnergyScreenAtNight; }
    }

    verification case vcR004 {
        doc /* Test: with vents closed in daylight, check CO2 dosing is active; check dosing is inactive otherwise. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement dosCO2InDaylightWhenVentsClosed; }
    }

    verification case vcR005 {
        doc /* Test: change day and night setpoints from the office PC and check the controller accepts them. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement changeSetpointsFromOfficePC; }
    }

    verification case vcR006 {
        doc /* Analysis: compare modelled energy consumption of the control strategy against a baseline strategy. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement minimiseEnergyUse; }
    }

    verification case vcR007 {
        doc /* Test: inject a climate computer failure and check the roof vents move to the safe position. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement ventsSafeOnControllerFailure; }
    }

    verification case vcR008 {
        doc /* Inspection: review office PC screens against the element limit per screen. */
        subject sut : GreenhouseClimateContext;
        objective { verify requirement clearUncluttedSoftwareScreens; }
    }
}
```