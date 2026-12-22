# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

## SysML v2 textual notation guide (OMG SysML v2 / Pilot Implementation)

Write **SysML v2 textual notation only**. SysML v1 concepts and notations are invalid:
no `<<block>>`, `«stereotypes»`, `block`, `valueType`, `flowPort`, `ValueProperty`,
`satisfy(...)` call syntax, `trace`, or XMI. Every statement ends with `;` or a `{ ... }` body.

Conventions required by Req2SysML:
1. Exactly one top-level `package <SystemName>Model { ... }` with
   `private import ScalarValues::*; private import ISQ::*; private import SI::*;` when quantities/units are used.
2. Each source requirement becomes a **requirement usage** whose short name is the original
   requirement ID in single-quoted angle brackets, e.g. `requirement <'REQ-012'> chargeStatusDisplay { doc /* ... */ }`.
   Put the ID short name only on the usage (never on a `requirement def`). Keep the original requirement
   text in a `doc /* ... */` comment. Names are lowerCamelCase identifiers (letters, digits, underscore).
3. Structure: `part def` (UpperCamelCase) for component types, one system `part def <System>` that owns
   `part` usages for its components, and one top-level usage `part <system> : <System>;`.
4. Satisfaction: `satisfy <requirementUsageName> by <system>.<partUsage>;` at package level.
   Never write `satisfy requirement X by ...` (that declares a new requirement instead of referencing one).
   A requirement may be satisfied by several parts (one `satisfy` statement per part).
5. Verification: a `verification` usage (or `verification def` + usage) with a `subject` and an
   `objective { verify <requirementUsageName>; }` block. One case may verify several requirements.
6. Quantities use ISQ types and SI units: `attribute maxLatency : DurationValue = 2 [s];`,
   `MassValue` `[kg]`, `LengthValue` `[m]`, `SpeedValue` `[m/s]`, `TemperatureValue`, `PowerValue` `[W]`,
   `ElectricCurrentValue` `[A]`, `TimeValue`. Use `Real`, `Integer`, `Boolean`, `String` for plain values.
   Percentages and other unitless numbers use `Real` without a unit. Verified unit symbols include
   `s`, `min`, `h`, `m`, `km`, `m/s`, `km/h`, `kg`, `W`, `kW`, `A`, `V`, `Hz`, `K`, `lx`, `dB`, `bit`, `byte`.
   NOT predefined (cause unresolved-reference errors): `ms`, `degC`, `percent`, `MB` -
   convert (e.g. `0.5 [s]` instead of `500 [ms]`) or use a plain `Real` attribute without unit.
7. Measurable constraints go inside the requirement:
   `subject <name> : <PartDef>; attribute <limit> : <Type> = <value> [<unit>]; require constraint { <name>.<attr> <= <limit> }`.
   The referenced attribute must exist in the subject's part definition.
8. Ports: `port def P { out item x : X; }`, used as `port p : P;` and conjugated as `port q : ~P;`.
   Items are declared with `item def`. Connect ports with `connect a.p to b.q;` inside the owning part def,
   or with `interface <name> : <InterfaceDef> connect <end1> ::> a.p to <end2> ::> b.q;`.
9. Every referenced name must be declared. Do not reference names from other packages except the
   standard library imports above. Never use a SysML v2 keyword as a name. The keywords are: `about`, `abstract`, `accept`, `action`, `actor`, `after`, `alias`, `all`, `allocate`, `allocation`, `analysis`, `and`, `as`, `assert`, `assign`, `assume`, `at`, `attribute`, `bind`, `binding`, `by`, `calc`, `case`, `comment`, `concern`, `connect`, `connection`, `constant`, `constraint`, `crosses`, `decide`, `def`, `default`, `defined`, `dependency`, `derived`, `do`, `doc`, `else`, `end`, `entry`, `enum`, `event`, `exhibit`, `exit`, `expose`, `false`, `filter`, `first`, `flow`, `for`, `fork`, `frame`, `from`, `hastype`, `if`, `implies`, `import`, `in`, `include`, `individual`, `inout`, `interface`, `istype`, `item`, `join`, `language`, `library`, `locale`, `loop`, `merge`, `message`, `meta`, `metadata`, `new`, `nonunique`, `not`, `null`, `objective`, `occurrence`, `of`, `or`, `ordered`, `out`, `package`, `parallel`, `part`, `perform`, `port`, `private`, `protected`, `public`, `redefines`, `ref`, `references`, `render`, `rendering`, `rep`, `require`, `requirement`, `return`, `satisfy`, `send`, `snapshot`, `specializes`, `stakeholder`, `standard`, `state`, `subject`, `subsets`, `succession`, `terminate`, `then`, `timeslice`, `to`, `transition`, `true`, `until`, `use`, `variant`, `variation`, `verification`, `verify`, `via`, `view`, `viewpoint`, `when`, `while`, `xor`.

### Validated reference example
The following model is accepted by the OMG SysML v2 Pilot Implementation without errors:

```sysml
package ThermostatModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def TemperatureReading;
    item def HeatingCommand;

    port def TemperaturePort {
        out item reading : TemperatureReading;
    }
    port def CommandPort {
        out item command : HeatingCommand;
    }

    interface def SensorLink {
        end sensorEnd : TemperaturePort;
        end controllerEnd : ~TemperaturePort;
    }

    // ---------------- Structure ----------------
    part def TemperatureSensor {
        port readingOut : TemperaturePort;
        attribute accuracy : TemperatureValue;
    }
    part def Controller {
        port readingIn : ~TemperaturePort;
        port commandOut : CommandPort;
        attribute responseTime : DurationValue;
    }
    part def Heater {
        port commandIn : ~CommandPort;
    }
    part def Thermostat {
        part sensor : TemperatureSensor;
        part controller : Controller;
        part heater : Heater;

        interface sensorToController : SensorLink connect
            sensorEnd ::> sensor.readingOut to controllerEnd ::> controller.readingIn;
        connect controller.commandOut to heater.commandIn;
    }

    part thermostat : Thermostat;

    // ---------------- Requirements ----------------
    requirement def MeasureTemperature {
        doc /* The thermostat shall measure the room temperature. */
    }
    requirement <'REQ-001'> measureTemperature : MeasureTemperature;

    requirement <'REQ-002'> controlLatency {
        doc /* The controller shall switch the heater within 2 seconds. */
        subject controller : Controller;
        attribute maxLatency : DurationValue = 2 [s];
        require constraint { controller.responseTime <= maxLatency }
    }

    requirement <'REQ-003'> heatOnDemand {
        doc /* The thermostat shall switch on the heater when the room is too cold. */
    }

    // ---------------- Satisfaction ----------------
    satisfy measureTemperature by thermostat.sensor;
    satisfy controlLatency by thermostat.controller;
    satisfy heatOnDemand by thermostat.controller;
    satisfy heatOnDemand by thermostat.heater;

    // ---------------- Verification ----------------
    verification def TemperatureMeasurementTest {
        subject testSubject : Thermostat;
        objective {
            verify measureTemperature;
        }
    }
    verification temperatureMeasurementTest : TemperatureMeasurementTest;

    verification latencyTest {
        subject testSubject : Thermostat;
        objective {
            verify controlLatency;
            verify heatOnDemand;
        }
    }
}
```



# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 19:18: no viable alternative at input 'state'
[ERROR semantic] line 19:18: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 19:18: A state must be typed by state definitions.

## Requirement IDs that MUST remain in the model
R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package SmartCarParkSystemModel {
   2 |     private import ScalarValues::*;
   3 |     private import ISQ::*;
   4 |     private import SI::*;
   5 | 
   6 |     // ---------------- Items ----------------
   7 |     item def SpaceOccupancyState;
   8 |     item def LevelFreeCount;
   9 |     item def FullStatus;
  10 |     item def PlateEvent;
  11 |     item def BarrierCommand;
  12 |     item def OccupancyQuery;
  13 |     item def OccupancyAnswer;
  14 |     item def ParkingDurationRecord;
  15 |     item def PaymentStatus;
  16 | 
  17 |     // ---------------- Ports ----------------
  18 |     port def SpaceStatePort {
  19 |         out item state : SpaceOccupancyState;
  20 |     }
  21 |     port def OccupancyFigurePort {
  22 |         out item count : LevelFreeCount;
  23 |     }
  24 |     port def FullStatusPort {
  25 |         out item status : FullStatus;
  26 |     }
  27 |     port def PlateEventPort {
  28 |         out item plateEvent : PlateEvent;
  29 |     }
  30 |     port def BarrierControlPort {
  31 |         out item command : BarrierCommand;
  32 |     }
  33 |     port def PaymentTransferPort {
  34 |         out item durationRecord : ParkingDurationRecord;
  35 |         in item paymentStatus : PaymentStatus;
  36 |     }
  37 |     port def DriverAppPort {
  38 |         out item query : OccupancyQuery;
  39 |         in item answer : OccupancyAnswer;
  40 |     }
  41 | 
  42 |     // ---------------- Interfaces ----------------
  43 |     interface def SpaceStateInterface {
  44 |         end sourceEnd : SpaceStatePort;
  45 |         end targetEnd : ~SpaceStatePort;
  46 |     }
  47 |     interface def OccupancyFigureInterface {
  48 |         end sourceEnd : OccupancyFigurePort;
  49 |         end targetEnd : ~OccupancyFigurePort;
  50 |     }
  51 |     interface def FullStatusInterface {
  52 |         end sourceEnd : FullStatusPort;
  53 |         end targetEnd : ~FullStatusPort;
  54 |     }
  55 |     interface def PlateEventInterface {
  56 |         end sourceEnd : PlateEventPort;
  57 |         end targetEnd : ~PlateEventPort;
  58 |     }
  59 |     interface def BarrierControlInterface {
  60 |         end sourceEnd : BarrierControlPort;
  61 |         end targetEnd : ~BarrierControlPort;
  62 |     }
  63 |     interface def PaymentTransferInterface {
  64 |         end sourceEnd : PaymentTransferPort;
  65 |         end targetEnd : ~PaymentTransferPort;
  66 |     }
  67 |     interface def DriverAppInterface {
  68 |         end sourceEnd : DriverAppPort;
  69 |         end targetEnd : ~DriverAppPort;
  70 |     }
  71 | 
  72 |     // ---------------- Component definitions ----------------
  73 |     part def SpaceSensor {
  74 |         port occupancyOut : SpaceStatePort;
  75 |         // temperatures in degrees Celsius (plain Real values)
  76 |         attribute minOperatingTemperature : Real = -20;
  77 |         attribute maxOperatingTemperature : Real = 50;
  78 |     }
  79 |     part def OccupancyManager {
  80 |         port sensorIn : ~SpaceStatePort;
  81 |         port displayOut : OccupancyFigurePort;
  82 |         port appOut : OccupancyFigurePort;
  83 |         port fullStatusOut : FullStatusPort;
  84 |         attribute maxDisplayUpdateDelay : DurationValue = 5 [s];
  85 |     }
  86 |     part def LevelDisplay {
  87 |         port figuresIn : ~OccupancyFigurePort;
  88 |     }
  89 |     part def MobileApp {
  90 |         port figuresIn : ~OccupancyFigurePort;
  91 |         port userIo : ~DriverAppPort;
  92 |     }
  93 |     part def PlateReader {
  94 |         port accessPlateOut : PlateEventPort;
  95 |         port sessionPlateOut : PlateEventPort;
  96 |         // percent of passages in daylight
  97 |         attribute daylightRecognitionRate : Real = 98;
  98 |     }
  99 |     part def AccessController {
 100 |         port plateIn : ~PlateEventPort;
 101 |         port fullStatusIn : ~FullStatusPort;
 102 |         port barrierCmdOut : BarrierControlPort;
 103 |     }
 104 |     part def EntryBarrier {
 105 |         port cmdIn : ~BarrierControlPort;
 106 |     }
 107 |     part def ParkingSessionManager {
 108 |         port plateIn : ~PlateEventPort;
 109 |         port paymentIo : PaymentTransferPort;
 110 |         attribute plateDataRetention : DurationValue = 24 [h];
 111 |     }
 112 |     part def Driver {
 113 |         port appPort : DriverAppPort;
 114 |     }
 115 |     part def CityPaymentPlatform {
 116 |         port durationIo : ~PaymentTransferPort;
 117 |     }
 118 | 
 119 |     // ---------------- System ----------------
 120 |     part def SmartCarParkSystem {
 121 |         part spaceSensor : SpaceSensor [1..*];
 122 |         part occupancyManager : OccupancyManager;
 123 |         part levelDisplay : LevelDisplay [1..*];
 124 |         part mobileApp : MobileApp;
 125 |         part plateReader : PlateReader [2];
 126 |         part accessController : AccessController;
 127 |         part entryBarrier : EntryBarrier;
 128 |         part parkingSessionManager : ParkingSessionManager;
 129 | 
 130 |         // external actors (outside the system boundary)
 131 |         part driver : Driver;
 132 |         part cityPaymentPlatform : CityPaymentPlatform;
 133 | 
 134 |         interface sensorToOccupancy : SpaceStateInterface connect
 135 |             sourceEnd ::> spaceSensor.occupancyOut to targetEnd ::> occupancyManager.sensorIn;
 136 |         interface occupancyToDisplay : OccupancyFigureInterface connect
 137 |             sourceEnd ::> occupancyManager.displayOut to targetEnd ::> levelDisplay.figuresIn;
 138 |         interface occupancyToApp : OccupancyFigureInterface connect
 139 |             sourceEnd ::> occupancyManager.appOut to targetEnd ::> mobileApp.figuresIn;
 140 |         interface occupancyToAccess : FullStatusInterface connect
 141 |             sourceEnd ::> occupancyManager.fullStatusOut to targetEnd ::> accessController.fullStatusIn;
 142 |         interface readerToAccess : PlateEventInterface connect
 143 |             sourceEnd ::> plateReader.accessPlateOut to targetEnd ::> accessController.plateIn;
 144 |         interface readerToSession : PlateEventInterface connect
 145 |             sourceEnd ::> plateReader.sessionPlateOut to targetEnd ::> parkingSessionManager.plateIn;
 146 |         interface accessToBarrier : BarrierControlInterface connect
 147 |             sourceEnd ::> accessController.barrierCmdOut to targetEnd ::> entryBarrier.cmdIn;
 148 |         interface sessionToPayment : PaymentTransferInterface connect
 149 |             sourceEnd ::> parkingSessionManager.paymentIo to targetEnd ::> cityPaymentPlatform.durationIo;
 150 |         interface driverToApp : DriverAppInterface connect
 151 |             sourceEnd ::> driver.appPort to targetEnd ::> mobileApp.userIo;
 152 |     }
 153 | 
 154 |     part smartCarParkSystem : SmartCarParkSystem;
 155 | 
 156 |     // ---------------- Requirements ----------------
 157 |     requirement <'R-001'> spaceOccupancySensor {
 158 |         doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
 159 |     }
 160 | 
 161 |     requirement <'R-002'> freeSpacesPerLevelDisplay {
 162 |         doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
 163 |     }
 164 | 
 165 |     requirement <'R-003'> licencePlateReading {
 166 |         doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
 167 |     }
 168 | 
 169 |     requirement <'R-004'> entryBarrierWhenFull {
 170 |         doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
 171 |     }
 172 | 
 173 |     requirement <'R-005'> mobileAppFreeSpaces {
 174 |         doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
 175 |     }
 176 | 
 177 |     requirement <'R-006'> parkingDurationTransmission {
 178 |         doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
 179 |     }
 180 | 
 181 |     requirement <'R-007'> occupancyUpdateDelay {
 182 |         doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
 183 |         subject manager : OccupancyManager;
 184 |         attribute maxUpdateDelay : DurationValue = 5 [s];
 185 |         require constraint { manager.maxDisplayUpdateDelay <= maxUpdateDelay }
 186 |     }
 187 | 
 188 |     requirement <'R-008'> plateRecognitionRate {
 189 |         doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
 190 |         subject reader : PlateReader;
 191 |         attribute minRecognitionRate : Real = 98;
 192 |         require constraint { reader.daylightRecognitionRate >= minRecognitionRate }
 193 |     }
 194 | 
 195 |     requirement <'R-009'> sensorOperatingTemperature {
 196 |         doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
 197 |         subject sensor : SpaceSensor;
 198 |         attribute lowerLimit : Real = -20;
 199 |         attribute upperLimit : Real = 50;
 200 |         require constraint { sensor.minOperatingTemperature <= lowerLimit }
 201 |         require constraint { sensor.maxOperatingTemperature >= upperLimit }
 202 |     }
 203 | 
 204 |     requirement <'R-010'> plateDataDeletion {
 205 |         doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
 206 |         subject sessionManager : ParkingSessionManager;
 207 |         attribute retentionPeriod : DurationValue = 24 [h];
 208 |         require constraint { sessionManager.plateDataRetention == retentionPeriod }
 209 |     }
 210 | 
 211 |     // ---------------- Satisfaction ----------------
 212 |     satisfy spaceOccupancySensor by smartCarParkSystem.spaceSensor;
 213 | 
 214 |     satisfy freeSpacesPerLevelDisplay by smartCarParkSystem.levelDisplay;
 215 |     satisfy freeSpacesPerLevelDisplay by smartCarParkSystem.occupancyManager;
 216 | 
 217 |     satisfy licencePlateReading by smartCarParkSystem.plateReader;
 218 | 
 219 |     satisfy entryBarrierWhenFull by smartCarParkSystem.accessController;
 220 |     satisfy entryBarrierWhenFull by smartCarParkSystem.entryBarrier;
 221 | 
 222 |     satisfy mobileAppFreeSpaces by smartCarParkSystem.mobileApp;
 223 |     satisfy mobileAppFreeSpaces by smartCarParkSystem.occupancyManager;
 224 | 
 225 |     satisfy parkingDurationTransmission by smartCarParkSystem.parkingSessionManager;
 226 | 
 227 |     satisfy occupancyUpdateDelay by smartCarParkSystem.occupancyManager;
 228 | 
 229 |     satisfy plateRecognitionRate by smartCarParkSystem.plateReader;
 230 | 
 231 |     satisfy sensorOperatingTemperature by smartCarParkSystem.spaceSensor;
 232 | 
 233 |     satisfy plateDataDeletion by smartCarParkSystem.parkingSessionManager;
 234 | 
 235 |     // ---------------- Verification ----------------
 236 |     verification verifySpaceDetection {
 237 |         doc /* Test: park and remove a vehicle at sample spaces and check that the sensor state matches. */
 238 |         subject testSubject : SmartCarParkSystem;
 239 |         objective {
 240 |             verify spaceOccupancySensor;
 241 |         }
 242 |     }
 243 | 
 244 |     verification verifyLevelDisplay {
 245 |         doc /* Demonstration: change the occupancy on several levels and check that each display shows the correct free count. */
 246 |         subject testSubject : SmartCarParkSystem;
 247 |         objective {
 248 |             verify freeSpacesPerLevelDisplay;
 249 |         }
 250 |     }
 251 | 
 252 |     verification verifyPlateReading {
 253 |         doc /* Demonstration: drive vehicles through entry and exit and check that a plate event is produced for each. */
 254 |         subject testSubject : SmartCarParkSystem;
 255 |         objective {
 256 |             verify licencePlateReading;
 257 |         }
 258 |     }
 259 | 
 260 |     verification verifyFullBarrierBehaviour {
 261 |         doc /* Test: with the car park full, the barrier stays closed for a non-season vehicle and opens for a valid season-ticket vehicle. */
 262 |         subject testSubject : SmartCarParkSystem;
 263 |         objective {
 264 |             verify entryBarrierWhenFull;
 265 |         }
 266 |     }
 267 | 
 268 |     verification verifyMobileAppCount {
 269 |         doc /* Demonstration: query the mobile app and compare the shown free count with the actual occupancy. */
 270 |         subject testSubject : SmartCarParkSystem;
 271 |         objective {
 272 |             verify mobileAppFreeSpaces;
 273 |         }
 274 |     }
 275 | 
 276 |     verification verifyDurationTransmission {
 277 |         doc /* Test: run an entry and exit with a known stay and check that the platform receives the correct duration on exit. */
 278 |         subject testSubject : SmartCarParkSystem;
 279 |         objective {
 280 |             verify parkingDurationTransmission;
 281 |         }
 282 |     }
 283 | 
 284 |     verification verifyUpdateLatency {
 285 |         doc /* Test: toggle space states and measure the time to display and app update; at most 5 s. */
 286 |         subject testSubject : SmartCarParkSystem;
 287 |         objective {
 288 |             verify occupancyUpdateDelay;
 289 |         }
 290 |     }
 291 | 
 292 |     verification verifyRecognitionRate {
 293 |         doc /* Test: run a statistically sufficient set of daylight passages and check at least 98 percent are read correctly. */
 294 |         subject testSubject : SmartCarParkSystem;
 295 |         objective {
 296 |             verify plateRecognitionRate;
 297 |         }
 298 |     }
 299 | 
 300 |     verification verifySensorTemperatureRange {
 301 |         doc /* Test: test sensors in an environmental chamber from -20 °C to 50 °C and check detection works across the range. */
 302 |         subject testSubject : SmartCarParkSystem;
 303 |         objective {
 304 |             verify sensorOperatingTemperature;
 305 |         }
 306 |     }
 307 | 
 308 |     verification verifyPlateDataDeletion {
 309 |         doc /* Test: check plate data is deleted 24 h after departure when paid and retained while payment is outstanding, using a clock-controlled test. */
 310 |         subject testSubject : SmartCarParkSystem;
 311 |         objective {
 312 |             verify plateDataDeletion;
 313 |         }
 314 |     }
 315 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

