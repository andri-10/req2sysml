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
[ERROR syntax] line 41:9: no viable alternative at input 'event'
[ERROR syntax] line 100:9: mismatched input 'require' expecting '}'
[ERROR syntax] line 211:13: no viable alternative at input 'subject'
[ERROR syntax] line 211:27: no viable alternative at input '.'
[ERROR syntax] line 212:13: mismatched input 'objective' expecting '}'
[ERROR syntax] line 212:63: missing EOF at '}'
[ERROR unresolved_reference] line 5:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 6:33: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 9:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 10:29: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 13:34: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 14:32: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 96:34: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 97:35: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 98:35: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 100:45: Couldn't resolve reference to Element 'maxDeviation'.
[ERROR unresolved_reference] line 104:29: Couldn't resolve reference to Type 'ReadingPort'.
[ERROR unresolved_reference] line 105:29: Couldn't resolve reference to Type 'SettingPort'.
[ERROR unresolved_reference] line 106:30: Couldn't resolve reference to Type 'DemandPort'.
[ERROR unresolved_reference] line 107:29: Couldn't resolve reference to Type 'AlarmPort'.
[ERROR unresolved_reference] line 109:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 110:38: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 114:28: Couldn't resolve reference to Type 'DemandPort'.
[ERROR unresolved_reference] line 115:31: Couldn't resolve reference to Type 'CommandPort'.
[ERROR unresolved_reference] line 116:29: Couldn't resolve reference to Type 'EventPort'.
[ERROR unresolved_reference] line 118:40: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 122:27: Couldn't resolve reference to Type 'EventPort'.
[ERROR unresolved_reference] line 123:31: Couldn't resolve reference to Type 'EventPort'.
[ERROR unresolved_reference] line 125:37: Couldn't resolve reference to Type 'Integer'.
[ERROR unresolved_reference] line 129:31: Couldn't resolve reference to Type 'ReportPort'.
[ERROR unresolved_reference] line 130:29: Couldn't resolve reference to Type 'EventPort'.
[ERROR unresolved_reference] line 131:30: Couldn't resolve reference to Type 'ReportPort'.
[ERROR unresolved_reference] line 135:35: Couldn't resolve reference to Type 'SettingPort'.
[ERROR unresolved_reference] line 136:33: Couldn't resolve reference to Type 'ReportPort'.
[ERROR unresolved_reference] line 137:27: Couldn't resolve reference to Type 'AlarmPort'.
[ERROR unresolved_reference] line 138:28: Couldn't resolve reference to Type 'ReportPort'.
[ERROR unresolved_reference] line 143:43: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 145:34: Couldn't resolve reference to Type 'ThermostatManager'.
[ERROR unresolved_reference] line 152:35: Couldn't resolve reference to Feature 'readingOut'.
[ERROR unresolved_reference] line 153:35: Couldn't resolve reference to Feature 'settingOut'.
... and 105 more errors

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ThemasModel {
   2 | 
   3 |     // ---------------- Items ----------------
   4 |     item def TemperatureReading {
   5 |         attribute thermostatId : String;
   6 |         attribute temperature : Real;     // degF
   7 |     }
   8 |     item def ThermostatSetting {
   9 |         attribute thermostatId : String;
  10 |         attribute setting : Real;         // degF
  11 |     }
  12 |     item def SetpointCommand {
  13 |         attribute thermostatId : String;
  14 |         attribute newSetting : Real;      // degF
  15 |     }
  16 |     item def HeatingCoolingDemand;
  17 |     item def UnitCommand;
  18 |     item def AlarmCondition;
  19 |     item def SystemEvent;
  20 |     item def ReportRequest;
  21 |     item def Report;
  22 | 
  23 |     // ---------------- Port definitions ----------------
  24 |     port def ReadingPort {
  25 |         item reading : TemperatureReading;
  26 |     }
  27 |     port def SettingPort {
  28 |         item setting : ThermostatSetting;
  29 |         item setpointCommand : SetpointCommand;
  30 |     }
  31 |     port def DemandPort {
  32 |         item demand : HeatingCoolingDemand;
  33 |     }
  34 |     port def AlarmPort {
  35 |         item alarm : AlarmCondition;
  36 |     }
  37 |     port def CommandPort {
  38 |         item command : UnitCommand;
  39 |     }
  40 |     port def EventPort {
  41 |         item event : SystemEvent;
  42 |     }
  43 |     port def ReportPort {
  44 |         item reportRequest : ReportRequest;
  45 |         item report : Report;
  46 |     }
  47 | 
  48 |     // ---------------- Requirements ----------------
  49 |     requirement <'R-001'> platformRequirement {
  50 |         doc /* The THEMAS system shall be designed to run on the Microsoft Windows NT operating system. */
  51 |     }
  52 |     requirement <'R-002'> heatingCoolingControlRequirement {
  53 |         doc /* The THEMAS system shall control the heating and cooling units that are defined as part of the THEMAS system. */
  54 |     }
  55 |     requirement <'R-003'> uniqueThermostatIdRequirement {
  56 |         doc /* Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system. */
  57 |     }
  58 |     requirement <'R-004'> concurrentUnitLimitRequirement {
  59 |         doc /* There shall be a maximum number of heating or cooling units that can be on at any given time. */
  60 |     }
  61 |     requirement <'R-005'> deviationLimitRequirement {
  62 |         doc /* The THEMAS system shall ensure the temperature reported by a given thermostat shall not exceed a maximum deviation value of 3 degrees Fahrenheit. */
  63 |     }
  64 |     requirement <'R-006'> initializationRequirement {
  65 |         doc /* When the THEMAS system is initialized, it shall first turn off all the heating and cooling units. Then, it shall check all the thermostats and determine if any thermostat's settings require a heating or cooling unit to be turned on back on. */
  66 |     }
  67 |     requirement <'R-007'> validRangeRequirement {
  68 |         doc /* The THEMAS system shall only respond to temperatures from the thermostats that are within the specified valid range. */
  69 |     }
  70 |     requirement <'R-008'> overtemperatureRequirement {
  71 |         doc /* The THEMAS system shall determine when a reported temperature or a changed temperature setting exceeds the limits set by the overtemperature values. */
  72 |     }
  73 |     requirement <'R-009'> activationRequirement {
  74 |         doc /* When the current temperature value exceeds the current temperature setting by a pre-defined amount, the THEMAS system shall activate the appropriate heating or cooling unit. */
  75 |     }
  76 |     requirement <'R-010'> deniedRequestEventRequirement {
  77 |         doc /* When a request for a heating unit or cooling to be turned is denied, an event shall be generated and the THEMAS system shall record that event. */
  78 |     }
  79 |     requirement <'R-011'> alarmRequirement {
  80 |         doc /* There are two events that shall result in an alarm condition: 1) an invalid temperature value is reported from a thermostat, or 2) the reported temperature has exceeded the defined limits. */
  81 |     }
  82 |     requirement <'R-012'> setpointChangeRequirement {
  83 |         doc /* The THEMAS system shall provide the supervisor a mechanism to change the temperature setting of any of the thermostats in the system. */
  84 |     }
  85 |     requirement <'R-013'> reportRequirement {
  86 |         doc /* The THEMAS shall provide the ability for the supervisor to select between two different types of reports: 1) the operational history of the THEMAS system for the past twelve months and 2) a statistical summary for any selected month. */
  87 |     }
  88 | 
  89 |     // ---------------- Internal component definitions ----------------
  90 |     part def ThermostatManager {
  91 |         in port readingIn : ReadingPort;
  92 |         out port readingOut : ReadingPort;
  93 |         out port settingOut : SettingPort;
  94 |         in port setpointCmdIn : SettingPort;
  95 | 
  96 |         attribute maxDeviation : Real = 3.0;   // degF
  97 |         attribute validRangeMin : Real;         // degF, not specified in requirements
  98 |         attribute validRangeMax : Real;         // degF, not specified in requirements
  99 | 
 100 |         require constraint deviationLimit { maxDeviation <= 3.0 }
 101 |     }
 102 | 
 103 |     part def TemperatureMonitor {
 104 |         in port readingIn : ReadingPort;
 105 |         in port settingIn : SettingPort;
 106 |         out port demandOut : DemandPort;
 107 |         out port alarmOut : AlarmPort;
 108 | 
 109 |         attribute overtemperatureLimit : Real;  // degF, not specified in requirements
 110 |         attribute activationOffset : Real;      // degF, not specified in requirements
 111 |     }
 112 | 
 113 |     part def HvacUnitController {
 114 |         in port demandIn : DemandPort;
 115 |         out port unitCmdOut : CommandPort;
 116 |         out port eventOut : EventPort;
 117 | 
 118 |         attribute maxConcurrentUnits : Integer;  // not specified in requirements
 119 |     }
 120 | 
 121 |     part def EventRecorder {
 122 |         in port eventIn : EventPort;
 123 |         out port historyOut : EventPort;
 124 | 
 125 |         attribute retentionPeriod : Integer = 12;  // months
 126 |     }
 127 | 
 128 |     part def ReportGenerator {
 129 |         in port reportReqIn : ReportPort;
 130 |         in port historyIn : EventPort;
 131 |         out port reportOut : ReportPort;
 132 |     }
 133 | 
 134 |     part def SupervisorConsole {
 135 |         out port setpointCmdOut : SettingPort;
 136 |         out port reportReqOut : ReportPort;
 137 |         in port alarmIn : AlarmPort;
 138 |         in port reportIn : ReportPort;
 139 |     }
 140 | 
 141 |     // ---------------- System of interest ----------------
 142 |     part def ThemasSystem {
 143 |         attribute targetOperatingSystem : String = "Microsoft Windows NT";
 144 | 
 145 |         part thermostatManager : ThermostatManager;
 146 |         part temperatureMonitor : TemperatureMonitor;
 147 |         part hvacUnitController : HvacUnitController;
 148 |         part eventRecorder : EventRecorder;
 149 |         part reportGenerator : ReportGenerator;
 150 |         part supervisorConsole : SupervisorConsole;
 151 | 
 152 |         connect thermostatManager.readingOut to temperatureMonitor.readingIn;
 153 |         connect thermostatManager.settingOut to temperatureMonitor.settingIn;
 154 |         connect supervisorConsole.setpointCmdOut to thermostatManager.setpointCmdIn;
 155 |         connect temperatureMonitor.demandOut to hvacUnitController.demandIn;
 156 |         connect temperatureMonitor.alarmOut to supervisorConsole.alarmIn;
 157 |         connect hvacUnitController.eventOut to eventRecorder.eventIn;
 158 |         connect supervisorConsole.reportReqOut to reportGenerator.reportReqIn;
 159 |         connect eventRecorder.historyOut to reportGenerator.historyIn;
 160 |         connect reportGenerator.reportOut to supervisorConsole.reportIn;
 161 |     }
 162 | 
 163 |     // ---------------- External component definitions ----------------
 164 |     part def Thermostat {
 165 |         out port readingOut : ReadingPort;
 166 |         attribute thermostatId : String;
 167 |     }
 168 | 
 169 |     part def HeatingCoolingUnit {
 170 |         in port cmdIn : CommandPort;
 171 |     }
 172 | 
 173 |     part def Supervisor;
 174 | 
 175 |     // ---------------- Context, allocations, and verification ----------------
 176 |     part def ThemasContext {
 177 |         part themas : ThemasSystem;
 178 |         part thermostat : Thermostat[1..*];
 179 |         part heatingCoolingUnit : HeatingCoolingUnit[1..*];
 180 |         part supervisor : Supervisor;
 181 | 
 182 |         connect thermostat.readingOut to themas.thermostatManager.readingIn;
 183 |         connect themas.hvacUnitController.unitCmdOut to heatingCoolingUnit.cmdIn;
 184 | 
 185 |         satisfy platformRequirement by themas;
 186 |         satisfy heatingCoolingControlRequirement by themas.hvacUnitController;
 187 |         satisfy uniqueThermostatIdRequirement by themas.thermostatManager;
 188 |         satisfy concurrentUnitLimitRequirement by themas.hvacUnitController;
 189 |         satisfy deviationLimitRequirement by themas.thermostatManager;
 190 |         satisfy initializationRequirement by themas.hvacUnitController;
 191 |         satisfy validRangeRequirement by themas.thermostatManager;
 192 |         satisfy overtemperatureRequirement by themas.temperatureMonitor;
 193 |         satisfy activationRequirement by themas.hvacUnitController;
 194 |         satisfy deniedRequestEventRequirement by themas.eventRecorder;
 195 |         satisfy alarmRequirement by themas.temperatureMonitor;
 196 |         satisfy setpointChangeRequirement by themas.supervisorConsole;
 197 |         satisfy reportRequirement by themas.reportGenerator;
 198 | 
 199 |         verification verifyPlatformCompatibility {
 200 |             doc /* Method: inspection. Confirm the build targets and runs on Microsoft Windows NT. */
 201 |             subject themas;
 202 |             objective { verify platformRequirement; }
 203 |         }
 204 |         verification verifyHeatingCoolingControl {
 205 |             doc /* Method: demonstration. Demonstrate commands switching each defined heating and cooling unit on and off. */
 206 |             subject themas;
 207 |             objective { verify heatingCoolingControlRequirement; }
 208 |         }
 209 |         verification verifyUniqueThermostatIds {
 210 |             doc /* Method: test. Register multiple thermostats and confirm each is addressed by a unique identifier and duplicates are rejected. */
 211 |             subject themas.thermostatManager;
 212 |             objective { verify uniqueThermostatIdRequirement; }
 213 |         }
 214 |         verification verifyConcurrentUnitLimit {
 215 |             doc /* Method: test. Issue more activation requests than the maximum and confirm no more than the limit are on at once. */
 216 |             subject themas.hvacUnitController;
 217 |             objective { verify concurrentUnitLimitRequirement; }
 218 |         }
 219 |         verification verifyDeviationLimit {
 220 |             doc /* Method: test. Inject readings with deviations at and beyond 3 degF and confirm the limit is enforced. */
 221 |             subject themas.thermostatManager;
 222 |             objective { verify deviationLimitRequirement; }
 223 |         }
 224 |         verification verifyInitializationSequence {
 225 |             doc /* Method: test. Start the system and confirm all units are turned off before thermostats are evaluated and units are activated. */
 226 |             subject themas.hvacUnitController;
 227 |             objective { verify initializationRequirement; }
 228 |         }
 229 |         verification verifyValidRangeFiltering {
 230 |             doc /* Method: test. Inject readings inside and outside the valid range and confirm only valid readings drive control. */
 231 |             subject themas.thermostatManager;
 232 |             objective { verify validRangeRequirement; }
 233 |         }
 234 |         verification verifyOvertemperatureDetection {
 235 |             doc /* Method: test. Inject readings and setting changes above and below the overtemperature limits and confirm correct detection. */
 236 |             subject themas.temperatureMonitor;
 237 |             objective { verify overtemperatureRequirement; }
 238 |         }
 239 |         verification verifyActivationOnDeviation {
 240 |             doc /* Method: demonstration. Raise temperature above setting by the predefined amount and confirm the correct unit activates. */
 241 |             subject themas.hvacUnitController;
 242 |             objective { verify activationRequirement; }
 243 |         }
 244 |         verification verifyDeniedRequestEvent {
 245 |             doc /* Method: test. Force a unit activation to be denied and confirm an event is generated and stored. */
 246 |             subject themas.eventRecorder;
 247 |             objective { verify deniedRequestEventRequirement; }
 248 |         }
 249 |         verification verifyAlarmGeneration {
 250 |             doc /* Method: test. Inject invalid readings and over-limit temperatures and confirm alarm conditions are raised. */
 251 |             subject themas.temperatureMonitor;
 252 |             objective { verify alarmRequirement; }
 253 |         }
 254 |         verification verifySetpointChange {
 255 |             doc /* Method: demonstration. Supervisor changes the setting of each thermostat and the new setting takes effect. */
 256 |             subject themas.supervisorConsole;
 257 |             objective { verify setpointChangeRequirement; }
 258 |         }
 259 |         verification verifyReportSelection {
 260 |             doc /* Method: demonstration. Supervisor requests the twelve-month history and a monthly statistical summary and both reports are correct. */
 261 |             subject themas.reportGenerator;
 262 |             objective { verify reportRequirement; }
 263 |         }
 264 |     }
 265 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

