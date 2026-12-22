```sysml
package CubeSatEPS {
    import ScalarValues::*;

    // ---------- Port definitions ----------
    port def PowerPort {
        attribute voltageV : Real;
        attribute currentA : Real;
    }
    port def DataPort {
        attribute payloadData : String;
    }

    // ---------- Part definitions ----------
    part def SolarArray {
        port pwrOut : PowerPort;
    }

    part def MPPTConverter {
        attribute trackingEnabled : Boolean = true;
        port pvIn : ~PowerPort;
        port pwrOut : PowerPort;
    }

    part def BatteryPack {
        attribute chemistry : String = "Li-ion";
        attribute massG : Real;
        attribute voltageV : Real;
        attribute temperatureC : Real;
        port batPort : PowerPort;
    }

    part def BatteryHeater {
        attribute onThresholdC : Real = 0.0;
        port heatPwrIn : ~PowerPort;
    }

    part def PayloadChannel {
        attribute switchable : Boolean = true;
        attribute currentLimitA : Real;
        port chOut : PowerPort;
    }

    part def LatchupProtection {
        attribute autoRecovery : Boolean = true;
    }

    part def PowerDistributionUnit {
        attribute massG : Real;
        attribute loadSheddingThresholdV : Real = 6.4;
        attribute bus3v3V : Real = 3.3;
        attribute bus5vV : Real = 5.0;
        port pvIn : ~PowerPort;
        port batIn : ~PowerPort;
        port heaterOut : PowerPort;
        port bus3v3 : PowerPort;
        port bus5v : PowerPort;
        port batteryBus : PowerPort;
        port obcData : DataPort;
        part channels : PayloadChannel[1..*];
        part latchupProtection : LatchupProtection;
    }

    part def EPS {
        attribute totalMassG : Real;
        attribute orbitAveragePowerEolW : Real;
        attribute tidToleranceKrad : Real;
        attribute regulatedBusesProvided : Boolean = true;
        attribute unregulatedBatteryBusProvided : Boolean = true;
        attribute allChannelsSwitchableAndLimited : Boolean = true;
        attribute telemetryOnRequest : Boolean = true;
        attribute selfRecoversFromSEL : Boolean = true;

        port solarIn : ~PowerPort;
        port bus3v3 : PowerPort;
        port bus5v : PowerPort;
        port batteryBus : PowerPort;
        port obcData : DataPort;

        part mppt : MPPTConverter;
        part battery : BatteryPack;
        part heater : BatteryHeater;
        part pdu : PowerDistributionUnit;

        bind solarIn = mppt.pvIn;
        bind bus3v3 = pdu.bus3v3;
        bind bus5v = pdu.bus5v;
        bind batteryBus = pdu.batteryBus;
        bind obcData = pdu.obcData;

        connect mppt.pwrOut to pdu.pvIn;
        connect battery.batPort to pdu.batIn;
        connect pdu.heaterOut to heater.heatPwrIn;
    }

    part def OBC {
        port eps3v3 : ~PowerPort;
        port epsData : ~DataPort;
    }

    part def Payload {
        port pwrIn : ~PowerPort;
    }

    part def CubeSat3U {
        attribute orbitAltitudeKm : Real = 550.0;
        part solarArray : SolarArray;
        part eps : EPS;
        part obc : OBC;
        part payload : Payload;

        connect solarArray.pwrOut to eps.solarIn;
        connect eps.bus3v3 to obc.eps3v3;
        connect eps.obcData to obc.epsData;
        connect eps.bus5v to payload.pwrIn;
    }

    // ---------- Requirements ----------
    package Requirements {
        requirement <'EPS-010'> harvestPower {
            doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
            subject eps : EPS;
            require constraint { eps.mppt.trackingEnabled }
        }
        requirement <'EPS-020'> storeEnergy {
            doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
            subject eps : EPS;
            require constraint { eps.battery.chemistry == "Li-ion" }
        }
        requirement <'EPS-030'> provideBuses {
            doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
            subject eps : EPS;
            require constraint { eps.pdu.bus3v3V == 3.3 and eps.pdu.bus5vV == 5.0 }
            require constraint { eps.regulatedBusesProvided and eps.unregulatedBatteryBusProvided }
        }
        requirement <'EPS-040'> payloadChannels {
            doc /* Each payload output shall have an individually switchable, current-limited channel. */
            subject eps : EPS;
            require constraint { eps.allChannelsSwitchableAndLimited }
        }
        requirement <'EPS-050'> reportTelemetry {
            doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
            subject eps : EPS;
            require constraint { eps.telemetryOnRequest }
        }
        requirement <'EPS-060'> loadShedding {
            doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
            subject eps : EPS;
            require constraint { eps.pdu.loadSheddingThresholdV == 6.4 }
        }
        requirement <'EPS-070'> batteryHeating {
            doc /* The EPS shall heat the battery when its temperature falls below 0 degC. */
            subject eps : EPS;
            require constraint { eps.heater.onThresholdC == 0.0 }
        }
        requirement <'EPS-080'> orbitAveragePower {
            doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
            subject eps : EPS;
            require constraint { eps.orbitAveragePowerEolW >= 6.0 }
        }
        requirement <'EPS-090'> massLimit {
            doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
            subject eps : EPS;
            require constraint { eps.totalMassG <= 350.0 }
        }
        requirement <'EPS-100'> latchupRecovery {
            doc /* The EPS shall recover automatically from a single-event latch-up. */
            subject eps : EPS;
            require constraint { eps.selfRecoversFromSEL }
        }
        requirement <'EPS-110'> radiationTolerance {
            doc /* The EPS shall withstand a total ionising dose of 10 krad. */
            subject eps : EPS;
            require constraint { eps.tidToleranceKrad >= 10.0 }
        }
    }

    // ---------- Satisfaction ----------
    part epsSystem : CubeSat3U;

    satisfy Requirements::harvestPower by epsSystem.eps.mppt;
    satisfy Requirements::storeEnergy by epsSystem.eps.battery;
    satisfy Requirements::provideBuses by epsSystem.eps.pdu;
    satisfy Requirements::payloadChannels by epsSystem.eps.pdu.channels;
    satisfy Requirements::reportTelemetry by epsSystem.eps.pdu;
    satisfy Requirements::loadShedding by epsSystem.eps.pdu;
    satisfy Requirements::batteryHeating by epsSystem.eps.heater;
    satisfy Requirements::orbitAveragePower by epsSystem.eps;
    satisfy Requirements::massLimit by epsSystem.eps;
    satisfy Requirements::latchupRecovery by epsSystem.eps.pdu.latchupProtection;
    satisfy Requirements::radiationTolerance by epsSystem.eps;

    // ---------- Verification cases ----------
    package Verification {
        import Requirements::*;

        verification def VerifyByTest {
            subject eps : EPS;
        }

        verification def VerifyHarvest :> VerifyByTest {
            objective { verify harvestPower; }
        }
        verification def VerifyStorage :> VerifyByTest {
            objective { verify storeEnergy; }
        }
        verification def VerifyBuses :> VerifyByTest {
            objective { verify provideBuses; }
        }
        verification def VerifyChannels :> VerifyByTest {
            objective { verify payloadChannels; }
        }
        verification def VerifyTelemetry :> VerifyByTest {
            objective { verify reportTelemetry; }
        }
        verification def VerifyLoadShedding :> VerifyByTest {
            objective { verify loadShedding; }
        }
        verification def VerifyHeating :> VerifyByTest {
            objective { verify batteryHeating; }
        }
        verification def VerifyPower :> VerifyByTest {
            objective { verify orbitAveragePower; }
        }
        verification def VerifyMass :> VerifyByTest {
            objective { verify massLimit; }
        }
        verification def VerifyLatchup :> VerifyByTest {
            objective { verify latchupRecovery; }
        }
        verification def VerifyRadiation :> VerifyByTest {
            objective { verify radiationTolerance; }
        }

        verification vcHarvest : VerifyHarvest;
        verification vcStorage : VerifyStorage;
        verification vcBuses : VerifyBuses;
        verification vcChannels : VerifyChannels;
        verification vcTelemetry : VerifyTelemetry;
        verification vcLoadShedding : VerifyLoadShedding;
        verification vcHeating : VerifyHeating;
        verification vcPower : VerifyPower;
        verification vcMass : VerifyMass;
        verification vcLatchup : VerifyLatchup;
        verification vcRadiation : VerifyRadiation;
    }
}
```