```sysml
package SmartParkingGuidanceModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // Context, not a requirement: approximately 3,000 vehicles use the car park on a typical weekday.
    // Context, not a requirement: payment is handled by the existing city payment platform.

    // ---------------- Items ----------------
    item def OccupancyStatus;
    item def FreeSpaceCount;
    item def PlateRead;
    item def ParkingDuration;
    item def BarrierCommand;

    // ---------------- Ports ----------------
    port def OccupancyPort {
        out item status : OccupancyStatus;
    }
    port def CountPort {
        out item count : FreeSpaceCount;
    }
    port def PlatePort {
        out item plate : PlateRead;
    }
    port def DurationPort {
        out item duration : ParkingDuration;
    }
    port def BarrierPort {
        out item command : BarrierCommand;
    }

    // ---------------- Structure ----------------
    part def SpaceSensor {
        port statusOut : OccupancyPort;
        attribute ambientTemperature : TemperatureValue;
    }
    part def LevelDisplay {
        port countIn : ~CountPort;
        attribute updateDelay : DurationValue;
    }
    part def LicencePlateReader {
        port plateOut : PlatePort;
        attribute recognitionRate : Real;
    }
    part def EntryBarrier {
        port commandIn : ~BarrierPort;
    }
    part def ParkingController {
        port statusIn : ~OccupancyPort;
        port countOut : CountPort;
        port plateInEntry : ~PlatePort;
        port plateInExit : ~PlatePort;
        port commandOut : BarrierPort;
        port durationOut : DurationPort;
    }
    part def MobileApp {
        port countIn : ~CountPort;
    }
    part def PaymentInterface {
        port durationIn : ~DurationPort;
    }
    part def PlateDataStore {
        attribute retentionPeriod : DurationValue = 24 [h];
    }
    part def CarParkSystem {
        attribute openingHours : DurationValue = 24 [h];

        part spaceSensors : SpaceSensor [400];
        part levelDisplays : LevelDisplay [5];
        part entryReader : LicencePlateReader;
        part exitReader : LicencePlateReader;
        part entryBarrier : EntryBarrier;
        part controller : ParkingController;
        part mobileApp : MobileApp;
        part paymentInterface : PaymentInterface;
        part plateDataStore : PlateDataStore;

        connect controller.commandOut to entryBarrier.commandIn;
        connect entryReader.plateOut to controller.plateInEntry;
        connect exitReader.plateOut to controller.plateInExit;
        connect controller.countOut to mobileApp.countIn;
        connect controller.durationOut to paymentInterface.durationIn;
    }

    part carPark : CarParkSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> spaceSensing {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
    }

    requirement <'R-002'> continuousOperation {
        doc /* The car park is open 24 hours a day. */
        subject facility : CarParkSystem;
        attribute requiredOpeningHours : DurationValue = 24 [h];
        require constraint { facility.openingHours >= requiredOpeningHours }
    }

    requirement <'R-003'> freeSpaceDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
    }

    requirement <'R-004'> licencePlateReading {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
    }

    requirement <'R-005'> entryBarrierControl {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
    }

    requirement <'R-006'> mobileFreeSpaceCheck {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
    }

    requirement <'R-007'> durationTransmission {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
    }

    requirement <'R-008'> occupancyUpdateTime {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        subject levelDisplay : LevelDisplay;
        attribute maxUpdateDelay : DurationValue = 5 [s];
        require constraint { levelDisplay.updateDelay <= maxUpdateDelay }
    }

    requirement <'R-009'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject reader : LicencePlateReader;
        attribute minRecognitionRate : Real = 0.98;
        require constraint { reader.recognitionRate >= minRecognitionRate }
    }

    requirement <'R-010'> sensorTemperatureRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sensor : SpaceSensor;
        attribute minOperatingTemperature : TemperatureValue = 253.15 [K];
        attribute maxOperatingTemperature : TemperatureValue = 323.15 [K];
        require constraint {
            sensor.ambientTemperature >= minOperatingTemperature and
            sensor.ambientTemperature <= maxOperatingTemperature
        }
    }

    requirement <'R-011'> plateDataRetention {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject store : PlateDataStore;
        attribute maxRetentionPeriod : DurationValue = 24 [h];
        require constraint { store.retentionPeriod <= maxRetentionPeriod }
    }

    // ---------------- Satisfaction ----------------
    satisfy spaceSensing by carPark.spaceSensors;

    satisfy continuousOperation by carPark.controller;

    satisfy freeSpaceDisplay by carPark.levelDisplays;
    satisfy freeSpaceDisplay by carPark.controller;

    satisfy licencePlateReading by carPark.entryReader;
    satisfy licencePlateReading by carPark.exitReader;

    satisfy entryBarrierControl by carPark.controller;
    satisfy entryBarrierControl by carPark.entryBarrier;

    satisfy mobileFreeSpaceCheck by carPark.mobileApp;

    satisfy durationTransmission by carPark.controller;
    satisfy durationTransmission by carPark.paymentInterface;

    satisfy occupancyUpdateTime by carPark.controller;
    satisfy occupancyUpdateTime by carPark.levelDisplays;

    satisfy plateRecognitionRate by carPark.entryReader;
    satisfy plateRecognitionRate by carPark.exitReader;

    satisfy sensorTemperatureRange by carPark.spaceSensors;

    satisfy plateDataRetention by carPark.plateDataStore;

    // ---------------- Verification ----------------
    verification sensingAndDisplayTest {
        subject testSubject : CarParkSystem;
        objective {
            verify spaceSensing;
            verify freeSpaceDisplay;
            verify occupancyUpdateTime;
            verify sensorTemperatureRange;
        }
    }

    verification plateAndBarrierTest {
        subject testSubject : CarParkSystem;
        objective {
            verify licencePlateReading;
            verify plateRecognitionRate;
            verify entryBarrierControl;
            verify plateDataRetention;
        }
    }

    verification operationTest {
        subject testSubject : CarParkSystem;
        objective {
            verify continuousOperation;
            verify mobileFreeSpaceCheck;
            verify durationTransmission;
        }
    }
}
```