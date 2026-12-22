```sysml
package GreenhouseClimateModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and ports ----------------
    item def Setpoint;
    item def SensorReading;
    item def ActuatorCommand;

    port def SetpointPort {
        out item setpoint : Setpoint;
    }
    port def SensorPort {
        out item reading : SensorReading;
    }
    port def CommandPort {
        out item command : ActuatorCommand;
    }

    // ---------------- Structure: component types ----------------
    part def OfficePc {
        port setpointOut : SetpointPort;
    }
    part def ClimateUserInterface;

    part def AirTemperatureSensor {
        port readingOut : SensorPort;
    }
    part def HumiditySensor {
        port readingOut : SensorPort;
    }
    part def DaylightSensor {
        port readingOut : SensorPort;
    }

    part def ClimateComputer {
        port setpointIn : ~SetpointPort;
        port temperatureIn : ~SensorPort;
        port humidityIn : ~SensorPort;
        port daylightIn : ~SensorPort;
        port ventCommandOut : CommandPort;
        port screenCommandOut : CommandPort;
        port co2CommandOut : CommandPort;
        port heatingCommandOut : CommandPort;
    }

    part def RoofVents {
        port commandIn : ~CommandPort;
    }
    part def EnergyScreen {
        port commandIn : ~CommandPort;
    }
    part def Co2Doser {
        port commandIn : ~CommandPort;
    }
    // District heating network is external; the valve is the local interface to it.
    part def HeatingValve {
        port commandIn : ~CommandPort;
    }

    // ---------------- Structure: system ----------------
    part def GreenhouseClimateControlSystem {
        part officePc : OfficePc;
        part climateSoftware : ClimateUserInterface;
        part climateComputer : ClimateComputer;
        part airTemperatureSensor : AirTemperatureSensor;
        part humiditySensor : HumiditySensor;
        part daylightSensor : DaylightSensor;
        part roofVents : RoofVents;
        part energyScreen : EnergyScreen;
        part co2Doser : Co2Doser;
        part heatingValve : HeatingValve;

        connect officePc.setpointOut to climateComputer.setpointIn;
        connect airTemperatureSensor.readingOut to climateComputer.temperatureIn;
        connect humiditySensor.readingOut to climateComputer.humidityIn;
        connect daylightSensor.readingOut to climateComputer.daylightIn;
        connect climateComputer.ventCommandOut to roofVents.commandIn;
        connect climateComputer.screenCommandOut to energyScreen.commandIn;
        connect climateComputer.co2CommandOut to co2Doser.commandIn;
        connect climateComputer.heatingCommandOut to heatingValve.commandIn;
    }

    part greenhouseControl : GreenhouseClimateControlSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> temperatureSetpointControl {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
    }

    requirement <'R-002'> roofVentHumidityOpening {
        doc /* The roof vents shall open when the humidity is too high. */
    }

    requirement <'R-003'> energyScreenNightClosing {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }

    requirement <'R-004'> co2DosingDaylight {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }

    requirement <'R-005'> setpointChangeFromOfficePc {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }

    requirement <'R-006'> minimumEnergyUse {
        doc /* The system should use as little energy as possible. */
    }

    requirement <'R-007'> ventSafePositionOnFailure {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
    }

    requirement <'R-008'> clearSoftwareScreens {
        doc /* The screens of the software should be clear and not overloaded. */
    }

    // ---------------- Satisfaction ----------------
    satisfy temperatureSetpointControl by greenhouseControl.climateComputer;
    satisfy temperatureSetpointControl by greenhouseControl.airTemperatureSensor;
    satisfy temperatureSetpointControl by greenhouseControl.heatingValve;

    satisfy roofVentHumidityOpening by greenhouseControl.climateComputer;
    satisfy roofVentHumidityOpening by greenhouseControl.humiditySensor;
    satisfy roofVentHumidityOpening by greenhouseControl.roofVents;

    satisfy energyScreenNightClosing by greenhouseControl.climateComputer;
    satisfy energyScreenNightClosing by greenhouseControl.daylightSensor;
    satisfy energyScreenNightClosing by greenhouseControl.energyScreen;

    satisfy co2DosingDaylight by greenhouseControl.climateComputer;
    satisfy co2DosingDaylight by greenhouseControl.daylightSensor;
    satisfy co2DosingDaylight by greenhouseControl.roofVents;
    satisfy co2DosingDaylight by greenhouseControl.co2Doser;

    satisfy setpointChangeFromOfficePc by greenhouseControl.officePc;
    satisfy setpointChangeFromOfficePc by greenhouseControl.climateComputer;

    satisfy minimumEnergyUse by greenhouseControl.climateComputer;

    satisfy ventSafePositionOnFailure by greenhouseControl.climateComputer;
    satisfy ventSafePositionOnFailure by greenhouseControl.roofVents;

    satisfy clearSoftwareScreens by greenhouseControl.climateSoftware;

    // ---------------- Verification ----------------
    verification testTemperatureSetpointControl {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify temperatureSetpointControl;
        }
    }

    verification testRoofVentHumidityOpening {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify roofVentHumidityOpening;
        }
    }

    verification testEnergyScreenNightClosing {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify energyScreenNightClosing;
        }
    }

    verification testCo2DosingDaylight {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify co2DosingDaylight;
        }
    }

    verification testSetpointChangeFromOfficePc {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify setpointChangeFromOfficePc;
        }
    }

    verification testMinimumEnergyUse {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify minimumEnergyUse;
        }
    }

    verification testVentSafePositionOnFailure {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify ventSafePositionOnFailure;
        }
    }

    verification testClearSoftwareScreens {
        subject testSubject : GreenhouseClimateControlSystem;
        objective {
            verify clearSoftwareScreens;
        }
    }
}
```