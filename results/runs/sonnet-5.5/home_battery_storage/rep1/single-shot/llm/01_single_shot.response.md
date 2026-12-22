```sysml
package ResidentialBessModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def DcPower;
    item def AcPower;
    item def BackupPower;
    item def TelemetryData;
    item def ControlCommand;

    port def DcPowerPort {
        inout item dcPower : DcPower;
    }
    port def AcPowerPort {
        inout item acPower : AcPower;
    }
    port def BackupPowerPort {
        out item backupPower : BackupPower;
    }
    port def TelemetryPort {
        out item telemetry : TelemetryData;
    }
    port def CommandPort {
        out item command : ControlCommand;
    }

    // ---------------- Structure ----------------
    part def BatteryPack {
        port dcPort : DcPowerPort;
        port telemetryOut : TelemetryPort;
        port protectionIn : ~CommandPort;
        attribute usableCapacity : EnergyValue;
        attribute capacityRetention : Real;
        attribute cycleCount : Integer;
        attribute maxCellTemperature : TemperatureValue;
    }

    part def BatteryManagementSystem {
        port telemetryIn : ~TelemetryPort;
        port protectionOut : CommandPort;
        attribute cellTemperatureLimit : TemperatureValue;
        attribute disconnectTemperature : TemperatureValue;
    }

    part def HybridInverter {
        port batteryDc : ~DcPowerPort;
        port gridAc : AcPowerPort;
        port commandIn : ~CommandPort;
        attribute backupSwitchOverTime : DurationValue;
    }

    part def BackupSwitch {
        port gridSide : ~AcPowerPort;
        port essentialLoadsOut : BackupPowerPort;
        attribute switchOverTime : DurationValue;
    }

    part def EnergyManagementController {
        port commandOut : CommandPort;
        port telemetryIn : ~TelemetryPort;
        port appTelemetryOut : TelemetryPort;
    }

    part def MobileApp {
        port telemetryIn : ~TelemetryPort;
        attribute showsStateOfCharge : Boolean;
        attribute showsEnergyFlows : Boolean;
    }

    part def GridConnectionUnit {
        port acPort : AcPowerPort;
        attribute compliantWithVdeAr4105 : Boolean;
    }

    part def BessSystem {
        part battery : BatteryPack;
        part bms : BatteryManagementSystem;
        part inverter : HybridInverter;
        part backupSwitch : BackupSwitch;
        part controller : EnergyManagementController;
        part app : MobileApp;
        part gridUnit : GridConnectionUnit;

        connect battery.dcPort to inverter.batteryDc;
        connect battery.telemetryOut to bms.telemetryIn;
        connect bms.protectionOut to battery.protectionIn;
        connect controller.commandOut to inverter.commandIn;
        connect controller.appTelemetryOut to app.telemetryIn;
        connect inverter.gridAc to gridUnit.acPort;
    }

    part bessSystem : BessSystem;

    // ---------------- Requirements ----------------
    requirement <'BESS-01'> chargeFromPvSurplus {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }

    requirement <'BESS-02'> dischargeToCoverConsumption {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }

    requirement <'BESS-03'> backupPowerDuringOutage {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }

    requirement <'BESS-04'> viewStateOfChargeInApp {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> minimumUsableCapacity {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        subject battery : BatteryPack;
        attribute minCapacity : Real = 10;
        require constraint { battery.usableCapacity >= minCapacity * 3600000 [J] }
    }

    requirement <'BESS-06'> backupSwitchOverTime {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        subject backupSwitch : BackupSwitch;
        attribute maxSwitchOver : DurationValue = 0.02 [s];
        require constraint { backupSwitch.switchOverTime < maxSwitchOver }
    }

    requirement <'BESS-07'> overTemperatureDisconnect {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        subject bms : BatteryManagementSystem;
        attribute limitTemperature : TemperatureValue = 333.15 [K];
        require constraint { bms.disconnectTemperature <= limitTemperature }
    }

    requirement <'BESS-08'> cycleLifeRetention {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject battery : BatteryPack;
        attribute minRetentionPercent : Real = 70;
        attribute requiredCycles : Integer = 6000;
        require constraint { battery.cycleCount < requiredCycles or battery.capacityRetention >= minRetentionPercent }
    }

    requirement <'BESS-09'> gridCodeCompliance {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
        subject gridUnit : GridConnectionUnit;
        require constraint { gridUnit.compliantWithVdeAr4105 == true }
    }

    // ---------------- Satisfaction ----------------
    satisfy chargeFromPvSurplus by bessSystem.controller;
    satisfy chargeFromPvSurplus by bessSystem.inverter;
    satisfy chargeFromPvSurplus by bessSystem.battery;
    satisfy dischargeToCoverConsumption by bessSystem.controller;
    satisfy dischargeToCoverConsumption by bessSystem.inverter;
    satisfy dischargeToCoverConsumption by bessSystem.battery;
    satisfy backupPowerDuringOutage by bessSystem.backupSwitch;
    satisfy backupPowerDuringOutage by bessSystem.inverter;
    satisfy viewStateOfChargeInApp by bessSystem.app;
    satisfy viewStateOfChargeInApp by bessSystem.controller;
    satisfy minimumUsableCapacity by bessSystem.battery;
    satisfy backupSwitchOverTime by bessSystem.backupSwitch;
    satisfy overTemperatureDisconnect by bessSystem.bms;
    satisfy cycleLifeRetention by bessSystem.battery;
    satisfy gridCodeCompliance by bessSystem.gridUnit;

    // ---------------- Verification ----------------
    verification chargingTest {
        subject testSubject : BessSystem;
        objective {
            verify chargeFromPvSurplus;
        }
    }

    verification dischargingTest {
        subject testSubject : BessSystem;
        objective {
            verify dischargeToCoverConsumption;
        }
    }

    verification backupModeTest {
        subject testSubject : BessSystem;
        objective {
            verify backupPowerDuringOutage;
            verify backupSwitchOverTime;
        }
    }

    verification appDisplayTest {
        subject testSubject : BessSystem;
        objective {
            verify viewStateOfChargeInApp;
        }
    }

    verification capacityTest {
        subject testSubject : BessSystem;
        objective {
            verify minimumUsableCapacity;
        }
    }

    verification thermalProtectionTest {
        subject testSubject : BessSystem;
        objective {
            verify overTemperatureDisconnect;
        }
    }

    verification cycleLifeTest {
        subject testSubject : BessSystem;
        objective {
            verify cycleLifeRetention;
        }
    }

    verification gridComplianceTest {
        subject testSubject : BessSystem;
        objective {
            verify gridCodeCompliance;
        }
    }
}
```