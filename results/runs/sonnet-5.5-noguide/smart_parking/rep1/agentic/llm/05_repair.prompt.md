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
[ERROR syntax] line 3:15: no viable alternative at input '::'
[ERROR syntax] line 4:14: no viable alternative at input '::'
[ERROR syntax] line 317:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 81:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 82:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 88:43: Couldn't resolve reference to Type 'DurationValue'.
[ERROR unresolved_reference] line 88:62: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 108:48: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 127:45: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 213:36: Couldn't resolve reference to Type 'DurationValue'.
[ERROR unresolved_reference] line 213:55: Couldn't resolve reference to Element 's'.
[ERROR unresolved_reference] line 214:39: Couldn't resolve reference to Type 'DurationValue'.
[ERROR unresolved_reference] line 221:41: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 228:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 229:39: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 239:36: Couldn't resolve reference to Type 'Real'.
[ERROR semantic] line 81:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 82:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 88:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 108:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 127:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 213:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 214:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 221:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 228:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 229:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 239:9: An attribute must be typed by attribute definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartCarParkModel {
   2 |     import ScalarValues::*;
   3 |     import ISQ::*;
   4 |     import SI::*;
   5 | 
   6 |     // ---------- Items ----------
   7 |     item def SpaceStateReport;
   8 |     item def LevelFreeSpaceCount;
   9 |     item def CarParkFullStatus;
  10 |     item def PlateReadEvent;
  11 |     item def SeasonTicketQuery;
  12 |     item def SeasonTicketResult;
  13 |     item def BarrierCommand;
  14 |     item def ParkingDurationReport;
  15 |     item def FreeSpaceInfo;
  16 | 
  17 |     // ---------- Port definitions ----------
  18 |     port def SpaceStatePort {
  19 |         out item report : SpaceStateReport;
  20 |     }
  21 |     port def FreeSpaceCountPort {
  22 |         out item count : LevelFreeSpaceCount;
  23 |     }
  24 |     port def FullStatusPort {
  25 |         out item status : CarParkFullStatus;
  26 |     }
  27 |     port def PlateEventPort {
  28 |         out item plateEvent : PlateReadEvent;
  29 |     }
  30 |     port def SeasonTicketPort {
  31 |         out item query : SeasonTicketQuery;
  32 |         in item result : SeasonTicketResult;
  33 |     }
  34 |     port def BarrierCommandPort {
  35 |         out item command : BarrierCommand;
  36 |     }
  37 |     port def DurationReportPort {
  38 |         out item durationReport : ParkingDurationReport;
  39 |     }
  40 |     port def DriverInfoPort {
  41 |         out item info : FreeSpaceInfo;
  42 |     }
  43 | 
  44 |     // ---------- Interface definitions ----------
  45 |     interface def SpaceStateInterface {
  46 |         end supplier : SpaceStatePort;
  47 |         end consumer : ~SpaceStatePort;
  48 |     }
  49 |     interface def FreeSpaceCountInterface {
  50 |         end supplier : FreeSpaceCountPort;
  51 |         end consumer : ~FreeSpaceCountPort;
  52 |     }
  53 |     interface def FullStatusInterface {
  54 |         end supplier : FullStatusPort;
  55 |         end consumer : ~FullStatusPort;
  56 |     }
  57 |     interface def PlateEventInterface {
  58 |         end supplier : PlateEventPort;
  59 |         end consumer : ~PlateEventPort;
  60 |     }
  61 |     interface def SeasonTicketInterface {
  62 |         end requester : SeasonTicketPort;
  63 |         end provider : ~SeasonTicketPort;
  64 |     }
  65 |     interface def BarrierCommandInterface {
  66 |         end supplier : BarrierCommandPort;
  67 |         end consumer : ~BarrierCommandPort;
  68 |     }
  69 |     interface def DurationReportInterface {
  70 |         end supplier : DurationReportPort;
  71 |         end consumer : ~DurationReportPort;
  72 |     }
  73 |     interface def DriverInfoInterface {
  74 |         end supplier : DriverInfoPort;
  75 |         end consumer : ~DriverInfoPort;
  76 |     }
  77 | 
  78 |     // ---------- Part definitions ----------
  79 |     part def SpaceOccupancySensor {
  80 |         doc /* Detects whether a vehicle occupies one parking space. One instance per space. */
  81 |         attribute minOperatingTemperature : Real = -20;  // unit: degC
  82 |         attribute maxOperatingTemperature : Real = 50;   // unit: degC
  83 |         port stateOut : SpaceStatePort;
  84 |     }
  85 | 
  86 |     part def OccupancyController {
  87 |         doc /* Aggregates space states into free-space counts per level and total. */
  88 |         attribute maxDisplayUpdateDelay : DurationValue = 5 [s];
  89 |         port sensorIn : ~SpaceStatePort;
  90 |         port levelCountsOut : FreeSpaceCountPort;
  91 |         port appOut : FreeSpaceCountPort;
  92 |         port fullStatusOut : FullStatusPort;
  93 |     }
  94 | 
  95 |     part def LevelDisplay {
  96 |         doc /* Display at the entrance of a level showing the free spaces on that level. */
  97 |         port countsIn : ~FreeSpaceCountPort;
  98 |     }
  99 | 
 100 |     part def MobileApp {
 101 |         doc /* Mobile application for drivers to check the current number of free spaces. */
 102 |         port occupancyIn : ~FreeSpaceCountPort;
 103 |         port userPort : DriverInfoPort;
 104 |     }
 105 | 
 106 |     part def PlateReader {
 107 |         doc /* Camera with plate recognition at the entry and exit lanes. */
 108 |         attribute minDaylightRecognitionRate : Real = 98;  // unit: percent
 109 |         port plateOut : PlateEventPort;
 110 |     }
 111 | 
 112 |     part def AccessController {
 113 |         doc /* Decides whether the entry barrier opens. */
 114 |         port plateIn : ~PlateEventPort;
 115 |         port fullStatusIn : ~FullStatusPort;
 116 |         port seasonQuery : SeasonTicketPort;
 117 |         port barrierCmdOut : BarrierCommandPort;
 118 |     }
 119 | 
 120 |     part def EntryBarrier {
 121 |         doc /* Physical barrier at the car park entry. */
 122 |         port cmdIn : ~BarrierCommandPort;
 123 |     }
 124 | 
 125 |     part def SessionManager {
 126 |         doc /* Maintains parking sessions and the season ticket register, reports durations, deletes plate data. */
 127 |         attribute plateDataRetentionHours : Real = 24;  // unit: hours
 128 |         port plateIn : ~PlateEventPort;
 129 |         port seasonService : ~SeasonTicketPort;
 130 |         port paymentOut : DurationReportPort;
 131 |     }
 132 | 
 133 |     part def CityPaymentPlatform {
 134 |         doc /* External city platform that receives parking durations and handles payment. */
 135 |         port durationIn : ~DurationReportPort;
 136 |     }
 137 | 
 138 |     part def Driver {
 139 |         doc /* External actor who checks free spaces in the app before arrival. */
 140 |         port appIn : ~DriverInfoPort;
 141 |     }
 142 | 
 143 |     part def SmartCarParkSystem {
 144 |         doc /* Sensor-based car park management system. */
 145 |         part spaceSensor : SpaceOccupancySensor [1..*];
 146 |         part occupancyController : OccupancyController;
 147 |         part levelDisplay : LevelDisplay [1..*];
 148 |         part mobileApp : MobileApp;
 149 |         part plateReader : PlateReader [2];
 150 |         part accessController : AccessController;
 151 |         part entryBarrier : EntryBarrier;
 152 |         part sessionManager : SessionManager;
 153 | 
 154 |         interface sensorToController : SpaceStateInterface
 155 |             connect spaceSensor.stateOut to occupancyController.sensorIn;
 156 |         interface controllerToDisplay : FreeSpaceCountInterface
 157 |             connect occupancyController.levelCountsOut to levelDisplay.countsIn;
 158 |         interface controllerToApp : FreeSpaceCountInterface
 159 |             connect occupancyController.appOut to mobileApp.occupancyIn;
 160 |         interface controllerToAccess : FullStatusInterface
 161 |             connect occupancyController.fullStatusOut to accessController.fullStatusIn;
 162 |         interface plateToAccess : PlateEventInterface
 163 |             connect plateReader.plateOut to accessController.plateIn;
 164 |         interface plateToSession : PlateEventInterface
 165 |             connect plateReader.plateOut to sessionManager.plateIn;
 166 |         interface accessToSession : SeasonTicketInterface
 167 |             connect accessController.seasonQuery to sessionManager.seasonService;
 168 |         interface accessToBarrier : BarrierCommandInterface
 169 |             connect accessController.barrierCmdOut to entryBarrier.cmdIn;
 170 |     }
 171 | 
 172 |     // ---------- Context (system plus external actors) ----------
 173 |     part def SmartCarParkContext {
 174 |         part carPark : SmartCarParkSystem;
 175 |         part cityPaymentPlatform : CityPaymentPlatform;
 176 |         part driver : Driver;
 177 | 
 178 |         interface sessionToPayment : DurationReportInterface
 179 |             connect carPark.sessionManager.paymentOut to cityPaymentPlatform.durationIn;
 180 |         interface appToDriver : DriverInfoInterface
 181 |             connect carPark.mobileApp.userPort to driver.appIn;
 182 |     }
 183 | 
 184 |     part smartCarPark : SmartCarParkContext;
 185 | 
 186 |     // ---------- Requirements ----------
 187 |     requirement <'R-001'> spaceSensorDetection {
 188 |         doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
 189 |     }
 190 | 
 191 |     requirement <'R-002'> levelFreeSpaceDisplay {
 192 |         doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
 193 |     }
 194 | 
 195 |     requirement <'R-003'> licencePlateReading {
 196 |         doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
 197 |     }
 198 | 
 199 |     requirement <'R-004'> entryBarrierWhenFull {
 200 |         doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
 201 |     }
 202 | 
 203 |     requirement <'R-005'> mobileAppFreeSpaces {
 204 |         doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
 205 |     }
 206 | 
 207 |     requirement <'R-006'> parkingDurationTransmission {
 208 |         doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
 209 |     }
 210 | 
 211 |     requirement <'R-007'> occupancyUpdateTime {
 212 |         doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
 213 |         attribute maxUpdateDelay : DurationValue = 5 [s];
 214 |         attribute actualUpdateDelay : DurationValue;
 215 |         require constraint { actualUpdateDelay <= maxUpdateDelay }
 216 |     }
 217 | 
 218 |     requirement <'R-008'> plateRecognitionRate {
 219 |         doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
 220 |         subject reader : PlateReader;
 221 |         attribute requiredRatePercent : Real = 98;
 222 |         require constraint { reader.minDaylightRecognitionRate >= requiredRatePercent }
 223 |     }
 224 | 
 225 |     requirement <'R-009'> sensorTemperatureRange {
 226 |         doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
 227 |         subject sensor : SpaceOccupancySensor;
 228 |         attribute lowerAmbientLimit : Real = -20;  // unit: degC
 229 |         attribute upperAmbientLimit : Real = 50;   // unit: degC
 230 |         require constraint {
 231 |             sensor.minOperatingTemperature <= lowerAmbientLimit and
 232 |             sensor.maxOperatingTemperature >= upperAmbientLimit
 233 |         }
 234 |     }
 235 | 
 236 |     requirement <'R-010'> plateDataDeletion {
 237 |         doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
 238 |         subject manager : SessionManager;
 239 |         attribute retentionHours : Real = 24;  // unit: hours
 240 |         require constraint { manager.plateDataRetentionHours == retentionHours }
 241 |     }
 242 | 
 243 |     // ---------- Satisfy ----------
 244 |     satisfy spaceSensorDetection by smartCarPark.carPark.spaceSensor;
 245 |     satisfy levelFreeSpaceDisplay by smartCarPark.carPark.levelDisplay;
 246 |     satisfy licencePlateReading by smartCarPark.carPark.plateReader;
 247 |     satisfy entryBarrierWhenFull by smartCarPark.carPark.accessController;
 248 |     satisfy entryBarrierWhenFull by smartCarPark.carPark.entryBarrier;
 249 |     satisfy mobileAppFreeSpaces by smartCarPark.carPark.mobileApp;
 250 |     satisfy parkingDurationTransmission by smartCarPark.carPark.sessionManager;
 251 |     satisfy occupancyUpdateTime by smartCarPark.carPark.occupancyController;
 252 |     satisfy occupancyUpdateTime by smartCarPark.carPark.levelDisplay;
 253 |     satisfy plateRecognitionRate by smartCarPark.carPark.plateReader;
 254 |     satisfy sensorTemperatureRange by smartCarPark.carPark.spaceSensor;
 255 |     satisfy plateDataDeletion by smartCarPark.carPark.sessionManager;
 256 | 
 257 |     // ---------- Verification cases ----------
 258 |     verification def VerifySpaceDetection {
 259 |         doc /* Park and remove a vehicle in sample spaces and check that every sensor reports the correct state. (test) */
 260 |         subject sut : SmartCarParkSystem;
 261 |         objective { verify spaceSensorDetection; }
 262 |     }
 263 | 
 264 |     verification def VerifyLevelDisplay {
 265 |         doc /* Change the occupancy of a level and check that its entrance display shows the correct free-space count. (demonstration) */
 266 |         subject sut : SmartCarParkSystem;
 267 |         objective { verify levelFreeSpaceDisplay; }
 268 |     }
 269 | 
 270 |     verification def VerifyPlateReading {
 271 |         doc /* Drive vehicles through the entry and exit lanes and check that a plate event is produced for each passage. (demonstration) */
 272 |         subject sut : SmartCarParkSystem;
 273 |         objective { verify licencePlateReading; }
 274 |     }
 275 | 
 276 |     verification def VerifyFullBarrierBehaviour {
 277 |         doc /* With the car park full, check that the barrier stays closed for a non-season vehicle and opens for a valid season ticket plate. (test) */
 278 |         subject sut : SmartCarParkSystem;
 279 |         objective { verify entryBarrierWhenFull; }
 280 |     }
 281 | 
 282 |     verification def VerifyMobileAppCount {
 283 |         doc /* Check that the mobile app shows the current free-space count from a remote location. (demonstration) */
 284 |         subject sut : SmartCarParkSystem;
 285 |         objective { verify mobileAppFreeSpaces; }
 286 |     }
 287 | 
 288 |     verification def VerifyDurationTransmission {
 289 |         doc /* Let a vehicle enter and leave and check that the platform receives the correct parking duration. (test) */
 290 |         subject sut : SmartCarParkSystem;
 291 |         objective { verify parkingDurationTransmission; }
 292 |     }
 293 | 
 294 |     verification def VerifyDisplayLatency {
 295 |         doc /* Timestamp a space state change and the resulting display update, and check that the delay is at most 5 s. (test) */
 296 |         subject sut : SmartCarParkSystem;
 297 |         objective { verify occupancyUpdateTime; }
 298 |     }
 299 | 
 300 |     verification def VerifyPlateRecognitionRate {
 301 |         doc /* Run a daylight passage campaign and check that at least 98 percent of plates are read correctly. (test) */
 302 |         subject sut : SmartCarParkSystem;
 303 |         objective { verify plateRecognitionRate; }
 304 |     }
 305 | 
 306 |     verification def VerifySensorTemperatureRange {
 307 |         doc /* Test sensors in a climatic chamber from -20 °C to 50 °C. (test) */
 308 |         subject sut : SmartCarParkSystem;
 309 |         objective { verify sensorTemperatureRange; }
 310 |     }
 311 | 
 312 |     verification def VerifyPlateDataDeletion {
 313 |         doc /* Check that plate data is deleted 24 hours after departure, and kept when payment is outstanding. (test) */
 314 |         subject sut : SmartCarParkSystem;
 315 |         objective { verify plateDataDeletion; }
 316 |     }
 317 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

