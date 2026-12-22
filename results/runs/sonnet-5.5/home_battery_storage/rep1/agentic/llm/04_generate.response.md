```sysml
package HomeBatteryEnergyStorageSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def DcPower;
    item def AcPower;
    item def CellMeasurement;
    item def ContactorCommand;
    item def DataMessage;
    item def BatteryStatus :> DataMessage;
    item def InverterStatus :> DataMessage;
    item def SwitchStatus :> DataMessage;
    item def PowerMeasurement :> DataMessage;
    item def PowerSetpoint :> DataMessage;
    item def ModeCommand :> DataMessage;
    item def EnergyFlowData :> DataMessage;
    item def DisplayInformation;

    // ---------------- Ports ----------------
    port def DcPowerPort {
        inout item power : DcPower;
    }
    port def AcPowerPort {
        inout item power : AcPower;
    }
    port def DataPort {
        out item payload : DataMessage;
    }
    port def BatteryControlPort {
        inout item cellMeasurement : CellMeasurement;
        inout item contactorCommand : ContactorCommand;
    }
    port def UserInterfacePort {
        out item display : DisplayInformation;
    }

    // ---------------- Interfaces ----------------
    interface def DcPowerInterface {
        end supplierEnd : DcPowerPort;
        end consumerEnd : DcPowerPort;
    }
    interface def AcPowerInterface {
        end supplierEnd : AcPowerPort;
        end consumerEnd : AcPowerPort;
    }
    interface def DataInterface {
        end supplierEnd : DataPort;
        end consumerEnd : ~DataPort;
    }
    interface def BatteryControlInterface {
        end supplierEnd : BatteryControlPort;
        end consumerEnd : BatteryControlPort;
    }
    interface def UserInterface {
        end supplierEnd : UserInterfacePort;
        end consumerEnd : ~UserInterfacePort;
    }

    // ---------------- Component definitions ----------------
    part def BatteryPack {
        port dcPort : DcPowerPort;
        port sensePort : BatteryControlPort;
        // usable capacity in kWh
        attribute usableCapacity : Real = 10;
        // percent
        attribute minCapacityRetention : Real = 70;
        attribute retentionCycleCount : Integer = 6000;
    }

    part def BatteryManagementSystem {
        port batteryPort : BatteryControlPort;
        port statusOut : DataPort;
        // degrees Celsius
        attribute cellTemperatureLimit : Real = 60;
    }

    part def HybridInverter {
        port pvIn : DcPowerPort;
        port batteryDc : DcPowerPort;
        port acPort : AcPowerPort;
        port controlIn : ~DataPort;
        port statusOut : DataPort;
        attribute gridCodeStandard : String = "VDE-AR-N 4105";
    }

    part def BackupTransferSwitch {
        port gridPort : AcPowerPort;
        port inverterPort : AcPowerPort;
        port essentialPort : AcPowerPort;
        port housePort : AcPowerPort;
        port statusOut : DataPort;
        attribute switchOverTime : DurationValue;
        attribute maxSwitchOverTime : DurationValue = 0.02 [s];
    }

    part def GridEnergyMeter {
        port measurementOut : DataPort;
    }

    part def EnergyManagementController {
        port meterIn : ~DataPort;
        port batteryStatusIn : ~DataPort;
        port inverterStatusIn : ~DataPort;
        port switchStatusIn : ~DataPort;
        port inverterControlOut : DataPort;
        port appOut : DataPort;
    }

    part def OwnerApp {
        port dataIn : ~DataPort;
        port userDisplay : UserInterfacePort;
    }

    // External parts
    part def PvArray {
        port dcOut : DcPowerPort;
    }
    part def PublicGrid {
        port gridPort : AcPowerPort;
    }
    part def EssentialLoadsCircuit {
        port supplyIn : AcPowerPort;
    }
    part def HouseholdLoads {
        port supplyIn : AcPowerPort;
    }
    part def Owner {
        port userInput : ~UserInterfacePort;
    }

    // ---------------- System ----------------
    part def HomeBatteryEnergyStorageSystem {
        part batteryPack : BatteryPack;
        part bms : BatteryManagementSystem;
        part hybridInverter : HybridInverter;
        part transferSwitch : BackupTransferSwitch;
        part energyMeter : GridEnergyMeter;
        part energyManager : EnergyManagementController;
        part ownerApp : OwnerApp;

        // external context
        part pvArray : PvArray;
        part publicGrid : PublicGrid;
        part essentialLoads : EssentialLoadsCircuit;
        part householdLoads : HouseholdLoads;
        part owner : Owner;

        interface pvToInverter : DcPowerInterface connect
            supplierEnd ::> pvArray.dcOut to consumerEnd ::> hybridInverter.pvIn;
        interface inverterToBattery : DcPowerInterface connect
            supplierEnd ::> hybridInverter.batteryDc to consumerEnd ::> batteryPack.dcPort;
        interface inverterToSwitch : AcPowerInterface connect
            supplierEnd ::> hybridInverter.acPort to consumerEnd ::> transferSwitch.inverterPort;
        interface switchToGrid : AcPowerInterface connect
            supplierEnd ::> transferSwitch.gridPort to consumerEnd ::> publicGrid.gridPort;
        interface switchToEssentialLoads : AcPowerInterface connect
            supplierEnd ::> transferSwitch.essentialPort to consumerEnd ::> essentialLoads.supplyIn;
        interface switchToHouseholdLoads : AcPowerInterface connect
            supplierEnd ::> transferSwitch.housePort to consumerEnd ::> householdLoads.supplyIn;
        interface bmsToBattery : BatteryControlInterface connect
            supplierEnd ::> bms.batteryPort to consumerEnd ::> batteryPack.sensePort;
        interface bmsToManager : DataInterface connect
            supplierEnd ::> bms.statusOut to consumerEnd ::> energyManager.batteryStatusIn;
        interface meterToManager : DataInterface connect
            supplierEnd ::> energyMeter.measurementOut to consumerEnd ::> energyManager.meterIn;
        interface inverterStatusToManager : DataInterface connect
            supplierEnd ::> hybridInverter.statusOut to consumerEnd ::> energyManager.inverterStatusIn;
        interface switchStatusToManager : DataInterface connect
            supplierEnd ::> transferSwitch.statusOut to consumerEnd ::> energyManager.switchStatusIn;
        interface managerToInverter : DataInterface connect
            supplierEnd ::> energyManager.inverterControlOut to consumerEnd ::> hybridInverter.controlIn;
        interface managerToApp : DataInterface connect
            supplierEnd ::> energyManager.appOut to consumerEnd ::> ownerApp.dataIn;
        interface appToOwner : UserInterface connect
            supplierEnd ::> ownerApp.userDisplay to consumerEnd ::> owner.userInput;
    }

    part homeBatteryEnergyStorageSystem : HomeBatteryEnergyStorageSystem;

    // ---------------- Requirements ----------------
    requirement <'BESS-01'> chargeFromPvSurplus {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }

    requirement <'BESS-02'> dischargeForHouseholdConsumption {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }

    requirement <'BESS-03'> backupPowerDuringOutage {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }

    requirement <'BESS-04'> ownerViewsStateOfCharge {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> usableCapacity {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        subject batteryPack : BatteryPack;
        attribute minUsableCapacityKWh : Real = 10;
        require constraint { batteryPack.usableCapacity >= minUsableCapacityKWh }
    }

    requirement <'BESS-06'> switchOverTime {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        subject transferSwitch : BackupTransferSwitch;
        attribute switchOverLimit : DurationValue = 0.02 [s];
        require constraint { transferSwitch.switchOverTime < switchOverLimit }
    }

    requirement <'BESS-07'> overTemperatureDisconnect {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        subject bms : BatteryManagementSystem;
        attribute disconnectThresholdC : Real = 60;
        require constraint { bms.cellTemperatureLimit <= disconnectThresholdC }
    }

    requirement <'BESS-08'> capacityRetention {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject batteryPack : BatteryPack;
        attribute requiredRetentionPercent : Real = 70;
        attribute requiredCycleCount : Integer = 6000;
        require constraint { batteryPack.minCapacityRetention >= requiredRetentionPercent }
        require constraint { batteryPack.retentionCycleCount >= requiredCycleCount }
    }

    requirement <'BESS-09'> gridCodeCompliance {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
        subject hybridInverter : HybridInverter;
        attribute requiredStandard : String = "VDE-AR-N 4105";
        require constraint { hybridInverter.gridCodeStandard == requiredStandard }
    }

    // ---------------- Satisfaction ----------------
    satisfy chargeFromPvSurplus by homeBatteryEnergyStorageSystem.energyManager;
    satisfy chargeFromPvSurplus by homeBatteryEnergyStorageSystem.hybridInverter;

    satisfy dischargeForHouseholdConsumption by homeBatteryEnergyStorageSystem.energyManager;
    satisfy dischargeForHouseholdConsumption by homeBatteryEnergyStorageSystem.hybridInverter;

    satisfy backupPowerDuringOutage by homeBatteryEnergyStorageSystem.transferSwitch;
    satisfy backupPowerDuringOutage by homeBatteryEnergyStorageSystem.hybridInverter;

    satisfy ownerViewsStateOfCharge by homeBatteryEnergyStorageSystem.energyManager;
    satisfy ownerViewsStateOfCharge by homeBatteryEnergyStorageSystem.ownerApp;

    satisfy usableCapacity by homeBatteryEnergyStorageSystem.batteryPack;

    satisfy switchOverTime by homeBatteryEnergyStorageSystem.transferSwitch;
    satisfy switchOverTime by homeBatteryEnergyStorageSystem.hybridInverter;

    satisfy overTemperatureDisconnect by homeBatteryEnergyStorageSystem.bms;

    satisfy capacityRetention by homeBatteryEnergyStorageSystem.batteryPack;

    satisfy gridCodeCompliance by homeBatteryEnergyStorageSystem.hybridInverter;

    // ---------------- Verification ----------------
    verification feedInSurplusChargeTest {
        doc /* Create PV production above household load and verify that the surplus charges the battery instead of being exported. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify chargeFromPvSurplus;
        }
    }

    verification dischargeCoverageTest {
        doc /* Reduce PV below household load and verify that the battery supplies the shortfall. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify dischargeForHouseholdConsumption;
        }
    }

    verification gridOutageBackupTest {
        doc /* Open the grid supply and verify that the essential-loads circuit stays powered from the battery. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify backupPowerDuringOutage;
        }
    }

    verification appDisplayDemonstration {
        doc /* Verify that the app shows state of charge and energy flows consistent with measured values. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify ownerViewsStateOfCharge;
        }
    }

    verification usableCapacityTest {
        doc /* Perform a full discharge at the rated power and measure the usable energy, which must be at least 10 kWh. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify usableCapacity;
        }
    }

    verification switchOverTimeTest {
        doc /* Measure the load-voltage interruption time on grid loss over repeated trials. It must be under 20 ms. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify switchOverTime;
        }
    }

    verification overTemperatureDisconnectTest {
        doc /* Inject simulated cell temperatures above 60 °C into the BMS and verify that the contactor opens. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify overTemperatureDisconnect;
        }
    }

    verification cycleLifeAnalysis {
        doc /* Use cell cycle-life test data and an ageing model to show at least 70 % retention after 6,000 full cycles. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify capacityRetention;
        }
    }

    verification gridCodeComplianceTest {
        doc /* Obtain a VDE-AR-N 4105 conformity test report and certificate for the grid connection. */
        subject testSubject : HomeBatteryEnergyStorageSystem;
        objective {
            verify gridCodeCompliance;
        }
    }
}
```