```sysml
package CubeSatEPS {
    doc /* Electrical Power Subsystem (EPS) of a 3U CubeSat in a 550 km sun-synchronous orbit.
           Derived from requirements.md. The OBC and payload are external to the EPS. */

    import ScalarValues::*;

    // ---------- Items and ports ----------

    item def PowerFlow;
    item def TelemetryReport;

    port def PowerPort {
        inout item flow : PowerFlow;
    }

    port def TelemetryPort {
        inout item report : TelemetryReport;
    }

    // ---------- Part definitions ----------

    part def SolarArray {
        doc /* Body-mounted solar arrays. */
        port powerOut : PowerPort;
    }

    part def MPPTCharger {
        doc /* Maximum power point tracking charger. */
        port solarIn : PowerPort;
        port batteryOut : PowerPort;
        attribute mpptEnabled : Boolean;
    }

    part def Battery {
        doc /* Lithium-ion battery pack for eclipse operation. */
        port powerPort : PowerPort;
        attribute capacityWh : Real;
        attribute voltageV : Real;
        attribute temperatureC : Real;
    }

    part def BatteryHeater {
        doc /* Heats the battery below its activation temperature. */
        port powerIn : PowerPort;
        attribute activationTempC : Real = 0.0;
        attribute heaterOn : Boolean;
    }

    part def BatteryBus {
        doc /* Unregulated battery bus. */
        port busIn : PowerPort;
        port busOut : PowerPort;
    }

    part def Regulator {
        doc /* Regulated bus converter. */
        port busIn : PowerPort;
        port busOut : PowerPort;
        attribute outputVoltageV : Real;
    }

    part def PayloadChannel {
        doc /* Individually switchable, current-limited payload output channel. */
        port powerIn : PowerPort;
        port powerOut : PowerPort;
        attribute switchable : Boolean = true;
        attribute currentLimitA : Real;
    }

    part def LoadSwitchController {
        doc /* Switches off non-essential loads on battery undervoltage. */
        port sensePort : PowerPort;
        attribute thresholdV : Real = 6.4;
    }

    part def TelemetryInterface {
        doc /* Reports bus voltages, currents and battery temperature to the OBC. */
        port obcPort : TelemetryPort;
        attribute reportsOnRequest : Boolean = true;
    }

    part def LatchupProtection {
        doc /* Automatic single-event latch-up recovery. */
        attribute autoRecovery : Boolean = true;
    }

    part def EPS {
        doc /* Top-level EPS composition. */

        port obcInterface : TelemetryPort;
        port unregulatedOut : PowerPort;
        port regulated3v3Out : PowerPort;
        port regulated5vOut : PowerPort;
        port payloadOut1 : PowerPort;
        port payloadOut2 : PowerPort;

        attribute massG : Real;
        attribute orbitAvgPowerEolW : Real;
        attribute tidRatingKrad : Real;

        part solarArray : SolarArray;
        part mppt : MPPTCharger;
        part battery : Battery;
        part batteryHeater : BatteryHeater;
        part batteryBus : BatteryBus;
        part reg3v3 : Regulator {
            attribute :>> outputVoltageV = 3.3;
        }
        part reg5v : Regulator {
            attribute :>> outputVoltageV = 5.0;
        }
        part payloadChannel1 : PayloadChannel;
        part payloadChannel2 : PayloadChannel;
        part loadShed : LoadSwitchController;
        part telemetry : TelemetryInterface;
        part latchupProtection : LatchupProtection;

        // Power path
        connect solarArray.powerOut to mppt.solarIn;
        connect mppt.batteryOut to battery.powerPort;
        connect battery.powerPort to batteryBus.busIn;
        connect batteryBus.busOut to unregulatedOut;
        connect batteryBus.busOut to reg3v3.busIn;
        connect batteryBus.busOut to reg5v.busIn;
        connect reg3v3.busOut to regulated3v3Out;
        connect reg5v.busOut to regulated5vOut;
        connect batteryBus.busOut to payloadChannel1.powerIn;
        connect batteryBus.busOut to payloadChannel2.powerIn;
        connect payloadChannel1.powerOut to payloadOut1;
        connect payloadChannel2.powerOut to payloadOut2;

        // Auxiliary connections
        connect battery.powerPort to batteryHeater.powerIn;
        connect battery.powerPort to loadShed.sensePort;
        connect telemetry.obcPort to obcInterface;
    }

    // ---------- System instance ----------

    part epsSystem : EPS;

    // ---------- Requirements ----------

    requirement <'EPS-010'> harvestPowerMPPT {
        doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
        subject sut : EPS;
        require constraint { sut.mppt.mpptEnabled == true }
    }

    requirement <'EPS-020'> storeEnergyBattery {
        doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
        subject sut : EPS;
        require constraint { sut.battery.capacityWh > 0.0 }
    }

    requirement <'EPS-030'> provideRegulatedAndUnregulatedBuses {
        doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
        subject sut : EPS;
        require constraint { sut.reg3v3.outputVoltageV == 3.3 and sut.reg5v.outputVoltageV == 5.0 }
    }

    requirement <'EPS-040'> payloadChannelSwitching {
        doc /* Each payload output shall have an individually switchable, current-limited channel. */
        subject sut : EPS;
        require constraint {
            sut.payloadChannel1.switchable == true and sut.payloadChannel2.switchable == true
        }
        require constraint {
            sut.payloadChannel1.currentLimitA > 0.0 and sut.payloadChannel2.currentLimitA > 0.0
        }
    }

    requirement <'EPS-050'> reportTelemetryOnRequest {
        doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
        subject sut : EPS;
        require constraint { sut.telemetry.reportsOnRequest == true }
    }

    requirement <'EPS-060'> undervoltageLoadShedding {
        doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
        subject sut : EPS;
        require constraint { sut.loadShed.thresholdV == 6.4 }
    }

    requirement <'EPS-070'> batteryHeating {
        doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
        subject sut : EPS;
        require constraint { sut.batteryHeater.activationTempC == 0.0 }
    }

    requirement <'EPS-080'> orbitAveragePowerEndOfLife {
        doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
        subject sut : EPS;
        require constraint { sut.orbitAvgPowerEolW >= 6.0 }
    }

    requirement <'EPS-090'> totalMassLimit {
        doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
        subject sut : EPS;
        require constraint { sut.massG <= 350.0 }
    }

    requirement <'EPS-100'> latchupAutoRecovery {
        doc /* The EPS shall recover automatically from a single-event latch-up. */
        subject sut : EPS;
        require constraint { sut.latchupProtection.autoRecovery == true }
    }

    requirement <'EPS-110'> totalIonisingDoseTolerance {
        doc /* The EPS shall withstand a total ionising dose of 10 krad. */
        subject sut : EPS;
        require constraint { sut.tidRatingKrad >= 10.0 }
    }

    // ---------- Satisfaction relationships ----------

    satisfy requirement harvestPowerMPPT by epsSystem.mppt;
    satisfy requirement harvestPowerMPPT by epsSystem.solarArray;

    satisfy requirement storeEnergyBattery by epsSystem.battery;

    satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.reg3v3;
    satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.reg5v;
    satisfy requirement provideRegulatedAndUnregulatedBuses by epsSystem.batteryBus;

    satisfy requirement payloadChannelSwitching by epsSystem.payloadChannel1;
    satisfy requirement payloadChannelSwitching by epsSystem.payloadChannel2;

    satisfy requirement reportTelemetryOnRequest by epsSystem.telemetry;

    satisfy requirement undervoltageLoadShedding by epsSystem.loadShed;

    satisfy requirement batteryHeating by epsSystem.batteryHeater;

    satisfy requirement orbitAveragePowerEndOfLife by epsSystem;

    satisfy requirement totalMassLimit by epsSystem;

    satisfy requirement latchupAutoRecovery by epsSystem.latchupProtection;

    satisfy requirement totalIonisingDoseTolerance by epsSystem;

    // ---------- Verification cases ----------

    verification verifyHarvestPowerMPPT {
        doc /* Method: Test. Measure MPPT tracking efficiency under simulated solar illumination. */
        subject sut : EPS;
        objective {
            verify requirement harvestPowerMPPT;
        }
    }

    verification verifyStoreEnergyBattery {
        doc /* Method: Inspection and Test. Confirm the Li-ion pack capacity and eclipse discharge. */
        subject sut : EPS;
        objective {
            verify requirement storeEnergyBattery;
        }
    }

    verification verifyRegulatedAndUnregulatedBuses {
        doc /* Method: Test. Measure 3.3 V, 5 V and battery bus output voltages under load. */
        subject sut : EPS;
        objective {
            verify requirement provideRegulatedAndUnregulatedBuses;
        }
    }

    verification verifyPayloadChannelSwitching {
        doc /* Method: Test. Verify per-channel switching and current limiting. */
        subject sut : EPS;
        objective {
            verify requirement payloadChannelSwitching;
        }
    }

    verification verifyReportTelemetryOnRequest {
        doc /* Method: Test. Request telemetry from the OBC interface and check contents. */
        subject sut : EPS;
        objective {
            verify requirement reportTelemetryOnRequest;
        }
    }

    verification verifyUndervoltageLoadShedding {
        doc /* Method: Test. Sweep battery voltage downward and verify load shed at 6.4 V. */
        subject sut : EPS;
        objective {
            verify requirement undervoltageLoadShedding;
        }
    }

    verification verifyBatteryHeating {
        doc /* Method: Test. Cool battery below 0 °C in thermal chamber and verify heater activation. */
        subject sut : EPS;
        objective {
            verify requirement batteryHeating;
        }
    }

    verification verifyOrbitAveragePowerEndOfLife {
        doc /* Method: Analysis. Orbit-average power budget at end-of-life degradation. */
        subject sut : EPS;
        objective {
            verify requirement orbitAveragePowerEndOfLife;
        }
    }

    verification verifyTotalMassLimit {
        doc /* Method: Inspection. Weigh EPS boards and battery. */
        subject sut : EPS;
        objective {
            verify requirement totalMassLimit;
        }
    }

    verification verifyLatchupAutoRecovery {
        doc /* Method: Test. Inject single-event latch-up in a radiation test facility and verify recovery. */
        subject sut : EPS;
        objective {
            verify requirement latchupAutoRecovery;
        }
    }

    verification verifyTotalIonisingDoseTolerance {
        doc /* Method: Test. Total ionising dose irradiation to 10 krad with functional checks. */
        subject sut : EPS;
        objective {
            verify requirement totalIonisingDoseTolerance;
        }
    }
}
```