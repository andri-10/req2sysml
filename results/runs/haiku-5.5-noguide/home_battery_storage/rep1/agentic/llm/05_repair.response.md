```sysml
package HomeEnergyStorageSystemModel {

    // ---------- Items ----------
    item def DcPower;
    item def AcPower;
    item def ControlCommand;
    item def DisconnectCommand;
    item def TemperatureReading;
    item def TelemetryData;
    item def EnergyFlow :> TelemetryData;
    item def StateOfCharge :> TelemetryData;

    // ---------- Port definitions ----------
    port def DcPowerPort {
        inout ref item dcPower : DcPower;
    }

    port def AcGridPort {
        inout ref item acPower : AcPower;
    }

    port def BackupLoadPort {
        out ref item acPower : AcPower;
    }

    port def ControlPort {
        ref item command : ControlCommand;
    }

    port def TelemetryPort {
        ref item telemetry : TelemetryData;
    }

    port def CellSensePort {
        ref item reading : TemperatureReading;
    }

    port def DisconnectPort {
        ref item command : DisconnectCommand;
    }

    // ---------- Internal part definitions ----------
    part def BatteryPack {
        port dcPort : DcPowerPort;
        port cellSense : CellSensePort;
        port disconnectIn : ~DisconnectPort;

        attribute usableCapacity : ScalarValues::Real = 10;            // kWh
        attribute capacityRetentionAt6000Cycles : ScalarValues::Real = 70;   // %
        attribute ratedCycleLife : ScalarValues::Integer = 6000;       // full cycles
    }

    part def BatteryManagementSystem {
        port cellSense : ~CellSensePort;
        port disconnectOut : DisconnectPort;
        port telemetryOut : TelemetryPort;

        attribute cellTempDisconnectThreshold : ScalarValues::Real = 60;   // °C
    }

    part def HybridInverter {
        port pvDc : ~DcPowerPort;
        port batteryDc : ~DcPowerPort;
        port acPort : AcGridPort;
        port controlIn : ~ControlPort;
        port telemetryOut : TelemetryPort;

        attribute gridStandard : ScalarValues::String = "VDE-AR-N 4105";
    }

    part def BackupTransferSwitch {
        port gridSide : AcGridPort;
        port inverterSide : ~AcGridPort;
        port essentialSide : BackupLoadPort;
        port controlIn : ~ControlPort;

        attribute switchOverTimeLimit : ScalarValues::Real = 20;   // ms (bound)
    }

    part def EnergyManagementController {
        port inverterControlOut : ControlPort;
        port switchControlOut : ControlPort;
        port inverterTelemetryIn : ~TelemetryPort;
        port bmsTelemetryIn : ~TelemetryPort;
        port appTelemetryOut : TelemetryPort;
    }

    part def OwnerApp {
        port telemetryIn : ~TelemetryPort;
    }

    // ---------- External part definitions ----------
    part def PvArray {
        port pvDc : DcPowerPort;
    }

    part def PublicGrid {
        port gridAc : ~AcGridPort;
    }

    part def EssentialLoads {
        port backupIn : ~BackupLoadPort;
    }

    part def HouseholdLoads;

    part def HomeOwner;

    // ---------- System definition (inside boundary) ----------
    part def HomeEnergyStorageSystem {
        part batteryPack : BatteryPack;
        part batteryManagementSystem : BatteryManagementSystem;
        part hybridInverter : HybridInverter;
        part backupTransferSwitch : BackupTransferSwitch;
        part energyManagementController : EnergyManagementController;
        part ownerApp : OwnerApp;

        connect batteryPack.dcPort to hybridInverter.batteryDc;
        connect hybridInverter.acPort to backupTransferSwitch.inverterSide;
        connect batteryPack.cellSense to batteryManagementSystem.cellSense;
        connect batteryManagementSystem.disconnectOut to batteryPack.disconnectIn;
        connect batteryManagementSystem.telemetryOut to energyManagementController.bmsTelemetryIn;
        connect hybridInverter.telemetryOut to energyManagementController.inverterTelemetryIn;
        connect energyManagementController.inverterControlOut to hybridInverter.controlIn;
        connect energyManagementController.switchControlOut to backupTransferSwitch.controlIn;
        connect energyManagementController.appTelemetryOut to ownerApp.telemetryIn;
    }

    // ---------- System context (system plus outside actors and systems) ----------
    part def HomeEnergyContext {
        part energySystem : HomeEnergyStorageSystem;
        part pvArray : PvArray;
        part publicGrid : PublicGrid;
        part essentialLoads : EssentialLoads;
        part householdLoads : HouseholdLoads;
        part homeOwner : HomeOwner;

        connect pvArray.pvDc to energySystem.hybridInverter.pvDc;
        connect energySystem.backupTransferSwitch.gridSide to publicGrid.gridAc;
        connect energySystem.backupTransferSwitch.essentialSide to essentialLoads.backupIn;
    }

    part homeEnergyContext : HomeEnergyContext;

    // ---------- Requirements ----------
    requirement <'BESS-01'> chargeBatteryFromPvSurplus {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }

    requirement <'BESS-02'> dischargeToHouseholdLoads {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }

    requirement <'BESS-03'> backupPowerDuringGridOutage {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }

    requirement <'BESS-04'> ownerViewStateAndEnergyFlows {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> usableCapacityMinimum {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        subject batteryPack : BatteryPack;
        require constraint { batteryPack.usableCapacity >= 10 }
    }

    requirement <'BESS-06'> backupSwitchOverTime {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
    }

    requirement <'BESS-07'> cellTemperatureDisconnect {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
    }

    requirement <'BESS-08'> cycleLifeCapacityRetention {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject batteryPack : BatteryPack;
        require constraint { batteryPack.capacityRetentionAt6000Cycles >= 70 }
        require constraint { batteryPack.ratedCycleLife == 6000 }
    }

    requirement <'BESS-09'> vdeArN4105Compliance {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
    }

    // ---------- Satisfy allocations ----------
    satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.energyManagementController;
    satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.hybridInverter;

    satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.energyManagementController;
    satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.hybridInverter;

    satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.backupTransferSwitch;
    satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.hybridInverter;

    satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.ownerApp;
    satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.energyManagementController;

    satisfy requirement 'BESS-05' by homeEnergyContext.energySystem.batteryPack;

    satisfy requirement 'BESS-06' by homeEnergyContext.energySystem.backupTransferSwitch;

    satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryManagementSystem;
    satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryPack;

    satisfy requirement 'BESS-08' by homeEnergyContext.energySystem.batteryPack;

    satisfy requirement 'BESS-09' by homeEnergyContext.energySystem.hybridInverter;

    // ---------- Verification cases ----------
    verification verifyPvSurplusCharging {
        doc /* Method: demonstration. Operate with PV generation exceeding household demand and confirm surplus charges the battery and export is reduced accordingly. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-01'; }
    }

    verification verifyHouseholdDischarge {
        doc /* Method: demonstration. Operate with PV generation below household demand and confirm the battery covers the shortfall. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-02'; }
    }

    verification verifyBackupSupply {
        doc /* Method: test. Simulate a grid outage and confirm the essential-loads circuit is energised from the battery through the inverter. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-03'; }
    }

    verification verifyOwnerAppDisplay {
        doc /* Method: demonstration. Confirm the app displays current state of charge and energy flows matching measured values. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-04'; }
    }

    verification verifyUsableCapacity {
        doc /* Method: test. Perform a full charge/discharge capacity measurement between BMS limits and confirm usable energy is at least 10 kWh. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-05'; }
    }

    verification verifySwitchOverTime {
        doc /* Method: test. Measure time from grid-loss detection to backup-mode energisation of the essential-loads circuit and confirm less than 20 ms. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-06'; }
    }

    verification verifyCellTemperatureDisconnect {
        doc /* Method: test. Inject a cell temperature above 60 °C in a hardware-in-the-loop setup and confirm the BMS opens the battery disconnect. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-07'; }
    }

    verification verifyCycleLife {
        doc /* Method: test. Run accelerated cycle testing to 6,000 full cycles and confirm remaining capacity is at least 70 % of initial capacity; supplemented by cell-level analysis. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-08'; }
    }

    verification verifyVdeArN4105Compliance {
        doc /* Method: test. Conformity testing of the grid interface against VDE-AR-N 4105, including protection and power quality tests, by an accredited test body. */
        subject sut : HomeEnergyStorageSystem;
        objective { verify requirement 'BESS-09'; }
    }
}
```