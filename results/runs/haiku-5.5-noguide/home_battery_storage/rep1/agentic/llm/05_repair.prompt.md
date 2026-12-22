# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR unresolved_reference] line 48:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 49:51: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 50:36: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 58:49: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 68:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 77:41: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 27:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 31:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 35:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 39:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 48:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 49:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 50:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 58:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 68:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 77:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
BESS-01, BESS-02, BESS-03, BESS-04, BESS-05, BESS-06, BESS-07, BESS-08, BESS-09

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package HomeEnergyStorageSystemModel {
   2 | 
   3 |     // ---------- Items ----------
   4 |     item def DcPower;
   5 |     item def AcPower;
   6 |     item def ControlCommand;
   7 |     item def DisconnectCommand;
   8 |     item def TemperatureReading;
   9 |     item def TelemetryData;
  10 |     item def EnergyFlow :> TelemetryData;
  11 |     item def StateOfCharge :> TelemetryData;
  12 | 
  13 |     // ---------- Port definitions ----------
  14 |     port def DcPowerPort {
  15 |         inout item dcPower : DcPower;
  16 |     }
  17 | 
  18 |     port def AcGridPort {
  19 |         inout item acPower : AcPower;
  20 |     }
  21 | 
  22 |     port def BackupLoadPort {
  23 |         out item acPower : AcPower;
  24 |     }
  25 | 
  26 |     port def ControlPort {
  27 |         item command : ControlCommand;
  28 |     }
  29 | 
  30 |     port def TelemetryPort {
  31 |         item telemetry : TelemetryData;
  32 |     }
  33 | 
  34 |     port def CellSensePort {
  35 |         item reading : TemperatureReading;
  36 |     }
  37 | 
  38 |     port def DisconnectPort {
  39 |         item command : DisconnectCommand;
  40 |     }
  41 | 
  42 |     // ---------- Internal part definitions ----------
  43 |     part def BatteryPack {
  44 |         port dcPort : DcPowerPort;
  45 |         port cellSense : CellSensePort;
  46 |         port disconnectIn : ~DisconnectPort;
  47 | 
  48 |         attribute usableCapacity : Real = 10;            // kWh
  49 |         attribute capacityRetentionAt6000Cycles : Real = 70;   // %
  50 |         attribute ratedCycleLife : Integer = 6000;       // full cycles
  51 |     }
  52 | 
  53 |     part def BatteryManagementSystem {
  54 |         port cellSense : ~CellSensePort;
  55 |         port disconnectOut : DisconnectPort;
  56 |         port telemetryOut : TelemetryPort;
  57 | 
  58 |         attribute cellTempDisconnectThreshold : Real = 60;   // °C
  59 |     }
  60 | 
  61 |     part def HybridInverter {
  62 |         port pvDc : ~DcPowerPort;
  63 |         port batteryDc : ~DcPowerPort;
  64 |         port acPort : AcGridPort;
  65 |         port controlIn : ~ControlPort;
  66 |         port telemetryOut : TelemetryPort;
  67 | 
  68 |         attribute gridStandard : String = "VDE-AR-N 4105";
  69 |     }
  70 | 
  71 |     part def BackupTransferSwitch {
  72 |         port gridSide : AcGridPort;
  73 |         port inverterSide : ~AcGridPort;
  74 |         port essentialSide : BackupLoadPort;
  75 |         port controlIn : ~ControlPort;
  76 | 
  77 |         attribute switchOverTimeLimit : Real = 20;   // ms (bound)
  78 |     }
  79 | 
  80 |     part def EnergyManagementController {
  81 |         port inverterControlOut : ControlPort;
  82 |         port switchControlOut : ControlPort;
  83 |         port inverterTelemetryIn : ~TelemetryPort;
  84 |         port bmsTelemetryIn : ~TelemetryPort;
  85 |         port appTelemetryOut : TelemetryPort;
  86 |     }
  87 | 
  88 |     part def OwnerApp {
  89 |         port telemetryIn : ~TelemetryPort;
  90 |     }
  91 | 
  92 |     // ---------- External part definitions ----------
  93 |     part def PvArray {
  94 |         port pvDc : DcPowerPort;
  95 |     }
  96 | 
  97 |     part def PublicGrid {
  98 |         port gridAc : ~AcGridPort;
  99 |     }
 100 | 
 101 |     part def EssentialLoads {
 102 |         port backupIn : ~BackupLoadPort;
 103 |     }
 104 | 
 105 |     part def HouseholdLoads;
 106 | 
 107 |     part def HomeOwner;
 108 | 
 109 |     // ---------- System definition (inside boundary) ----------
 110 |     part def HomeEnergyStorageSystem {
 111 |         part batteryPack : BatteryPack;
 112 |         part batteryManagementSystem : BatteryManagementSystem;
 113 |         part hybridInverter : HybridInverter;
 114 |         part backupTransferSwitch : BackupTransferSwitch;
 115 |         part energyManagementController : EnergyManagementController;
 116 |         part ownerApp : OwnerApp;
 117 | 
 118 |         connect batteryPack.dcPort to hybridInverter.batteryDc;
 119 |         connect hybridInverter.acPort to backupTransferSwitch.inverterSide;
 120 |         connect batteryPack.cellSense to batteryManagementSystem.cellSense;
 121 |         connect batteryManagementSystem.disconnectOut to batteryPack.disconnectIn;
 122 |         connect batteryManagementSystem.telemetryOut to energyManagementController.bmsTelemetryIn;
 123 |         connect hybridInverter.telemetryOut to energyManagementController.inverterTelemetryIn;
 124 |         connect energyManagementController.inverterControlOut to hybridInverter.controlIn;
 125 |         connect energyManagementController.switchControlOut to backupTransferSwitch.controlIn;
 126 |         connect energyManagementController.appTelemetryOut to ownerApp.telemetryIn;
 127 |     }
 128 | 
 129 |     // ---------- System context (system plus outside actors and systems) ----------
 130 |     part def HomeEnergyContext {
 131 |         part energySystem : HomeEnergyStorageSystem;
 132 |         part pvArray : PvArray;
 133 |         part publicGrid : PublicGrid;
 134 |         part essentialLoads : EssentialLoads;
 135 |         part householdLoads : HouseholdLoads;
 136 |         part homeOwner : HomeOwner;
 137 | 
 138 |         connect pvArray.pvDc to energySystem.hybridInverter.pvDc;
 139 |         connect energySystem.backupTransferSwitch.gridSide to publicGrid.gridAc;
 140 |         connect energySystem.backupTransferSwitch.essentialSide to essentialLoads.backupIn;
 141 |     }
 142 | 
 143 |     part homeEnergyContext : HomeEnergyContext;
 144 | 
 145 |     // ---------- Requirements ----------
 146 |     requirement <'BESS-01'> chargeBatteryFromPvSurplus {
 147 |         doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
 148 |     }
 149 | 
 150 |     requirement <'BESS-02'> dischargeToHouseholdLoads {
 151 |         doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
 152 |     }
 153 | 
 154 |     requirement <'BESS-03'> backupPowerDuringGridOutage {
 155 |         doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
 156 |     }
 157 | 
 158 |     requirement <'BESS-04'> ownerViewStateAndEnergyFlows {
 159 |         doc /* The owner shall be able to view state of charge and energy flows in the app. */
 160 |     }
 161 | 
 162 |     requirement <'BESS-05'> usableCapacityMinimum {
 163 |         doc /* The usable battery capacity shall be at least 10 kWh. */
 164 |         subject batteryPack : BatteryPack;
 165 |         require constraint { batteryPack.usableCapacity >= 10 }
 166 |     }
 167 | 
 168 |     requirement <'BESS-06'> backupSwitchOverTime {
 169 |         doc /* Switch-over to backup mode shall take less than 20 ms. */
 170 |     }
 171 | 
 172 |     requirement <'BESS-07'> cellTemperatureDisconnect {
 173 |         doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
 174 |     }
 175 | 
 176 |     requirement <'BESS-08'> cycleLifeCapacityRetention {
 177 |         doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
 178 |         subject batteryPack : BatteryPack;
 179 |         require constraint { batteryPack.capacityRetentionAt6000Cycles >= 70 }
 180 |         require constraint { batteryPack.ratedCycleLife == 6000 }
 181 |     }
 182 | 
 183 |     requirement <'BESS-09'> vdeArN4105Compliance {
 184 |         doc /* Grid connection shall comply with VDE-AR-N 4105. */
 185 |     }
 186 | 
 187 |     // ---------- Satisfy allocations ----------
 188 |     satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.energyManagementController;
 189 |     satisfy requirement 'BESS-01' by homeEnergyContext.energySystem.hybridInverter;
 190 | 
 191 |     satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.energyManagementController;
 192 |     satisfy requirement 'BESS-02' by homeEnergyContext.energySystem.hybridInverter;
 193 | 
 194 |     satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.backupTransferSwitch;
 195 |     satisfy requirement 'BESS-03' by homeEnergyContext.energySystem.hybridInverter;
 196 | 
 197 |     satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.ownerApp;
 198 |     satisfy requirement 'BESS-04' by homeEnergyContext.energySystem.energyManagementController;
 199 | 
 200 |     satisfy requirement 'BESS-05' by homeEnergyContext.energySystem.batteryPack;
 201 | 
 202 |     satisfy requirement 'BESS-06' by homeEnergyContext.energySystem.backupTransferSwitch;
 203 | 
 204 |     satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryManagementSystem;
 205 |     satisfy requirement 'BESS-07' by homeEnergyContext.energySystem.batteryPack;
 206 | 
 207 |     satisfy requirement 'BESS-08' by homeEnergyContext.energySystem.batteryPack;
 208 | 
 209 |     satisfy requirement 'BESS-09' by homeEnergyContext.energySystem.hybridInverter;
 210 | 
 211 |     // ---------- Verification cases ----------
 212 |     verification verifyPvSurplusCharging {
 213 |         doc /* Method: demonstration. Operate with PV generation exceeding household demand and confirm surplus charges the battery and export is reduced accordingly. */
 214 |         subject sut : HomeEnergyStorageSystem;
 215 |         objective { verify requirement 'BESS-01'; }
 216 |     }
 217 | 
 218 |     verification verifyHouseholdDischarge {
 219 |         doc /* Method: demonstration. Operate with PV generation below household demand and confirm the battery covers the shortfall. */
 220 |         subject sut : HomeEnergyStorageSystem;
 221 |         objective { verify requirement 'BESS-02'; }
 222 |     }
 223 | 
 224 |     verification verifyBackupSupply {
 225 |         doc /* Method: test. Simulate a grid outage and confirm the essential-loads circuit is energised from the battery through the inverter. */
 226 |         subject sut : HomeEnergyStorageSystem;
 227 |         objective { verify requirement 'BESS-03'; }
 228 |     }
 229 | 
 230 |     verification verifyOwnerAppDisplay {
 231 |         doc /* Method: demonstration. Confirm the app displays current state of charge and energy flows matching measured values. */
 232 |         subject sut : HomeEnergyStorageSystem;
 233 |         objective { verify requirement 'BESS-04'; }
 234 |     }
 235 | 
 236 |     verification verifyUsableCapacity {
 237 |         doc /* Method: test. Perform a full charge/discharge capacity measurement between BMS limits and confirm usable energy is at least 10 kWh. */
 238 |         subject sut : HomeEnergyStorageSystem;
 239 |         objective { verify requirement 'BESS-05'; }
 240 |     }
 241 | 
 242 |     verification verifySwitchOverTime {
 243 |         doc /* Method: test. Measure time from grid-loss detection to backup-mode energisation of the essential-loads circuit and confirm less than 20 ms. */
 244 |         subject sut : HomeEnergyStorageSystem;
 245 |         objective { verify requirement 'BESS-06'; }
 246 |     }
 247 | 
 248 |     verification verifyCellTemperatureDisconnect {
 249 |         doc /* Method: test. Inject a cell temperature above 60 °C in a hardware-in-the-loop setup and confirm the BMS opens the battery disconnect. */
 250 |         subject sut : HomeEnergyStorageSystem;
 251 |         objective { verify requirement 'BESS-07'; }
 252 |     }
 253 | 
 254 |     verification verifyCycleLife {
 255 |         doc /* Method: test. Run accelerated cycle testing to 6,000 full cycles and confirm remaining capacity is at least 70 % of initial capacity; supplemented by cell-level analysis. */
 256 |         subject sut : HomeEnergyStorageSystem;
 257 |         objective { verify requirement 'BESS-08'; }
 258 |     }
 259 | 
 260 |     verification verifyVdeArN4105Compliance {
 261 |         doc /* Method: test. Conformity testing of the grid interface against VDE-AR-N 4105, including protection and power quality tests, by an accredited test body. */
 262 |         subject sut : HomeEnergyStorageSystem;
 263 |         objective { verify requirement 'BESS-09'; }
 264 |     }
 265 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

