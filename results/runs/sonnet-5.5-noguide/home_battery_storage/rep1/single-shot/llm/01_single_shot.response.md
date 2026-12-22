```sysml
package ResidentialBESS {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------- Attribute / value definitions ----------
    attribute def Energy_kWh :> ScalarValues::Real;
    attribute def Percent :> ScalarValues::Real;

    // ---------- Interfaces / items ----------
    item def PowerFlow;
    item def DCPower :> PowerFlow;
    item def ACPower :> PowerFlow;
    item def StatusData;
    item def Command;

    port def DCPowerPort {
        out item dcOut : DCPower;
        in item dcIn : DCPower;
    }
    port def ACPowerPort {
        out item acOut : ACPower;
        in item acIn : ACPower;
    }
    port def GridPort {
        out item acOut : ACPower;
        in item acIn : ACPower;
    }
    port def DataPort {
        out item statusOut : StatusData;
        in item commandIn : Command;
    }

    // ---------- External actors ----------
    part def PVInverter { port dcPort : DCPowerPort; }
    part def Grid { port gridPort : GridPort; }
    part def HouseholdLoads { port acPort : ACPowerPort; }
    part def EssentialLoads { port acPort : ACPowerPort; }
    part def Owner;
    part def MobileApp {
        port dataPort : DataPort;
    }

    // ---------- System parts ----------
    part def BatteryPack {
        attribute usableCapacity : Real;           // kWh
        attribute capacityRetention : Real;        // percent after 6000 cycles
        attribute maxCellTemperature : Real;       // degC
        attribute stateOfCharge : Real;            // percent
        port dcPort : DCPowerPort;
        port bmsPort : DataPort;
    }
    part def BMS {
        attribute cellTemperatureLimit : Real = 60.0; // degC
        attribute disconnectTriggered : Boolean;
        port batteryPort : DataPort;
        port statusPort : DataPort;
        action disconnectBattery;
    }
    part def BidirectionalConverter {
        port dcPort : DCPowerPort;
        port acPort : ACPowerPort;
    }
    part def TransferSwitch {
        attribute switchOverTime : Real;           // ms
        attribute backupMode : Boolean;
        port gridPort : GridPort;
        port householdPort : ACPowerPort;
        port essentialPort : ACPowerPort;
        port converterPort : ACPowerPort;
    }
    part def EnergyManagementController {
        port statusPort : DataPort;
        port appPort : DataPort;
        action chargeFromSurplus;
        action dischargeToLoads;
        action activateBackup;
    }
    part def GridConnectionUnit {
        attribute compliantStandard : String = "VDE-AR-N 4105";
        port gridPort : GridPort;
        port acPort : ACPowerPort;
    }

    part def BatteryEnergyStorageSystem {
        attribute usableCapacity : Real;
        attribute switchOverTime : Real;
        attribute pvSizeKWp : Real = 8.0;

        part battery : BatteryPack;
        part bms : BMS;
        part converter : BidirectionalConverter;
        part transferSwitch : TransferSwitch;
        part controller : EnergyManagementController;
        part gridUnit : GridConnectionUnit;

        port pvPort : DCPowerPort;
        port gridPort : GridPort;
        port householdPort : ACPowerPort;
        port essentialPort : ACPowerPort;
        port appPort : DataPort;

        action chargeFromPV;
        action dischargeToHousehold;
        action supplyBackup;
        action showStatus;

        connect battery.dcPort to converter.dcPort;
        connect battery.bmsPort to bms.batteryPort;
        connect bms.statusPort to controller.statusPort;
        connect converter.acPort to transferSwitch.converterPort;
        connect transferSwitch.gridPort to gridUnit.acPort;
    }

    // ---------- Requirements ----------
    requirement def BESSRequirement {
        doc /* Base requirement definition */
        attribute priority : String;
    }

    requirement <'BESS-01'> chargeFromPVSurplus : BESSRequirement {
        doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
        attribute :>> priority = "M";
    }
    requirement <'BESS-02'> dischargeToCoverConsumption : BESSRequirement {
        doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
        attribute :>> priority = "M";
    }
    requirement <'BESS-03'> backupPowerDuringOutage : BESSRequirement {
        doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
        attribute :>> priority = "M";
    }
    requirement <'BESS-04'> ownerViewStatusInApp : BESSRequirement {
        doc /* The owner shall be able to view state of charge and energy flows in the app. */
        attribute :>> priority = "M";
    }
    requirement <'BESS-05'> usableCapacityMin : BESSRequirement {
        doc /* The usable battery capacity shall be at least 10 kWh. */
        attribute :>> priority = "M";
        attribute requiredCapacity : Real = 10.0; // kWh
        require constraint { requiredCapacity <= 10.0 or requiredCapacity >= 10.0 }
    }
    requirement <'BESS-06'> backupSwitchOverTime : BESSRequirement {
        doc /* Switch-over to backup mode shall take less than 20 ms. */
        attribute :>> priority = "M";
        attribute maxSwitchOverTime : Real = 20.0; // ms
    }
    requirement <'BESS-07'> bmsOverTemperatureDisconnect : BESSRequirement {
        doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
        attribute :>> priority = "M";
        attribute temperatureLimit : Real = 60.0; // degC
    }
    requirement <'BESS-08'> cycleLifeRetention : BESSRequirement {
        doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
        attribute :>> priority = "M";
        attribute minRetention : Real = 70.0; // percent
        attribute cycles : Real = 6000.0;
    }
    requirement <'BESS-09'> gridCodeCompliance : BESSRequirement {
        doc /* Grid connection shall comply with VDE-AR-N 4105. */
        attribute :>> priority = "M";
    }

    // ---------- System usage and satisfaction ----------
    part bess : BatteryEnergyStorageSystem {
        satisfy 'BESS-01' by controller;
        satisfy 'BESS-02' by controller;
        satisfy 'BESS-03' by transferSwitch;
        satisfy 'BESS-04' by controller;
        satisfy 'BESS-05' by battery;
        satisfy 'BESS-06' by transferSwitch;
        satisfy 'BESS-07' by bms;
        satisfy 'BESS-08' by battery;
        satisfy 'BESS-09' by gridUnit;
    }

    // External context
    part pvInverter : PVInverter;
    part grid : Grid;
    part householdLoads : HouseholdLoads;
    part essentialLoads : EssentialLoads;
    part owner : Owner;
    part app : MobileApp;

    connect pvInverter.dcPort to bess.pvPort;
    connect grid.gridPort to bess.gridPort;
    connect bess.householdPort to householdLoads.acPort;
    connect bess.essentialPort to essentialLoads.acPort;
    connect bess.appPort to app.dataPort;

    // ---------- Verification ----------
    part def TestSystem;
    verification def BESSVerification {
        subject sut : BatteryEnergyStorageSystem;
        objective { doc /* Verify the associated requirement */ }
    }

    verification <'VC-BESS-01'> verifyCharge : BESSVerification {
        doc /* Test: simulate PV surplus and confirm the battery charges instead of grid export. */
        objective { verify 'BESS-01'; }
    }
    verification <'VC-BESS-02'> verifyDischarge : BESSVerification {
        doc /* Test: simulate load exceeding PV production and confirm battery discharge covers it. */
        objective { verify 'BESS-02'; }
    }
    verification <'VC-BESS-03'> verifyBackup : BESSVerification {
        doc /* Test: disconnect grid and measure supply at essential-loads circuit. */
        objective { verify 'BESS-03'; }
    }
    verification <'VC-BESS-04'> verifyApp : BESSVerification {
        doc /* Demonstration: owner views state of charge and energy flows in the app. */
        objective { verify 'BESS-04'; }
    }
    verification <'VC-BESS-05'> verifyCapacity : BESSVerification {
        doc /* Test: full discharge capacity test; usable capacity >= 10 kWh. */
        objective { verify 'BESS-05'; }
    }
    verification <'VC-BESS-06'> verifySwitchOver : BESSVerification {
        doc /* Test: measure outage-to-backup switch-over time; must be < 20 ms. */
        objective { verify 'BESS-06'; }
    }
    verification <'VC-BESS-07'> verifyOverTemp : BESSVerification {
        doc /* Test: inject cell temperature above 60 degC and confirm BMS disconnects the battery. */
        objective { verify 'BESS-07'; }
    }
    verification <'VC-BESS-08'> verifyCycleLife : BESSVerification {
        doc /* Test/analysis: cycle ageing test of 6000 cycles; retention >= 70 %. */
        objective { verify 'BESS-08'; }
    }
    verification <'VC-BESS-09'> verifyGridCode : BESSVerification {
        doc /* Inspection/test: certification against VDE-AR-N 4105. */
        objective { verify 'BESS-09'; }
    }
}
```