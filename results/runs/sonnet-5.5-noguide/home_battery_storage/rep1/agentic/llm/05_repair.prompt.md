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
[ERROR syntax] line 2:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 2:24: no viable alternative at input '::'
[ERROR syntax] line 379:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 58:36: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 59:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 60:41: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 73:50: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 98:40: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 109:39: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 58:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 59:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 60:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 73:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 98:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 109:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
BESS-01, BESS-02, BESS-03, BESS-04, BESS-05, BESS-06, BESS-07, BESS-08, BESS-09

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package HomeBatteryEnergyStorageSystemModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     doc /* Residential battery energy storage system coupled to an existing PV installation and the public grid.
   5 |            Units: capacity in kWh, retention in %, time in ms, temperature in degC (carried in attribute names/docs). */
   6 | 
   7 |     // ---------------------------------------------------------------
   8 |     // Items
   9 |     // ---------------------------------------------------------------
  10 |     item def DcPower;
  11 |     item def AcPower;
  12 |     item def CellMeasurement;
  13 |     item def ContactorCommand;
  14 |     item def BatteryStatus;
  15 |     item def GridState;
  16 |     item def PowerSetpoint;
  17 |     item def EnergyFlowData;
  18 |     item def Telemetry;
  19 | 
  20 |     // ---------------------------------------------------------------
  21 |     // Port definitions
  22 |     // ---------------------------------------------------------------
  23 |     port def DcPowerPort {
  24 |         inout item dcPower : DcPower;
  25 |     }
  26 |     port def AcPowerPort {
  27 |         inout item acPower : AcPower;
  28 |     }
  29 |     port def DataPort;
  30 |     port def ControlPort;
  31 |     port def BatterySensePort :> DataPort;
  32 | 
  33 |     // ---------------------------------------------------------------
  34 |     // Interface definitions
  35 |     // ---------------------------------------------------------------
  36 |     interface def DcPowerInterface {
  37 |         end supplier : DcPowerPort;
  38 |         end consumer : DcPowerPort;
  39 |     }
  40 |     interface def AcPowerInterface {
  41 |         end supplier : AcPowerPort;
  42 |         end consumer : AcPowerPort;
  43 |     }
  44 |     interface def DataInterface {
  45 |         end producer : DataPort;
  46 |         end consumer : ~DataPort;
  47 |     }
  48 |     interface def ControlInterface {
  49 |         end commander : ControlPort;
  50 |         end receiver : ~ControlPort;
  51 |     }
  52 | 
  53 |     // ---------------------------------------------------------------
  54 |     // Part definitions (inside the system)
  55 |     // ---------------------------------------------------------------
  56 |     part def BatteryPack {
  57 |         doc /* Electrochemical cells and the pack-level contactor; stores energy. */
  58 |         attribute usableCapacity : Real;          // kWh
  59 |         attribute minCapacityRetention : Real;    // %
  60 |         attribute retentionCycleCount : Integer = 6000; // full cycles
  61 | 
  62 |         port dcPort : DcPowerPort;
  63 |         port sensePort : BatterySensePort {
  64 |             out item cellMeasurement : CellMeasurement;
  65 |         }
  66 |         port contactorCmdPort : ~ControlPort {
  67 |             in item contactorCommand : ContactorCommand;
  68 |         }
  69 |     }
  70 | 
  71 |     part def BatteryManagementSystem {
  72 |         doc /* Monitors cell voltage and temperature, opens the battery contactor on over-temperature; reports state of charge and limits. */
  73 |         attribute cellOverTemperatureThreshold : Real = 60; // degC
  74 | 
  75 |         port sensePort : ~BatterySensePort {
  76 |             in item cellMeasurement : CellMeasurement;
  77 |         }
  78 |         port contactorCmdPort : ControlPort {
  79 |             out item contactorCommand : ContactorCommand;
  80 |         }
  81 |         port statusPort : DataPort {
  82 |             out item batteryStatus : BatteryStatus;
  83 |         }
  84 |     }
  85 | 
  86 |     part def PowerConversionUnit {
  87 |         doc /* Bidirectional hybrid inverter/charger between battery DC, PV and the AC household bus. */
  88 |         port batteryDcPort : DcPowerPort;
  89 |         port pvPort : AcPowerPort;
  90 |         port acBusPort : AcPowerPort;
  91 |         port setpointPort : ~ControlPort {
  92 |             in item powerSetpoint : PowerSetpoint;
  93 |         }
  94 |     }
  95 | 
  96 |     part def GridProtectionUnit {
  97 |         doc /* Grid-interconnection protection and monitoring providing VDE-AR-N 4105 compliance; detects grid loss. */
  98 |         attribute applicableGridCode : String = "VDE-AR-N 4105";
  99 | 
 100 |         port gridSidePort : AcPowerPort;
 101 |         port houseSidePort : AcPowerPort;
 102 |         port gridStatePort : DataPort {
 103 |             out item gridState : GridState;
 104 |         }
 105 |     }
 106 | 
 107 |     part def BackupTransferSwitch {
 108 |         doc /* Automatic changeover isolating the essential-loads circuit from the grid and supplying it from the inverter backup output. */
 109 |         attribute maxSwitchOverTime : Real; // ms
 110 | 
 111 |         port houseBusPort : AcPowerPort;
 112 |         port backupSourcePort : AcPowerPort;
 113 |         port essentialLoadsPort : AcPowerPort;
 114 |         port gridStatePort : ~DataPort {
 115 |             in item gridState : GridState;
 116 |         }
 117 |     }
 118 | 
 119 |     part def EnergyMeter {
 120 |         doc /* Measures PV, grid, battery and household power flows at the connection point. */
 121 |         port acMeasurePort : AcPowerPort;
 122 |         port flowDataPort : DataPort {
 123 |             out item energyFlowData : EnergyFlowData;
 124 |         }
 125 |     }
 126 | 
 127 |     part def EnergyManagementController {
 128 |         doc /* Selects charge, discharge or backup mode and issues power setpoints within BMS limits. */
 129 |         port flowDataPort : ~DataPort {
 130 |             in item energyFlowData : EnergyFlowData;
 131 |         }
 132 |         port batteryStatusPort : ~DataPort {
 133 |             in item batteryStatus : BatteryStatus;
 134 |         }
 135 |         port gridStatePort : ~DataPort {
 136 |             in item gridState : GridState;
 137 |         }
 138 |         port setpointPort : ControlPort {
 139 |             out item powerSetpoint : PowerSetpoint;
 140 |         }
 141 |         port telemetryPort : DataPort {
 142 |             out item telemetry : Telemetry;
 143 |         }
 144 |     }
 145 | 
 146 |     part def ConnectivityGateway {
 147 |         doc /* Provides the owner app with state of charge and energy-flow data. */
 148 |         port telemetryPort : ~DataPort {
 149 |             in item telemetry : Telemetry;
 150 |         }
 151 |         port appPort : DataPort {
 152 |             out item telemetry : Telemetry;
 153 |         }
 154 |     }
 155 | 
 156 |     // ---------------------------------------------------------------
 157 |     // Part definitions (external actors / systems)
 158 |     // ---------------------------------------------------------------
 159 |     part def PvGenerator {
 160 |         doc /* Existing PV installation (external). */
 161 |         port outPort : AcPowerPort;
 162 |     }
 163 |     part def PublicGrid {
 164 |         doc /* Public low-voltage distribution grid (external). */
 165 |         port gridPort : AcPowerPort;
 166 |     }
 167 |     part def HouseholdLoads {
 168 |         doc /* Non-essential household consumers (external). */
 169 |         port supplyPort : AcPowerPort;
 170 |     }
 171 |     part def EssentialLoadsCircuit {
 172 |         doc /* Circuit of critical loads kept supplied during outages (external). */
 173 |         port supplyPort : AcPowerPort;
 174 |     }
 175 |     part def OwnerApp {
 176 |         doc /* Owner's mobile/web application (external). */
 177 |         port dataPort : ~DataPort {
 178 |             in item telemetry : Telemetry;
 179 |         }
 180 |     }
 181 |     part def Owner;
 182 | 
 183 |     // ---------------------------------------------------------------
 184 |     // System definition
 185 |     // ---------------------------------------------------------------
 186 |     part def HomeBatteryEnergyStorageSystem {
 187 |         part batteryPack : BatteryPack;
 188 |         part bms : BatteryManagementSystem;
 189 |         part powerConversionUnit : PowerConversionUnit;
 190 |         part gridProtectionUnit : GridProtectionUnit;
 191 |         part backupTransferSwitch : BackupTransferSwitch;
 192 |         part energyMeter : EnergyMeter;
 193 |         part energyController : EnergyManagementController;
 194 |         part connectivityGateway : ConnectivityGateway;
 195 | 
 196 |         interface batteryToPcu : DcPowerInterface
 197 |             connect supplier ::> batteryPack.dcPort to consumer ::> powerConversionUnit.batteryDcPort;
 198 |         interface batteryToBms : DataInterface
 199 |             connect producer ::> batteryPack.sensePort to consumer ::> bms.sensePort;
 200 |         interface bmsToContactor : ControlInterface
 201 |             connect commander ::> bms.contactorCmdPort to receiver ::> batteryPack.contactorCmdPort;
 202 |         interface pcuToProtection : AcPowerInterface
 203 |             connect supplier ::> powerConversionUnit.acBusPort to consumer ::> gridProtectionUnit.houseSidePort;
 204 |         interface protectionToSwitch : AcPowerInterface
 205 |             connect supplier ::> gridProtectionUnit.houseSidePort to consumer ::> backupTransferSwitch.houseBusPort;
 206 |         interface pcuBackupToSwitch : AcPowerInterface
 207 |             connect supplier ::> powerConversionUnit.acBusPort to consumer ::> backupTransferSwitch.backupSourcePort;
 208 |         interface protectionToMeter : AcPowerInterface
 209 |             connect supplier ::> gridProtectionUnit.houseSidePort to consumer ::> energyMeter.acMeasurePort;
 210 |         interface gridStateToSwitch : DataInterface
 211 |             connect producer ::> gridProtectionUnit.gridStatePort to consumer ::> backupTransferSwitch.gridStatePort;
 212 |         interface gridStateToController : DataInterface
 213 |             connect producer ::> gridProtectionUnit.gridStatePort to consumer ::> energyController.gridStatePort;
 214 |         interface meterToController : DataInterface
 215 |             connect producer ::> energyMeter.flowDataPort to consumer ::> energyController.flowDataPort;
 216 |         interface bmsToController : DataInterface
 217 |             connect producer ::> bms.statusPort to consumer ::> energyController.batteryStatusPort;
 218 |         interface controllerToPcu : ControlInterface
 219 |             connect commander ::> energyController.setpointPort to receiver ::> powerConversionUnit.setpointPort;
 220 |         interface controllerToGateway : DataInterface
 221 |             connect producer ::> energyController.telemetryPort to consumer ::> connectivityGateway.telemetryPort;
 222 |     }
 223 | 
 224 |     // ---------------------------------------------------------------
 225 |     // Requirements
 226 |     // ---------------------------------------------------------------
 227 |     requirement <'BESS-01'> chargeFromPvSurplus {
 228 |         doc /* The system shall charge the battery from PV surplus that would otherwise be exported to the grid. */
 229 |     }
 230 | 
 231 |     requirement <'BESS-02'> dischargeToCoverConsumption {
 232 |         doc /* The system shall discharge the battery to cover household consumption when PV production is insufficient. */
 233 |     }
 234 | 
 235 |     requirement <'BESS-03'> backupPowerDuringOutage {
 236 |         doc /* During a grid outage the system shall supply backup power to the essential-loads circuit. */
 237 |     }
 238 | 
 239 |     requirement <'BESS-04'> viewSocAndEnergyFlows {
 240 |         doc /* The owner shall be able to view state of charge and energy flows in the app. */
 241 |     }
 242 | 
 243 |     requirement <'BESS-05'> usableBatteryCapacity {
 244 |         doc /* The usable battery capacity shall be at least 10 kWh. */
 245 |         subject battery : BatteryPack;
 246 |         require constraint { battery.usableCapacity >= 10 }
 247 |     }
 248 | 
 249 |     requirement <'BESS-06'> backupSwitchOverTime {
 250 |         doc /* Switch-over to backup mode shall take less than 20 ms. */
 251 |         subject transferSwitch : BackupTransferSwitch;
 252 |         require constraint { transferSwitch.maxSwitchOverTime < 20 }
 253 |     }
 254 | 
 255 |     requirement <'BESS-07'> cellOverTemperatureDisconnect {
 256 |         doc /* The BMS shall disconnect the battery if any cell temperature exceeds 60 °C. */
 257 |         subject batteryManagement : BatteryManagementSystem;
 258 |         require constraint { batteryManagement.cellOverTemperatureThreshold <= 60 }
 259 |     }
 260 | 
 261 |     requirement <'BESS-08'> batteryCycleLife {
 262 |         doc /* The battery shall retain at least 70 % of its capacity after 6,000 full cycles. */
 263 |         subject battery : BatteryPack;
 264 |         require constraint { battery.minCapacityRetention >= 70 }
 265 |         require constraint { battery.retentionCycleCount == 6000 }
 266 |     }
 267 | 
 268 |     requirement <'BESS-09'> gridCodeCompliance {
 269 |         doc /* Grid connection shall comply with VDE-AR-N 4105. */
 270 |         subject protectionUnit : GridProtectionUnit;
 271 |         require constraint { protectionUnit.applicableGridCode == "VDE-AR-N 4105" }
 272 |     }
 273 | 
 274 |     // ---------------------------------------------------------------
 275 |     // Operational context with external parts, external connections, allocations
 276 |     // ---------------------------------------------------------------
 277 |     part def HomeEnergyContext {
 278 |         part hbess : HomeBatteryEnergyStorageSystem;
 279 |         part pvGenerator : PvGenerator;
 280 |         part publicGrid : PublicGrid;
 281 |         part householdLoads : HouseholdLoads;
 282 |         part essentialLoads : EssentialLoadsCircuit;
 283 |         part ownerApp : OwnerApp;
 284 |         part owner : Owner;
 285 | 
 286 |         interface pvToPcu : AcPowerInterface
 287 |             connect supplier ::> pvGenerator.outPort to consumer ::> hbess.powerConversionUnit.pvPort;
 288 |         interface gridToProtection : AcPowerInterface
 289 |             connect supplier ::> publicGrid.gridPort to consumer ::> hbess.gridProtectionUnit.gridSidePort;
 290 |         interface switchToEssential : AcPowerInterface
 291 |             connect supplier ::> hbess.backupTransferSwitch.essentialLoadsPort to consumer ::> essentialLoads.supplyPort;
 292 |         interface protectionToHousehold : AcPowerInterface
 293 |             connect supplier ::> hbess.gridProtectionUnit.houseSidePort to consumer ::> householdLoads.supplyPort;
 294 |         interface gatewayToApp : DataInterface
 295 |             connect producer ::> hbess.connectivityGateway.appPort to consumer ::> ownerApp.dataPort;
 296 | 
 297 |         // Requirement allocations
 298 |         satisfy chargeFromPvSurplus by hbess.energyController;
 299 |         satisfy chargeFromPvSurplus by hbess.powerConversionUnit;
 300 |         satisfy dischargeToCoverConsumption by hbess.energyController;
 301 |         satisfy dischargeToCoverConsumption by hbess.powerConversionUnit;
 302 |         satisfy backupPowerDuringOutage by hbess.backupTransferSwitch;
 303 |         satisfy backupPowerDuringOutage by hbess.powerConversionUnit;
 304 |         satisfy viewSocAndEnergyFlows by hbess.connectivityGateway;
 305 |         satisfy usableBatteryCapacity by hbess.batteryPack;
 306 |         satisfy backupSwitchOverTime by hbess.backupTransferSwitch;
 307 |         satisfy cellOverTemperatureDisconnect by hbess.bms;
 308 |         satisfy batteryCycleLife by hbess.batteryPack;
 309 |         satisfy gridCodeCompliance by hbess.gridProtectionUnit;
 310 |     }
 311 | 
 312 |     // ---------------------------------------------------------------
 313 |     // Verification cases
 314 |     // ---------------------------------------------------------------
 315 |     verification def PvSurplusChargingTest {
 316 |         doc /* Method: test. Simulate PV surplus and verify battery charging instead of export. */
 317 |         subject testedSystem : HomeBatteryEnergyStorageSystem;
 318 |         objective {
 319 |             verify chargeFromPvSurplus;
 320 |         }
 321 |     }
 322 | 
 323 |     verification def DeficitDischargeTest {
 324 |         doc /* Method: test. Apply load above PV production and verify battery discharge covers the deficit. */
 325 |         subject testedSystem : HomeBatteryEnergyStorageSystem;
 326 |         objective {
 327 |             verify dischargeToCoverConsumption;
 328 |         }
 329 |     }
 330 | 
 331 |     verification def OutageBackupTest {
 332 |         doc /* Method: test. Open the grid supply, verify essential loads stay powered and switch-over time is below 20 ms. */
 333 |         subject testedSystem : HomeBatteryEnergyStorageSystem;
 334 |         objective {
 335 |             verify backupPowerDuringOutage;
 336 |             verify backupSwitchOverTime;
 337 |         }
 338 |     }
 339 | 
 340 |     verification def AppDisplayDemonstration {
 341 |         doc /* Method: demonstration. Show state of charge and energy flows in the app. */
 342 |         subject testedSystem : HomeBatteryEnergyStorageSystem;
 343 |         objective {
 344 |             verify viewSocAndEnergyFlows;
 345 |         }
 346 |     }
 347 | 
 348 |     verification def CapacityTest {
 349 |         doc /* Method: test. Full discharge test to measure usable capacity of at least 10 kWh. */
 350 |         subject testedBattery : BatteryPack;
 351 |         objective {
 352 |             verify usableBatteryCapacity;
 353 |         }
 354 |     }
 355 | 
 356 |     verification def OverTemperatureDisconnectTest {
 357 |         doc /* Method: test. Inject cell temperature above 60 °C and verify the battery is disconnected. */
 358 |         subject testedBms : BatteryManagementSystem;
 359 |         objective {
 360 |             verify cellOverTemperatureDisconnect;
 361 |         }
 362 |     }
 363 | 
 364 |     verification def CycleLifeAnalysis {
 365 |         doc /* Method: analysis. Evaluate cell cycling data to show at least 70 % retention after 6,000 full cycles. */
 366 |         subject testedBattery : BatteryPack;
 367 |         objective {
 368 |             verify batteryCycleLife;
 369 |         }
 370 |     }
 371 | 
 372 |     verification def GridCodeComplianceTest {
 373 |         doc /* Method: test. Certified test per VDE-AR-N 4105 with a conformity certificate review. */
 374 |         subject testedProtection : GridProtectionUnit;
 375 |         objective {
 376 |             verify gridCodeCompliance;
 377 |         }
 378 |     }
 379 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

