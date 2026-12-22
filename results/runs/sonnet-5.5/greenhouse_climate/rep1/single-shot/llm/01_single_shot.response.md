```sysml
package GreenhouseClimateControlModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def TemperatureReading;
    item def HumidityReading;
    item def LightReading;
    item def VentCommand;
    item def ScreenCommand;
    item def Co2Command;
    item def HeatCommand;
    item def SetpointData;

    // ---------------- Ports ----------------
    port def TemperaturePort { out item reading : TemperatureReading; }
    port def HumidityPort { out item reading : HumidityReading; }
    port def LightPort { out item reading : LightReading; }
    port def VentCommandPort { out item command : VentCommand; }
    port def ScreenCommandPort { out item command : ScreenCommand; }
    port def Co2CommandPort { out item command : Co2Command; }
    port def HeatCommandPort { out item command : HeatCommand; }
    port def SetpointPort { out item setpoints : SetpointData; }

    // ---------------- Part definitions ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
    }
    part def HumiditySensor {
        port readingOut : HumidityPort;
    }
    part def LightSensor {
        port readingOut : LightPort;
    }
    part def RoofVent {
        port commandIn : ~VentCommandPort;
        attribute failSafePosition : Real;
    }
    part def EnergyScreen {
        port commandIn : ~ScreenCommandPort;
    }
    part def Co2Doser {
        port commandIn : ~Co2CommandPort;
    }
    part def HeatingValve {
        port commandIn : ~HeatCommandPort;
    }
    part def DistrictHeatingNetwork;

    part def OperatorInterface {
        attribute itemsPerScreen : Integer;
    }
    part def OfficePC {
        port setpointOut : SetpointPort;
        part operatorInterface : OperatorInterface;
    }

    part def ClimateComputer {
        port temperatureIn : ~TemperaturePort;
        port humidityIn : ~HumidityPort;
        port lightIn : ~LightPort;
        port setpointIn : ~SetpointPort;
        port ventCommandOut : VentCommandPort;
        port screenCommandOut : ScreenCommandPort;
        port co2CommandOut : Co2CommandPort;
        port heatCommandOut : HeatCommandPort;
        attribute temperatureDeviation : TemperatureValue;
        attribute dayNightSetpointsSupported : Boolean;
    }

    part def GreenhouseClimateSystem {
        attribute coveredAreaHa : Real;
        attribute cropGrownYearRound : Boolean;

        part climateComputer : ClimateComputer;
        part temperatureSensor : TemperatureSensor;
        part humiditySensor : HumiditySensor;
        part lightSensor : LightSensor;
        part roofVent : RoofVent;
        part energyScreen : EnergyScreen;
        part co2Doser : Co2Doser;
        part heatingValve : HeatingValve;
        part officePC : OfficePC;
        part districtHeating : DistrictHeatingNetwork;

        connect temperatureSensor.readingOut to climateComputer.temperatureIn;
        connect humiditySensor.readingOut to climateComputer.humidityIn;
        connect lightSensor.readingOut to climateComputer.lightIn;
        connect officePC.setpointOut to climateComputer.setpointIn;
        connect climateComputer.ventCommandOut to roofVent.commandIn;
        connect climateComputer.screenCommandOut to energyScreen.commandIn;
        connect climateComputer.co2CommandOut to co2Doser.commandIn;
        connect climateComputer.heatCommandOut to heatingValve.commandIn;
    }

    part greenhouseClimateSystem : GreenhouseClimateSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> temperatureSetpointControl {
        doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
        subject controller : ClimateComputer;
        attribute maxDeviation : TemperatureValue = 1 [K];
        require constraint { controller.temperatureDeviation <= maxDeviation }
    }

    requirement <'R-002'> greenhouseArea {
        doc /* The greenhouse covers 2 hectares. */
        subject greenhouse : GreenhouseClimateSystem;
        attribute requiredAreaHa : Real = 2;
        require constraint { greenhouse.coveredAreaHa == requiredAreaHa }
    }

    requirement <'R-003'> ventOpenOnHighHumidity {
        doc /* The roof vents shall open when the humidity is too high. */
    }

    requirement <'R-004'> energyScreenClosesAtNight {
        doc /* The energy screen shall close at night to reduce heat loss. */
    }

    requirement <'R-005'> co2DosingInDaylight {
        doc /* CO2 shall be dosed during daylight when the vents are closed. */
    }

    requirement <'R-006'> yearRoundTomatoes {
        doc /* Tomatoes are grown year-round. */
        subject greenhouse : GreenhouseClimateSystem;
        require constraint { greenhouse.cropGrownYearRound }
    }

    requirement <'R-007'> setpointChangeFromOfficePC {
        doc /* The grower shall be able to change setpoints from the office PC. */
    }

    requirement <'R-008'> minimalEnergyUse {
        doc /* The system should use as little energy as possible. */
    }

    requirement <'R-009'> ventSafePositionOnFailure {
        doc /* If the climate computer fails, the vents shall move to a safe position. */
        subject vent : RoofVent;
        attribute safePosition : Real = 0;
        require constraint { vent.failSafePosition == safePosition }
    }

    requirement <'R-010'> clearSoftwareScreens {
        doc /* The screens of the software should be clear and not overloaded. */
        subject ui : OperatorInterface;
        attribute maxItems : Integer = 12;
        require constraint { ui.itemsPerScreen <= maxItems }
    }

    // ---------------- Satisfaction ----------------
    satisfy temperatureSetpointControl by greenhouseClimateSystem.climateComputer;
    satisfy temperatureSetpointControl by greenhouseClimateSystem.temperatureSensor;
    satisfy temperatureSetpointControl by greenhouseClimateSystem.heatingValve;
    satisfy greenhouseArea by greenhouseClimateSystem;
    satisfy ventOpenOnHighHumidity by greenhouseClimateSystem.humiditySensor;
    satisfy ventOpenOnHighHumidity by greenhouseClimateSystem.climateComputer;
    satisfy ventOpenOnHighHumidity by greenhouseClimateSystem.roofVent;
    satisfy energyScreenClosesAtNight by greenhouseClimateSystem.energyScreen;
    satisfy energyScreenClosesAtNight by greenhouseClimateSystem.climateComputer;
    satisfy co2DosingInDaylight by greenhouseClimateSystem.co2Doser;
    satisfy co2DosingInDaylight by greenhouseClimateSystem.lightSensor;
    satisfy co2DosingInDaylight by greenhouseClimateSystem.climateComputer;
    satisfy yearRoundTomatoes by greenhouseClimateSystem;
    satisfy setpointChangeFromOfficePC by greenhouseClimateSystem.officePC;
    satisfy setpointChangeFromOfficePC by greenhouseClimateSystem.climateComputer;
    satisfy minimalEnergyUse by greenhouseClimateSystem.climateComputer;
    satisfy minimalEnergyUse by greenhouseClimateSystem.energyScreen;
    satisfy ventSafePositionOnFailure by greenhouseClimateSystem.roofVent;
    satisfy clearSoftwareScreens by greenhouseClimateSystem.officePC;

    // ---------------- Verification ----------------
    verification temperatureControlTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify temperatureSetpointControl; }
    }
    verification greenhouseAreaInspection {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify greenhouseArea; }
    }
    verification ventHumidityTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify ventOpenOnHighHumidity; }
    }
    verification energyScreenNightTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify energyScreenClosesAtNight; }
    }
    verification co2DosingTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify co2DosingInDaylight; }
    }
    verification yearRoundOperationReview {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify yearRoundTomatoes; }
    }
    verification setpointChangeTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify setpointChangeFromOfficePC; }
    }
    verification energyUseAnalysis {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify minimalEnergyUse; }
    }
    verification ventFailSafeTest {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify ventSafePositionOnFailure; }
    }
    verification userInterfaceReview {
        subject testSubject : GreenhouseClimateSystem;
        objective { verify clearSoftwareScreens; }
    }
}
```