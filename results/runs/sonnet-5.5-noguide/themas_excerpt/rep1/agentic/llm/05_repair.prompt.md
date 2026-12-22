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
[ERROR syntax] line 41:35: no viable alternative at input 'event'
[ERROR syntax] line 327:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 5:40: Couldn't resolve reference to Classifier 'Real'.
[ERROR unresolved_reference] line 6:29: Couldn't resolve reference to Classifier 'Integer'.
[ERROR unresolved_reference] line 10:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 14:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 18:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 22:28: Couldn't resolve reference to Type 'Boolean'.
[ERROR unresolved_reference] line 25:28: Couldn't resolve reference to Type 'Boolean'.
[ERROR unresolved_reference] line 75:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 109:32: Couldn't resolve reference to Type 'Integer'.
[ERROR semantic] line 10:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 14:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 18:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 22:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 25:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 75:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 109:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ThemasModel {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------- Basic value types ----------
   5 |     attribute def DegreesFahrenheit :> Real;
   6 |     attribute def Months :> Integer;
   7 | 
   8 |     // ---------- Items exchanged ----------
   9 |     item def TemperatureReading {
  10 |         attribute thermostatId : String;
  11 |         attribute temperature : DegreesFahrenheit;
  12 |     }
  13 |     item def ValidatedReading {
  14 |         attribute thermostatId : String;
  15 |         attribute temperature : DegreesFahrenheit;
  16 |     }
  17 |     item def SettingChange {
  18 |         attribute thermostatId : String;
  19 |         attribute newSetting : DegreesFahrenheit;
  20 |     }
  21 |     item def UnitRequest {
  22 |         attribute unitOn : Boolean;
  23 |     }
  24 |     item def UnitCommand {
  25 |         attribute unitOn : Boolean;
  26 |     }
  27 |     item def ThemasEvent;
  28 |     item def HistoryRecord;
  29 |     item def HistoryQuery;
  30 |     item def HistoryData;
  31 |     item def ReportRequest;
  32 |     item def ReportDocument;
  33 |     item def AlarmNotice;
  34 | 
  35 |     // ---------- Port definitions ----------
  36 |     port def ReadingPort { out item reading : TemperatureReading; }
  37 |     port def ValidatedReadingPort { out item validated : ValidatedReading; }
  38 |     port def SettingPort { out item setting : SettingChange; }
  39 |     port def UnitRequestPort { out item request : UnitRequest; }
  40 |     port def UnitCommandPort { out item command : UnitCommand; }
  41 |     port def EventPort { out item event : ThemasEvent; }
  42 |     port def RecordPort { out item record : HistoryRecord; }
  43 |     port def AlarmNoticePort { out item notice : AlarmNotice; }
  44 |     port def HistoryQueryPort {
  45 |         out item query : HistoryQuery;
  46 |         in item data : HistoryData;
  47 |     }
  48 |     port def ReportRequestPort {
  49 |         out item request : ReportRequest;
  50 |         in item document : ReportDocument;
  51 |     }
  52 |     port def SupervisorDialogPort {
  53 |         inout item settingChange : SettingChange;
  54 |         inout item reportRequest : ReportRequest;
  55 |         inout item reportDocument : ReportDocument;
  56 |         inout item alarmNotice : AlarmNotice;
  57 |     }
  58 | 
  59 |     // ---------- Interface definitions ----------
  60 |     interface def ReadingInterface { end supplier : ReadingPort; end consumer : ~ReadingPort; }
  61 |     interface def ValidatedReadingInterface { end supplier : ValidatedReadingPort; end consumer : ~ValidatedReadingPort; }
  62 |     interface def SettingInterface { end supplier : SettingPort; end consumer : ~SettingPort; }
  63 |     interface def UnitRequestInterface { end supplier : UnitRequestPort; end consumer : ~UnitRequestPort; }
  64 |     interface def UnitCommandInterface { end supplier : UnitCommandPort; end consumer : ~UnitCommandPort; }
  65 |     interface def EventInterface { end supplier : EventPort; end consumer : ~EventPort; }
  66 |     interface def RecordInterface { end supplier : RecordPort; end consumer : ~RecordPort; }
  67 |     interface def AlarmNoticeInterface { end supplier : AlarmNoticePort; end consumer : ~AlarmNoticePort; }
  68 |     interface def HistoryQueryInterface { end supplier : HistoryQueryPort; end consumer : ~HistoryQueryPort; }
  69 |     interface def ReportRequestInterface { end supplier : ReportRequestPort; end consumer : ~ReportRequestPort; }
  70 |     interface def SupervisorDialogInterface { end supplier : SupervisorDialogPort; end consumer : ~SupervisorDialogPort; }
  71 | 
  72 |     // ---------- External part definitions ----------
  73 |     part def Thermostat {
  74 |         doc /* External thermostat device that reports a temperature and holds a temperature setting. */
  75 |         attribute thermostatId : String;
  76 |         attribute currentSetting : DegreesFahrenheit;
  77 |         port readingOut : ReadingPort;
  78 |     }
  79 |     part def HeatingCoolingUnit {
  80 |         doc /* External heating or cooling unit switched on or off by THEMAS. */
  81 |         port commandIn : ~UnitCommandPort;
  82 |     }
  83 |     part def Supervisor {
  84 |         doc /* Human supervisor who changes settings and requests reports. */
  85 |         port consoleInOut : SupervisorDialogPort;
  86 |     }
  87 | 
  88 |     // ---------- Internal part definitions ----------
  89 |     part def ThermostatMonitor {
  90 |         doc /* Receives readings, associates each with the thermostat's unique identifier, checks valid range, maximum deviation and overtemperature limits, and forwards only valid readings. */
  91 |         attribute maxReportedDeviation : DegreesFahrenheit = 3;
  92 |         attribute validRangeMin : DegreesFahrenheit;
  93 |         attribute validRangeMax : DegreesFahrenheit;
  94 |         attribute overtemperatureLimit : DegreesFahrenheit;
  95 |         port readingIn : ~ReadingPort;
  96 |         port validatedOut : ValidatedReadingPort;
  97 |         port alarmTriggerOut : EventPort;
  98 |     }
  99 |     part def TemperatureController {
 100 |         doc /* Holds thermostat settings, applies setting changes, decides when to request unit activation, and runs the initialization sequence. */
 101 |         attribute activationDelta : DegreesFahrenheit;
 102 |         port validatedIn : ~ValidatedReadingPort;
 103 |         port settingIn : ~SettingPort;
 104 |         port unitRequestOut : UnitRequestPort;
 105 |         port alarmTriggerOut : EventPort;
 106 |     }
 107 |     part def UnitPowerLimiter {
 108 |         doc /* Switches units on or off, enforces the maximum number of units on at once, denies excess requests, and turns all units off on initialization. */
 109 |         attribute maxUnitsOn : Integer;
 110 |         port unitRequestIn : ~UnitRequestPort;
 111 |         port commandOut : UnitCommandPort;
 112 |         port denialOut : EventPort;
 113 |     }
 114 |     part def AlarmEventManager {
 115 |         doc /* Generates events and alarm conditions from triggers, notifies the console, and passes events to the history log. */
 116 |         port eventIn : ~EventPort;
 117 |         port recordOut : RecordPort;
 118 |         port alarmNoticeOut : AlarmNoticePort;
 119 |     }
 120 |     part def HistoryLog {
 121 |         doc /* Persistent store of events and operational data, retained for at least twelve months. */
 122 |         attribute retentionPeriodMonths : Months = 12;
 123 |         port recordIn : ~RecordPort;
 124 |         port queryIn : ~HistoryQueryPort;
 125 |     }
 126 |     part def ReportGenerator {
 127 |         doc /* Produces the twelve-month operational history report or the statistical summary for a selected month. */
 128 |         port requestIn : ~ReportRequestPort;
 129 |         port historyQueryOut : HistoryQueryPort;
 130 |     }
 131 |     part def SupervisorConsole {
 132 |         doc /* Supervisor interface for changing thermostat settings, selecting reports and receiving alarm notices. */
 133 |         port supervisorDialog : ~SupervisorDialogPort;
 134 |         port settingOut : SettingPort;
 135 |         port reportOut : ReportRequestPort;
 136 |         port alarmNoticeIn : ~AlarmNoticePort;
 137 |     }
 138 | 
 139 |     // ---------- System ----------
 140 |     part def ThemasSystem {
 141 |         doc /* THEMAS thermostat-driven heating and cooling management system hosted on Windows NT. */
 142 |         part thermostatMonitor : ThermostatMonitor;
 143 |         part temperatureController : TemperatureController;
 144 |         part unitPowerLimiter : UnitPowerLimiter;
 145 |         part alarmEventManager : AlarmEventManager;
 146 |         part historyLog : HistoryLog;
 147 |         part reportGenerator : ReportGenerator;
 148 |         part supervisorConsole : SupervisorConsole;
 149 | 
 150 |         interface monitorToController : ValidatedReadingInterface
 151 |             connect supplier ::> thermostatMonitor.validatedOut to consumer ::> temperatureController.validatedIn;
 152 |         interface monitorToAlarm : EventInterface
 153 |             connect supplier ::> thermostatMonitor.alarmTriggerOut to consumer ::> alarmEventManager.eventIn;
 154 |         interface controllerToAlarm : EventInterface
 155 |             connect supplier ::> temperatureController.alarmTriggerOut to consumer ::> alarmEventManager.eventIn;
 156 |         interface controllerToLimiter : UnitRequestInterface
 157 |             connect supplier ::> temperatureController.unitRequestOut to consumer ::> unitPowerLimiter.unitRequestIn;
 158 |         interface limiterToAlarm : EventInterface
 159 |             connect supplier ::> unitPowerLimiter.denialOut to consumer ::> alarmEventManager.eventIn;
 160 |         interface alarmToHistory : RecordInterface
 161 |             connect supplier ::> alarmEventManager.recordOut to consumer ::> historyLog.recordIn;
 162 |         interface alarmToConsole : AlarmNoticeInterface
 163 |             connect supplier ::> alarmEventManager.alarmNoticeOut to consumer ::> supervisorConsole.alarmNoticeIn;
 164 |         interface consoleToController : SettingInterface
 165 |             connect supplier ::> supervisorConsole.settingOut to consumer ::> temperatureController.settingIn;
 166 |         interface consoleToReports : ReportRequestInterface
 167 |             connect supplier ::> supervisorConsole.reportOut to consumer ::> reportGenerator.requestIn;
 168 |         interface reportsToHistory : HistoryQueryInterface
 169 |             connect supplier ::> reportGenerator.historyQueryOut to consumer ::> historyLog.queryIn;
 170 |     }
 171 | 
 172 |     // ---------- Context (system plus external actors) ----------
 173 |     part def ThemasContext {
 174 |         part thermostat : Thermostat[1..*];
 175 |         part heatingCoolingUnit : HeatingCoolingUnit[1..*];
 176 |         part supervisor : Supervisor;
 177 |         part themasSystem : ThemasSystem;
 178 | 
 179 |         interface thermostatToMonitor : ReadingInterface
 180 |             connect supplier ::> thermostat.readingOut to consumer ::> themasSystem.thermostatMonitor.readingIn;
 181 |         interface limiterToUnits : UnitCommandInterface
 182 |             connect supplier ::> themasSystem.unitPowerLimiter.commandOut to consumer ::> heatingCoolingUnit.commandIn;
 183 |         interface supervisorToConsole : SupervisorDialogInterface
 184 |             connect supplier ::> supervisor.consoleInOut to consumer ::> themasSystem.supervisorConsole.supervisorDialog;
 185 |     }
 186 | 
 187 |     part themasContext : ThemasContext;
 188 | 
 189 |     // ---------- Requirements ----------
 190 |     requirement <'R-001'> windowsNtPortability {
 191 |         doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
 192 |     }
 193 |     requirement <'R-002'> controlUnits {
 194 |         doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
 195 |     }
 196 |     requirement <'R-003'> uniqueThermostatId {
 197 |         doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
 198 |     }
 199 |     requirement <'R-004'> maxUnitsOnLimit {
 200 |         doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
 201 |     }
 202 |     requirement <'R-005'> maxReportedDeviationReq {
 203 |         doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
 204 |         subject monitor : ThermostatMonitor;
 205 |         require constraint { monitor.maxReportedDeviation <= 3 }
 206 |     }
 207 |     requirement <'R-006'> initializationSequence {
 208 |         doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
 209 |     }
 210 |     requirement <'R-007'> validRangeResponse {
 211 |         doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
 212 |     }
 213 |     requirement <'R-008'> overtemperatureDetection {
 214 |         doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
 215 |     }
 216 |     requirement <'R-009'> activateUnit {
 217 |         doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
 218 |     }
 219 |     requirement <'R-010'> deniedRequestEvent {
 220 |         doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
 221 |     }
 222 |     requirement <'R-011'> alarmCondition {
 223 |         doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
 224 |     }
 225 |     requirement <'R-012'> changeSetting {
 226 |         doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
 227 |     }
 228 |     requirement <'R-013'> supervisorReports {
 229 |         doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
 230 |         subject log : HistoryLog;
 231 |         require constraint { log.retentionPeriodMonths >= 12 }
 232 |     }
 233 | 
 234 |     // ---------- Satisfy (allocations) ----------
 235 |     satisfy windowsNtPortability by themasContext.themasSystem.thermostatMonitor;
 236 |     satisfy windowsNtPortability by themasContext.themasSystem.temperatureController;
 237 |     satisfy windowsNtPortability by themasContext.themasSystem.unitPowerLimiter;
 238 |     satisfy windowsNtPortability by themasContext.themasSystem.alarmEventManager;
 239 |     satisfy windowsNtPortability by themasContext.themasSystem.historyLog;
 240 |     satisfy windowsNtPortability by themasContext.themasSystem.reportGenerator;
 241 |     satisfy windowsNtPortability by themasContext.themasSystem.supervisorConsole;
 242 | 
 243 |     satisfy controlUnits by themasContext.themasSystem.temperatureController;
 244 |     satisfy controlUnits by themasContext.themasSystem.unitPowerLimiter;
 245 | 
 246 |     satisfy uniqueThermostatId by themasContext.themasSystem.thermostatMonitor;
 247 | 
 248 |     satisfy maxUnitsOnLimit by themasContext.themasSystem.unitPowerLimiter;
 249 | 
 250 |     satisfy maxReportedDeviationReq by themasContext.themasSystem.thermostatMonitor;
 251 | 
 252 |     satisfy initializationSequence by themasContext.themasSystem.temperatureController;
 253 |     satisfy initializationSequence by themasContext.themasSystem.unitPowerLimiter;
 254 | 
 255 |     satisfy validRangeResponse by themasContext.themasSystem.thermostatMonitor;
 256 | 
 257 |     satisfy overtemperatureDetection by themasContext.themasSystem.thermostatMonitor;
 258 |     satisfy overtemperatureDetection by themasContext.themasSystem.temperatureController;
 259 | 
 260 |     satisfy activateUnit by themasContext.themasSystem.temperatureController;
 261 | 
 262 |     satisfy deniedRequestEvent by themasContext.themasSystem.unitPowerLimiter;
 263 |     satisfy deniedRequestEvent by themasContext.themasSystem.alarmEventManager;
 264 |     satisfy deniedRequestEvent by themasContext.themasSystem.historyLog;
 265 | 
 266 |     satisfy alarmCondition by themasContext.themasSystem.alarmEventManager;
 267 | 
 268 |     satisfy changeSetting by themasContext.themasSystem.supervisorConsole;
 269 |     satisfy changeSetting by themasContext.themasSystem.temperatureController;
 270 | 
 271 |     satisfy supervisorReports by themasContext.themasSystem.supervisorConsole;
 272 |     satisfy supervisorReports by themasContext.themasSystem.reportGenerator;
 273 |     satisfy supervisorReports by themasContext.themasSystem.historyLog;
 274 | 
 275 |     // ---------- Verification cases ----------
 276 |     verification def VerifyPlatformPortability {
 277 |         doc /* Method: demonstration. Install and run the system on Windows NT and exercise the main functions. */
 278 |         subject sut : ThemasSystem;
 279 |         objective { verify windowsNtPortability; }
 280 |     }
 281 |     verification def VerifyUnitControlAndInit {
 282 |         doc /* Method: test. Simulate thermostats and units. Check that activation occurs at the pre-defined deviation, and that initialization turns all units off before re-evaluating the thermostats. */
 283 |         subject sut : ThemasSystem;
 284 |         objective {
 285 |             verify controlUnits;
 286 |             verify initializationSequence;
 287 |             verify activateUnit;
 288 |         }
 289 |     }
 290 |     verification def VerifyThermostatIdentity {
 291 |         doc /* Method: inspection. Inspect the configuration and data model to confirm unique thermostat identifiers. */
 292 |         subject sut : ThemasSystem;
 293 |         objective { verify uniqueThermostatId; }
 294 |     }
 295 |     verification def VerifyMaxUnitsOn {
 296 |         doc /* Method: test. Request more units than the maximum. Verify that excess requests are denied and that a denial event is generated and recorded. */
 297 |         subject sut : ThemasSystem;
 298 |         objective {
 299 |             verify maxUnitsOnLimit;
 300 |             verify deniedRequestEvent;
 301 |         }
 302 |     }
 303 |     verification def VerifyReportedDeviation {
 304 |         doc /* Method: analysis. Analyse the reported temperature against a reference to confirm the deviation is no more than 3 degrees Fahrenheit. */
 305 |         subject sut : ThemasSystem;
 306 |         objective { verify maxReportedDeviationReq; }
 307 |     }
 308 |     verification def VerifyRangeAndLimits {
 309 |         doc /* Method: test. Inject valid, invalid and overtemperature readings and setting changes. Verify that only valid readings are acted on and that alarms are raised for invalid or over-limit values. */
 310 |         subject sut : ThemasSystem;
 311 |         objective {
 312 |             verify validRangeResponse;
 313 |             verify overtemperatureDetection;
 314 |             verify alarmCondition;
 315 |         }
 316 |     }
 317 |     verification def VerifySettingChange {
 318 |         doc /* Method: demonstration. Supervisor changes the setting of any thermostat and the new setting takes effect. */
 319 |         subject sut : ThemasSystem;
 320 |         objective { verify changeSetting; }
 321 |     }
 322 |     verification def VerifyReports {
 323 |         doc /* Method: test. Generate the twelve-month history report and the statistical summary for a selected month from seeded history data. */
 324 |         subject sut : ThemasSystem;
 325 |         objective { verify supervisorReports; }
 326 |     }
 327 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

