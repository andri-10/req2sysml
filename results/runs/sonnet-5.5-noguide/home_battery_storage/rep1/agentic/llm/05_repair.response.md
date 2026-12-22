```sysml
package HomeBatteryEnergyStorageSystemModel {
    private import ScalarValues::*;

    doc /* Residential battery energy storage system coupled to an existing PV installation and the public grid.
           Units: capacity in kWh, retention in %, time in ms, temperature in degC (carried in attribute names/docs). */

    // ---------------------------------------------------------------
    // Items
    // ---------------------------------------------------------------
    item def DcPower;
    item def AcPower;
    item def CellMeasurement;
    item def ContactorCommand;
    item def BatteryStatus;
    item def GridState;
    item def PowerSetpoint;
    item def EnergyFlowData;
    item def Telemetry;

    // ---------------------------------------------------------------
    // Port definitions
    // ---------------------------------------------------------------
    port def DcPowerPort {
        inout item dcPower : DcPower;
    }
    port def AcPowerPort {
        inout item acPower : AcPower;
    }
    port def DataPort;
    port def ControlPort;
    port def BatterySensePort :> DataPort;

    // ---------------------------------------------------------------
    // Interface definitions
    // ---------------------------------------------------------------
    interface def DcPowerInterface {
        end supplier : DcPowerPort;
        end consumer : DcPowerPort;
    }
    interface def AcPowerInterface {
        end supplier : AcPowerPort;
        end consumer : AcPowerPort;
    }
    interface def DataInterface {
        end producer : DataPort;
        end consumer : ~DataPort;
    }
    interface def ControlInterface {
        end commander : ControlPort;
        end receiver : ~ControlPort;
    }

    // ---------------------------------------------------------------
    // Part definitions (inside the system)
    // ---------------------------------------------------------------
    part def BatteryPack {
        doc /* Electrochemical cells and the pack-level contactor; stores energy. */
        attribute usableCapacity : Real;          // kWh
        attribute minCapacityRetention : Real;    // %
        attribute retentionCycleCount : Integer = 6000; // full cycles

        port dcPort : DcPowerPort;
        port sensePort : BatterySensePort {
            out item cellMeasurement : CellMeasurement;
        }
        port contactorCmdPort : ~ControlPort {
            in item contactorCommand : ContactorCommand;
        }
    }

    part def BatteryManagementSystem {
        doc /* Monitors cell voltage and temperature, opens the battery contactor on over-temperature; reports state of charge and limits. */
        attribute cellOverTemperatureThreshold : Real = 60; // degC

        port sensePort : ~BatterySensePort {
            in item cellMeasurement : CellMeasurement;
        }
        port contactorCmdPort : ControlPort {
            out item contactorCommand : ContactorCommand;
        }
        port statusPort : DataPort {
            out item batteryStatus : BatteryStatus;
        }
    }

    part def PowerConversionUnit {
        doc /* Bidirectional hybrid inverter/charger between battery DC, PV and the AC household bus. */
        port batteryDcPort : DcPowerPort;
        port pvPort : AcPowerPort;
        port acBusPort : AcPowerPort;
        port setpointPort : ~ControlPort {
            in item powerSetpoint : PowerSetpoint;
        }
    }

    part def GridProtectionUnit {
        doc /* Grid-interconnection protection and monitoring providing VDE-AR-N 4105 compliance; detects grid loss. */
        attribute applicableGridCode : String = "VDE-AR-N 4105";

        port gridSidePort : AcPowerPort;
        port houseSidePort : AcPowerPort;
        port gridStatePort : DataPort {
            out item gridState : GridState;
        }
    }

    part def BackupTransferSwitch {
        doc /* Automatic changeover isolating the essential-loads circuit from the grid and supplying it from the inverter backup output. */
        attribute maxSwitchOverTime : Real; // ms

        port houseBusPort : AcPowerPort;
        port backupSourcePort : AcPowerPort;
        port essentialLoadsPort : AcPowerPort;
        port gridStatePort : ~DataPort {
            in item gridState : GridState;
        }
    }

    part def EnergyMeter {
        doc /* Measures PV, grid, battery and household power flows at the connection point. */
        port acMeasurePort : AcPowerPort;
        port flowDataPort : DataPort {
            out item energyFlowData : EnergyFlowData;
        }
    }

    part def EnergyManagementController {
        doc /* Selects charge, discharge or backup mode and issues power setpoints within BMS limits. */
        port flowDataPort : ~DataPort {
            in item energyFlowData : EnergyFlowData;
        }
        port batteryStatusPort : ~DataPort {
            in item batteryStatus : BatteryStatus;
        }
        port gridStatePort : ~DataPort {
            in item gridState : GridState;
        }
        port setpointPort : ControlPort {
            out item powerSetpoint : PowerSetpoint;
        }
        port telemetryPort : DataPort {
            out item telemetry : Telemetry;
        }
    }

    part def ConnectivityGateway {
        doc /* Provides the owner app with state of charge and energy-flow data. */
        port telemetryPort : ~DataPort {
            in item telemetry : Telemetry;
        }
        port appPort : DataPort {
            out item telemetry : Telemetry;
        }
    }

    // ---------------------------------------------------------------
    // Part definitions (external actors / systems)
    // ---------------------------------------------------------------
    part def PvGenerator {
        doc /* Existing PV installation (external). */
        port outPort : AcPowerPort;
    }
    part def PublicGrid {
        doc /* Public low-voltage distribution grid (external). */
        port gridPort : AcPowerPort;
    }
    part def HouseholdLoads {
        doc /* Non-essential household consumers (external). */
        port supplyPort : AcPowerPort;
    }
    part def EssentialLoadsCircuit {
        doc /* Circuit of critical loads kept supplied during outages (external). */
        port supplyPort : AcPowerPort;
    }
    part def OwnerApp {
        doc /* Owner's mobile/web application (external). */
        port dataPort : ~DataPort {
            in item telemetry : Telemetry;
        }
    }
    part def Owner;

    // ---------------------------------------------------------------
    // System definition
    // ---------------------------------------------------------------
    part def HomeBatteryEnergyStorageSystem {
        part batteryPack : BatteryPack;
        part bms : BatteryManagementSystem;
        part powerConversionUnit : PowerConversionUnit;
        part gridProtectionUnit : GridProtectionUnit;
        part backupTransferSwitch : BackupTransferSwitch;
        part energyMeter : EnergyMeter;
        part energyController : EnergyManagementController;
        part connectivityGateway : ConnectivityGateway;

        interface batteryToPcu : DcPowerInterface
            connect supplier ::> batteryPack.dcPort to consumer ::> powerConversionUnit.batteryDcPort;
        interface batteryToBms : DataInterface
            connect producer ::> batteryPack.sensePort to consumer ::> bms.sensePort;
        interface bmsToContactor : ControlInterface
            connect commander ::> bms.contactorCmdPort to receiver ::> batteryPack.contactorCmdPort;
        interface pcuToProtection : AcPowerInterface
            connect supplier ::> powerConversionUnit.acBusPort to consumer ::> gridProtectionUnit.houseSidePort;
        interface protectionToSwitch : AcPowerInterface
            connect supplier ::> gridProtectionUnit.houseSidePort to consumer ::> backupTransferSwitch.houseBusPort;
        interface pcuBackupToSwitch : AcPowerInterface
            connect supplier ::> powerConversionUnit.acBusPort to consumer ::> backupTransferSwitch.backupSourcePort;
        interface protectionToMeter : AcPowerInterface
            connect supplier ::> gridProtectionUnit.houseSidePort to consumer ::> energyMeter.acMeasurePort;
        interface gridStateToSwitch : DataInterface
            connect producer ::> gridProtectionUnit.gridStatePort to consumer ::> backupTransferSwitch.gridStatePort;
        interface gridStateToController : DataInterface
            connect producer ::> gridProtectionUnit.gridStatePort to consumer ::> energyController.gridStatePort;
        interface meterToController : DataInterface
            connect producer ::> energyMeter.flowDataPort to consumer ::> energyController.flowDataPort;
        interface bmsToController : DataInterface
            connect producer ::> bms.statusPort to consumer ::> energyController.batteryStatusPort;
        interface controllerToPcu : ControlInterface
            connect commander ::> energyController.setpointPort to receiver ::> powerConversionUnit.setpointPort;
        interface controllerToGateway : DataInterface
            connect producer ::> energyController.telemetryPort to consumer ::> connectivityGateway.telemetryPort;
    }

    // ---------------------------------------------------------------
    // Requirements
    // ---------------------------------------------------------------
    requirement <'BESS-01'> chargeFromPvSurplus {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
    }

    requirement <'BESS-02'> dischargeToCoverConsumption {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
    }

    requirement <'BESS-03'> backupPowerDuringOutage {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
    }

    requirement <'BESS-04'> viewSocAndEnergyFlows {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
    }

    requirement <'BESS-05'> usableBatteryCapacity {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        subject battery : BatteryPack;
        require constraint { battery.usableCapacity >= 10 }
    }

    requirement <'BESS-06'> backupSwitchOverTime {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        subject transferSwitch : BackupTransferSwitch;
        require constraint { transferSwitch.maxSwitchOverTime < 20 }
    }

    requirement <'BESS-07'> cellOverTemperatureDisconnect {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        subject batteryManagement : BatteryManagementSystem;
        require constraint { batteryManagement.cellOverTemperatureThreshold <= 60 }
    }

    requirement <'BESS-08'> batteryCycleLife {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        subject battery : BatteryPack;
        require constraint { battery.minCapacityRetention >= 70 }
        require constraint { battery.retentionCycleCount == 6000 }
    }

    requirement <'BESS-09'> gridCodeCompliance {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
        subject protectionUnit : GridProtectionUnit;
        require constraint { protectionUnit.applicableGridCode == "VDE-AR-N 4105" }
    }

    // ---------------------------------------------------------------
    // Operational context with external parts, external connections, allocations
    // ---------------------------------------------------------------
    part def HomeEnergyContext {
        part hbess : HomeBatteryEnergyStorageSystem;
        part pvGenerator : PvGenerator;
        part publicGrid : PublicGrid;
        part householdLoads : HouseholdLoads;
        part essentialLoads : EssentialLoadsCircuit;
        part ownerApp : OwnerApp;
        part owner : Owner;

        interface pvToPcu : AcPowerInterface
            connect supplier ::> pvGenerator.outPort to consumer ::> hbess.powerConversionUnit.pvPort;
        interface gridToProtection : AcPowerInterface
            connect supplier ::> publicGrid.gridPort to consumer ::> hbess.gridProtectionUnit.gridSidePort;
        interface switchToEssential : AcPowerInterface
            connect supplier ::> hbess.backupTransferSwitch.essentialLoadsPort to consumer ::> essentialLoads.supplyPort;
        interface protectionToHousehold : AcPowerInterface
            connect supplier ::> hbess.gridProtectionUnit.houseSidePort to consumer ::> householdLoads.supplyPort;
        interface gatewayToApp : DataInterface
            connect producer ::> hbess.connectivityGateway.appPort to consumer ::> ownerApp.dataPort;

        // Requirement allocations
        satisfy chargeFromPvSurplus by hbess.energyController;
        satisfy chargeFromPvSurplus by hbess.powerConversionUnit;
        satisfy dischargeToCoverConsumption by hbess.energyController;
        satisfy dischargeToCoverConsumption by hbess.powerConversionUnit;
        satisfy backupPowerDuringOutage by hbess.backupTransferSwitch;
        satisfy backupPowerDuringOutage by hbess.powerConversionUnit;
        satisfy viewSocAndEnergyFlows by hbess.connectivityGateway;
        satisfy usableBatteryCapacity by hbess.batteryPack;
        satisfy backupSwitchOverTime by hbess.backupTransferSwitch;
        satisfy cellOverTemperatureDisconnect by hbess.bms;
        satisfy batteryCycleLife by hbess.batteryPack;
        satisfy gridCodeCompliance by hbess.gridProtectionUnit;
    }

    // ---------------------------------------------------------------
    // Verification cases
    // ---------------------------------------------------------------
    verification def PvSurplusChargingTest {
        doc /* Method: test. Simulate PV surplus and verify battery charging instead of export. */
        subject testedSystem : HomeBatteryEnergyStorageSystem;
        objective {
            verify chargeFromPvSurplus;
        }
    }

    verification def DeficitDischargeTest {
        doc /* Method: test. Apply load above PV production and verify battery discharge covers the deficit. */
        subject testedSystem : HomeBatteryEnergyStorageSystem;
        objective {
            verify dischargeToCoverConsumption;
        }
    }

    verification def OutageBackupTest {
        doc /* Method: test. Open the grid supply, verify essential loads stay powered and switch-over time is below 20 ms. */
        subject testedSystem : HomeBatteryEnergyStorageSystem;
        objective {
            verify backupPowerDuringOutage;
            verify backupSwitchOverTime;
        }
    }

    verification def AppDisplayDemonstration {
        doc /* Method: demonstration. Show state of charge and energy flows in the app. */
        subject testedSystem : HomeBatteryEnergyStorageSystem;
        objective {
            verify viewSocAndEnergyFlows;
        }
    }

    verification def CapacityTest {
        doc /* Method: test. Full discharge test to measure usable capacity of at least 10 kWh. */
        subject testedBattery : BatteryPack;
        objective {
            verify usableBatteryCapacity;
        }
    }

    verification def OverTemperatureDisconnectTest {
        doc /* Method: test. Inject cell temperature above 60 °C and verify the battery is disconnected. */
        subject testedBms : BatteryManagementSystem;
        objective {
            verify cellOverTemperatureDisconnect;
        }
    }

    verification def CycleLifeAnalysis {
        doc /* Method: analysis. Evaluate cell cycling data to show at least 70 % retention after 6,000 full cycles. */
        subject testedBattery : BatteryPack;
        objective {
            verify batteryCycleLife;
        }
    }

    verification def GridCodeComplianceTest {
        doc /* Method: test. Certified test per VDE-AR-N 4105 with a conformity certificate review. */
        subject testedProtection : GridProtectionUnit;
        objective {
            verify gridCodeCompliance;
        }
    }
}
```