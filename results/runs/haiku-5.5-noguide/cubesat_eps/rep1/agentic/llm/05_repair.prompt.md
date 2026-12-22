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
[ERROR semantic] line 19:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 23:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 27:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 31:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 35:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 39:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 43:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 47:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 51:9: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 57:5: Must have at least two related elements

## Requirement IDs that MUST remain in the model
EPS-010, EPS-020, EPS-030, EPS-040, EPS-050, EPS-060, EPS-070, EPS-080, EPS-090, EPS-100, EPS-110

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package EpsSubsystemModel {
   2 | 
   3 |     // ------------------------------------------------------------
   4 |     // Items
   5 |     // ------------------------------------------------------------
   6 |     item def PowerFlow;
   7 |     item def HeatFlow;
   8 |     item def StatusData;
   9 |     item def BatteryStatus :> StatusData;
  10 |     item def BusStatus :> StatusData;
  11 |     item def SwitchCommand;
  12 |     item def TelemetryRequest;
  13 |     item def TelemetryFrame;
  14 | 
  15 |     // ------------------------------------------------------------
  16 |     // Port definitions
  17 |     // ------------------------------------------------------------
  18 |     port def SolarPowerPort {
  19 |         item powerFlow : PowerFlow;
  20 |     }
  21 | 
  22 |     port def BatteryPowerPort {
  23 |         item powerFlow : PowerFlow;
  24 |     }
  25 | 
  26 |     port def BusPowerPort {
  27 |         item powerFlow : PowerFlow;
  28 |     }
  29 | 
  30 |     port def PayloadPowerPort {
  31 |         item powerFlow : PowerFlow;
  32 |     }
  33 | 
  34 |     port def ThermalPort {
  35 |         item heatFlow : HeatFlow;
  36 |     }
  37 | 
  38 |     port def StatusPort {
  39 |         item statusData : StatusData;
  40 |     }
  41 | 
  42 |     port def SwitchControlPort {
  43 |         item switchCommand : SwitchCommand;
  44 |     }
  45 | 
  46 |     port def CommandPort {
  47 |         item telemetryRequest : TelemetryRequest;
  48 |     }
  49 | 
  50 |     port def TelemetryPort {
  51 |         item telemetryFrame : TelemetryFrame;
  52 |     }
  53 | 
  54 |     // ------------------------------------------------------------
  55 |     // Interface definition (OBC data interface)
  56 |     // ------------------------------------------------------------
  57 |     interface def ObcDataInterface {
  58 |         doc /* OBC data interface: housekeeping telemetry request and report. Protocol, data rates and message formats are not specified. */
  59 |     }
  60 | 
  61 |     // ------------------------------------------------------------
  62 |     // Requirements
  63 |     // ------------------------------------------------------------
  64 |     requirement <'EPS-010'> eps010Mppt {
  65 |         doc /* The EPS shall harvest power from the body-mounted solar arrays using maximum power point tracking. */
  66 |     }
  67 | 
  68 |     requirement <'EPS-020'> eps020Storage {
  69 |         doc /* The EPS shall store energy in a lithium-ion battery pack for eclipse operation. */
  70 |     }
  71 | 
  72 |     requirement <'EPS-030'> eps030BusRegulation {
  73 |         doc /* The EPS shall provide regulated 3.3 V and 5 V buses and an unregulated battery bus. */
  74 |         attribute regulated3v3Voltage : ScalarValues::Real;
  75 |         attribute regulated5vVoltage : ScalarValues::Real;
  76 |         require constraint { regulated3v3Voltage == 3.3 }
  77 |         require constraint { regulated5vVoltage == 5 }
  78 |     }
  79 | 
  80 |     requirement <'EPS-040'> eps040ChannelSwitching {
  81 |         doc /* Each payload output shall have an individually switchable, current-limited channel. */
  82 |     }
  83 | 
  84 |     requirement <'EPS-050'> eps050Telemetry {
  85 |         doc /* The EPS shall report bus voltages, currents and battery temperature to the OBC on request. */
  86 |     }
  87 | 
  88 |     requirement <'EPS-060'> eps060LoadShed {
  89 |         doc /* The EPS shall switch off non-essential loads when the battery voltage drops below 6.4 V. */
  90 |         attribute batteryVoltage : ScalarValues::Real;
  91 |         require constraint { batteryVoltage < 6.4 }
  92 |     }
  93 | 
  94 |     requirement <'EPS-070'> eps070BatteryHeating {
  95 |         doc /* The EPS shall heat the battery when its temperature falls below 0 °C. */
  96 |         attribute batteryTemperature : ScalarValues::Real;
  97 |         require constraint { batteryTemperature < 0 }
  98 |     }
  99 | 
 100 |     requirement <'EPS-080'> eps080OrbitAveragePower {
 101 |         doc /* The EPS shall provide an orbit-average power of at least 6 W at end of life. */
 102 |         attribute orbitAveragePower : ScalarValues::Real;
 103 |         require constraint { orbitAveragePower >= 6 }
 104 |     }
 105 | 
 106 |     requirement <'EPS-090'> eps090MassBudget {
 107 |         doc /* The EPS boards and battery shall have a total mass not exceeding 350 g. */
 108 |         attribute totalMass : ScalarValues::Real;
 109 |         require constraint { totalMass <= 350 }
 110 |     }
 111 | 
 112 |     requirement <'EPS-100'> eps100LatchUpRecovery {
 113 |         doc /* The EPS shall recover automatically from a single-event latch-up. */
 114 |     }
 115 | 
 116 |     requirement <'EPS-110'> eps110TotalIonisingDose {
 117 |         doc /* The EPS shall withstand a total ionising dose of 10 krad. */
 118 |         attribute totalIonisingDose : ScalarValues::Real;
 119 |         require constraint { totalIonisingDose == 10 }
 120 |     }
 121 | 
 122 |     // ------------------------------------------------------------
 123 |     // Part definitions: EPS internal components
 124 |     // ------------------------------------------------------------
 125 |     part def MpptHarvester {
 126 |         doc /* Maximum-power-point-tracking converter that harvests power from the solar arrays and charges the battery pack. */
 127 |         in port solarIn : SolarPowerPort;
 128 |         out port batteryOut : BatteryPowerPort;
 129 |         attribute orbitAveragePowerEol : ScalarValues::Real = 6; // W
 130 |     }
 131 | 
 132 |     part def BatteryPack {
 133 |         doc /* Lithium-ion battery pack that stores energy for eclipse operation and reports its voltage and temperature. */
 134 |         in port chargeIn : BatteryPowerPort;
 135 |         out port powerOut : BatteryPowerPort;
 136 |         in port heatIn : ThermalPort;
 137 |         out port statusOut : StatusPort;
 138 |         attribute chemistry : ScalarValues::String = "lithium-ion";
 139 |     }
 140 | 
 141 |     part def BatteryHeater {
 142 |         doc /* Heater that warms the battery pack when its temperature falls below 0 °C. */
 143 |         in port powerIn : BatteryPowerPort;
 144 |         out port heatOut : ThermalPort;
 145 |         attribute heatOnTemperature : ScalarValues::Real = 0; // °C
 146 |     }
 147 | 
 148 |     part def BusRegulator {
 149 |         doc /* Produces the regulated 3.3 V and 5 V buses, passes the unregulated battery bus through, detects and recovers from single-event latch-up, and reports bus status. */
 150 |         in port batteryIn : BatteryPowerPort;
 151 |         out port regulated3v3Out : BusPowerPort;
 152 |         out port regulated5vOut : BusPowerPort;
 153 |         out port batteryBusOut : BatteryPowerPort;
 154 |         out port statusOut : StatusPort;
 155 |         attribute regulated3v3Voltage : ScalarValues::Real = 3.3; // V
 156 |         attribute regulated5vVoltage : ScalarValues::Real = 5; // V
 157 |     }
 158 | 
 159 |     part def PayloadSwitchArray {
 160 |         doc /* Provides each payload output with an individually switchable, current-limited channel. */
 161 |         in port busIn : BusPowerPort;
 162 |         out port payloadOut : PayloadPowerPort;
 163 |         in port commandIn : SwitchControlPort;
 164 |     }
 165 | 
 166 |     part def LoadShedController {
 167 |         doc /* Monitors battery voltage and commands the payload switch channels off when the voltage falls below 6.4 V. */
 168 |         in port batteryStatusIn : StatusPort;
 169 |         out port switchCmdOut : SwitchControlPort;
 170 |         attribute undervoltageThreshold : ScalarValues::Real = 6.4; // V
 171 |     }
 172 | 
 173 |     part def HousekeepingTelemetry {
 174 |         doc /* Collects bus voltages, bus currents and battery temperature and returns them to the OBC when requested. */
 175 |         in port busStatusIn : StatusPort;
 176 |         in port batteryStatusIn : StatusPort;
 177 |         in port requestIn : CommandPort;
 178 |         out port telemetryOut : TelemetryPort;
 179 |     }
 180 | 
 181 |     // ------------------------------------------------------------
 182 |     // Part definitions: electronics assembly
 183 |     // ------------------------------------------------------------
 184 |     part def EpsBoardAssembly {
 185 |         doc /* Electronics assembly that groups the EPS boards. Carries the total mass budget for boards and battery, and the total ionising dose tolerance for the electronics. */
 186 |         attribute totalMassLimit : ScalarValues::Real = 350; // g
 187 |         attribute totalIonisingDoseTolerance : ScalarValues::Real = 10; // krad
 188 | 
 189 |         part mpptHarvester : MpptHarvester;
 190 |         part busRegulator : BusRegulator;
 191 |         part payloadSwitchArray : PayloadSwitchArray;
 192 |         part loadShedController : LoadShedController;
 193 |         part housekeepingTelemetry : HousekeepingTelemetry;
 194 |     }
 195 | 
 196 |     // ------------------------------------------------------------
 197 |     // Part definitions: EPS subsystem
 198 |     // ------------------------------------------------------------
 199 |     part def EpsSubsystem {
 200 |         doc /* Electrical power subsystem of the spacecraft. */
 201 | 
 202 |         part epsBoardAssembly : EpsBoardAssembly;
 203 |         part batteryPack : BatteryPack;
 204 |         part batteryHeater : BatteryHeater;
 205 | 
 206 |         // Internal connections
 207 |         connection batteryCharge connect epsBoardAssembly.mpptHarvester.batteryOut to batteryPack.chargeIn;
 208 |         connection batteryToRegulator connect batteryPack.powerOut to epsBoardAssembly.busRegulator.batteryIn;
 209 |         connection regulated5vToSwitch connect epsBoardAssembly.busRegulator.regulated5vOut to epsBoardAssembly.payloadSwitchArray.busIn;
 210 |         connection heaterPower connect epsBoardAssembly.busRegulator.batteryBusOut to batteryHeater.powerIn;
 211 |         connection heatToBattery connect batteryHeater.heatOut to batteryPack.heatIn;
 212 |         connection batteryStatusToLoadShed connect batteryPack.statusOut to epsBoardAssembly.loadShedController.batteryStatusIn;
 213 |         connection loadShedCommand connect epsBoardAssembly.loadShedController.switchCmdOut to epsBoardAssembly.payloadSwitchArray.commandIn;
 214 |         connection batteryStatusToTelemetry connect batteryPack.statusOut to epsBoardAssembly.housekeepingTelemetry.batteryStatusIn;
 215 |         connection busStatusToTelemetry connect epsBoardAssembly.busRegulator.statusOut to epsBoardAssembly.housekeepingTelemetry.busStatusIn;
 216 | 
 217 |         // Allocations (requirement satisfaction)
 218 |         satisfy eps010Mppt by epsBoardAssembly.mpptHarvester;
 219 |         satisfy eps020Storage by batteryPack;
 220 |         satisfy eps030BusRegulation by epsBoardAssembly.busRegulator;
 221 |         satisfy eps040ChannelSwitching by epsBoardAssembly.payloadSwitchArray;
 222 |         satisfy eps050Telemetry by epsBoardAssembly.housekeepingTelemetry;
 223 |         satisfy eps060LoadShed by epsBoardAssembly.loadShedController;
 224 |         satisfy eps070BatteryHeating by batteryHeater;
 225 |         satisfy eps080OrbitAveragePower by epsBoardAssembly.mpptHarvester;
 226 |         satisfy eps090MassBudget by epsBoardAssembly;
 227 |         satisfy eps090MassBudget by batteryPack;
 228 |         satisfy eps100LatchUpRecovery by epsBoardAssembly.busRegulator;
 229 |         satisfy eps110TotalIonisingDose by epsBoardAssembly;
 230 |         satisfy eps110TotalIonisingDose by batteryPack;
 231 |     }
 232 | 
 233 |     // ------------------------------------------------------------
 234 |     // External actors and system context
 235 |     // ------------------------------------------------------------
 236 |     part def SolarArrays {
 237 |         doc /* External body-mounted solar arrays supplying power to the harvester. */
 238 |         out port powerOut : SolarPowerPort;
 239 |     }
 240 | 
 241 |     part def Obc {
 242 |         doc /* External on-board computer that requests telemetry and may command payload switch channels. */
 243 |         out port requestOut : CommandPort;
 244 |         in port telemetryIn : TelemetryPort;
 245 |         out port switchCmdOut : SwitchControlPort;
 246 |     }
 247 | 
 248 |     part def Payloads {
 249 |         doc /* External payloads consuming power through the switched channels. */
 250 |         in port powerIn : PayloadPowerPort;
 251 |     }
 252 | 
 253 |     part def EpsContext {
 254 |         doc /* System context: EPS subsystem with its external actors. */
 255 |         part eps : EpsSubsystem;
 256 |         part solarArrays : SolarArrays;
 257 |         part obc : Obc;
 258 |         part payloads : Payloads;
 259 | 
 260 |         connection solarHarvest connect solarArrays.powerOut to eps.epsBoardAssembly.mpptHarvester.solarIn;
 261 |         connection payloadFeed connect eps.epsBoardAssembly.payloadSwitchArray.payloadOut to payloads.powerIn;
 262 |         connection obcSwitchCommand connect obc.switchCmdOut to eps.epsBoardAssembly.payloadSwitchArray.commandIn;
 263 |         interface telemetryRequest : ObcDataInterface connect obc.requestOut to eps.epsBoardAssembly.housekeepingTelemetry.requestIn;
 264 |         interface telemetryReport : ObcDataInterface connect eps.epsBoardAssembly.housekeepingTelemetry.telemetryOut to obc.telemetryIn;
 265 |     }
 266 | 
 267 |     // ------------------------------------------------------------
 268 |     // Verification cases
 269 |     // ------------------------------------------------------------
 270 |     verification verifyMpptTracking {
 271 |         doc /* Method: test. Sweep the solar array simulator I-V curve and confirm the harvester operates at maximum power point. */
 272 |         subject testedSystem : EpsSubsystem;
 273 |         objective {
 274 |             verify eps010Mppt;
 275 |         }
 276 |     }
 277 | 
 278 |     verification verifyEclipseStorage {
 279 |         doc /* Method: demonstration. Run a simulated eclipse discharge cycle on the battery pack and confirm energy supply to the bus. */
 280 |         subject testedSystem : EpsSubsystem;
 281 |         objective {
 282 |             verify eps020Storage;
 283 |         }
 284 |     }
 285 | 
 286 |     verification verifyBusRegulation {
 287 |         doc /* Method: test. Measure the 3.3 V and 5 V outputs across input range and load, and confirm the unregulated battery bus is present. */
 288 |         subject testedSystem : EpsSubsystem;
 289 |         objective {
 290 |             verify eps030BusRegulation;
 291 |         }
 292 |     }
 293 | 
 294 |     verification verifyChannelSwitching {
 295 |         doc /* Method: test. Switch each channel on and off individually and confirm current limiting at the set limit. */
 296 |         subject testedSystem : EpsSubsystem;
 297 |         objective {
 298 |             verify eps040ChannelSwitching;
 299 |         }
 300 |     }
 301 | 
 302 |     verification verifyHousekeepingReport {
 303 |         doc /* Method: test. Request telemetry from the OBC and compare the reported bus voltages, currents and battery temperature with reference measurements. */
 304 |         subject testedSystem : EpsSubsystem;
 305 |         objective {
 306 |             verify eps050Telemetry;
 307 |         }
 308 |     }
 309 | 
 310 |     verification verifyLoadShedding {
 311 |         doc /* Method: test. Lower the battery voltage in a test fixture and confirm non-essential loads switch off below 6.4 V. */
 312 |         subject testedSystem : EpsSubsystem;
 313 |         objective {
 314 |             verify eps060LoadShed;
 315 |         }
 316 |     }
 317 | 
 318 |     verification verifyBatteryHeating {
 319 |         doc /* Method: test. Cool the battery pack in a thermal chamber below 0 °C and confirm the heater activates. */
 320 |         subject testedSystem : EpsSubsystem;
 321 |         objective {
 322 |             verify eps070BatteryHeating;
 323 |         }
 324 |     }
 325 | 
 326 |     verification verifyOrbitAveragePower {
 327 |         doc /* Method: analysis. Compute end-of-life orbit-average power from array degradation and eclipse profile, and confirm at least 6 W. */
 328 |         subject testedSystem : EpsSubsystem;
 329 |         objective {
 330 |             verify eps080OrbitAveragePower;
 331 |         }
 332 |     }
 333 | 
 334 |     verification verifyMassBudget {
 335 |         doc /* Method: inspection. Weigh the EPS boards and battery pack and confirm the total does not exceed 350 g. */
 336 |         subject testedSystem : EpsSubsystem;
 337 |         objective {
 338 |             verify eps090MassBudget;
 339 |         }
 340 |     }
 341 | 
 342 |     verification verifyLatchUpRecovery {
 343 |         doc /* Method: test. Inject a latch-up event with a heavy-ion or pulsed-laser source and confirm automatic recovery. */
 344 |         subject testedSystem : EpsSubsystem;
 345 |         objective {
 346 |             verify eps100LatchUpRecovery;
 347 |         }
 348 |     }
 349 | 
 350 |     verification verifyTidTolerance {
 351 |         doc /* Method: test. Irradiate representative electronics and battery samples to 10 krad and confirm functional performance afterwards. */
 352 |         subject testedSystem : EpsSubsystem;
 353 |         objective {
 354 |             verify eps110TotalIonisingDose;
 355 |         }
 356 |     }
 357 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

