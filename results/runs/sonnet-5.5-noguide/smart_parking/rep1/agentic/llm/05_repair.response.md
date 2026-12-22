```sysml
package SmartCarParkModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------- Items ----------
    item def SpaceStateReport;
    item def LevelFreeSpaceCount;
    item def CarParkFullStatus;
    item def PlateReadEvent;
    item def SeasonTicketQuery;
    item def SeasonTicketResult;
    item def BarrierCommand;
    item def ParkingDurationReport;
    item def FreeSpaceInfo;

    // ---------- Port definitions ----------
    port def SpaceStatePort {
        out item report : SpaceStateReport;
    }
    port def FreeSpaceCountPort {
        out item count : LevelFreeSpaceCount;
    }
    port def FullStatusPort {
        out item status : CarParkFullStatus;
    }
    port def PlateEventPort {
        out item plateEvent : PlateReadEvent;
    }
    port def SeasonTicketPort {
        out item query : SeasonTicketQuery;
        in item result : SeasonTicketResult;
    }
    port def BarrierCommandPort {
        out item command : BarrierCommand;
    }
    port def DurationReportPort {
        out item durationReport : ParkingDurationReport;
    }
    port def DriverInfoPort {
        out item info : FreeSpaceInfo;
    }

    // ---------- Interface definitions ----------
    interface def SpaceStateInterface {
        end supplier : SpaceStatePort;
        end consumer : ~SpaceStatePort;
    }
    interface def FreeSpaceCountInterface {
        end supplier : FreeSpaceCountPort;
        end consumer : ~FreeSpaceCountPort;
    }
    interface def FullStatusInterface {
        end supplier : FullStatusPort;
        end consumer : ~FullStatusPort;
    }
    interface def PlateEventInterface {
        end supplier : PlateEventPort;
        end consumer : ~PlateEventPort;
    }
    interface def SeasonTicketInterface {
        end requester : SeasonTicketPort;
        end provider : ~SeasonTicketPort;
    }
    interface def BarrierCommandInterface {
        end supplier : BarrierCommandPort;
        end consumer : ~BarrierCommandPort;
    }
    interface def DurationReportInterface {
        end supplier : DurationReportPort;
        end consumer : ~DurationReportPort;
    }
    interface def DriverInfoInterface {
        end supplier : DriverInfoPort;
        end consumer : ~DriverInfoPort;
    }

    // ---------- Part definitions ----------
    part def SpaceOccupancySensor {
        doc /* Detects whether a vehicle occupies one parking space. One instance per space. */
        attribute minOperatingTemperature : Real = -20;  // unit: degC
        attribute maxOperatingTemperature : Real = 50;   // unit: degC
        port stateOut : SpaceStatePort;
    }

    part def OccupancyController {
        doc /* Aggregates space states into free-space counts per level and total. */
        attribute maxDisplayUpdateDelay : DurationValue = 5 [s];
        port sensorIn : ~SpaceStatePort;
        port levelCountsOut : FreeSpaceCountPort;
        port appOut : FreeSpaceCountPort;
        port fullStatusOut : FullStatusPort;
    }

    part def LevelDisplay {
        doc /* Display at the entrance of a level showing the free spaces on that level. */
        port countsIn : ~FreeSpaceCountPort;
    }

    part def MobileApp {
        doc /* Mobile application for drivers to check the current number of free spaces. */
        port occupancyIn : ~FreeSpaceCountPort;
        port userPort : DriverInfoPort;
    }

    part def PlateReader {
        doc /* Camera with plate recognition at the entry and exit lanes. */
        attribute minDaylightRecognitionRate : Real = 98;  // unit: percent
        port plateOut : PlateEventPort;
    }

    part def AccessController {
        doc /* Decides whether the entry barrier opens. */
        port plateIn : ~PlateEventPort;
        port fullStatusIn : ~FullStatusPort;
        port seasonQuery : SeasonTicketPort;
        port barrierCmdOut : BarrierCommandPort;
    }

    part def EntryBarrier {
        doc /* Physical barrier at the car park entry. */
        port cmdIn : ~BarrierCommandPort;
    }

    part def SessionManager {
        doc /* Maintains parking sessions and the season ticket register, reports durations, deletes plate data. */
        attribute plateDataRetentionHours : Real = 24;  // unit: hours
        port plateIn : ~PlateEventPort;
        port seasonService : ~SeasonTicketPort;
        port paymentOut : DurationReportPort;
    }

    part def CityPaymentPlatform {
        doc /* External city platform that receives parking durations and handles payment. */
        port durationIn : ~DurationReportPort;
    }

    part def Driver {
        doc /* External actor who checks free spaces in the app before arrival. */
        port appIn : ~DriverInfoPort;
    }

    part def SmartCarParkSystem {
        doc /* Sensor-based car park management system. */
        part spaceSensor : SpaceOccupancySensor [1..*];
        part occupancyController : OccupancyController;
        part levelDisplay : LevelDisplay [1..*];
        part mobileApp : MobileApp;
        part plateReader : PlateReader [2];
        part accessController : AccessController;
        part entryBarrier : EntryBarrier;
        part sessionManager : SessionManager;

        interface sensorToController : SpaceStateInterface
            connect spaceSensor.stateOut to occupancyController.sensorIn;
        interface controllerToDisplay : FreeSpaceCountInterface
            connect occupancyController.levelCountsOut to levelDisplay.countsIn;
        interface controllerToApp : FreeSpaceCountInterface
            connect occupancyController.appOut to mobileApp.occupancyIn;
        interface controllerToAccess : FullStatusInterface
            connect occupancyController.fullStatusOut to accessController.fullStatusIn;
        interface plateToAccess : PlateEventInterface
            connect plateReader.plateOut to accessController.plateIn;
        interface plateToSession : PlateEventInterface
            connect plateReader.plateOut to sessionManager.plateIn;
        interface accessToSession : SeasonTicketInterface
            connect accessController.seasonQuery to sessionManager.seasonService;
        interface accessToBarrier : BarrierCommandInterface
            connect accessController.barrierCmdOut to entryBarrier.cmdIn;
    }

    // ---------- Context (system plus external actors) ----------
    part def SmartCarParkContext {
        part carPark : SmartCarParkSystem;
        part cityPaymentPlatform : CityPaymentPlatform;
        part driver : Driver;

        interface sessionToPayment : DurationReportInterface
            connect carPark.sessionManager.paymentOut to cityPaymentPlatform.durationIn;
        interface appToDriver : DriverInfoInterface
            connect carPark.mobileApp.userPort to driver.appIn;
    }

    part smartCarPark : SmartCarParkContext;

    // ---------- Requirements ----------
    requirement <'R-001'> spaceSensorDetection {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
    }

    requirement <'R-002'> levelFreeSpaceDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
    }

    requirement <'R-003'> licencePlateReading {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
    }

    requirement <'R-004'> entryBarrierWhenFull {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
    }

    requirement <'R-005'> mobileAppFreeSpaces {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
    }

    requirement <'R-006'> parkingDurationTransmission {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
    }

    requirement <'R-007'> occupancyUpdateTime {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        attribute maxUpdateDelay : DurationValue = 5 [s];
        attribute actualUpdateDelay : DurationValue;
        require constraint { actualUpdateDelay <= maxUpdateDelay }
    }

    requirement <'R-008'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject reader : PlateReader;
        attribute requiredRatePercent : Real = 98;
        require constraint { reader.minDaylightRecognitionRate >= requiredRatePercent }
    }

    requirement <'R-009'> sensorTemperatureRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sensor : SpaceOccupancySensor;
        attribute lowerAmbientLimit : Real = -20;  // unit: degC
        attribute upperAmbientLimit : Real = 50;   // unit: degC
        require constraint {
            sensor.minOperatingTemperature <= lowerAmbientLimit and
            sensor.maxOperatingTemperature >= upperAmbientLimit
        }
    }

    requirement <'R-010'> plateDataDeletion {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject manager : SessionManager;
        attribute retentionHours : Real = 24;  // unit: hours
        require constraint { manager.plateDataRetentionHours == retentionHours }
    }

    // ---------- Satisfy ----------
    satisfy spaceSensorDetection by smartCarPark.carPark.spaceSensor;
    satisfy levelFreeSpaceDisplay by smartCarPark.carPark.levelDisplay;
    satisfy licencePlateReading by smartCarPark.carPark.plateReader;
    satisfy entryBarrierWhenFull by smartCarPark.carPark.accessController;
    satisfy entryBarrierWhenFull by smartCarPark.carPark.entryBarrier;
    satisfy mobileAppFreeSpaces by smartCarPark.carPark.mobileApp;
    satisfy parkingDurationTransmission by smartCarPark.carPark.sessionManager;
    satisfy occupancyUpdateTime by smartCarPark.carPark.occupancyController;
    satisfy occupancyUpdateTime by smartCarPark.carPark.levelDisplay;
    satisfy plateRecognitionRate by smartCarPark.carPark.plateReader;
    satisfy sensorTemperatureRange by smartCarPark.carPark.spaceSensor;
    satisfy plateDataDeletion by smartCarPark.carPark.sessionManager;

    // ---------- Verification cases ----------
    verification def VerifySpaceDetection {
        doc /* Park and remove a vehicle in sample spaces and check that every sensor reports the correct state. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify spaceSensorDetection; }
    }

    verification def VerifyLevelDisplay {
        doc /* Change the occupancy of a level and check that its entrance display shows the correct free-space count. (demonstration) */
        subject sut : SmartCarParkSystem;
        objective { verify levelFreeSpaceDisplay; }
    }

    verification def VerifyPlateReading {
        doc /* Drive vehicles through the entry and exit lanes and check that a plate event is produced for each passage. (demonstration) */
        subject sut : SmartCarParkSystem;
        objective { verify licencePlateReading; }
    }

    verification def VerifyFullBarrierBehaviour {
        doc /* With the car park full, check that the barrier stays closed for a non-season vehicle and opens for a valid season ticket plate. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify entryBarrierWhenFull; }
    }

    verification def VerifyMobileAppCount {
        doc /* Check that the mobile app shows the current free-space count from a remote location. (demonstration) */
        subject sut : SmartCarParkSystem;
        objective { verify mobileAppFreeSpaces; }
    }

    verification def VerifyDurationTransmission {
        doc /* Let a vehicle enter and leave and check that the platform receives the correct parking duration. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify parkingDurationTransmission; }
    }

    verification def VerifyDisplayLatency {
        doc /* Timestamp a space state change and the resulting display update, and check that the delay is at most 5 s. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify occupancyUpdateTime; }
    }

    verification def VerifyPlateRecognitionRate {
        doc /* Run a daylight passage campaign and check that at least 98 percent of plates are read correctly. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify plateRecognitionRate; }
    }

    verification def VerifySensorTemperatureRange {
        doc /* Test sensors in a climatic chamber from -20 °C to 50 °C. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify sensorTemperatureRange; }
    }

    verification def VerifyPlateDataDeletion {
        doc /* Check that plate data is deleted 24 hours after departure, and kept when payment is outstanding. (test) */
        subject sut : SmartCarParkSystem;
        objective { verify plateDataDeletion; }
    }
}
```