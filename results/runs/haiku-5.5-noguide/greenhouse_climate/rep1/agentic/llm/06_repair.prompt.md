# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 2 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 169:9: no viable alternative at input 'verify'
[ERROR syntax] line 177:9: no viable alternative at input 'verify'
[ERROR syntax] line 178:5: missing EOF at '}'
[ERROR unresolved_reference] line 173:23: Couldn't resolve reference to Type 'ClimateControlSystem'.
[ERROR unresolved_reference] line 173:46: Couldn't resolve reference to Element 'climateControlContext'.
[ERROR unresolved_reference] line 173:68: Couldn't resolve reference to Element 'climateControlSystem'.
[ERROR semantic] line 173:9: A usage must be typed by definitions.

## Previous attempts
- attempt 1: 13 -> 7 errors

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, CO2, CO2-2, CO2-3, R-007, R-008

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package ClimateControlSystemModel {
   2 | 
   3 |     // ---------------- Items ----------------
   4 |     item def SensorReading;
   5 |     item def ActuatorCommand;
   6 |     item def Setpoint;
   7 |     item def Heartbeat;
   8 |     item def SetpointRequest;
   9 |     item def UiRequest;
  10 | 
  11 |     // ---------------- Port definitions ----------------
  12 |     port def SensorDataPort {
  13 |         out item sensorReading : SensorReading;
  14 |     }
  15 |     port def ActuatorCommandPort {
  16 |         out item actuatorCommand : ActuatorCommand;
  17 |     }
  18 |     port def SetpointPort {
  19 |         out item setpoint : Setpoint;
  20 |     }
  21 |     port def HeartbeatPort {
  22 |         out item heartbeat : Heartbeat;
  23 |     }
  24 |     port def UiRequestPort {
  25 |         out item uiRequest : UiRequest;
  26 |     }
  27 |     port def SetpointRequestPort {
  28 |         out item setpointRequest : SetpointRequest;
  29 |     }
  30 | 
  31 |     // ---------------- Requirements ----------------
  32 |     requirement <'R-001'> temperatureSetpointControl {
  33 |         doc /* The system shall keep the greenhouse air temperature at the setpoint chosen by the grower for day and night. */
  34 |     }
  35 | 
  36 |     requirement <'R-002'> humidityVentOpening {
  37 |         doc /* The roof vents shall open when the humidity is too high. */
  38 |     }
  39 | 
  40 |     requirement <'R-003'> nightEnergyScreenClosure {
  41 |         doc /* The energy screen shall close at night to reduce heat loss. */
  42 |     }
  43 | 
  44 |     requirement <'CO2'> co2DosingConditions {
  45 |         doc /* CO2 shall be dosed during daylight when the vents are closed. */
  46 |     }
  47 | 
  48 |     requirement <'CO2-2'> officeSetpointChange {
  49 |         doc /* The grower shall be able to change setpoints from the office PC. */
  50 |     }
  51 | 
  52 |     requirement <'CO2-3'> energyEfficientControl {
  53 |         doc /* The system should use as little energy as possible. */
  54 |     }
  55 | 
  56 |     requirement <'R-007'> failsafeVentPosition {
  57 |         doc /* If the climate computer fails, the vents shall move to a safe position. */
  58 |     }
  59 | 
  60 |     requirement <'R-008'> userScreenClarity {
  61 |         doc /* The screens of the software should be clear and not overloaded. */
  62 |     }
  63 | 
  64 |     // ---------------- Internal part definitions ----------------
  65 |     part def ClimateComputer {
  66 |         port sensorIn : ~SensorDataPort;
  67 |         port setpointIn : ~SetpointPort;
  68 |         port ventCmdOut : ActuatorCommandPort;
  69 |         port screenCmdOut : ActuatorCommandPort;
  70 |         port co2CmdOut : ActuatorCommandPort;
  71 |         port heartbeatOut : HeartbeatPort;
  72 | 
  73 |         attribute dayTemperatureSetpoint : ScalarValues::Real;     // degC
  74 |         attribute nightTemperatureSetpoint : ScalarValues::Real;   // degC
  75 |         attribute humidityHighThreshold : ScalarValues::Real;      // percent
  76 |     }
  77 | 
  78 |     part def VentDrive {
  79 |         port cmdIn : ~ActuatorCommandPort;
  80 |         port failsafeIn : ~ActuatorCommandPort;
  81 |     }
  82 | 
  83 |     part def EnergyScreenDrive {
  84 |         port cmdIn : ~ActuatorCommandPort;
  85 |     }
  86 | 
  87 |     part def Co2Doser {
  88 |         port cmdIn : ~ActuatorCommandPort;
  89 |     }
  90 | 
  91 |     part def FailsafeWatchdog {
  92 |         port heartbeatIn : ~HeartbeatPort;
  93 |         port safeCmdOut : ActuatorCommandPort;
  94 | 
  95 |         attribute heartbeatTimeout : ScalarValues::Real;           // s (value not specified in requirements)
  96 |     }
  97 | 
  98 |     part def SetpointEditor {
  99 |         port requestIn : ~SetpointRequestPort;
 100 |         port setpointOut : SetpointPort;
 101 |     }
 102 | 
 103 |     part def ClimateUserInterface {
 104 |         port screenIn : ~UiRequestPort;
 105 |         port requestOut : SetpointRequestPort;
 106 |     }
 107 | 
 108 |     // ---------------- Internal system ----------------
 109 |     part def ClimateControlSystem {
 110 |         part climateComputer : ClimateComputer;
 111 |         part ventDrive : VentDrive;
 112 |         part energyScreenDrive : EnergyScreenDrive;
 113 |         part co2Doser : Co2Doser;
 114 |         part failsafeWatchdog : FailsafeWatchdog;
 115 |         part setpointEditor : SetpointEditor;
 116 |         part userInterface : ClimateUserInterface;
 117 | 
 118 |         connection ventCommand connect climateComputer.ventCmdOut to ventDrive.cmdIn;
 119 |         connection screenCommand connect climateComputer.screenCmdOut to energyScreenDrive.cmdIn;
 120 |         connection co2Command connect climateComputer.co2CmdOut to co2Doser.cmdIn;
 121 |         connection heartbeatLink connect climateComputer.heartbeatOut to failsafeWatchdog.heartbeatIn;
 122 |         connection failsafeVentOverride connect failsafeWatchdog.safeCmdOut to ventDrive.failsafeIn;
 123 |         connection setpointRequest connect userInterface.requestOut to setpointEditor.requestIn;
 124 |         connection setpointUpdate connect setpointEditor.setpointOut to climateComputer.setpointIn;
 125 |     }
 126 | 
 127 |     // ---------------- External actors ----------------
 128 |     part def Grower {
 129 |         doc /* External actor who selects setpoints and monitors the greenhouse. */
 130 |     }
 131 | 
 132 |     part def OfficePc {
 133 |         port uiOut : UiRequestPort;
 134 |     }
 135 | 
 136 |     part def GreenhouseEnvironment {
 137 |         port sensorOut : SensorDataPort;
 138 |     }
 139 | 
 140 |     // ---------------- System context ----------------
 141 |     part def ClimateControlContext {
 142 |         part climateControlSystem : ClimateControlSystem;
 143 |         part grower : Grower;
 144 |         part officePc : OfficePc;
 145 |         part greenhouseEnvironment : GreenhouseEnvironment;
 146 | 
 147 |         connection sensorFeed connect greenhouseEnvironment.sensorOut to climateControlSystem.climateComputer.sensorIn;
 148 |         connection uiToOffice connect officePc.uiOut to climateControlSystem.userInterface.screenIn;
 149 |     }
 150 | 
 151 |     part climateControlContext : ClimateControlContext;
 152 | 
 153 |     // ---------------- Allocations (requirement satisfaction) ----------------
 154 |     satisfy temperatureSetpointControl by climateControlContext.climateControlSystem.climateComputer;
 155 |     satisfy humidityVentOpening by climateControlContext.climateControlSystem.ventDrive;
 156 |     satisfy nightEnergyScreenClosure by climateControlContext.climateControlSystem.energyScreenDrive;
 157 |     satisfy co2DosingConditions by climateControlContext.climateControlSystem.co2Doser;
 158 |     satisfy officeSetpointChange by climateControlContext.climateControlSystem.setpointEditor;
 159 |     satisfy energyEfficientControl by climateControlContext.climateControlSystem.climateComputer;
 160 |     satisfy failsafeVentPosition by climateControlContext.climateControlSystem.failsafeWatchdog;
 161 |     satisfy userScreenClarity by climateControlContext.climateControlSystem.userInterface;
 162 | 
 163 |     // ---------------- Verification cases ----------------
 164 |     verification verifyTemperatureSetpointTracking {
 165 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 166 |         objective {
 167 |             doc /* Method: test. Simulate greenhouse thermal response and confirm air temperature stays within tolerance of day and night setpoints. */
 168 |         }
 169 |         verify requirement temperatureSetpointControl;
 170 |     }
 171 | 
 172 |     verification verifyHumidityVentOpening {
 173 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 174 |         objective {
 175 |             doc /* Method: test. Inject high humidity readings and confirm the vents open. */
 176 |         }
 177 |         verify requirement humidityVentOpening;
 178 |     }
 179 | 
 180 |     verification verifyNightScreenClosure {
 181 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 182 |         objective {
 183 |             doc /* Method: test. Trigger night mode and confirm the energy screen closes. */
 184 |         }
 185 |         verify requirement nightEnergyScreenClosure;
 186 |     }
 187 | 
 188 |     verification verifyCo2DosingConditions {
 189 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 190 |         objective {
 191 |             doc /* Method: test. Confirm CO2 is dosed only in daylight with vents closed and not otherwise. */
 192 |         }
 193 |         verify requirement co2DosingConditions;
 194 |     }
 195 | 
 196 |     verification verifySetpointChangeFromOfficePc {
 197 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 198 |         objective {
 199 |             doc /* Method: demonstration. From the office PC, change day and night setpoints and confirm the climate computer applies them. */
 200 |         }
 201 |         verify requirement officeSetpointChange;
 202 |     }
 203 | 
 204 |     verification verifyEnergyConsumption {
 205 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 206 |         objective {
 207 |             doc /* Method: analysis. Simulate a season with the control strategy and compare energy use against a baseline. */
 208 |         }
 209 |         verify requirement energyEfficientControl;
 210 |     }
 211 | 
 212 |     verification verifyVentSafePositionOnFailure {
 213 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 214 |         objective {
 215 |             doc /* Method: test. Stop the heartbeat and confirm the watchdog moves the vents to the safe position within the timeout. */
 216 |         }
 217 |         verify requirement failsafeVentPosition;
 218 |     }
 219 | 
 220 |     verification inspectUserScreenClarity {
 221 |         subject sut : ClimateControlSystem = climateControlContext.climateControlSystem;
 222 |         objective {
 223 |             doc /* Method: inspection. Review the user screens against usability heuristics for clarity and uncluttered layout. */
 224 |         }
 225 |         verify requirement userScreenClarity;
 226 |     }
 227 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

