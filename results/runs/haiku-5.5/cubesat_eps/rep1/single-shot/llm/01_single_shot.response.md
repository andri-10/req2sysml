```sysml
package EpsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TelemetryReport;

    port def TelemetryPort {
        out item telemetry : TelemetryReport;
    }

    // ---------------- Component types ----------------
    part def SolarArray;

    part def MpptController;

    part def BatteryPack {
        attribute temperature : TemperatureValue;
        attribute heaterActivationTemperature : TemperatureValue;
    }

    part def BatteryHeater;

    part def BusDistribution;

    part def PayloadChannel {
        attribute currentLimit : ElectricCurrentValue;
    }

    part def TelemetryInterface {
        port telemetryOut : TelemetryPort;
    }

    part def LoadProtection;

    part def LatchUpRecovery;

    part def Eps {
        attribute orbitAveragePower : PowerValue;
        attribute totalMass : MassValue;
        attribute loadDisconnectVoltage : ElectricPotentialValue;
        attribute tidWithstand : Real;

        part solarArrays : SolarArray [1..*];
        part mpptController : MpptController;
        part batteryPack : BatteryPack;
        part batteryHeater : BatteryHeater;
        part busDistribution : BusDistribution;
        part payloadChannels : PayloadChannel [1..*];
        part telemetryInterface : TelemetryInterface;
        part loadProtection : LoadProtection;
        part latchUpRecovery : LatchUpRecovery;
    }

    part def Obc {
        port telemetryIn : ~TelemetryPort;
    }

    // ---------------- Structure ----------------
    part eps : Eps;
    part obc : Obc;

    connect eps.telemetryInterface.telemetryOut to obc.telemetryIn;

    // ---------------- Requirements ----------------
    requirement <'EPS-010'> mpptHarvesting {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }

    requirement <'EPS-020'> batteryStorage {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }

    requirement <'EPS-030'> regulatedBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
    }

    requirement <'EPS-040'> payloadChannelSwitching {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
    }

    requirement <'EPS-050'> telemetryReporting {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
    }

    requirement <'EPS-060'> undervoltageLoadShedding {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        subject eps : Eps;
        attribute cutoffVoltage : ElectricPotentialValue = 6.4 [V];
        require constraint { eps.loadDisconnectVoltage == cutoffVoltage }
    }

    requirement <'EPS-070'> batteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        subject battery : BatteryPack;
        attribute freezingPoint : TemperatureValue = 273.15 [K];
        require constraint { battery.heaterActivationTemperature >= freezingPoint }
    }

    requirement <'EPS-080'> orbitPowerTarget {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        subject eps : Eps;
        attribute minOrbitPower : PowerValue = 6 [W];
        require constraint { eps.orbitAveragePower >= minOrbitPower }
    }

    requirement <'EPS-090'> massBudget {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        subject eps : Eps;
        attribute maxMass : MassValue = 0.35 [kg];
        require constraint { eps.totalMass <= maxMass }
    }

    requirement <'EPS-100'> singleEventLatchUpRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
    }

    requirement <'EPS-110'> totalIonisingDoseTolerance {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        subject eps : Eps;
        attribute requiredTid : Real = 10;
        require constraint { eps.tidWithstand >= requiredTid }
    }

    // ---------------- Satisfaction ----------------
    satisfy mpptHarvesting by eps.solarArrays;
    satisfy mpptHarvesting by eps.mpptController;
    satisfy batteryStorage by eps.batteryPack;
    satisfy regulatedBuses by eps.busDistribution;
    satisfy payloadChannelSwitching by eps.payloadChannels;
    satisfy telemetryReporting by eps.telemetryInterface;
    satisfy undervoltageLoadShedding by eps.loadProtection;
    satisfy batteryHeating by eps.batteryHeater;
    satisfy batteryHeating by eps.batteryPack;
    satisfy orbitPowerTarget by eps;
    satisfy massBudget by eps;
    satisfy singleEventLatchUpRecovery by eps.latchUpRecovery;
    satisfy totalIonisingDoseTolerance by eps;

    // ---------------- Verification ----------------
    verification functionalVerification {
        subject testSubject : Eps;
        objective {
            verify mpptHarvesting;
            verify batteryStorage;
            verify regulatedBuses;
            verify payloadChannelSwitching;
            verify telemetryReporting;
            verify undervoltageLoadShedding;
            verify batteryHeating;
        }
    }

    verification analysisVerification {
        subject testSubject : Eps;
        objective {
            verify orbitPowerTarget;
            verify massBudget;
            verify singleEventLatchUpRecovery;
            verify totalIonisingDoseTolerance;
        }
    }
}
```