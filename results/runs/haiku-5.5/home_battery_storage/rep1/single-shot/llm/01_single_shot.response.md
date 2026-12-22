```sysml
package ResidentialBESSModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and interfaces ----------------
    item def EnergyFlow;
    item def StateOfCharge;
    item def BackupPower;
    item def GridPowerExchange;

    port def EnergyFlowPort {
        out item flow : EnergyFlow;
    }
    port def StateOfChargePort {
        out item soc : StateOfCharge;
    }
    port def BackupPowerPort {
        out item backup : BackupPower;
    }
    port def GridPort {
        out item exchange : GridPowerExchange;
    }
    port def TemperatureSignalPort {
        out item temperature : TemperatureValue;
    }

    // ---------------- Structure ----------------
    part def Battery {
        attribute usableCapacity : EnergyValue;
        attribute cycleCount : Real;
        attribute retainedCapacityFraction : Real;
        port energyOut : EnergyFlowPort;
        port socOut : StateOfChargePort;
        port tempOut : TemperatureSignalPort;
    }

    part def BatteryManagementSystem {
        attribute maxCellTemperature : TemperatureValue;
        attribute disconnectThreshold : TemperatureValue = 60 [K];
        attribute switchOverTime : DurationValue;
        port tempIn : ~TemperatureSignalPort;
        port socIn : ~StateOfChargePort;
        port energyIn : ~EnergyFlowPort;
        port energyFwd : EnergyFlowPort;
        port disconnectCmd : EnergyFlowPort;
    }

    part def PVChargeController {
        port pvIn : ~EnergyFlowPort;
        port batteryOut : EnergyFlowPort;
        port gridOut : GridPort;
    }

    part def InverterDischargeController {
        port batteryIn : ~EnergyFlowPort;
        port householdOut : EnergyFlowPort;
        attribute switchOverTime : DurationValue;
    }

    part def BackupSwitch {
        port backupIn : ~BackupPowerPort;
        port essentialLoadsOut : BackupPowerPort;
        attribute switchOverTime : DurationValue;
    }

    part def GridInterface {
        port gridIn : ~GridPort;
        attribute complianceStandard : String;
    }

    part def EnergyMonitoringApp {
        port socIn : ~StateOfChargePort;
        port flowIn : ~EnergyFlowPort;
    }

    part def ResidentialBESS {
        part battery : Battery;
        part bms : BatteryManagementSystem;
        part pvCharger : PVChargeController;
        part dischargeCtrl : InverterDischargeController;
        part backupSwitch : BackupSwitch;
        part gridIf : GridInterface;
        part monitorApp : EnergyMonitoringApp;

        connect battery.energyOut to bms.energyIn;
        connect battery.socOut to bms.socIn;
        connect battery.tempOut to bms.tempIn;
        connect bms.energyFwd to dischargeCtrl.batteryIn;
        connect pvCharger.batteryOut to battery.energyOut;
        connect pvCharger.gridOut to gridIf.gridIn;
        connect dischargeCtrl.householdOut to backupSwitch.backupIn;
        connect battery.socOut to monitorApp.socIn;
        connect bms.energyFwd to monitorApp.flowIn;
    }

    part residentialBess : ResidentialBESS;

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

    requirement <'BESS-04'> ownerViewsStateAndFlows {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> minimumUsableCapacity {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        subject battery : Battery;
        attribute minCapacity : EnergyValue = 10 [kW*h];
        require constraint { battery.usableCapacity >= minCapacity }
    }

    requirement <'BESS-06'> backupSwitchOverTime {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        subject backupSwitch : BackupSwitch;
        attribute maxSwitchOverTime : DurationValue = 0.02 [s];
        require constraint { backupSwitch.switchOverTime < maxSwitchOverTime }
    }

    requirement <'BESS-07'> bmsDisconnectOnOverTemperature {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        subject bms : BatteryManagementSystem;
        attribute maxAllowedTemperature : TemperatureValue = 60 [K];
        require constraint { bms.maxCellTemperature <= maxAllowedTemperature }
    }

    requirement <'BESS-08'> cycleLifeRetention {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject battery : Battery;
        attribute minRetention : Real = 0.70;
        attribute requiredCycles : Real = 6000;
        require constraint { battery.retainedCapacityFraction >= minRetention }
    }

    requirement <'BESS-09'> gridComplianceVdeAr4105 {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
        subject gridIf : GridInterface;
        require constraint { gridIf.complianceStandard == "VDE-AR-N 4105" }
    }

    // ---------------- Satisfaction ----------------
    satisfy chargeFromPvSurplus by residentialBess.pvCharger;
    satisfy chargeFromPvSurplus by residentialBess.battery;

    satisfy dischargeToCoverConsumption by residentialBess.dischargeCtrl;
    satisfy dischargeToCoverConsumption by residentialBess.battery;

    satisfy backupPowerDuringOutage by residentialBess.backupSwitch;
    satisfy backupPowerDuringOutage by residentialBess.dischargeCtrl;

    satisfy ownerViewsStateAndFlows by residentialBess.monitorApp;

    satisfy minimumUsableCapacity by residentialBess.battery;

    satisfy backupSwitchOverTime by residentialBess.backupSwitch;

    satisfy bmsDisconnectOnOverTemperature by residentialBess.bms;

    satisfy cycleLifeRetention by residentialBess.battery;

    satisfy gridComplianceVdeAr4105 by residentialBess.gridIf;

    // ---------------- Verification ----------------
    verification chargeFromPvSurplusTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify chargeFromPvSurplus;
        }
    }

    verification dischargeToCoverConsumptionTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify dischargeToCoverConsumption;
        }
    }

    verification backupPowerDuringOutageTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify backupPowerDuringOutage;
        }
    }

    verification ownerViewsStateAndFlowsTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify ownerViewsStateAndFlows;
        }
    }

    verification minimumUsableCapacityTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify minimumUsableCapacity;
        }
    }

    verification backupSwitchOverTimeTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify backupSwitchOverTime;
        }
    }

    verification bmsDisconnectOnOverTemperatureTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify bmsDisconnectOnOverTemperature;
        }
    }

    verification cycleLifeRetentionTest {
        subject testSubject : ResidentialBESS;
        objective {
            verify cycleLifeRetention;
        }
    }

    verification gridComplianceVdeAr4105Test {
        subject testSubject : ResidentialBESS;
        objective {
            verify gridComplianceVdeAr4105;
        }
    }
}
```