```sysml
package CubeSatEpsModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TelemetryData;
    item def ShedCommand;

    port def TelemetryPort {
        out item telemetry : TelemetryData;
    }
    port def ShedPort {
        out item shedCmd : ShedCommand;
    }

    // ---------------- Structure ----------------
    part def SolarPowerHarvester {
        attribute mpptEnabled : Boolean;
    }
    part def BatteryPack {
        attribute cellChemistry : String;
        attribute batteryVoltage : Real;
        attribute batteryTemperature : Real;
        attribute batteryMass : MassValue;
    }
    part def PowerDistribution {
        attribute bus3v3Voltage : Real = 3.3;
        attribute bus5vVoltage : Real = 5.0;
        attribute hasUnregulatedBatteryBus : Boolean;
    }
    part def PayloadChannel {
        port shedIn : ~ShedPort;
        attribute switchable : Boolean;
        attribute currentLimit : ElectricCurrentValue;
    }
    part def TelemetryUnit {
        port telemetryOut : TelemetryPort;
        attribute reportsBusVoltages : Boolean;
        attribute reportsBusCurrents : Boolean;
        attribute reportsBatteryTemperature : Boolean;
    }
    part def LoadShedController {
        port shedOut : ShedPort;
        attribute shedThresholdVoltage : Real;
    }
    part def BatteryHeater {
        attribute heaterOnTemperature : Real;
    }
    part def LatchupProtection {
        attribute autoRecovery : Boolean;
    }

    part def Eps {
        port obcTelemetry : TelemetryPort;

        part solarHarvester : SolarPowerHarvester;
        part battery : BatteryPack;
        part distribution : PowerDistribution;
        part payloadChannel : PayloadChannel;
        part telemetryUnit : TelemetryUnit;
        part loadShedController : LoadShedController;
        part batteryHeater : BatteryHeater;
        part latchupProtection : LatchupProtection;

        attribute orbitAveragePowerEol : PowerValue;
        attribute totalMass : MassValue;
        attribute tidTolerance : Real; // krad

        connect loadShedController.shedOut to payloadChannel.shedIn;
    }

    part eps : Eps;

    // ---------------- Requirements ----------------
    requirement <'EPS-010'> harvestSolarPower {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }

    requirement <'EPS-020'> storeEnergy {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }

    requirement <'EPS-030'> provideBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        subject distribution : PowerDistribution;
        attribute nominal3v3 : Real = 3.3;
        attribute nominal5v : Real = 5.0;
        require constraint { distribution.bus3v3Voltage == nominal3v3 and distribution.bus5vVoltage == nominal5v }
    }

    requirement <'EPS-040'> switchableChannels {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
        subject channel : PayloadChannel;
        attribute minLimit : ElectricCurrentValue = 0 [A];
        require constraint { channel.switchable and channel.currentLimit > minLimit }
    }

    requirement <'EPS-050'> reportTelemetry {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
        subject telemetryUnit : TelemetryUnit;
        require constraint { telemetryUnit.reportsBusVoltages and telemetryUnit.reportsBusCurrents and telemetryUnit.reportsBatteryTemperature }
    }

    requirement <'EPS-060'> shedNonEssentialLoads {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        subject controller : LoadShedController;
        attribute thresholdVoltage : Real = 6.4;
        require constraint { controller.shedThresholdVoltage >= thresholdVoltage }
    }

    requirement <'EPS-070'> heatBattery {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        subject heater : BatteryHeater;
        attribute minTemperatureCelsius : Real = 0.0;
        require constraint { heater.heaterOnTemperature >= minTemperatureCelsius }
    }

    requirement <'EPS-080'> orbitAveragePower {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        subject epsSubject : Eps;
        attribute minPower : PowerValue = 6 [W];
        require constraint { epsSubject.orbitAveragePowerEol >= minPower }
    }

    requirement <'EPS-090'> massLimit {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        subject epsSubject : Eps;
        attribute maxMass : MassValue = 0.35 [kg];
        require constraint { epsSubject.totalMass <= maxMass }
    }

    requirement <'EPS-100'> latchupRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
        subject protection : LatchupProtection;
        require constraint { protection.autoRecovery }
    }

    requirement <'EPS-110'> radiationTolerance {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        subject epsSubject : Eps;
        attribute requiredDose : Real = 10.0;
        require constraint { epsSubject.tidTolerance >= requiredDose }
    }

    // ---------------- Satisfaction ----------------
    satisfy harvestSolarPower by eps.solarHarvester;
    satisfy storeEnergy by eps.battery;
    satisfy provideBuses by eps.distribution;
    satisfy switchableChannels by eps.payloadChannel;
    satisfy reportTelemetry by eps.telemetryUnit;
    satisfy shedNonEssentialLoads by eps.loadShedController;
    satisfy shedNonEssentialLoads by eps.payloadChannel;
    satisfy heatBattery by eps.batteryHeater;
    satisfy heatBattery by eps.battery;
    satisfy orbitAveragePower by eps.solarHarvester;
    satisfy orbitAveragePower by eps.battery;
    satisfy massLimit by eps;
    satisfy latchupRecovery by eps.latchupProtection;
    satisfy radiationTolerance by eps;

    // ---------------- Verification ----------------
    verification harvestSolarPowerTest {
        subject testSubject : Eps;
        objective { verify harvestSolarPower; }
    }
    verification storeEnergyTest {
        subject testSubject : Eps;
        objective { verify storeEnergy; }
    }
    verification provideBusesTest {
        subject testSubject : Eps;
        objective { verify provideBuses; }
    }
    verification switchableChannelsTest {
        subject testSubject : Eps;
        objective { verify switchableChannels; }
    }
    verification reportTelemetryTest {
        subject testSubject : Eps;
        objective { verify reportTelemetry; }
    }
    verification shedNonEssentialLoadsTest {
        subject testSubject : Eps;
        objective { verify shedNonEssentialLoads; }
    }
    verification heatBatteryTest {
        subject testSubject : Eps;
        objective { verify heatBattery; }
    }
    verification orbitAveragePowerTest {
        subject testSubject : Eps;
        objective { verify orbitAveragePower; }
    }
    verification massLimitTest {
        subject testSubject : Eps;
        objective { verify massLimit; }
    }
    verification latchupRecoveryTest {
        subject testSubject : Eps;
        objective { verify latchupRecovery; }
    }
    verification radiationToleranceTest {
        subject testSubject : Eps;
        objective { verify radiationTolerance; }
    }
}
```