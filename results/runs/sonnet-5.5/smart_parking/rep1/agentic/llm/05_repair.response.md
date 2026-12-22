```sysml
package SmartCarParkSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def SpaceOccupancyState;
    item def LevelFreeCount;
    item def FullStatus;
    item def PlateEvent;
    item def BarrierCommand;
    item def OccupancyQuery;
    item def OccupancyAnswer;
    item def ParkingDurationRecord;
    item def PaymentStatus;

    // ---------------- Ports ----------------
    port def SpaceStatePort {
        out item occupancyState : SpaceOccupancyState;
    }
    port def OccupancyFigurePort {
        out item count : LevelFreeCount;
    }
    port def FullStatusPort {
        out item status : FullStatus;
    }
    port def PlateEventPort {
        out item plateEvent : PlateEvent;
    }
    port def BarrierControlPort {
        out item command : BarrierCommand;
    }
    port def PaymentTransferPort {
        out item durationRecord : ParkingDurationRecord;
        in item paymentStatus : PaymentStatus;
    }
    port def DriverAppPort {
        out item query : OccupancyQuery;
        in item answer : OccupancyAnswer;
    }

    // ---------------- Interfaces ----------------
    interface def SpaceStateInterface {
        end sourceEnd : SpaceStatePort;
        end targetEnd : ~SpaceStatePort;
    }
    interface def OccupancyFigureInterface {
        end sourceEnd : OccupancyFigurePort;
        end targetEnd : ~OccupancyFigurePort;
    }
    interface def FullStatusInterface {
        end sourceEnd : FullStatusPort;
        end targetEnd : ~FullStatusPort;
    }
    interface def PlateEventInterface {
        end sourceEnd : PlateEventPort;
        end targetEnd : ~PlateEventPort;
    }
    interface def BarrierControlInterface {
        end sourceEnd : BarrierControlPort;
        end targetEnd : ~BarrierControlPort;
    }
    interface def PaymentTransferInterface {
        end sourceEnd : PaymentTransferPort;
        end targetEnd : ~PaymentTransferPort;
    }
    interface def DriverAppInterface {
        end sourceEnd : DriverAppPort;
        end targetEnd : ~DriverAppPort;
    }

    // ---------------- Component definitions ----------------
    part def SpaceSensor {
        port occupancyOut : SpaceStatePort;
        // temperatures in degrees Celsius (plain Real values)
        attribute minOperatingTemperature : Real = -20;
        attribute maxOperatingTemperature : Real = 50;
    }
    part def OccupancyManager {
        port sensorIn : ~SpaceStatePort;
        port displayOut : OccupancyFigurePort;
        port appOut : OccupancyFigurePort;
        port fullStatusOut : FullStatusPort;
        attribute maxDisplayUpdateDelay : DurationValue = 5 [s];
    }
    part def LevelDisplay {
        port figuresIn : ~OccupancyFigurePort;
    }
    part def MobileApp {
        port figuresIn : ~OccupancyFigurePort;
        port userIo : ~DriverAppPort;
    }
    part def PlateReader {
        port accessPlateOut : PlateEventPort;
        port sessionPlateOut : PlateEventPort;
        // percent of passages in daylight
        attribute daylightRecognitionRate : Real = 98;
    }
    part def AccessController {
        port plateIn : ~PlateEventPort;
        port fullStatusIn : ~FullStatusPort;
        port barrierCmdOut : BarrierControlPort;
    }
    part def EntryBarrier {
        port cmdIn : ~BarrierControlPort;
    }
    part def ParkingSessionManager {
        port plateIn : ~PlateEventPort;
        port paymentIo : PaymentTransferPort;
        attribute plateDataRetention : DurationValue = 24 [h];
    }
    part def Driver {
        port appPort : DriverAppPort;
    }
    part def CityPaymentPlatform {
        port durationIo : ~PaymentTransferPort;
    }

    // ---------------- System ----------------
    part def SmartCarParkSystem {
        part spaceSensor : SpaceSensor [1..*];
        part occupancyManager : OccupancyManager;
        part levelDisplay : LevelDisplay [1..*];
        part mobileApp : MobileApp;
        part plateReader : PlateReader [2];
        part accessController : AccessController;
        part entryBarrier : EntryBarrier;
        part parkingSessionManager : ParkingSessionManager;

        // external actors (outside the system boundary)
        part driver : Driver;
        part cityPaymentPlatform : CityPaymentPlatform;

        interface sensorToOccupancy : SpaceStateInterface connect
            sourceEnd ::> spaceSensor.occupancyOut to targetEnd ::> occupancyManager.sensorIn;
        interface occupancyToDisplay : OccupancyFigureInterface connect
            sourceEnd ::> occupancyManager.displayOut to targetEnd ::> levelDisplay.figuresIn;
        interface occupancyToApp : OccupancyFigureInterface connect
            sourceEnd ::> occupancyManager.appOut to targetEnd ::> mobileApp.figuresIn;
        interface occupancyToAccess : FullStatusInterface connect
            sourceEnd ::> occupancyManager.fullStatusOut to targetEnd ::> accessController.fullStatusIn;
        interface readerToAccess : PlateEventInterface connect
            sourceEnd ::> plateReader.accessPlateOut to targetEnd ::> accessController.plateIn;
        interface readerToSession : PlateEventInterface connect
            sourceEnd ::> plateReader.sessionPlateOut to targetEnd ::> parkingSessionManager.plateIn;
        interface accessToBarrier : BarrierControlInterface connect
            sourceEnd ::> accessController.barrierCmdOut to targetEnd ::> entryBarrier.cmdIn;
        interface sessionToPayment : PaymentTransferInterface connect
            sourceEnd ::> parkingSessionManager.paymentIo to targetEnd ::> cityPaymentPlatform.durationIo;
        interface driverToApp : DriverAppInterface connect
            sourceEnd ::> driver.appPort to targetEnd ::> mobileApp.userIo;
    }

    part smartCarParkSystem : SmartCarParkSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> spaceOccupancySensor {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
    }

    requirement <'R-002'> freeSpacesPerLevelDisplay {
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

    requirement <'R-007'> occupancyUpdateDelay {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        subject manager : OccupancyManager;
        attribute maxUpdateDelay : DurationValue = 5 [s];
        require constraint { manager.maxDisplayUpdateDelay <= maxUpdateDelay }
    }

    requirement <'R-008'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject reader : PlateReader;
        attribute minRecognitionRate : Real = 98;
        require constraint { reader.daylightRecognitionRate >= minRecognitionRate }
    }

    requirement <'R-009'> sensorOperatingTemperature {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sensor : SpaceSensor;
        attribute lowerLimit : Real = -20;
        attribute upperLimit : Real = 50;
        require constraint { sensor.minOperatingTemperature <= lowerLimit }
        require constraint { sensor.maxOperatingTemperature >= upperLimit }
    }

    requirement <'R-010'> plateDataDeletion {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject sessionManager : ParkingSessionManager;
        attribute retentionPeriod : DurationValue = 24 [h];
        require constraint { sessionManager.plateDataRetention == retentionPeriod }
    }

    // ---------------- Satisfaction ----------------
    satisfy spaceOccupancySensor by smartCarParkSystem.spaceSensor;

    satisfy freeSpacesPerLevelDisplay by smartCarParkSystem.levelDisplay;
    satisfy freeSpacesPerLevelDisplay by smartCarParkSystem.occupancyManager;

    satisfy licencePlateReading by smartCarParkSystem.plateReader;

    satisfy entryBarrierWhenFull by smartCarParkSystem.accessController;
    satisfy entryBarrierWhenFull by smartCarParkSystem.entryBarrier;

    satisfy mobileAppFreeSpaces by smartCarParkSystem.mobileApp;
    satisfy mobileAppFreeSpaces by smartCarParkSystem.occupancyManager;

    satisfy parkingDurationTransmission by smartCarParkSystem.parkingSessionManager;

    satisfy occupancyUpdateDelay by smartCarParkSystem.occupancyManager;

    satisfy plateRecognitionRate by smartCarParkSystem.plateReader;

    satisfy sensorOperatingTemperature by smartCarParkSystem.spaceSensor;

    satisfy plateDataDeletion by smartCarParkSystem.parkingSessionManager;

    // ---------------- Verification ----------------
    verification verifySpaceDetection {
        doc /* Test: park and remove a vehicle at sample spaces and check that the sensor state matches. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify spaceOccupancySensor;
        }
    }

    verification verifyLevelDisplay {
        doc /* Demonstration: change the occupancy on several levels and check that each display shows the correct free count. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify freeSpacesPerLevelDisplay;
        }
    }

    verification verifyPlateReading {
        doc /* Demonstration: drive vehicles through entry and exit and check that a plate event is produced for each. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify licencePlateReading;
        }
    }

    verification verifyFullBarrierBehaviour {
        doc /* Test: with the car park full, the barrier stays closed for a non-season vehicle and opens for a valid season-ticket vehicle. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify entryBarrierWhenFull;
        }
    }

    verification verifyMobileAppCount {
        doc /* Demonstration: query the mobile app and compare the shown free count with the actual occupancy. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify mobileAppFreeSpaces;
        }
    }

    verification verifyDurationTransmission {
        doc /* Test: run an entry and exit with a known stay and check that the platform receives the correct duration on exit. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify parkingDurationTransmission;
        }
    }

    verification verifyUpdateLatency {
        doc /* Test: toggle space states and measure the time to display and app update; at most 5 s. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify occupancyUpdateDelay;
        }
    }

    verification verifyRecognitionRate {
        doc /* Test: run a statistically sufficient set of daylight passages and check at least 98 percent are read correctly. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify plateRecognitionRate;
        }
    }

    verification verifySensorTemperatureRange {
        doc /* Test: test sensors in an environmental chamber from -20 °C to 50 °C and check detection works across the range. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify sensorOperatingTemperature;
        }
    }

    verification verifyPlateDataDeletion {
        doc /* Test: check plate data is deleted 24 h after departure when paid and retained while payment is outstanding, using a clock-controlled test. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify plateDataDeletion;
        }
    }
}
```