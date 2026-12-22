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
[ERROR syntax] line 255:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 30:52: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 31:52: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 37:52: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 50:55: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 68:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 137:42: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 143:44: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 149:47: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 155:40: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 30:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 31:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 37:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 50:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 68:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 137:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 143:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 149:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 155:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package CarParkManagement {
   2 |     import ScalarValues::*;
   3 | 
   4 |     // ---------------------------------------------------------------
   5 |     // Items
   6 |     // ---------------------------------------------------------------
   7 |     item def SpaceStateEvent;
   8 |     item def FreeSpaceCount;
   9 |     item def PlateRead;
  10 |     item def VehicleEvent;
  11 |     item def ParkingDurationReport;
  12 |     item def ParkingSession;
  13 | 
  14 |     // ---------------------------------------------------------------
  15 |     // Port definitions (producer side carries the out/inout item)
  16 |     // Consumers use the conjugate (~) port usage.
  17 |     // ---------------------------------------------------------------
  18 |     port def SpaceStatePort { out item spaceStateEvent : SpaceStateEvent; }
  19 |     port def FreeSpaceCountPort { out item freeSpaceCount : FreeSpaceCount; }
  20 |     port def PlateReadPort { out item plateRead : PlateRead; }
  21 |     port def VehicleEventPort { out item vehicleEvent : VehicleEvent; }
  22 |     port def DurationReportPort { out item durationReport : ParkingDurationReport; }
  23 |     port def SessionRecordPort { inout item sessionRecord : ParkingSession; }
  24 | 
  25 |     // ---------------------------------------------------------------
  26 |     // Component part definitions
  27 |     // ---------------------------------------------------------------
  28 |     part def SpaceSensor {
  29 |         port spaceStateOut : SpaceStatePort;
  30 |         attribute minOperatingTemperatureCelsius : Real = -20;
  31 |         attribute maxOperatingTemperatureCelsius : Real = 50;
  32 |     }
  33 | 
  34 |     part def OccupancyManager {
  35 |         port spaceStateIn : ~SpaceStatePort;
  36 |         port freeCountOut : FreeSpaceCountPort;
  37 |         attribute maxDisplayUpdateLatencySeconds : Real = 5;
  38 |     }
  39 | 
  40 |     part def LevelDisplay {
  41 |         port freeCountIn : ~FreeSpaceCountPort;
  42 |     }
  43 | 
  44 |     part def MobileApp {
  45 |         port freeCountIn : ~FreeSpaceCountPort;
  46 |     }
  47 | 
  48 |     part def PlateReader {
  49 |         port plateOut : PlateReadPort;
  50 |         attribute minDaylightRecognitionRatePercent : Real = 98;
  51 |     }
  52 | 
  53 |     part def BarrierController {
  54 |         port plateIn : ~PlateReadPort;
  55 |         port freeCountIn : ~FreeSpaceCountPort;
  56 |         port vehicleEventOut : VehicleEventPort;
  57 |     }
  58 | 
  59 |     part def ParkingSessionManager {
  60 |         port plateIn : ~PlateReadPort;
  61 |         port vehicleEventIn : ~VehicleEventPort;
  62 |         port paymentOut : DurationReportPort;
  63 |         port sessionRecordInout : SessionRecordPort;
  64 |     }
  65 | 
  66 |     part def LicencePlateRetentionManager {
  67 |         port sessionRecordInout : SessionRecordPort;
  68 |         attribute plateDataRetentionHours : Real = 24;
  69 |     }
  70 | 
  71 |     // External to the system boundary
  72 |     part def CityPaymentPlatform {
  73 |         port paymentIn : ~DurationReportPort;
  74 |     }
  75 | 
  76 |     // ---------------------------------------------------------------
  77 |     // System definition (inside the boundary)
  78 |     // ---------------------------------------------------------------
  79 |     part def CarParkManagementSystem {
  80 |         part spaceSensor : SpaceSensor [1..*];
  81 |         part occupancyManager : OccupancyManager;
  82 |         part levelDisplay : LevelDisplay [1..*];
  83 |         part mobileApp : MobileApp;
  84 |         part plateReader : PlateReader [1..*];
  85 |         part barrierController : BarrierController [1..*];
  86 |         part parkingSessionManager : ParkingSessionManager;
  87 |         part licencePlateRetentionManager : LicencePlateRetentionManager;
  88 | 
  89 |         connect spaceSensor.spaceStateOut to occupancyManager.spaceStateIn;
  90 |         connect occupancyManager.freeCountOut to levelDisplay.freeCountIn;
  91 |         connect occupancyManager.freeCountOut to mobileApp.freeCountIn;
  92 |         connect occupancyManager.freeCountOut to barrierController.freeCountIn;
  93 |         connect plateReader.plateOut to barrierController.plateIn;
  94 |         connect plateReader.plateOut to parkingSessionManager.plateIn;
  95 |         connect barrierController.vehicleEventOut to parkingSessionManager.vehicleEventIn;
  96 |         connect parkingSessionManager.sessionRecordInout to licencePlateRetentionManager.sessionRecordInout;
  97 |     }
  98 | 
  99 |     // Context: system plus external city payment platform
 100 |     part def CarParkContext {
 101 |         part carParkSystem : CarParkManagementSystem;
 102 |         part cityPaymentPlatform : CityPaymentPlatform; // external
 103 |         connect carParkSystem.parkingSessionManager.paymentOut to cityPaymentPlatform.paymentIn;
 104 |     }
 105 | 
 106 |     part carParkContext : CarParkContext;
 107 | 
 108 |     // ---------------------------------------------------------------
 109 |     // Requirements (IDs preserved as short names)
 110 |     // ---------------------------------------------------------------
 111 |     requirement <'R-001'> spaceOccupancyDetection {
 112 |         doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
 113 |     }
 114 | 
 115 |     requirement <'R-002'> levelFreeSpaceDisplay {
 116 |         doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
 117 |     }
 118 | 
 119 |     requirement <'R-003'> licencePlateCapture {
 120 |         doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
 121 |     }
 122 | 
 123 |     requirement <'R-004'> barrierFullPolicy {
 124 |         doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
 125 |     }
 126 | 
 127 |     requirement <'R-005'> mobileAppFreeSpaceAccess {
 128 |         doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
 129 |     }
 130 | 
 131 |     requirement <'R-006'> parkingDurationTransmission {
 132 |         doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
 133 |     }
 134 | 
 135 |     requirement <'R-007'> occupancyUpdateLatency {
 136 |         doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
 137 |         attribute updateLatencySeconds : Real;
 138 |         require constraint { updateLatencySeconds <= 5 }
 139 |     }
 140 | 
 141 |     requirement <'R-008'> daylightRecognitionRate {
 142 |         doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
 143 |         attribute recognitionRatePercent : Real;
 144 |         require constraint { recognitionRatePercent >= 98 }
 145 |     }
 146 | 
 147 |     requirement <'R-009'> sensorEnvironmentalRange {
 148 |         doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
 149 |         attribute ambientTemperatureCelsius : Real;
 150 |         require constraint { ambientTemperatureCelsius >= -20 and ambientTemperatureCelsius <= 50 }
 151 |     }
 152 | 
 153 |     requirement <'R-010'> plateDataRetention {
 154 |         doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
 155 |         attribute deletionDelayHours : Real;
 156 |         require constraint { deletionDelayHours == 24 }
 157 |     }
 158 | 
 159 |     // ---------------------------------------------------------------
 160 |     // Satisfy relationships (one per architecture allocation)
 161 |     // ---------------------------------------------------------------
 162 |     satisfy spaceOccupancyDetection by carParkContext.carParkSystem.spaceSensor;
 163 |     satisfy levelFreeSpaceDisplay by carParkContext.carParkSystem.levelDisplay;
 164 |     satisfy licencePlateCapture by carParkContext.carParkSystem.plateReader;
 165 |     satisfy barrierFullPolicy by carParkContext.carParkSystem.barrierController;
 166 |     satisfy mobileAppFreeSpaceAccess by carParkContext.carParkSystem.mobileApp;
 167 |     satisfy parkingDurationTransmission by carParkContext.carParkSystem.parkingSessionManager;
 168 |     satisfy occupancyUpdateLatency by carParkContext.carParkSystem.occupancyManager;
 169 |     satisfy daylightRecognitionRate by carParkContext.carParkSystem.plateReader;
 170 |     satisfy sensorEnvironmentalRange by carParkContext.carParkSystem.spaceSensor;
 171 |     satisfy plateDataRetention by carParkContext.carParkSystem.licencePlateRetentionManager;
 172 | 
 173 |     // ---------------------------------------------------------------
 174 |     // Verification cases
 175 |     // ---------------------------------------------------------------
 176 |     verification verifySpaceOccupancyDetection {
 177 |         subject sut : CarParkContext;
 178 |         objective {
 179 |             doc /* Method: test. Park and remove test vehicles at each space in a sensor test bed and confirm the sensor reports the correct occupancy state. */
 180 |             verify spaceOccupancyDetection;
 181 |         }
 182 |     }
 183 | 
 184 |     verification verifyLevelFreeCountDisplay {
 185 |         subject sut : CarParkContext;
 186 |         objective {
 187 |             doc /* Method: demonstration. Observe each level entrance display during occupancy changes and confirm it shows the correct free-space count for that level. */
 188 |             verify levelFreeSpaceDisplay;
 189 |         }
 190 |     }
 191 | 
 192 |     verification verifyPlateCapture {
 193 |         subject sut : CarParkContext;
 194 |         objective {
 195 |             doc /* Method: test. Drive test vehicles through entry and exit gates and confirm a licence plate read is produced for each passage. */
 196 |             verify licencePlateCapture;
 197 |         }
 198 |     }
 199 | 
 200 |     verification verifyBarrierFullPolicy {
 201 |         subject sut : CarParkContext;
 202 |         objective {
 203 |             doc /* Method: test. Simulate full and non-full car park states with and without valid season tickets and confirm the barrier opens only when permitted. */
 204 |             verify barrierFullPolicy;
 205 |         }
 206 |     }
 207 | 
 208 |     verification verifyMobileAppFreeCount {
 209 |         subject sut : CarParkContext;
 210 |         objective {
 211 |             doc /* Method: demonstration. Open the mobile app remotely before arrival and confirm the displayed free-space count matches the current system state. */
 212 |             verify mobileAppFreeSpaceAccess;
 213 |         }
 214 |     }
 215 | 
 216 |     verification verifyDurationTransmission {
 217 |         subject sut : CarParkContext;
 218 |         objective {
 219 |             doc /* Method: test. Complete test sessions and confirm the correct parking duration is transmitted to the payment platform on each departure. */
 220 |             verify parkingDurationTransmission;
 221 |         }
 222 |     }
 223 | 
 224 |     verification verifyOccupancyUpdateLatency {
 225 |         subject sut : CarParkContext;
 226 |         objective {
 227 |             doc /* Method: test. Trigger space state changes and measure the time until the level display and mobile app reflect the change; confirm it is no more than 5 seconds. */
 228 |             verify occupancyUpdateLatency;
 229 |         }
 230 |     }
 231 | 
 232 |     verification verifyDaylightRecognitionRate {
 233 |         subject sut : CarParkContext;
 234 |         objective {
 235 |             doc /* Method: test. Run a field trial of at least a statistically significant number of daylight passages and confirm at least 98 percent are recognised correctly. */
 236 |             verify daylightRecognitionRate;
 237 |         }
 238 |     }
 239 | 
 240 |     verification verifySensorEnvironmentalRange {
 241 |         subject sut : CarParkContext;
 242 |         objective {
 243 |             doc /* Method: test. Operate space sensors in an environmental chamber at -20 °C and 50 °C and confirm correct occupancy detection at both limits. */
 244 |             verify sensorEnvironmentalRange;
 245 |         }
 246 |     }
 247 | 
 248 |     verification verifyPlateDataRetention {
 249 |         subject sut : CarParkContext;
 250 |         objective {
 251 |             doc /* Method: analysis. Review the retention logic and run tests with departure and outstanding-payment scenarios to confirm plate data is deleted 24 hours after departure unless payment is outstanding. */
 252 |             verify plateDataRetention;
 253 |         }
 254 |     }
 255 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

