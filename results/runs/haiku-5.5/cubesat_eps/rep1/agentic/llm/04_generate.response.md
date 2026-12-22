```sysml
package ElectricalPowerSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def ElectricalPower;
    item def TelemetryFrame;
    item def ControlCommand;
    item def Measurement;

    // ---------------- Port definitions ----------------
    port def ElectricalPowerPort {
        inout item power : ElectricalPower;
    }
    port def TelemetryPort {
        inout item telemetry : TelemetryFrame;
        inout item command : ControlCommand;
    }
    port def ControlPort {
        inout item command : ControlCommand;
    }
    port def MeasurementPort {
        inout item measurement : Measurement;
    }

    // ---------------- Component part definitions ----------------
    part def BodyMountedSolarArrays {
        // External: supplies unregulated input power to the MPPT converter.
        port solarOut : ElectricalPowerPort;
    }

    part def OnboardComputer {
        // External: requests EPS telemetry and issues EPS commands.
        port obcLink : TelemetryPort;
    }

    part def MpptConverter {
        port solarIn : ElectricalPowerPort;
        port harvestOut : ElectricalPowerPort;
        // EPS-080: orbit-average power in W
        attribute orbitAveragePowerMin : PowerValue = 6 [W];
    }

    part def BatteryPack {
        port batteryBus : ElectricalPowerPort;
        port cellMeasurementOut : MeasurementPort;
    }

    part def BatteryHeater {
        port heaterPower : ElectricalPowerPort;
        port tempIn : MeasurementPort;
        // EPS-070: enable temperature in degrees Celsius (°C)
        attribute heatEnableTemperature : Real = 0;
    }

    part def PowerConditioner {
        port batteryIn : ElectricalPowerPort;
        port regulated3v3Out : ElectricalPowerPort;
        port regulated5vOut : ElectricalPowerPort;
        // EPS-030: regulated bus voltages in V
        attribute regulated3v3Voltage : Real = 3.3;
        attribute regulated5vVoltage : Real = 5;
        // EPS-110: total ionising dose in krad
        attribute totalIonisingDoseMin : Real = 10;
    }

    part def PayloadPowerSwitch {
        port unregulatedIn : ElectricalPowerPort;
        port regulated3v3In : ElectricalPowerPort;
        port regulated5vIn : ElectricalPowerPort;
        port payloadOut : ElectricalPowerPort;
        port switchControl : ControlPort;
    }

    part def EpsController {
        port obcLink : TelemetryPort;
        port measurementIn : MeasurementPort;
        port controlOut : ControlPort;
        // EPS-060: undervoltage threshold in V
        attribute undervoltageThreshold : Real = 6.4;
        // EPS-090: total mass budget
        attribute totalMassLimit : MassValue = 0.35 [kg];
    }

    // ---------------- System ----------------
    part def ElectricalPowerSystem {
        part bodyMountedSolarArrays : BodyMountedSolarArrays;
        part onboardComputer : OnboardComputer;
        part mpptConverter : MpptConverter;
        part batteryPack : BatteryPack;
        part batteryHeater : BatteryHeater;
        part powerConditioner : PowerConditioner;
        part payloadPowerSwitch : PayloadPowerSwitch;
        part epsController : EpsController;

        connect bodyMountedSolarArrays.solarOut to mpptConverter.solarIn;
        connect mpptConverter.harvestOut to batteryPack.batteryBus;
        connect batteryPack.batteryBus to powerConditioner.batteryIn;
        connect batteryPack.batteryBus to payloadPowerSwitch.unregulatedIn;
        connect powerConditioner.regulated3v3Out to payloadPowerSwitch.regulated3v3In;
        connect powerConditioner.regulated5vOut to payloadPowerSwitch.regulated5vIn;
        connect batteryPack.batteryBus to batteryHeater.heaterPower;
        connect batteryPack.cellMeasurementOut to batteryHeater.tempIn;
        connect batteryPack.cellMeasurementOut to epsController.measurementIn;
        connect epsController.controlOut to payloadPowerSwitch.switchControl;
        connect onboardComputer.obcLink to epsController.obcLink;
    }

    part eps : ElectricalPowerSystem;

    // ---------------- Requirements ----------------
    requirement <'EPS-010'> harvestMppt {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }

    requirement <'EPS-020'> energyStorage {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }

    requirement <'EPS-030'> regulatedBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        subject powerConditioner : PowerConditioner;
        attribute v3Limit : Real = 3.3;
        attribute v5Limit : Real = 5;
        require constraint {
            powerConditioner.regulated3v3Voltage == v3Limit and powerConditioner.regulated5vVoltage == v5Limit
        }
    }

    requirement <'EPS-040'> payloadChannels {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
    }

    requirement <'EPS-050'> telemetryReporting {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
    }

    requirement <'EPS-060'> undervoltageShedding {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        subject epsController : EpsController;
        attribute thresholdLimit : Real = 6.4;
        require constraint {
            epsController.undervoltageThreshold == thresholdLimit
        }
    }

    requirement <'EPS-070'> batteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        subject batteryHeater : BatteryHeater;
        attribute tempLimit : Real = 0;
        require constraint {
            batteryHeater.heatEnableTemperature == tempLimit
        }
    }

    requirement <'EPS-080'> orbitAveragePower {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        subject mpptConverter : MpptConverter;
        attribute minPower : PowerValue = 6 [W];
        require constraint {
            mpptConverter.orbitAveragePowerMin >= minPower
        }
    }

    requirement <'EPS-090'> totalMassBudget {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        subject epsController : EpsController;
        attribute massLimit : MassValue = 0.35 [kg];
        require constraint {
            epsController.totalMassLimit <= massLimit
        }
    }

    requirement <'EPS-100'> latchUpRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
    }

    requirement <'EPS-110'> totalIonisingDose {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        subject powerConditioner : PowerConditioner;
        attribute tidMin : Real = 10;
        require constraint {
            powerConditioner.totalIonisingDoseMin >= tidMin
        }
    }

    // ---------------- Satisfaction ----------------
    satisfy harvestMppt by eps.mpptConverter;

    satisfy energyStorage by eps.batteryPack;

    satisfy regulatedBuses by eps.powerConditioner;

    satisfy payloadChannels by eps.payloadPowerSwitch;

    satisfy telemetryReporting by eps.epsController;

    satisfy undervoltageShedding by eps.epsController;

    satisfy batteryHeating by eps.batteryHeater;

    satisfy orbitAveragePower by eps.mpptConverter;

    satisfy totalMassBudget by eps.batteryPack;
    satisfy totalMassBudget by eps.batteryHeater;
    satisfy totalMassBudget by eps.mpptConverter;
    satisfy totalMassBudget by eps.powerConditioner;
    satisfy totalMassBudget by eps.payloadPowerSwitch;
    satisfy totalMassBudget by eps.epsController;

    satisfy latchUpRecovery by eps.powerConditioner;

    satisfy totalIonisingDose by eps.mpptConverter;
    satisfy totalIonisingDose by eps.powerConditioner;
    satisfy totalIonisingDose by eps.payloadPowerSwitch;
    satisfy totalIonisingDose by eps.epsController;

    // ---------------- Verification ----------------
    verification mpptTrackingTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify harvestMppt;
        }
    }

    verification orbitAveragePowerAnalysis {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify orbitAveragePower;
        }
    }

    verification batteryEclipseTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify energyStorage;
        }
    }

    verification regulatedBusTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify regulatedBuses;
        }
    }

    verification payloadChannelTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify payloadChannels;
        }
    }

    verification telemetryReportTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify telemetryReporting;
        }
    }

    verification undervoltageSheddingTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify undervoltageShedding;
        }
    }

    verification batteryHeaterThermalTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify batteryHeating;
        }
    }

    verification epsMassInspection {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify totalMassBudget;
        }
    }

    verification latchUpInjectionTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify latchUpRecovery;
        }
    }

    verification totalIonisingDoseTest {
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify totalIonisingDose;
        }
    }
}
```