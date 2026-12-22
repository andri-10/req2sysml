```sysml
package SmartParkingGuidanceSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def OccupancyStatus;
    item def FreeSpaceCount;
    item def PlateData;
    item def BarrierCommand;
    item def ParkingDuration;

    // ---------------- Ports ----------------
    port def OccupancyPort {
        out item status : OccupancyStatus;
    }
    port def FreeSpacePort {
        out item count : FreeSpaceCount;
    }
    port def PlatePort {
        out item plate : PlateData;
    }
    port def BarrierCommandPort {
        out item command : BarrierCommand;
    }
    port def DurationPort {
        out item duration : ParkingDuration;
    }

    // ---------------- Part definitions ----------------
    part def ParkingSpaceSensor {
        port occupancyOut : OccupancyPort;
        attribute detectsOccupancy : Boolean;
        attribute minOperatingTemp : Real;   // degrees Celsius
        attribute maxOperatingTemp : Real;   // degrees Celsius
    }

    part def LevelDisplay {
        port countIn : ~FreeSpacePort;
        attribute showsFreeSpaces : Boolean;
        attribute updateDelay : DurationValue;
    }

    part def PlateReader {
        port plateOut : PlatePort;
        attribute readsEntryAndExit : Boolean;
        attribute recognitionRate : Real;    // percent, daylight
    }

    part def EntryBarrier {
        port commandIn : ~BarrierCommandPort;
        attribute isClosed : Boolean;
        attribute carParkFull : Boolean;
        attribute hasValidSeasonTicket : Boolean;
    }

    part def PlateDataStore {
        attribute paymentOutstanding : Boolean;
        attribute retentionTime : DurationValue;
    }

    part def MobileAppService {
        port countIn : ~FreeSpacePort;
        attribute providesFreeSpaces : Boolean;
    }

    part def PaymentPlatformInterface {
        port durationIn : ~DurationPort;
        attribute transmitsDuration : Boolean;
    }

    part def GuidanceController {
        port occupancyIn : ~OccupancyPort;
        port plateIn : ~PlatePort;
        port displayOut : FreeSpacePort;
        port appOut : FreeSpacePort;
        port barrierOut : BarrierCommandPort;
        port durationOut : DurationPort;
        attribute operatingHoursPerDay : DurationValue;
        attribute dailyVehicleCapacity : Integer;
    }

    part def SmartParkingSystem {
        part spaceSensor : ParkingSpaceSensor[400];
        part levelDisplay : LevelDisplay[5];
        part plateReader : PlateReader;
        part entryBarrier : EntryBarrier;
        part plateDataStore : PlateDataStore;
        part mobileAppService : MobileAppService;
        part paymentInterface : PaymentPlatformInterface;
        part controller : GuidanceController;

        connect spaceSensor.occupancyOut to controller.occupancyIn;
        connect plateReader.plateOut to controller.plateIn;
        connect controller.displayOut to levelDisplay.countIn;
        connect controller.appOut to mobileAppService.countIn;
        connect controller.barrierOut to entryBarrier.commandIn;
        connect controller.durationOut to paymentInterface.durationIn;
    }

    part smartParkingSystem : SmartParkingSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> spaceOccupancySensor {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
        subject sensor : ParkingSpaceSensor;
        require constraint { sensor.detectsOccupancy == true }
    }

    requirement <'R-002'> openAroundTheClock {
        doc /* The car park is open 24 hours a day. */
        subject controller : GuidanceController;
        attribute requiredHours : DurationValue = 24 [h];
        require constraint { controller.operatingHoursPerDay >= requiredHours }
    }

    requirement <'R-003'> freeSpacesPerLevelDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
        subject display : LevelDisplay;
        require constraint { display.showsFreeSpaces == true }
    }

    requirement <'R-004'> licencePlateReading {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
        subject reader : PlateReader;
        require constraint { reader.readsEntryAndExit == true }
    }

    requirement <'R-005'> barrierClosedWhenFull {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
        subject barrier : EntryBarrier;
        require constraint { (barrier.carParkFull and not barrier.hasValidSeasonTicket) implies barrier.isClosed }
    }

    requirement <'R-006'> typicalWeekdayLoad {
        doc /* Approximately 3,000 vehicles use the car park on a typical weekday. */
        subject controller : GuidanceController;
        attribute expectedVehicles : Integer = 3000;
        require constraint { controller.dailyVehicleCapacity >= expectedVehicles }
    }

    requirement <'R-007'> mobileAppFreeSpaces {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
        subject app : MobileAppService;
        require constraint { app.providesFreeSpaces == true }
    }

    requirement <'R-008'> transmitParkingDuration {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
        subject paymentLink : PaymentPlatformInterface;
        require constraint { paymentLink.transmitsDuration == true }
    }

    requirement <'R-009'> occupancyUpdateTime {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        subject display : LevelDisplay;
        attribute maxUpdateDelay : DurationValue = 5 [s];
        require constraint { display.updateDelay <= maxUpdateDelay }
    }

    requirement <'R-010'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject reader : PlateReader;
        attribute minRate : Real = 98;
        require constraint { reader.recognitionRate >= minRate }
    }

    requirement <'R-011'> sensorTemperatureRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sensor : ParkingSpaceSensor;
        attribute lowLimit : Real = -20;
        attribute highLimit : Real = 50;
        require constraint { sensor.minOperatingTemp <= lowLimit and sensor.maxOperatingTemp >= highLimit }
    }

    requirement <'R-012'> plateDataRetention {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject store : PlateDataStore;
        attribute maxRetention : DurationValue = 24 [h];
        require constraint { (not store.paymentOutstanding) implies (store.retentionTime <= maxRetention) }
    }

    // ---------------- Satisfaction ----------------
    satisfy spaceOccupancySensor by smartParkingSystem.spaceSensor;
    satisfy openAroundTheClock by smartParkingSystem.controller;
    satisfy freeSpacesPerLevelDisplay by smartParkingSystem.levelDisplay;
    satisfy freeSpacesPerLevelDisplay by smartParkingSystem.controller;
    satisfy licencePlateReading by smartParkingSystem.plateReader;
    satisfy barrierClosedWhenFull by smartParkingSystem.entryBarrier;
    satisfy barrierClosedWhenFull by smartParkingSystem.controller;
    satisfy typicalWeekdayLoad by smartParkingSystem.controller;
    satisfy mobileAppFreeSpaces by smartParkingSystem.mobileAppService;
    satisfy mobileAppFreeSpaces by smartParkingSystem.controller;
    satisfy transmitParkingDuration by smartParkingSystem.paymentInterface;
    satisfy transmitParkingDuration by smartParkingSystem.controller;
    satisfy occupancyUpdateTime by smartParkingSystem.levelDisplay;
    satisfy occupancyUpdateTime by smartParkingSystem.controller;
    satisfy plateRecognitionRate by smartParkingSystem.plateReader;
    satisfy sensorTemperatureRange by smartParkingSystem.spaceSensor;
    satisfy plateDataRetention by smartParkingSystem.plateDataStore;

    // ---------------- Verification ----------------
    verification spaceOccupancySensorTest {
        subject testSubject : SmartParkingSystem;
        objective { verify spaceOccupancySensor; }
    }

    verification openAroundTheClockTest {
        subject testSubject : SmartParkingSystem;
        objective { verify openAroundTheClock; }
    }

    verification freeSpacesDisplayTest {
        subject testSubject : SmartParkingSystem;
        objective { verify freeSpacesPerLevelDisplay; }
    }

    verification licencePlateReadingTest {
        subject testSubject : SmartParkingSystem;
        objective { verify licencePlateReading; }
    }

    verification barrierClosedWhenFullTest {
        subject testSubject : SmartParkingSystem;
        objective { verify barrierClosedWhenFull; }
    }

    verification typicalWeekdayLoadTest {
        subject testSubject : SmartParkingSystem;
        objective { verify typicalWeekdayLoad; }
    }

    verification mobileAppFreeSpacesTest {
        subject testSubject : SmartParkingSystem;
        objective { verify mobileAppFreeSpaces; }
    }

    verification transmitParkingDurationTest {
        subject testSubject : SmartParkingSystem;
        objective { verify transmitParkingDuration; }
    }

    verification occupancyUpdateTimeTest {
        subject testSubject : SmartParkingSystem;
        objective { verify occupancyUpdateTime; }
    }

    verification plateRecognitionRateTest {
        subject testSubject : SmartParkingSystem;
        objective { verify plateRecognitionRate; }
    }

    verification sensorTemperatureRangeTest {
        subject testSubject : SmartParkingSystem;
        objective { verify sensorTemperatureRange; }
    }

    verification plateDataRetentionTest {
        subject testSubject : SmartParkingSystem;
        objective { verify plateDataRetention; }
    }
}
```