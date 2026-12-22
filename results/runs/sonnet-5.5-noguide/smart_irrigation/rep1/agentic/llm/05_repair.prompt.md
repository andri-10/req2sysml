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
[ERROR syntax] line 28:40: no viable alternative at input 'flow'
[ERROR semantic] line 28:40: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 28:40: A flow usage must be typed by flow definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartIrrigationSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------- Basic value types ----------
   7 |     attribute def DurationValue :> ScalarValues::Real;
   8 |     attribute def RainfallValue :> ScalarValues::Real;
   9 | 
  10 |     // ---------- Items ----------
  11 |     item def MoistureReading;
  12 |     item def ValveCommand;
  13 |     item def PumpCommand;
  14 |     item def FlowReading;
  15 |     item def WeatherForecast;
  16 |     item def ConfigurationSetting;
  17 |     item def WaterVolumeRecord;
  18 |     item def BurstPipeAlarm;
  19 |     item def DataQuery;
  20 |     item def HistoryData;
  21 |     item def DisplayContent;
  22 |     item def UserInput;
  23 | 
  24 |     // ---------- Port definitions ----------
  25 |     port def MoistureReportPort { out item moisture : MoistureReading; }
  26 |     port def ValveCommandPort { in item valveCommand : ValveCommand; }
  27 |     port def PumpCommandPort { in item pumpCommand : PumpCommand; }
  28 |     port def FlowReportPort { out item flow : FlowReading; }
  29 |     port def ForecastPort { out item forecast : WeatherForecast; }
  30 |     port def ConfigPort { out item setting : ConfigurationSetting; }
  31 |     port def RecordPort {
  32 |         out item moisture : MoistureReading;
  33 |         out item volume : WaterVolumeRecord;
  34 |     }
  35 |     port def AlarmPort { out item alarm : BurstPipeAlarm; }
  36 |     port def DataQueryPort {
  37 |         inout item query : DataQuery;
  38 |         inout item history : HistoryData;
  39 |     }
  40 |     port def UserInterfacePort {
  41 |         inout item content : DisplayContent;
  42 |         inout item input : UserInput;
  43 |     }
  44 | 
  45 |     // Conjugated usage helpers are used via ~ in part definitions.
  46 | 
  47 |     // ---------- Interface definitions ----------
  48 |     interface def MoistureReportInterface {
  49 |         end supplier : MoistureReportPort;
  50 |         end consumer : ~MoistureReportPort;
  51 |     }
  52 |     interface def ValveCommandInterface {
  53 |         end supplier : ~ValveCommandPort;
  54 |         end consumer : ValveCommandPort;
  55 |     }
  56 |     interface def PumpCommandInterface {
  57 |         end supplier : ~PumpCommandPort;
  58 |         end consumer : PumpCommandPort;
  59 |     }
  60 |     interface def FlowReportInterface {
  61 |         end supplier : FlowReportPort;
  62 |         end consumer : ~FlowReportPort;
  63 |     }
  64 |     interface def ForecastInterface {
  65 |         end supplier : ForecastPort;
  66 |         end consumer : ~ForecastPort;
  67 |     }
  68 |     interface def ConfigInterface {
  69 |         end supplier : ConfigPort;
  70 |         end consumer : ~ConfigPort;
  71 |     }
  72 |     interface def RecordInterface {
  73 |         end supplier : RecordPort;
  74 |         end consumer : ~RecordPort;
  75 |     }
  76 |     interface def AlarmInterface {
  77 |         end supplier : AlarmPort;
  78 |         end consumer : ~AlarmPort;
  79 |     }
  80 |     interface def DataQueryInterface {
  81 |         end requester : DataQueryPort;
  82 |         end provider : ~DataQueryPort;
  83 |     }
  84 |     interface def UserInterface {
  85 |         end user : UserInterfacePort;
  86 |         end device : ~UserInterfacePort;
  87 |     }
  88 | 
  89 |     // ---------- Part definitions ----------
  90 |     part def SoilMoistureSensorNode {
  91 |         attribute batteryLife : DurationValue;   // years
  92 |         port moistureOut : MoistureReportPort;
  93 |     }
  94 | 
  95 |     part def ZoneValve {
  96 |         port cmdIn : ValveCommandPort;
  97 |     }
  98 | 
  99 |     part def Pump {
 100 |         port cmdIn : PumpCommandPort;
 101 |     }
 102 | 
 103 |     part def FlowMeter {
 104 |         port flowOut : FlowReportPort;
 105 |     }
 106 | 
 107 |     part def IrrigationController {
 108 |         attribute moistureThreshold : ScalarValues::Real;
 109 |         attribute rainSkipThreshold : RainfallValue;  // mm
 110 |         attribute forecastHorizon : DurationValue;    // hours
 111 |         port moistureIn : ~MoistureReportPort;
 112 |         port flowIn : ~FlowReportPort;
 113 |         port forecastIn : ~ForecastPort;
 114 |         port configIn : ~ConfigPort;
 115 |         port valveCmdOut : ~ValveCommandPort;
 116 |         port pumpCmdOut : ~PumpCommandPort;
 117 |         port recordOut : RecordPort;
 118 |         port alarmOut : AlarmPort;
 119 |     }
 120 | 
 121 |     part def IrrigationDataStore {
 122 |         attribute volumeAggregationPeriod : DurationValue;  // days
 123 |         port recordIn : ~RecordPort;
 124 |         port queryPort : DataQueryPort;
 125 |     }
 126 | 
 127 |     part def WebDashboard {
 128 |         port dataPort : DataQueryPort;
 129 |         port alarmIn : ~AlarmPort;
 130 |         port configOut : ConfigPort;
 131 |         port uiPort : UserInterfacePort;
 132 |     }
 133 | 
 134 |     part def WeatherForecastService {
 135 |         port forecastOut : ForecastPort;
 136 |     }
 137 | 
 138 |     part def Farmer {
 139 |         port uiPort : ~UserInterfacePort;
 140 |     }
 141 | 
 142 |     // ---------- Requirements ----------
 143 |     requirement def IrrigationRequirement;
 144 | 
 145 |     requirement <'R-001'> measureSoilMoisture : IrrigationRequirement {
 146 |         doc /* The system shall measure the soil moisture in each zone. */
 147 |     }
 148 | 
 149 |     requirement <'R-002'> openValveBelowThreshold : IrrigationRequirement {
 150 |         doc /* The system shall open the valve of a zone when its soil moisture falls below the configured threshold. */
 151 |     }
 152 | 
 153 |     requirement <'R-003'> skipIrrigationOnRain : IrrigationRequirement {
 154 |         doc /* The system shall skip scheduled irrigation if the weather forecast predicts more than 5 mm of rain in the next 24 hours. */
 155 |         attribute predictedRainfall : RainfallValue;   // mm
 156 |         attribute forecastHorizon : DurationValue;     // hours
 157 |         require constraint rainOverLimit { predictedRainfall > 5 }
 158 |         require constraint horizon24h { forecastHorizon == 24 }
 159 |     }
 160 | 
 161 |     requirement <'R-004'> pumpOnlyWithOpenValve : IrrigationRequirement {
 162 |         doc /* The pump shall only run while at least one zone valve is open. */
 163 |     }
 164 | 
 165 |     requirement <'R-005'> recordWaterVolume : IrrigationRequirement {
 166 |         doc /* The system shall record the water volume used per zone and per day. */
 167 |     }
 168 | 
 169 |     requirement <'R-006'> dashboardView : IrrigationRequirement {
 170 |         doc /* The farmer shall be able to view moisture levels and water consumption on a web dashboard. */
 171 |     }
 172 | 
 173 |     requirement <'R-007'> burstPipeResponse : IrrigationRequirement {
 174 |         doc /* The system shall stop the pump and raise an alarm if the measured flow indicates a burst pipe. */
 175 |     }
 176 | 
 177 |     requirement <'R-008'> sensorBatteryLife : IrrigationRequirement {
 178 |         doc /* Sensor nodes shall operate for at least two years on one battery set. */
 179 |         attribute batteryLife : DurationValue;   // years
 180 |         require constraint minBatteryLife { batteryLife >= 2 }
 181 |     }
 182 | 
 183 |     requirement <'R-009'> dashboardUsability : IrrigationRequirement {
 184 |         doc /* The dashboard should be simple enough for farmers with little computer experience. */
 185 |     }
 186 | 
 187 |     // ---------- System ----------
 188 |     part smartIrrigationSystem : SmartIrrigationSystem;
 189 | 
 190 |     part def SmartIrrigationSystem {
 191 |         part sensorNode : SoilMoistureSensorNode[1..*] {
 192 |             attribute :>> batteryLife = 2;   // years
 193 |         }
 194 |         part zoneValve : ZoneValve[1..*];
 195 |         part pump : Pump;
 196 |         part flowMeter : FlowMeter[1..*];
 197 |         part controller : IrrigationController {
 198 |             attribute :>> rainSkipThreshold = 5;   // mm
 199 |             attribute :>> forecastHorizon = 24;    // hours
 200 |         }
 201 |         part dataStore : IrrigationDataStore {
 202 |             attribute :>> volumeAggregationPeriod = 1;   // day
 203 |         }
 204 |         part dashboard : WebDashboard;
 205 |         part weatherService : WeatherForecastService;   // external
 206 |         part farmer : Farmer;                           // external
 207 | 
 208 |         // ---------- Connections ----------
 209 |         interface moistureLink : MoistureReportInterface
 210 |             connect supplier ::> sensorNode.moistureOut to consumer ::> controller.moistureIn;
 211 |         interface valveCmdLink : ValveCommandInterface
 212 |             connect supplier ::> controller.valveCmdOut to consumer ::> zoneValve.cmdIn;
 213 |         interface pumpCmdLink : PumpCommandInterface
 214 |             connect supplier ::> controller.pumpCmdOut to consumer ::> pump.cmdIn;
 215 |         interface flowLink : FlowReportInterface
 216 |             connect supplier ::> flowMeter.flowOut to consumer ::> controller.flowIn;
 217 |         interface forecastLink : ForecastInterface
 218 |             connect supplier ::> weatherService.forecastOut to consumer ::> controller.forecastIn;
 219 |         interface configLink : ConfigInterface
 220 |             connect supplier ::> dashboard.configOut to consumer ::> controller.configIn;
 221 |         interface recordLink : RecordInterface
 222 |             connect supplier ::> controller.recordOut to consumer ::> dataStore.recordIn;
 223 |         interface alarmLink : AlarmInterface
 224 |             connect supplier ::> controller.alarmOut to consumer ::> dashboard.alarmIn;
 225 |         interface dataQueryLink : DataQueryInterface
 226 |             connect requester ::> dashboard.dataPort to provider ::> dataStore.queryPort;
 227 |         interface farmerUiLink : UserInterface
 228 |             connect user ::> farmer.uiPort to device ::> dashboard.uiPort;
 229 | 
 230 |         // ---------- Allocations (satisfy) ----------
 231 |         satisfy measureSoilMoisture by sensorNode;
 232 |         satisfy openValveBelowThreshold by controller;
 233 |         satisfy skipIrrigationOnRain by controller;
 234 |         satisfy pumpOnlyWithOpenValve by controller;
 235 |         satisfy recordWaterVolume by dataStore;
 236 |         satisfy dashboardView by dashboard;
 237 |         satisfy burstPipeResponse by controller;
 238 |         satisfy sensorBatteryLife by sensorNode;
 239 |         satisfy dashboardUsability by dashboard;
 240 |     }
 241 | 
 242 |     // ---------- Verification cases ----------
 243 |     verification def VerificationCase {
 244 |         subject systemUnderTest : SmartIrrigationSystem;
 245 |     }
 246 | 
 247 |     verification verifyMoistureMeasurement : VerificationCase {
 248 |         doc /* Test: place a sensor node in soil of known moisture and check that the reported value matches a reference within the sensor tolerance. */
 249 |         subject systemUnderTest : SmartIrrigationSystem;
 250 |         objective { verify measureSoilMoisture; }
 251 |     }
 252 | 
 253 |     verification verifyThresholdValveOpening : VerificationCase {
 254 |         doc /* Test: simulate moisture dropping below the threshold in one zone and check that only that zone's valve opens. */
 255 |         subject systemUnderTest : SmartIrrigationSystem;
 256 |         objective { verify openValveBelowThreshold; }
 257 |     }
 258 | 
 259 |     verification verifyRainSkip : VerificationCase {
 260 |         doc /* Test: inject forecasts of 4.9 mm, 5 mm and 5.1 mm over 24 hours and check that scheduled irrigation is skipped only above 5 mm. */
 261 |         subject systemUnderTest : SmartIrrigationSystem;
 262 |         objective { verify skipIrrigationOnRain; }
 263 |     }
 264 | 
 265 |     verification verifyPumpInterlock : VerificationCase {
 266 |         doc /* Test: check that the pump runs only while at least one valve is open, and stops when the last valve closes. */
 267 |         subject systemUnderTest : SmartIrrigationSystem;
 268 |         objective { verify pumpOnlyWithOpenValve; }
 269 |     }
 270 | 
 271 |     verification verifyWaterVolumeRecording : VerificationCase {
 272 |         doc /* Test: run a known flow in each zone over a day and compare the recorded per-zone daily volume with the reference. */
 273 |         subject systemUnderTest : SmartIrrigationSystem;
 274 |         objective { verify recordWaterVolume; }
 275 |     }
 276 | 
 277 |     verification verifyDashboardContent : VerificationCase {
 278 |         doc /* Demonstration: show moisture levels and water consumption per zone on the web dashboard. */
 279 |         subject systemUnderTest : SmartIrrigationSystem;
 280 |         objective { verify dashboardView; }
 281 |     }
 282 | 
 283 |     verification verifyBurstPipeResponse : VerificationCase {
 284 |         doc /* Test: inject a flow profile that indicates a burst and check that the pump stops and the alarm is raised. */
 285 |         subject systemUnderTest : SmartIrrigationSystem;
 286 |         objective { verify burstPipeResponse; }
 287 |     }
 288 | 
 289 |     verification verifyBatteryLife : VerificationCase {
 290 |         doc /* Analysis: compute the energy budget from duty cycle and measured current draw, and show that battery life is at least two years. */
 291 |         subject systemUnderTest : SmartIrrigationSystem;
 292 |         objective { verify sensorBatteryLife; }
 293 |     }
 294 | 
 295 |     verification verifyDashboardUsability : VerificationCase {
 296 |         doc /* Demonstration: have representative farmers with little computer experience complete the core tasks and record success rate and feedback. */
 297 |         subject systemUnderTest : SmartIrrigationSystem;
 298 |         objective { verify dashboardUsability; }
 299 |     }
 300 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

