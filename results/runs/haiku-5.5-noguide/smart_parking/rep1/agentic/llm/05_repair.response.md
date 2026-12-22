```sysml
package CarParkManagement {

    // ---------------------------------------------------------------
    // Items
    // ---------------------------------------------------------------
    item def SpaceStateEvent;
    item def FreeSpaceCount;
    item def PlateRead;
    item def VehicleEvent;
    item def ParkingDurationReport;
    item def ParkingSession;

    // ---------------------------------------------------------------
    // Port definitions (producer side carries the out/inout item)
    // Consumers use the conjugate (~) port usage.
    // ---------------------------------------------------------------
    port def SpaceStatePort { out item spaceStateEvent : SpaceStateEvent; }
    port def FreeSpaceCountPort { out item freeSpaceCount : FreeSpaceCount; }
    port def PlateReadPort { out item plateRead : PlateRead; }
    port def VehicleEventPort { out item vehicleEvent : VehicleEvent; }
    port def DurationReportPort { out item durationReport : ParkingDurationReport; }
    port def SessionRecordPort { inout item sessionRecord : ParkingSession; }

    // ---------------------------------------------------------------
    // Component part definitions
    // ---------------------------------------------------------------
    part def SpaceSensor {
        port spaceStateOut : SpaceStatePort;
        attribute minOperatingTemperatureCelsius : ScalarValues::Real = -20;
        attribute maxOperatingTemperatureCelsius : ScalarValues::Real = 50;
    }

    part def OccupancyManager {
        port spaceStateIn : ~SpaceStatePort;
        port freeCountOut : FreeSpaceCountPort;
        attribute maxDisplayUpdateLatencySeconds : ScalarValues::Real = 5;
    }

    part def LevelDisplay {
        port freeCountIn : ~FreeSpaceCountPort;
    }

    part def MobileApp {
        port freeCountIn : ~FreeSpaceCountPort;
    }

    part def PlateReader {
        port plateOut : PlateReadPort;
        attribute minDaylightRecognitionRatePercent : ScalarValues::Real = 98;
    }

    part def BarrierController {
        port plateIn : ~PlateReadPort;
        port freeCountIn : ~FreeSpaceCountPort;
        port vehicleEventOut : VehicleEventPort;
    }

    part def ParkingSessionManager {
        port plateIn : ~PlateReadPort;
        port vehicleEventIn : ~VehicleEventPort;
        port paymentOut : DurationReportPort;
        port sessionRecordInout : SessionRecordPort;
    }

    part def LicencePlateRetentionManager {
        port sessionRecordInout : SessionRecordPort;
        attribute plateDataRetentionHours : ScalarValues::Real = 24;
    }

    // External to the system boundary
    part def CityPaymentPlatform {
        port paymentIn : ~DurationReportPort;
    }

    // ---------------------------------------------------------------
    // System definition (inside the boundary)
    // ---------------------------------------------------------------
    part def CarParkManagementSystem {
        part spaceSensor : SpaceSensor [1..*];
        part occupancyManager : OccupancyManager;
        part levelDisplay : LevelDisplay [1..*];
        part mobileApp : MobileApp;
        part plateReader : PlateReader [1..*];
        part barrierController : BarrierController [1..*];
        part parkingSessionManager : ParkingSessionManager;
        part licencePlateRetentionManager : LicencePlateRetentionManager;

        connect spaceSensor.spaceStateOut to occupancyManager.spaceStateIn;
        connect occupancyManager.freeCountOut to levelDisplay.freeCountIn;
        connect occupancyManager.freeCountOut to mobileApp.freeCountIn;
        connect occupancyManager.freeCountOut to barrierController.freeCountIn;
        connect plateReader.plateOut to barrierController.plateIn;
        connect plateReader.plateOut to parkingSessionManager.plateIn;
        connect barrierController.vehicleEventOut to parkingSessionManager.vehicleEventIn;
        connect parkingSessionManager.sessionRecordInout to licencePlateRetentionManager.sessionRecordInout;
    }

    // Context: system plus external city payment platform
    part def CarParkContext {
        part carParkSystem : CarParkManagementSystem;
        part cityPaymentPlatform : CityPaymentPlatform; // external
        connect carParkSystem.parkingSessionManager.paymentOut to cityPaymentPlatform.paymentIn;
    }

    part carParkContext : CarParkContext;

    // ---------------------------------------------------------------
    // Requirements (IDs preserved as short names)
    // ---------------------------------------------------------------
    requirement <'R-001'> spaceOccupancyDetection {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
    }

    requirement <'R-002'> levelFreeSpaceDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
    }

    requirement <'R-003'> licencePlateCapture {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
    }

    requirement <'R-004'> barrierFullPolicy {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
    }

    requirement <'R-005'> mobileAppFreeSpaceAccess {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
    }

    requirement <'R-006'> parkingDurationTransmission {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
    }

    requirement <'R-007'> occupancyUpdateLatency {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        attribute updateLatencySeconds : ScalarValues::Real;
        require constraint { updateLatencySeconds <= 5 }
    }

    requirement <'R-008'> daylightRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        attribute recognitionRatePercent : ScalarValues::Real;
        require constraint { recognitionRatePercent >= 98 }
    }

    requirement <'R-009'> sensorEnvironmentalRange {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        attribute ambientTemperatureCelsius : ScalarValues::Real;
        require constraint { ambientTemperatureCelsius >= -20 and ambientTemperatureCelsius <= 50 }
    }

    requirement <'R-010'> plateDataRetention {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        attribute deletionDelayHours : ScalarValues::Real;
        require constraint { deletionDelayHours == 24 }
    }

    // ---------------------------------------------------------------
    // Satisfy relationships (one per architecture allocation)
    // ---------------------------------------------------------------
    satisfy spaceOccupancyDetection by carParkContext.carParkSystem.spaceSensor;
    satisfy levelFreeSpaceDisplay by carParkContext.carParkSystem.levelDisplay;
    satisfy licencePlateCapture by carParkContext.carParkSystem.plateReader;
    satisfy barrierFullPolicy by carParkContext.carParkSystem.barrierController;
    satisfy mobileAppFreeSpaceAccess by carParkContext.carParkSystem.mobileApp;
    satisfy parkingDurationTransmission by carParkContext.carParkSystem.parkingSessionManager;
    satisfy occupancyUpdateLatency by carParkContext.carParkSystem.occupancyManager;
    satisfy daylightRecognitionRate by carParkContext.carParkSystem.plateReader;
    satisfy sensorEnvironmentalRange by carParkContext.carParkSystem.spaceSensor;
    satisfy plateDataRetention by carParkContext.carParkSystem.licencePlateRetentionManager;

    // ---------------------------------------------------------------
    // Verification cases
    // ---------------------------------------------------------------
    verification verifySpaceOccupancyDetection {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Park and remove test vehicles at each space in a sensor test bed and confirm the sensor reports the correct occupancy state. */
            verify spaceOccupancyDetection;
        }
    }

    verification verifyLevelFreeCountDisplay {
        subject sut : CarParkContext;
        objective {
            doc /* Method: demonstration. Observe each level entrance display during occupancy changes and confirm it shows the correct free-space count for that level. */
            verify levelFreeSpaceDisplay;
        }
    }

    verification verifyPlateCapture {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Drive test vehicles through entry and exit gates and confirm a licence plate read is produced for each passage. */
            verify licencePlateCapture;
        }
    }

    verification verifyBarrierFullPolicy {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Simulate full and non-full car park states with and without valid season tickets and confirm the barrier opens only when permitted. */
            verify barrierFullPolicy;
        }
    }

    verification verifyMobileAppFreeCount {
        subject sut : CarParkContext;
        objective {
            doc /* Method: demonstration. Open the mobile app remotely before arrival and confirm the displayed free-space count matches the current system state. */
            verify mobileAppFreeSpaceAccess;
        }
    }

    verification verifyDurationTransmission {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Complete test sessions and confirm the correct parking duration is transmitted to the payment platform on each departure. */
            verify parkingDurationTransmission;
        }
    }

    verification verifyOccupancyUpdateLatency {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Trigger space state changes and measure the time until the level display and mobile app reflect the change; confirm it is no more than 5 seconds. */
            verify occupancyUpdateLatency;
        }
    }

    verification verifyDaylightRecognitionRate {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Run a field trial of at least a statistically significant number of daylight passages and confirm at least 98 percent are recognised correctly. */
            verify daylightRecognitionRate;
        }
    }

    verification verifySensorEnvironmentalRange {
        subject sut : CarParkContext;
        objective {
            doc /* Method: test. Operate space sensors in an environmental chamber at -20 °C and 50 °C and confirm correct occupancy detection at both limits. */
            verify sensorEnvironmentalRange;
        }
    }

    verification verifyPlateDataRetention {
        subject sut : CarParkContext;
        objective {
            doc /* Method: analysis. Review the retention logic and run tests with departure and outstanding-payment scenarios to confirm plate data is deleted 24 hours after departure unless payment is outstanding. */
            verify plateDataRetention;
        }
    }
}
```