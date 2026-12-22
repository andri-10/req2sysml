```sysml
package ResidentialBatteryEnergyStorageSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DcPower;
    item def AcPower;
    item def CellTelemetry;
    item def ContactorCommand;
    item def InverterCommand;
    item def MeterReading;
    item def EnergyFlowData;
    item def StateOfChargeData;

    // ---------------- Port definitions ----------------
    port def DcPowerPort {
        inout item dcPower : DcPower;
    }
    port def AcPowerPort {
        inout item acPower : AcPower;
    }
    port def BatteryTelemetryPort {
        inout item cellTelemetry : CellTelemetry;
    }
    port def ContactorControlPort {
        in item contactorCommand : ContactorCommand;
    }
    port def InverterCommandPort {
        in item inverterCommand : InverterCommand;
    }
    port def MeterReadingPort {
        out item meterReading : MeterReading;
    }
    port def AppLinkPort {
        inout item energyFlowData : EnergyFlowData;
        inout item stateOfChargeData : StateOfChargeData;
    }

    // ---------------- External part definitions ----------------
    part def PvArray {
        port pvPort : DcPowerPort;
    }
    part def PublicGrid {
        port gridPort : AcPowerPort;
    }
    part def EssentialLoadsCircuit {
        port supplyPort : AcPowerPort;
    }

    // ---------------- Component part definitions ----------------
    part def BatteryPack {
        port dcPort : DcPowerPort;
        port telemetryPort : BatteryTelemetryPort;
        port contactorPort : ContactorControlPort;
        attribute usableCapacity : Real = 10;
        attribute cycleLifeTarget : Integer = 6000;
        attribute minCapacityRetention : Real = 70;
    }

    part def BatteryManagementSystem {
        port packPort : BatteryTelemetryPort;
        port contactorPort : ContactorControlPort;
        attribute cellTempDisconnectLimit : Real = 60;
    }

    part def HybridInverter {
        port pvPort : DcPowerPort;
        port dcPort : DcPowerPort;
        port acGridPort : AcPowerPort;
        port acLoadPort : AcPowerPort;
        port commandPort : InverterCommandPort;
    }

    part def EnergyManagementController {
        port meterPort : MeterReadingPort;
        port inverterCommandPort : InverterCommandPort;
        port appPort : AppLinkPort;
    }

    part def BackupPowerSwitch {
        port gridPort : AcPowerPort;
        port inverterPort : AcPowerPort;
        port essentialLoadsPort : AcPowerPort;
        attribute switchOverTimeLimit : DurationValue = 0.020 [s];
    }

    part def GridInterfaceUnit {
        port publicGridPort : AcPowerPort;
        port inverterPort : AcPowerPort;
        port switchPort : AcPowerPort;
        port meterPort : MeterReadingPort;
    }

    part def OwnerMonitoringApp {
        port appPort : AppLinkPort;
    }

    // ---------------- System part definition ----------------
    part def ResidentialBatteryEnergyStorageSystem {
        part batteryPack : BatteryPack;
        part batteryManagementSystem : BatteryManagementSystem;
        part hybridInverter : HybridInverter;
        part energyManagementController : EnergyManagementController;
        part backupPowerSwitch : BackupPowerSwitch;
        part gridInterfaceUnit : GridInterfaceUnit;
        part ownerMonitoringApp : OwnerMonitoringApp;

        connect hybridInverter.dcPort to batteryPack.dcPort;
        connect batteryManagementSystem.packPort to batteryPack.telemetryPort;
        connect batteryManagementSystem.contactorPort to batteryPack.contactorPort;
        connect energyManagementController.inverterCommandPort to hybridInverter.commandPort;
        connect gridInterfaceUnit.meterPort to energyManagementController.meterPort;
        connect gridInterfaceUnit.inverterPort to hybridInverter.acGridPort;
        connect gridInterfaceUnit.switchPort to backupPowerSwitch.gridPort;
        connect hybridInverter.acLoadPort to backupPowerSwitch.inverterPort;
        connect energyManagementController.appPort to ownerMonitoringApp.appPort;
    }

    // ---------------- Top-level usages ----------------
    part residentialBatteryEnergyStorageSystem : ResidentialBatteryEnergyStorageSystem;
    part pvArray : PvArray;
    part publicGrid : PublicGrid;
    part essentialLoadsCircuit : EssentialLoadsCircuit;

    // ---------------- Requirements ----------------
    requirement <'BESS-01'> pvSurplusCharging {
        doc /* The residential battery energy storage system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }

    requirement <'BESS-02'> pvDeficitDischarge {
        doc /* The residential battery energy storage system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }

    requirement <'BESS-03'> backupPowerSupply {
        doc /* During a grid outage the residential battery energy storage system shall supply backup power to the essential-loads circuit. */
    }

    requirement <'BESS-04'> ownerEnergyFlowView {
        doc /* The residential battery energy storage system shall allow the owner to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> usableBatteryCapacity {
        doc /* The residential battery energy storage system shall provide a usable battery capacity of at least 10 kWh. */
        subject batteryPack : BatteryPack;
        attribute minUsableCapacity : Real = 10;
        require constraint { batteryPack.usableCapacity >= minUsableCapacity }
    }

    requirement <'BESS-06'> switchOverTime {
        doc /* The residential battery energy storage system shall complete switch-over to backup mode in less than 20 ms. */
        subject backupPowerSwitch : BackupPowerSwitch;
        attribute maxSwitchOverTime : DurationValue = 0.020 [s];
        require constraint { backupPowerSwitch.switchOverTimeLimit < maxSwitchOverTime }
    }

    requirement <'BESS-07'> cellOverTemperatureDisconnect {
        doc /* The battery management system (BMS) shall disconnect the battery if any cell temperature exceeds 60 °C. */
        subject batteryManagementSystem : BatteryManagementSystem;
        attribute maxCellTemperature : Real = 60;
        require constraint { batteryManagementSystem.cellTempDisconnectLimit == maxCellTemperature }
    }

    requirement <'BESS-08'> batteryCycleLife {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject batteryPack : BatteryPack;
        attribute minRetention : Real = 70;
        attribute requiredCycles : Integer = 6000;
        require constraint { batteryPack.minCapacityRetention >= minRetention }
        require constraint { batteryPack.cycleLifeTarget == requiredCycles }
    }

    requirement <'BESS-09'> vdeArN4105Compliance {
        doc /* The residential battery energy storage system grid connection shall comply with VDE-AR-N 4105. */
    }

    // ---------------- Satisfaction ----------------
    satisfy pvSurplusCharging by residentialBatteryEnergyStorageSystem.energyManagementController;
    satisfy pvDeficitDischarge by residentialBatteryEnergyStorageSystem.energyManagementController;
    satisfy backupPowerSupply by residentialBatteryEnergyStorageSystem.hybridInverter;
    satisfy ownerEnergyFlowView by residentialBatteryEnergyStorageSystem.ownerMonitoringApp;
    satisfy usableBatteryCapacity by residentialBatteryEnergyStorageSystem.batteryPack;
    satisfy switchOverTime by residentialBatteryEnergyStorageSystem.backupPowerSwitch;
    satisfy cellOverTemperatureDisconnect by residentialBatteryEnergyStorageSystem.batteryManagementSystem;
    satisfy batteryCycleLife by residentialBatteryEnergyStorageSystem.batteryPack;
    satisfy vdeArN4105Compliance by residentialBatteryEnergyStorageSystem.gridInterfaceUnit;

    // ---------------- Verification ----------------
    verification pvSurplusChargingTest {
        subject testSubject : ResidentialBatteryEnergyStorageSystem;
        objective {
            verify pvSurplusCharging;
        }
    }

    verification pvDeficitDischargeTest {
        subject testSubject : ResidentialBatteryEnergyStorageSystem;
        objective {
            verify pvDeficitDischarge;
        }
    }

    verification backupOperationTest {
        subject testSubject : ResidentialBatteryEnergyStorageSystem;
        objective {
            verify backupPowerSupply;
        }
    }

    verification appDataInspection {
        subject testSubject : ResidentialBatteryEnergyStorageSystem;
        objective {
            verify ownerEnergyFlowView;
        }
    }

    verification usableCapacityTest {
        subject testSubject : BatteryPack;
        objective {
            verify usableBatteryCapacity;
        }
    }

    verification switchOverTimingTest {
        subject testSubject : BackupPowerSwitch;
        objective {
            verify switchOverTime;
        }
    }

    verification overTemperatureDisconnectTest {
        subject testSubject : BatteryManagementSystem;
        objective {
            verify cellOverTemperatureDisconnect;
        }
    }

    verification cycleLifeAnalysis {
        subject testSubject : BatteryPack;
        objective {
            verify batteryCycleLife;
        }
    }

    verification vdeComplianceInspection {
        subject testSubject : GridInterfaceUnit;
        objective {
            verify vdeArN4105Compliance;
        }
    }
}
```