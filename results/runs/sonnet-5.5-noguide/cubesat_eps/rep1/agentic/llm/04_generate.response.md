```sysml
package ElectricalPowerSystemModel {
    private import ScalarValues::*;

    // ---------- Items ----------
    item def ElectricalPower;
    item def TelemetryRequest;
    item def HousekeepingData;
    item def MeasurementSignal;
    item def SwitchCommand;

    // ---------- Port definitions ----------
    port def PowerPort {
        inout item power : ElectricalPower;
    }
    port def DataPort {
        inout item request : TelemetryRequest;
        inout item housekeeping : HousekeepingData;
    }
    port def SensePort {
        out item measurement : MeasurementSignal;
    }
    port def ControlPort {
        out item command : SwitchCommand;
    }

    // ---------- Interface definitions ----------
    interface def PowerInterface {
        end supplierPort : PowerPort;
        end consumerPort : PowerPort;
    }
    interface def DataInterface {
        end endA : DataPort;
        end endB : DataPort;
    }
    interface def SenseInterface {
        end sensor : SensePort;
        end monitor : ~SensePort;
    }
    interface def ControlInterface {
        end commander : ControlPort;
        end actuator : ~ControlPort;
    }

    // ---------- Part definitions ----------
    // External: body-mounted solar arrays
    part def SolarArray {
        port pvPowerOut : PowerPort;
    }

    // External: on-board computer
    part def ObcInterface {
        port dataPort : DataPort;
    }

    // External: payload and platform loads
    part def PayloadLoad {
        port loadPowerIn : PowerPort;
    }

    part def MpptConverter {
        port pvIn : PowerPort;
        port chargeOut : PowerPort;
        attribute orbitAveragePowerEol : Real = 6; // W, EPS-080
    }

    part def BatteryPack {
        port chargePort : PowerPort;
        port tempSensePort : SensePort;
    }

    part def BatteryHeater {
        port heaterPowerIn : PowerPort;
        port heaterCmdIn : ~ControlPort;
        attribute heatingThreshold : Real = 0; // degC, EPS-070
    }

    part def BusRegulator {
        port batteryBusIn : PowerPort;
        port bus3v3Out : PowerPort;
        port bus5vOut : PowerPort;
        port batteryBusOut : PowerPort;
        attribute regulatedBus1Voltage : Real = 3.3; // V, EPS-030
        attribute regulatedBus2Voltage : Real = 5;   // V, EPS-030
    }

    part def PayloadSwitchChannel {
        port busIn : PowerPort;
        port loadOut : PowerPort;
        port switchCmdIn : ~ControlPort;
        port currentSenseOut : SensePort;
    }

    part def EpsController {
        port obcDataPort : DataPort;
        port senseIn : ~SensePort;
        port heaterCmdOut : ControlPort;
        port loadCmdOut : ControlPort;
        attribute loadShedVoltageThreshold : Real = 6.4; // V, EPS-060
    }

    // ---------- System ----------
    part def ElectricalPowerSystem {
        // External elements (outside the EPS boundary)
        part solarArray : SolarArray;
        part obc : ObcInterface;
        part payloadLoad : PayloadLoad;

        // Internal elements
        part mpptConverter : MpptConverter;
        part batteryPack : BatteryPack;
        part batteryHeater : BatteryHeater;
        part busRegulator : BusRegulator;
        part payloadSwitchChannel : PayloadSwitchChannel[1..*];
        part epsController : EpsController;

        // Connections
        interface solarToMppt : PowerInterface
            connect supplierPort ::> solarArray.pvPowerOut to consumerPort ::> mpptConverter.pvIn;
        interface mpptToBattery : PowerInterface
            connect supplierPort ::> mpptConverter.chargeOut to consumerPort ::> batteryPack.chargePort;
        interface batteryToRegulator : PowerInterface
            connect supplierPort ::> batteryPack.chargePort to consumerPort ::> busRegulator.batteryBusIn;
        interface batteryToHeater : PowerInterface
            connect supplierPort ::> batteryPack.chargePort to consumerPort ::> batteryHeater.heaterPowerIn;
        interface regulatorToChannel : PowerInterface
            connect supplierPort ::> busRegulator.bus5vOut to consumerPort ::> payloadSwitchChannel.busIn;
        interface channelToPayload : PowerInterface
            connect supplierPort ::> payloadSwitchChannel.loadOut to consumerPort ::> payloadLoad.loadPowerIn;

        interface batteryTempToController : SenseInterface
            connect sensor ::> batteryPack.tempSensePort to monitor ::> epsController.senseIn;
        interface channelCurrentToController : SenseInterface
            connect sensor ::> payloadSwitchChannel.currentSenseOut to monitor ::> epsController.senseIn;

        interface controllerToHeater : ControlInterface
            connect commander ::> epsController.heaterCmdOut to actuator ::> batteryHeater.heaterCmdIn;
        interface controllerToChannel : ControlInterface
            connect commander ::> epsController.loadCmdOut to actuator ::> payloadSwitchChannel.switchCmdIn;

        interface controllerToObc : DataInterface
            connect endA ::> epsController.obcDataPort to endB ::> obc.dataPort;
    }

    part eps : ElectricalPowerSystem;

    // ---------- Requirements ----------
    requirement <'EPS-010'> harvestSolarPower {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
    }

    requirement <'EPS-020'> storeEnergy {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
    }

    requirement <'EPS-030'> provideBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        attribute regulatedBus1Voltage : Real = 3.3; // V
        attribute regulatedBus2Voltage : Real = 5;   // V
        require constraint { regulatedBus1Voltage == 3.3 }
        require constraint { regulatedBus2Voltage == 5 }
    }

    requirement <'EPS-040'> switchableChannels {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
    }

    requirement <'EPS-050'> reportHousekeeping {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
    }

    requirement <'EPS-060'> loadShedding {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        attribute loadShedVoltageThreshold : Real = 6.4; // V
        require constraint { loadShedVoltageThreshold == 6.4 }
    }

    requirement <'EPS-070'> batteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        attribute heatingThreshold : Real = 0; // degC
        require constraint { heatingThreshold == 0 }
    }

    requirement <'EPS-080'> orbitAveragePower {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        attribute orbitAveragePowerEol : Real; // W
        require constraint { orbitAveragePowerEol >= 6 }
    }

    requirement <'EPS-090'> massLimit {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        attribute totalMass : Real; // g
        require constraint { totalMass <= 350 }
    }

    requirement <'EPS-100'> latchupRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
    }

    requirement <'EPS-110'> totalIonisingDose {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        attribute totalIonisingDoseWithstood : Real; // krad
        require constraint { totalIonisingDoseWithstood >= 10 }
    }

    // ---------- Allocations (satisfy) ----------
    satisfy harvestSolarPower by eps.mpptConverter;
    satisfy storeEnergy by eps.batteryPack;
    satisfy provideBuses by eps.busRegulator;
    satisfy switchableChannels by eps.payloadSwitchChannel;
    satisfy reportHousekeeping by eps.epsController;
    satisfy loadShedding by eps.epsController;
    satisfy batteryHeating by eps.batteryHeater;
    satisfy orbitAveragePower by eps.mpptConverter;
    satisfy orbitAveragePower by eps.batteryPack;
    satisfy massLimit by eps.mpptConverter;
    satisfy massLimit by eps.batteryPack;
    satisfy massLimit by eps.busRegulator;
    satisfy massLimit by eps.payloadSwitchChannel;
    satisfy massLimit by eps.epsController;
    satisfy massLimit by eps.batteryHeater;
    satisfy latchupRecovery by eps.payloadSwitchChannel;
    satisfy totalIonisingDose by eps.mpptConverter;
    satisfy totalIonisingDose by eps.busRegulator;
    satisfy totalIonisingDose by eps.payloadSwitchChannel;
    satisfy totalIonisingDose by eps.epsController;

    // ---------- Verification cases ----------
    verification verifyMppt {
        doc /* Method: test. Test MPPT efficiency/tracking with a solar array simulator. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify harvestSolarPower; }
    }

    verification verifyBatteryStorage {
        doc /* Method: test. Eclipse-profile discharge test of the battery pack. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify storeEnergy; }
    }

    verification verifyBusVoltages {
        doc /* Method: test. Measure 3.3 V, 5 V and battery bus voltages across load and input range. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify provideBuses; }
    }

    verification verifyPayloadChannels {
        doc /* Method: test. Switch each channel and inject overload to confirm current limiting. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify switchableChannels; }
    }

    verification verifyTelemetry {
        doc /* Method: demonstration. Request housekeeping from an OBC simulator and check returned values. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify reportHousekeeping; }
    }

    verification verifyLoadShedding {
        doc /* Method: test. Ramp battery voltage down with a supply and verify non-essential loads switch off below 6.4 V. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify loadShedding; }
    }

    verification verifyBatteryHeating {
        doc /* Method: test. Thermal-chamber test confirming heater activation below 0 °C. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify batteryHeating; }
    }

    verification verifyPowerBudget {
        doc /* Method: analysis. Orbit energy balance analysis at end-of-life array degradation showing at least 6 W orbit average. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify orbitAveragePower; }
    }

    verification verifyMass {
        doc /* Method: inspection. Weigh EPS boards and battery; total at most 350 g. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify massLimit; }
    }

    verification verifyLatchupRecovery {
        doc /* Method: test. Inject emulated latch-up current and verify automatic recovery. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify latchupRecovery; }
    }

    verification verifyTid {
        doc /* Method: analysis. Component TID data review and radiation-tolerance analysis, supported by dose testing where data is lacking, to 10 krad. */
        subject epsUnderTest : ElectricalPowerSystem;
        objective { verify totalIonisingDose; }
    }
}
```