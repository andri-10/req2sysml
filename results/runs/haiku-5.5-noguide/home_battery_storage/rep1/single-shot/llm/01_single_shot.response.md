```sysml
package ResidentialBESS {
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ---------- Requirement definitions ----------

    requirement def ChargeFromPVSurplusReq {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }
    requirement def DischargeToCoverConsumptionReq {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }
    requirement def BackupPowerDuringOutageReq {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }
    requirement def AppMonitoringReq {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }
    requirement def UsableCapacityReq {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        attribute minUsableCapacity : EnergyValue = 10 [kWh];
    }
    requirement def BackupSwitchOverTimeReq {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        attribute maxSwitchOverTime : DurationValue = 20 [ms];
    }
    requirement def CellTemperatureProtectionReq {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        attribute maxCellTemperature : TemperatureValue = 60 [°C];
    }
    requirement def CycleLifeReq {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        attribute requiredCycles : Integer = 6000;
        attribute minCapacityRetention : Real = 0.70;
    }
    requirement def GridComplianceReq {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
    }

    // ---------- Port definitions ----------

    port def EnergyPort {
        out attribute power : PowerValue;
    }
    port def ElectricalPort {
        inout attribute power : PowerValue;
    }
    port def DataPort {
        out attribute stateOfCharge : Real;
        out attribute energyFlows : Real;
    }
    port def BackupPort {
        out attribute power : PowerValue;
    }

    // ---------- Part definitions ----------

    part def PVInverter {
        port pvOut : EnergyPort;
        port gridPort : ElectricalPort;
    }
    part def Grid {
        port connection : ElectricalPort;
    }
    part def HouseholdLoads {
        port mainIn : ElectricalPort;
        port essentialIn : ElectricalPort;
    }
    part def EssentialLoadsCircuit {
        port supplyIn : BackupPort;
    }
    part def BatteryCell {
        attribute temperature : TemperatureValue;
    }
    part def Battery {
        attribute usableCapacity : EnergyValue;
        attribute stateOfCharge : Real;
        attribute cycleCount : Integer;
        attribute capacityRetention : Real;
        port dcPort : ElectricalPort;
        part cells : BatteryCell[*];
    }
    part def BMS {
        attribute maxCellTemperature : TemperatureValue = 60 [°C];
        port batteryPort : ElectricalPort;
        port gridSwitchCmd : ElectricalPort;
        perform action monitorAndProtect;
    }
    part def BackupTransferSwitch {
        attribute switchOverTime : DurationValue;
        port gridIn : ElectricalPort;
        port batteryIn : ElectricalPort;
        port backupOut : BackupPort;
    }
    part def BESSController {
        port dataOut : DataPort;
        port pvIn : EnergyPort;
        port gridIf : ElectricalPort;
    }
    part def OwnerApp {
        port dataIn : DataPort;
    }
    part def ResidentialBESS {
        part battery : Battery;
        part bms : BMS;
        part controller : BESSController;
        part transferSwitch : BackupTransferSwitch;
    }

    // ---------- System context usages ----------

    part residentialBESS : ResidentialBESS;
    part pvInverter : PVInverter;
    part grid : Grid;
    part householdLoads : HouseholdLoads;
    part essentialLoads : EssentialLoadsCircuit;
    part ownerApp : OwnerApp;

    // ---------- Connections ----------

    connection pvToController : ElectricalPort connect pvInverter.gridPort to residentialBESS.controller.gridIf;
    connection controllerToBattery connect residentialBESS.controller.gridIf to residentialBESS.battery.dcPort;
    connection gridToTransfer connect grid.connection to residentialBESS.transferSwitch.gridIn;
    connection batteryToTransfer connect residentialBESS.battery.dcPort to residentialBESS.transferSwitch.batteryIn;
    connection backupToLoads connect residentialBESS.transferSwitch.backupOut to essentialLoads.supplyIn;
    connection loadsFromGrid connect grid.connection to householdLoads.mainIn;
    connection appData connect residentialBESS.controller.dataOut to ownerApp.dataIn;

    // ---------- Requirement usages with satisfaction and verification ----------

    requirement <'BESS-01'> chargeFromPVSurplus : ChargeFromPVSurplusReq {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }
    requirement <'BESS-02'> dischargeToCoverConsumption : DischargeToCoverConsumptionReq {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }
    requirement <'BESS-03'> backupPowerDuringOutage : BackupPowerDuringOutageReq {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }
    requirement <'BESS-04'> appMonitoring : AppMonitoringReq {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }
    requirement <'BESS-05'> usableCapacity : UsableCapacityReq {
        doc /* The usable battery capacity shall be at least 10 kWh. */
    }
    requirement <'BESS-06'> backupSwitchOverTime : BackupSwitchOverTimeReq {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
    }
    requirement <'BESS-07'> cellTemperatureProtection : CellTemperatureProtectionReq {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
    }
    requirement <'BESS-08'> cycleLife : CycleLifeReq {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
    }
    requirement <'BESS-09'> gridCompliance : GridComplianceReq {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
    }

    // Satisfaction relationships
    satisfy requirement chargeFromPVSurplus by residentialBESS.controller;
    satisfy requirement dischargeToCoverConsumption by residentialBESS.battery;
    satisfy requirement backupPowerDuringOutage by residentialBESS.transferSwitch;
    satisfy requirement appMonitoring by ownerApp;
    satisfy requirement usableCapacity by residentialBESS.battery;
    satisfy requirement backupSwitchOverTime by residentialBESS.transferSwitch;
    satisfy requirement cellTemperatureProtection by residentialBESS.bms;
    satisfy requirement cycleLife by residentialBESS.battery;
    satisfy requirement gridCompliance by residentialBESS.controller;

    // ---------- Verification cases ----------

    verification def VerifyChargeFromPVSurplus {
        subject sut : ResidentialBESS;
        objective { doc /* Verify battery charging occurs only from PV surplus energy otherwise exported. */ }
    }
    verification def VerifyDischargeToCoverConsumption {
        subject sut : ResidentialBESS;
        objective { doc /* Verify battery discharges to cover load when PV production is insufficient. */ }
    }
    verification def VerifyBackupPowerDuringOutage {
        subject sut : ResidentialBESS;
        objective { doc /* Simulate grid outage and verify essential-loads circuit is powered. */ }
    }
    verification def VerifyAppMonitoring {
        subject sut : OwnerApp;
        objective { doc /* Verify SoC and energy flows are displayed in the app. */ }
    }
    verification def VerifyUsableCapacity {
        subject sut : Battery;
        objective { doc /* Measure usable capacity and compare against 10 kWh. */ }
    }
    verification def VerifyBackupSwitchOverTime {
        subject sut : BackupTransferSwitch;
        objective { doc /* Measure grid-to-backup switch-over time and compare against 20 ms. */ }
    }
    verification def VerifyCellTemperatureProtection {
        subject sut : BMS;
        objective { doc /* Inject cell temperature above 60 °C and verify battery disconnection. */ }
    }
    verification def VerifyCycleLife {
        subject sut : Battery;
        objective { doc /* Execute 6,000 full cycles and verify retained capacity is at least 70 %. */ }
    }
    verification def VerifyGridCompliance {
        subject sut : ResidentialBESS;
        objective { doc /* Verify grid connection behaviour against VDE-AR-N 4105 test procedures. */ }
    }

    verify requirement chargeFromPVSurplus by VerifyChargeFromPVSurplus;
    verify requirement dischargeToCoverConsumption by VerifyDischargeToCoverConsumption;
    verify requirement backupPowerDuringOutage by VerifyBackupPowerDuringOutage;
    verify requirement appMonitoring by VerifyAppMonitoring;
    verify requirement usableCapacity by VerifyUsableCapacity;
    verify requirement backupSwitchOverTime by VerifyBackupSwitchOverTime;
    verify requirement cellTemperatureProtection by VerifyCellTemperatureProtection;
    verify requirement cycleLife by VerifyCycleLife;
    verify requirement gridCompliance by VerifyGridCompliance;
}
```