```sysml
package SmartParkingGuidanceSystem {
    import ScalarValues::*;

    doc /* Context taken from the source document (not requirements, so no requirement usage):
          - The municipal car park has 400 spaces on five levels.
          - The car park is open 24 hours a day.
          - About 3,000 vehicles use it on a typical weekday.
          - Payment is handled by the existing city payment platform (external system).
          Requirement IDs R-001 ... R-010 are assigned in document order because the source has no IDs. */

    // ---------- Port definitions ----------
    port def OccupancyPort { out attribute occupied : Boolean; }
    port def FreeSpacesPort { attribute freeSpaces : Integer; }
    port def PlateDataPort { attribute plate : String; attribute isEntry : Boolean; }
    port def BarrierCommandPort { attribute open : Boolean; }
    port def DurationPort { attribute plate : String; attribute durationMinutes : Real; }
    port def AppQueryPort { attribute freeSpaces : Integer; }

    // ---------- Part definitions ----------
    part def Vehicle { attribute plate : String; attribute hasValidSeasonTicket : Boolean; }

    part def SpaceSensor {
        attribute minOperatingTempC : Real = -20;
        attribute maxOperatingTempC : Real = 50;
        port occ : OccupancyPort;
    }

    part def ParkingSpace {
        attribute occupied : Boolean;
        part sensor : SpaceSensor;
    }

    part def LevelDisplay { port freeIn : FreeSpacesPort; }

    part def Level {
        attribute freeSpaces : Integer;
        part spaces : ParkingSpace[1..*];
        part display : LevelDisplay;
        port occOut : OccupancyPort;
    }

    part def PlateReader { port plateOut : PlateDataPort; }

    part def EntryBarrier { port cmd : BarrierCommandPort; }

    part def MobileApp { port query : AppQueryPort; }

    part def PaymentPlatform { port durationIn : DurationPort; }

    part def CentralController {
        attribute totalSpaces : Integer = 400;
        attribute freeSpacesTotal : Integer;
        attribute plateRetentionHours : Real = 24;
        port occIn : ~OccupancyPort;
        port plateIn : ~PlateDataPort;
        port barrierCmd : ~BarrierCommandPort;
        port durationOut : ~DurationPort;
        port displayOut : ~FreeSpacesPort;
        port appOut : ~AppQueryPort;
    }

    part def CarPark {
        attribute numberOfLevels : Integer = 5;
        attribute numberOfSpaces : Integer = 400;
        attribute openingHoursPerDay : Integer = 24;
        part levels : Level[5];
        part entryPlateReader : PlateReader;
        part exitPlateReader : PlateReader;
        part entryBarrier : EntryBarrier;
        part controller : CentralController;
        part mobileApp : MobileApp;
        part paymentPlatform : PaymentPlatform;

        connect levels.occOut to controller.occIn;
        connect entryPlateReader.plateOut to controller.plateIn;
        connect entryBarrier.cmd to controller.barrierCmd;
        connect controller.durationOut to paymentPlatform.durationIn;
        connect controller.displayOut to levels.display.freeIn;
        connect controller.appOut to mobileApp.query;
    }

    part carPark : CarPark;

    // ---------- Requirements ----------
    requirement <'R-001'> spaceSensor {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
        attribute spacesWithSensor : Integer;
        attribute totalSpaces : Integer;
        require constraint { spacesWithSensor == totalSpaces }
    }

    requirement <'R-002'> freeSpacesPerLevelDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
        attribute levelsWithDisplay : Integer;
        attribute numberOfLevels : Integer;
        require constraint { levelsWithDisplay == numberOfLevels }
    }

    requirement <'R-003'> licencePlateReading {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
        attribute passagesRead : Integer;
        attribute passagesTotal : Integer;
        require constraint { passagesRead == passagesTotal }
    }

    requirement <'R-004'> barrierClosedWhenFull {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
        attribute carParkFull : Boolean;
        attribute validSeasonTicket : Boolean;
        attribute barrierOpen : Boolean;
        require constraint { (carParkFull and not validSeasonTicket) implies not barrierOpen }
    }

    requirement <'R-005'> mobileAppFreeSpaces {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
        attribute appFreeSpaces : Integer;
        attribute actualFreeSpaces : Integer;
        require constraint { appFreeSpaces == actualFreeSpaces }
    }

    requirement <'R-006'> transmitParkingDuration {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
        attribute durationsTransmitted : Integer;
        attribute vehiclesLeft : Integer;
        require constraint { durationsTransmitted == vehiclesLeft }
    }

    requirement <'R-007'> occupancyUpdateTime {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        attribute maxUpdateDelayS : Real = 5;
        attribute actualUpdateDelayS : Real;
        require constraint { actualUpdateDelayS <= maxUpdateDelayS }
    }

    requirement <'R-008'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        attribute minRecognitionPercent : Real = 98;
        attribute actualRecognitionPercent : Real;
        require constraint { actualRecognitionPercent >= minRecognitionPercent }
    }

    requirement <'R-009'> sensorTemperatureRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        attribute minTempC : Real = -20;
        attribute maxTempC : Real = 50;
        attribute sensorOperatingMinC : Real;
        attribute sensorOperatingMaxC : Real;
        require constraint { sensorOperatingMinC <= minTempC and sensorOperatingMaxC >= maxTempC }
    }

    requirement <'R-010'> plateDataDeletion {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        attribute retentionLimitHours : Real = 24;
        attribute hoursSinceDeparture : Real;
        attribute paymentOutstanding : Boolean;
        attribute plateDataDeleted : Boolean;
        require constraint { (hoursSinceDeparture >= retentionLimitHours and not paymentOutstanding) implies plateDataDeleted }
    }

    // ---------- Satisfaction ----------
    satisfy 'R-001' by carPark.levels;
    satisfy 'R-002' by carPark.levels;
    satisfy 'R-003' by carPark.entryPlateReader;
    satisfy 'R-004' by carPark.entryBarrier;
    satisfy 'R-005' by carPark.mobileApp;
    satisfy 'R-006' by carPark.controller;
    satisfy 'R-007' by carPark.controller;
    satisfy 'R-008' by carPark.exitPlateReader;
    satisfy 'R-009' by carPark.levels;
    satisfy 'R-010' by carPark.controller;

    // ---------- Verification cases ----------
    verification def VerifySpaceSensor {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-001'; }
    }
    verification def VerifyLevelDisplay {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-002'; }
    }
    verification def VerifyPlateReading {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-003'; }
    }
    verification def VerifyBarrierWhenFull {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-004'; }
    }
    verification def VerifyMobileApp {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-005'; }
    }
    verification def VerifyDurationTransmission {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-006'; }
    }
    verification def VerifyUpdateTime {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-007'; }
    }
    verification def VerifyRecognitionRate {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-008'; }
    }
    verification def VerifySensorTemperature {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-009'; }
    }
    verification def VerifyPlateDeletion {
        subject carParkUnderTest : CarPark;
        objective { verify 'R-010'; }
    }

    verification verifySpaceSensor : VerifySpaceSensor;
    verification verifyLevelDisplay : VerifyLevelDisplay;
    verification verifyPlateReading : VerifyPlateReading;
    verification verifyBarrierWhenFull : VerifyBarrierWhenFull;
    verification verifyMobileApp : VerifyMobileApp;
    verification verifyDurationTransmission : VerifyDurationTransmission;
    verification verifyUpdateTime : VerifyUpdateTime;
    verification verifyRecognitionRate : VerifyRecognitionRate;
    verification verifySensorTemperature : VerifySensorTemperature;
    verification verifyPlateDeletion : VerifyPlateDeletion;
}
```