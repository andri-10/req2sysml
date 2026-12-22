```sysml
package ElectricalPowerSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def SolarPower;
    item def BatteryPower;
    item def RegulatedPower;
    item def HeatFlow;
    item def TelemetryRequest;
    item def EpsTelemetry;
    item def BatterySenseData;
    item def BusSenseData;
    item def ChannelSenseData;
    item def ChannelCommand;
    item def HeaterCommand;

    // ---------------- Ports ----------------
    port def PowerPort {
        out item solar : SolarPower;
        out item battery : BatteryPower;
        out item regulated : RegulatedPower;
    }
    port def DataPort {
        inout item request : TelemetryRequest;
        inout item telemetry : EpsTelemetry;
    }
    port def ControlPort {
        out item channelCommand : ChannelCommand;
        out item heaterCommand : HeaterCommand;
    }
    port def SensePort {
        out item batterySense : BatterySenseData;
        out item busSense : BusSenseData;
        out item channelSense : ChannelSenseData;
    }
    port def HeatPort {
        out item heat : HeatFlow;
    }

    // ---------------- Component definitions ----------------
    part def SolarArrays {
        port arrayOut : PowerPort;
    }
    part def Obc {
        port epsLink : ~DataPort;
    }
    part def PayloadUnit {
        port powerIn : ~PowerPort;
    }
    part def MpptConverter {
        port arrayIn : ~PowerPort;
        port chargeOut : PowerPort;
        attribute minOrbitAveragePowerEol : PowerValue = 6 [W];
        attribute totalIonisingDoseToleranceKrad : Real = 10;
    }
    part def BatteryPack {
        port chargeIn : ~PowerPort;
        port busOut : PowerPort;
        port heaterPowerOut : PowerPort;
        port heatIn : ~HeatPort;
        port senseOut : SensePort;
        attribute epsTotalMassLimit : MassValue = 0.35 [kg];
    }
    part def BatteryHeater {
        port powerIn : ~PowerPort;
        port controlIn : ~ControlPort;
        port heatOut : HeatPort;
    }
    part def PowerRegulationUnit {
        port batteryBusIn : ~PowerPort;
        port busOut : PowerPort;
        port senseOut : SensePort;
        attribute regulatedBus1VoltageV : Real = 3.3;
        attribute regulatedBus2VoltageV : Real = 5;
        attribute totalIonisingDoseToleranceKrad : Real = 10;
    }
    part def PayloadSwitchBank {
        port powerIn : ~PowerPort;
        port payloadOut : PowerPort;
        port controlIn : ~ControlPort;
        port senseOut : SensePort;
        attribute totalIonisingDoseToleranceKrad : Real = 10;
    }
    part def EpsController {
        port obcLink : DataPort;
        port batterySenseIn : ~SensePort;
        port busSenseIn : ~SensePort;
        port channelSenseIn : ~SensePort;
        port switchControlOut : ControlPort;
        port heaterControlOut : ControlPort;
        attribute loadSheddingVoltageThresholdV : Real = 6.4;
        attribute heaterOnTemperatureThresholdCelsius : Real = 0;
        attribute totalIonisingDoseToleranceKrad : Real = 10;
    }

    // ---------------- System ----------------
    part def ElectricalPowerSystem {
        part solarArrays : SolarArrays;
        part obc : Obc;
        part payloadUnits : PayloadUnit [1..*];
        part mpptConverter : MpptConverter;
        part batteryPack : BatteryPack;
        part batteryHeater : BatteryHeater;
        part powerRegulationUnit : PowerRegulationUnit;
        part payloadSwitchBank : PayloadSwitchBank;
        part epsController : EpsController;

        connect solarArrays.arrayOut to mpptConverter.arrayIn;
        connect mpptConverter.chargeOut to batteryPack.chargeIn;
        connect batteryPack.busOut to powerRegulationUnit.batteryBusIn;
        connect batteryPack.heaterPowerOut to batteryHeater.powerIn;
        connect batteryHeater.heatOut to batteryPack.heatIn;
        connect powerRegulationUnit.busOut to payloadSwitchBank.powerIn;
        connect payloadSwitchBank.payloadOut to payloadUnits.powerIn;
        connect batteryPack.senseOut to epsController.batterySenseIn;
        connect powerRegulationUnit.senseOut to epsController.busSenseIn;
        connect payloadSwitchBank.senseOut to epsController.channelSenseIn;
        connect epsController.switchControlOut to payloadSwitchBank.controlIn;
        connect epsController.heaterControlOut to batteryHeater.controlIn;
        connect epsController.obcLink to obc.epsLink;
    }

    part electricalPowerSystem : ElectricalPowerSystem;

    // ---------------- Requirements ----------------
    requirement <'EPS-010'> harvestSolarPower {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }
    requirement <'EPS-020'> storeEnergy {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }
    requirement <'EPS-030'> provideBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        subject regulation : PowerRegulationUnit;
        attribute bus1Voltage : Real = 3.3;
        attribute bus2Voltage : Real = 5;
        require constraint { regulation.regulatedBus1VoltageV == bus1Voltage }
        require constraint { regulation.regulatedBus2VoltageV == bus2Voltage }
    }
    requirement <'EPS-040'> switchablePayloadChannels {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
    }
    requirement <'EPS-050'> reportTelemetry {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
    }
    requirement <'EPS-060'> loadShedding {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        subject controller : EpsController;
        attribute sheddingThreshold : Real = 6.4;
        require constraint { controller.loadSheddingVoltageThresholdV == sheddingThreshold }
    }
    requirement <'EPS-070'> batteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        subject controller : EpsController;
        attribute heatingThreshold : Real = 0;
        require constraint { controller.heaterOnTemperatureThresholdCelsius == heatingThreshold }
    }
    requirement <'EPS-080'> orbitAveragePower {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        subject converter : MpptConverter;
        attribute requiredPower : PowerValue = 6 [W];
        require constraint { converter.minOrbitAveragePowerEol >= requiredPower }
    }
    requirement <'EPS-090'> totalMassLimit {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        subject battery : BatteryPack;
        attribute maxMass : MassValue = 0.35 [kg];
        require constraint { battery.epsTotalMassLimit <= maxMass }
    }
    requirement <'EPS-100'> latchUpRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
    }
    requirement <'EPS-110'> totalIonisingDose {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        subject regulation : PowerRegulationUnit;
        attribute requiredDoseKrad : Real = 10;
        require constraint { regulation.totalIonisingDoseToleranceKrad >= requiredDoseKrad }
    }

    // ---------------- Satisfaction ----------------
    satisfy harvestSolarPower by electricalPowerSystem.mpptConverter;
    satisfy storeEnergy by electricalPowerSystem.batteryPack;
    satisfy provideBuses by electricalPowerSystem.powerRegulationUnit;
    satisfy switchablePayloadChannels by electricalPowerSystem.payloadSwitchBank;
    satisfy reportTelemetry by electricalPowerSystem.epsController;
    satisfy loadShedding by electricalPowerSystem.epsController;
    satisfy loadShedding by electricalPowerSystem.payloadSwitchBank;
    satisfy batteryHeating by electricalPowerSystem.epsController;
    satisfy batteryHeating by electricalPowerSystem.batteryHeater;
    satisfy orbitAveragePower by electricalPowerSystem.mpptConverter;
    satisfy orbitAveragePower by electricalPowerSystem.batteryPack;
    satisfy totalMassLimit by electricalPowerSystem.mpptConverter;
    satisfy totalMassLimit by electricalPowerSystem.batteryPack;
    satisfy totalMassLimit by electricalPowerSystem.batteryHeater;
    satisfy totalMassLimit by electricalPowerSystem.powerRegulationUnit;
    satisfy totalMassLimit by electricalPowerSystem.payloadSwitchBank;
    satisfy totalMassLimit by electricalPowerSystem.epsController;
    satisfy latchUpRecovery by electricalPowerSystem.epsController;
    satisfy latchUpRecovery by electricalPowerSystem.payloadSwitchBank;
    satisfy totalIonisingDose by electricalPowerSystem.mpptConverter;
    satisfy totalIonisingDose by electricalPowerSystem.powerRegulationUnit;
    satisfy totalIonisingDose by electricalPowerSystem.payloadSwitchBank;
    satisfy totalIonisingDose by electricalPowerSystem.epsController;

    // ---------------- Verification ----------------
    verification verifyMpptHarvest {
        doc /* Test with a solar array simulator over varying I-V curves. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify harvestSolarPower;
        }
    }
    verification verifyBatteryStorage {
        doc /* Charge/discharge cycles with an eclipse load profile. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify storeEnergy;
        }
    }
    verification verifyBusVoltages {
        doc /* Measure 3.3 V and 5 V regulation and battery bus presence. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify provideBuses;
        }
    }
    verification verifyPayloadChannels {
        doc /* Switch each channel individually and inject overload to check current limiting. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify switchablePayloadChannels;
        }
    }
    verification verifyTelemetry {
        doc /* OBC simulator requests telemetry and compares against reference measurements. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify reportTelemetry;
        }
    }
    verification verifyLoadShedding {
        doc /* Ramp battery simulator voltage below 6.4 V and check non-essential channels switch off. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify loadShedding;
        }
    }
    verification verifyBatteryHeating {
        doc /* Thermal-chamber test that the heater turns on below 0 degrees Celsius. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify batteryHeating;
        }
    }
    verification verifyOrbitAveragePower {
        doc /* Analysis: orbit power budget with end-of-life degradation. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify orbitAveragePower;
        }
    }
    verification verifyMass {
        doc /* Inspection: weigh flight boards and battery. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify totalMassLimit;
        }
    }
    verification verifyLatchupRecovery {
        doc /* Inject emulated latch-up current and check automatic recovery. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify latchUpRecovery;
        }
    }
    verification verifyRadiationTolerance {
        doc /* Analysis: component TID ratings and test data against 10 krad. */
        subject testSubject : ElectricalPowerSystem;
        objective {
            verify totalIonisingDose;
        }
    }
}
```