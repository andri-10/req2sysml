```sysml
package SmartParkingGuidance {

    private import ScalarValues::*;

    // ------------------------------------------------------------------
    // Enumerations and items
    // ------------------------------------------------------------------

    enum def OccupancyState {
        enum occupied;
        enum vacant;
    }

    enum def BarrierState {
        enum open;
        enum closed;
    }

    enum def TicketType {
        enum standard;
        enum seasonTicket;
    }

    item def OccupancyReport {
        attribute levelNumber : Integer;
        attribute freeSpaces : Integer;
    }

    item def ParkingDurationRecord {
        attribute licencePlate : String;
        attribute durationMinutes : Real;
    }

    item def PlateRecord {
        attribute licencePlate : String;
        attribute entryTime : String;
        attribute exitTime : String;
        attribute paymentOutstanding : Boolean;
    }

    // ------------------------------------------------------------------
    // Ports (defined from the provider's perspective)
    // ------------------------------------------------------------------

    port def OccupancyPort {
        out item occupancyState : OccupancyState;
    }

    port def OccupancyReportPort {
        out item report : OccupancyReport;
    }

    port def PlateReadPort {
        out item plate : PlateRecord;
    }

    port def BarrierCommandPort {
        out item barrierCommand : BarrierState;
    }

    port def DurationTransferPort {
        out item durationRecord : ParkingDurationRecord;
    }

    // ------------------------------------------------------------------
    // Structural part definitions
    // ------------------------------------------------------------------

    part def SpaceSensor {
        attribute minOperatingTempC : Real = -20.0;
        attribute maxOperatingTempC : Real = 50.0;
        port occupancyOut : OccupancyPort;
    }

    part def ParkingSpace {
        part sensor : SpaceSensor;
    }

    part def LevelDisplay {
        attribute levelNumber : Integer;
        port reportIn : ~OccupancyReportPort;
    }

    part def ParkingLevel {
        attribute levelNumber : Integer;
        part spaces : ParkingSpace[80];
        part display : LevelDisplay;
        port occupancyOut : OccupancyPort;     // aggregated sensor state of the level
        port reportIn : ~OccupancyReportPort;  // free-space report from controller
        connect reportIn to display.reportIn;
    }

    part def LicencePlateReader {
        attribute daylightRecognitionRate : Real;
        port plateOut : PlateReadPort;
    }

    part def EntryBarrier {
        attribute barrierState : BarrierState;
        port commandIn : ~BarrierCommandPort;
    }

    part def PlateDataStore {
        attribute retentionHoursAfterExit : Real = 24.0;
        port plateIn : ~PlateReadPort;
    }

    part def MobileAppService {
        port reportIn : ~OccupancyReportPort;
    }

    part def ParkingController {
        attribute fullThreshold : Integer = 400;
        attribute freeSpaceTotal : Integer;
        port occupancyIn : ~OccupancyPort;
        port reportOut : OccupancyReportPort;
        port barrierCmdOut : BarrierCommandPort;
        port entryPlateIn : ~PlateReadPort;
        port exitPlateIn : ~PlateReadPort;
        port plateStoreOut : PlateReadPort;
        port durationOut : DurationTransferPort;
    }

    part def CarPark {
        attribute totalSpaces : Integer = 400;
        attribute levelCount : Integer = 5;
        part level1 : ParkingLevel;
        part level2 : ParkingLevel;
        part level3 : ParkingLevel;
        part level4 : ParkingLevel;
        part level5 : ParkingLevel;
        part entryBarrier : EntryBarrier;
        part entryPlateReader : LicencePlateReader;
        part exitPlateReader : LicencePlateReader;
        part controller : ParkingController;
        part plateStore : PlateDataStore;
        part mobileApp : MobileAppService;

        // Sensor state aggregation to controller
        connect level1.occupancyOut to controller.occupancyIn;
        connect level2.occupancyOut to controller.occupancyIn;
        connect level3.occupancyOut to controller.occupancyIn;
        connect level4.occupancyOut to controller.occupancyIn;
        connect level5.occupancyOut to controller.occupancyIn;

        // Free-space reports to displays and mobile app
        connect controller.reportOut to level1.reportIn;
        connect controller.reportOut to level2.reportIn;
        connect controller.reportOut to level3.reportIn;
        connect controller.reportOut to level4.reportIn;
        connect controller.reportOut to level5.reportIn;
        connect controller.reportOut to mobileApp.reportIn;

        // Barrier, plate reading and plate storage
        connect controller.barrierCmdOut to entryBarrier.commandIn;
        connect entryPlateReader.plateOut to controller.entryPlateIn;
        connect exitPlateReader.plateOut to controller.exitPlateIn;
        connect controller.plateStoreOut to plateStore.plateIn;
    }

    part def CityPaymentPlatform {
        // Existing external city payment platform
        port durationIn : ~DurationTransferPort;
    }

    part def Vehicle {
        attribute licencePlate : String;
        attribute ticketType : TicketType;
        attribute paymentOutstanding : Boolean = false;
    }

    part def SmartParkingGuidanceSystem {
        // System-level properties used by requirement constraints
        attribute sensorsPerSpaceInstalled : Boolean;
        attribute openHoursPerDay : Real;
        attribute freeSpaceDisplayPerLevel : Boolean;
        attribute plateReadAtEntryAndExit : Boolean;
        attribute barrierClosedWhenFull : Boolean;
        attribute typicalDailyVehicles : Integer;
        attribute mobileFreeSpaceQueryAvailable : Boolean;
        attribute durationTransmittedOnExit : Boolean;
        attribute displayUpdateLatencyS : Real;
        attribute plateRecognitionRateDaylight : Real;
        attribute sensorMinOperatingTempC : Real;
        attribute sensorMaxOperatingTempC : Real;
        attribute plateRetentionHoursAfterExit : Real;

        part carPark : CarPark;
    }

    part def ParkingContext {
        part smartParkingSystem : SmartParkingGuidanceSystem;
        part cityPayment : CityPaymentPlatform;

        connect smartParkingSystem.carPark.controller.durationOut to cityPayment.durationIn;
    }

    // ------------------------------------------------------------------
    // Requirements (short names = original requirement IDs, R-001 ... R-012)
    // ------------------------------------------------------------------

    requirement <'R-001'> r001SpaceSensing {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.sensorsPerSpaceInstalled == true }
    }

    requirement <'R-002'> r002OpenHours {
        doc /* The car park is open 24 hours a day. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.openHoursPerDay == 24.0 }
    }

    requirement <'R-003'> r003FreeSpaceDisplayPerLevel {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.freeSpaceDisplayPerLevel == true }
    }

    requirement <'R-004'> r004PlateReadEntryExit {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.plateReadAtEntryAndExit == true }
    }

    requirement <'R-005'> r005BarrierClosedWhenFull {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.barrierClosedWhenFull == true }
    }

    requirement <'R-006'> r006ThroughputContext {
        doc /* Approximately 3,000 vehicles use the car park on a typical weekday. */
        subject sut : SmartParkingGuidanceSystem;
        attribute expectedDailyVehicles : Integer = 3000;
        require constraint { sut.typicalDailyVehicles >= expectedDailyVehicles }
    }

    requirement <'R-007'> r007MobileFreeSpaceQuery {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.mobileFreeSpaceQueryAvailable == true }
    }

    requirement <'R-008'> r008DurationTransmission {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
        subject sut : SmartParkingGuidanceSystem;
        require constraint { sut.durationTransmittedOnExit == true }
    }

    requirement <'R-009'> r009DisplayUpdateLatency {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        subject sut : SmartParkingGuidanceSystem;
        attribute maxUpdateLatencyS : Real = 5.0;
        require constraint { sut.displayUpdateLatencyS <= maxUpdateLatencyS }
    }

    requirement <'R-010'> r010PlateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject sut : SmartParkingGuidanceSystem;
        attribute minRecognitionRate : Real = 0.98;
        require constraint { sut.plateRecognitionRateDaylight >= minRecognitionRate }
    }

    requirement <'R-011'> r011SensorTemperatureRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sut : SmartParkingGuidanceSystem;
        attribute requiredMinC : Real = -20.0;
        attribute requiredMaxC : Real = 50.0;
        require constraint {
            sut.sensorMinOperatingTempC <= requiredMinC and sut.sensorMaxOperatingTempC >= requiredMaxC
        }
    }

    requirement <'R-012'> r012PlateDataDeletion {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject sut : SmartParkingGuidanceSystem;
        attribute retentionHours : Real = 24.0;
        require constraint { sut.plateRetentionHoursAfterExit == retentionHours }
    }

    // ------------------------------------------------------------------
    // Satisfaction relationships
    // ------------------------------------------------------------------

    part def SatisfactionAllocation {
        // Placed in the context so that satisfy statements resolve against the system structure
    }

    // Satisfy statements are attached to the context part to resolve structural targets
    part def ParkingContextSatisfaction {
        part ctx : ParkingContext;
    }

    satisfy r001SpaceSensing by ParkingContext::smartParkingSystem.carPark.level1.spaces;
    satisfy r002OpenHours by ParkingContext::smartParkingSystem.carPark.controller;
    satisfy r003FreeSpaceDisplayPerLevel by ParkingContext::smartParkingSystem.carPark.level1.display;
    satisfy r004PlateReadEntryExit by ParkingContext::smartParkingSystem.carPark.entryPlateReader;
    satisfy r005BarrierClosedWhenFull by ParkingContext::smartParkingSystem.carPark.entryBarrier;
    satisfy r006ThroughputContext by ParkingContext::smartParkingSystem;
    satisfy r007MobileFreeSpaceQuery by ParkingContext::smartParkingSystem.carPark.mobileApp;
    satisfy r008DurationTransmission by ParkingContext::smartParkingSystem.carPark.controller;
    satisfy r009DisplayUpdateLatency by ParkingContext::smartParkingSystem.carPark.controller;
    satisfy r010PlateRecognitionRate by ParkingContext::smartParkingSystem.carPark.entryPlateReader;
    satisfy r011SensorTemperatureRange by ParkingContext::smartParkingSystem.carPark.level1.spaces;
    satisfy r012PlateDataDeletion by ParkingContext::smartParkingSystem.carPark.plateStore;

    // ------------------------------------------------------------------
    // Verification cases
    // ------------------------------------------------------------------

    verification verifyR001SpaceSensing {
        doc /* Method: Inspection. Acceptance: all 400 spaces have an occupancy sensor. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r001SpaceSensing; }
    }

    verification verifyR002OpenHours {
        doc /* Method: Test. Acceptance: barrier and display remain operational over a continuous 24-hour run. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r002OpenHours; }
    }

    verification verifyR003FreeSpaceDisplayPerLevel {
        doc /* Method: Demonstration. Acceptance: each level entrance display shows its correct free-space count. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r003FreeSpaceDisplayPerLevel; }
    }

    verification verifyR004PlateReadEntryExit {
        doc /* Method: Test. Acceptance: plate is captured for every entry and exit passage in a test run. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r004PlateReadEntryExit; }
    }

    verification verifyR005BarrierClosedWhenFull {
        doc /* Method: Test. Acceptance: barrier stays closed at 400 occupied spaces, opens only for valid season tickets. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r005BarrierClosedWhenFull; }
    }

    verification verifyR006ThroughputContext {
        doc /* Method: Analysis. Acceptance: traffic model confirms approximately 3,000 vehicles per typical weekday. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r006ThroughputContext; }
    }

    verification verifyR007MobileFreeSpaceQuery {
        doc /* Method: Test. Acceptance: mobile app returns the current free-space count before arrival. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r007MobileFreeSpaceQuery; }
    }

    verification verifyR008DurationTransmission {
        doc /* Method: Test. Acceptance: duration record reaches the payment platform for each exit. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r008DurationTransmission; }
    }

    verification verifyR009DisplayUpdateLatency {
        doc /* Method: Test. Acceptance: display updates within 5 s of a space state change in all test cases. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r009DisplayUpdateLatency; }
    }

    verification verifyR010PlateRecognitionRate {
        doc /* Method: Test. Acceptance: at least 98 percent correct recognition across a daylight passage sample. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r010PlateRecognitionRate; }
    }

    verification verifyR011SensorTemperatureRange {
        doc /* Method: Test. Acceptance: sensors pass functional tests at -20 °C and 50 °C in an environmental chamber. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r011SensorTemperatureRange; }
    }

    verification verifyR012PlateDataDeletion {
        doc /* Method: Inspection and Test. Acceptance: plate records are deleted 24 h after exit unless payment is outstanding. */
        subject sut : SmartParkingGuidanceSystem;
        objective { verify requirement r012PlateDataDeletion; }
    }
}
```