```sysml
package SmartCarParkSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def OccupancyState;
    item def OccupancyCount;
    item def PlateRead;
    item def BarrierCommand;
    item def VehicleEvent;
    item def ParkingDuration;
    item def PaymentStatus;
    item def SeasonTicketStatus;

    // ---------------- Port definitions ----------------
    port def SensorReadingPort {
        out item occupancyState : OccupancyState;
    }
    port def OccupancyDataPort {
        out item occupancyCount : OccupancyCount;
    }
    port def PlateReadPort {
        out item plateRead : PlateRead;
    }
    port def BarrierCommandPort {
        out item barrierCommand : BarrierCommand;
    }
    port def SeasonTicketPort {
        out item seasonTicketStatus : SeasonTicketStatus;
    }
    port def VehicleEventPort {
        out item vehicleEvent : VehicleEvent;
    }
    port def PaymentPort {
        out item parkingDuration : ParkingDuration;
    }
    port def PaymentStatusPort {
        out item paymentStatus : PaymentStatus;
    }
    port def DriverAppPort {
        out item occupancyCount : OccupancyCount;
    }

    // ---------------- Component part definitions ----------------
    // Per-space occupancy sensor. Operating range per R-009 (degC, stored as Real).
    part def SpaceSensor {
        port occupancyOut : SensorReadingPort;
        attribute operatingTempMin : Real = -20;   // degC
        attribute operatingTempMax : Real = 50;    // degC
    }

    // Aggregates per-space states into free-space counts; update delay bounded per R-007.
    part def OccupancyController {
        port sensorIn : ~SensorReadingPort;
        port displayOut : OccupancyDataPort;
        port accessOut : OccupancyDataPort;
        port appOut : OccupancyDataPort;
        attribute maxUpdateDelay : DurationValue = 5 [s];
    }

    // Display at each level entrance showing free spaces on that level.
    part def LevelDisplay {
        port displayIn : ~OccupancyDataPort;
    }

    // Camera with licence plate recognition at entry and exit; recognition rate per R-008.
    part def PlateCamera {
        port plateOut : PlateReadPort;
        attribute minRecognitionRate : Real = 98;  // percent
    }

    // Decides barrier command from occupancy and season-ticket status; emits vehicle events.
    part def AccessController {
        port plateIn : ~PlateReadPort;
        port occupancyIn : ~OccupancyDataPort;
        port seasonIn : ~SeasonTicketPort;
        port barrierOut : BarrierCommandPort;
        port eventsOut : VehicleEventPort;
    }

    // Physical entry barrier, controlled by the access controller.
    part def EntryBarrier {
        port commandIn : ~BarrierCommandPort;
    }

    // Back-end service providing free-space counts to the driver's app before arrival.
    part def MobileAppService {
        port occupancyIn : ~OccupancyDataPort;
        port driverOut : DriverAppPort;
    }

    // Tracks vehicle sessions, computes duration on departure, transmits to payment platform.
    part def ParkingSessionManager {
        port eventsIn : ~VehicleEventPort;
        port paymentOut : PaymentPort;
        port departureOut : VehicleEventPort;
    }

    // Holds plate data and deletes it after the retention period per R-010.
    part def PlateDataRetentionManager {
        port eventsIn : ~VehicleEventPort;
        port statusIn : ~PaymentStatusPort;
        attribute retentionPeriod : DurationValue = 24 [h];
    }

    // External: driver's smartphone running the car park app.
    part def DriverDevice {
        port appIn : ~DriverAppPort;
    }

    // External: city payment and season-ticket platform.
    part def CityPaymentPlatform {
        port paymentIn : ~PaymentPort;
        port statusOut : PaymentStatusPort;
        port seasonOut : SeasonTicketPort;
    }

    // ---------------- System ----------------
    part def SmartCarParkSystem {
        part spaceSensor : SpaceSensor [1..*];
        part occupancyController : OccupancyController;
        part levelDisplay : LevelDisplay [1..*];
        part plateCamera : PlateCamera;
        part accessController : AccessController;
        part entryBarrier : EntryBarrier;
        part mobileAppService : MobileAppService;
        part parkingSessionManager : ParkingSessionManager;
        part plateDataRetentionManager : PlateDataRetentionManager;

        // External context (outside the system boundary)
        part driverDevice : DriverDevice;
        part cityPaymentPlatform : CityPaymentPlatform;

        // Connections
        connect spaceSensor.occupancyOut to occupancyController.sensorIn;
        connect occupancyController.displayOut to levelDisplay.displayIn;
        connect occupancyController.accessOut to accessController.occupancyIn;
        connect occupancyController.appOut to mobileAppService.occupancyIn;
        connect plateCamera.plateOut to accessController.plateIn;
        connect accessController.barrierOut to entryBarrier.commandIn;
        connect accessController.eventsOut to parkingSessionManager.eventsIn;
        connect parkingSessionManager.paymentOut to cityPaymentPlatform.paymentIn;
        connect parkingSessionManager.departureOut to plateDataRetentionManager.eventsIn;
        connect cityPaymentPlatform.statusOut to plateDataRetentionManager.statusIn;
        connect cityPaymentPlatform.seasonOut to accessController.seasonIn;
        connect mobileAppService.driverOut to driverDevice.appIn;
    }

    part smartCarParkSystem : SmartCarParkSystem;

    // ---------------- Requirements ----------------
    requirement <'R-001'> spaceOccupancyDetection {
        doc /* Each parking space shall be equipped with a sensor that detects whether a vehicle occupies it. */
    }

    requirement <'R-002'> levelFreeSpaceDisplay {
        doc /* The system shall show the number of free spaces per level on the display at the entrance of each level. */
    }

    requirement <'R-003'> licencePlateCapture {
        doc /* The system shall read the licence plate of each vehicle entering or leaving the car park. */
    }

    requirement <'R-004'> entryBarrierControl {
        doc /* The entry barrier shall stay closed when the car park is full, except for vehicles with a valid season ticket. */
    }

    requirement <'R-005'> driverFreeSpaceView {
        doc /* Drivers shall be able to check the current number of free spaces in a mobile app before arriving. */
    }

    requirement <'R-006'> parkingDurationTransmission {
        doc /* The system shall transmit the parking duration of each vehicle to the city payment platform when the vehicle leaves. */
    }

    requirement <'R-007'> occupancyUpdateDelay {
        doc /* Displayed occupancy figures shall be updated no later than 5 seconds after a space changes state. */
        subject controller : OccupancyController;
        attribute maxUpdateDelayLimit : DurationValue = 5 [s];
        require constraint { controller.maxUpdateDelay <= maxUpdateDelayLimit }
    }

    requirement <'R-008'> plateRecognitionRate {
        doc /* Licence plates shall be recognised correctly in at least 98 percent of passages in daylight. */
        subject camera : PlateCamera;
        attribute minRecognitionRateLimit : Real = 98;
        require constraint { camera.minRecognitionRate >= minRecognitionRateLimit }
    }

    requirement <'R-009'> sensorOperatingTemperature {
        doc /* Space sensors shall operate at ambient temperatures between -20 °C and 50 °C. */
        subject sensor : SpaceSensor;
        attribute minAmbientTemp : Real = -20;   // degC
        attribute maxAmbientTemp : Real = 50;    // degC
        require constraint { sensor.operatingTempMin <= minAmbientTemp }
        require constraint { sensor.operatingTempMax >= maxAmbientTemp }
    }

    requirement <'R-010'> plateDataRetention {
        doc /* Licence plate data shall be deleted 24 hours after the vehicle has left, unless payment is outstanding. */
        subject retentionManager : PlateDataRetentionManager;
        attribute retentionLimit : DurationValue = 24 [h];
        require constraint { retentionManager.retentionPeriod == retentionLimit }
    }

    // ---------------- Satisfaction ----------------
    // Allocations use the substantive component assignments (REQ-nnn mapped to R-nnn by order).
    // Auto-allocations of R-002..R-010 to spaceSensor were replaced because they contradict
    // the substantive allocations and are not supported by the requirement text.
    satisfy spaceOccupancyDetection by smartCarParkSystem.spaceSensor;
    satisfy levelFreeSpaceDisplay by smartCarParkSystem.levelDisplay;
    satisfy licencePlateCapture by smartCarParkSystem.plateCamera;
    satisfy entryBarrierControl by smartCarParkSystem.accessController;
    satisfy entryBarrierControl by smartCarParkSystem.entryBarrier;
    satisfy driverFreeSpaceView by smartCarParkSystem.mobileAppService;
    satisfy parkingDurationTransmission by smartCarParkSystem.parkingSessionManager;
    satisfy occupancyUpdateDelay by smartCarParkSystem.occupancyController;
    satisfy plateRecognitionRate by smartCarParkSystem.plateCamera;
    satisfy sensorOperatingTemperature by smartCarParkSystem.spaceSensor;
    satisfy plateDataRetention by smartCarParkSystem.plateDataRetentionManager;

    // ---------------- Verification ----------------
    verification verifySpaceDetection {
        doc /* Method: test. Park and remove test vehicles in each space type and confirm that each sensor reports the correct occupancy state. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify spaceOccupancyDetection;
        }
    }

    verification verifyLevelDisplayCounts {
        doc /* Method: demonstration. Compare the free-space count shown on each level display with the actual number of free spaces on that level. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify levelFreeSpaceDisplay;
        }
    }

    verification verifyPlateCapture {
        doc /* Method: test. Drive test vehicles through entry and exit and confirm that every passage produces a plate read. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify licencePlateCapture;
        }
    }

    verification verifyBarrierControl {
        doc /* Method: test. Simulate full and not-full car park states with and without valid season tickets and confirm the barrier response. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify entryBarrierControl;
        }
    }

    verification verifyAppOccupancy {
        doc /* Method: demonstration. From a driver device before arrival, confirm that the app shows the current free-space count. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify driverFreeSpaceView;
        }
    }

    verification verifyDurationTransmission {
        doc /* Method: test. Check that the transmitted duration equals the time between entry and exit for each test vehicle. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify parkingDurationTransmission;
        }
    }

    verification verifyUpdateLatency {
        doc /* Method: test. Toggle space states and measure the time until the displayed count changes; it must be no more than 5 s. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify occupancyUpdateDelay;
        }
    }

    verification verifyPlateRecognitionRate {
        doc /* Method: test. Run a daylight field trial with a statistically significant number of passages and confirm at least 98 percent correct reads. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify plateRecognitionRate;
        }
    }

    verification verifySensorTemperature {
        doc /* Method: test. Operate sensors in an environmental chamber at -20 °C and 50 °C and confirm correct function. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify sensorOperatingTemperature;
        }
    }

    verification verifyPlateRetention {
        doc /* Method: inspection. Inspect the retention configuration and deletion logic, and check by analysis that deletion happens 24 hours after departure unless payment is outstanding. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify plateDataRetention;
        }
    }

    // Residual verification from the architecture (auto-added), covering all requirements.
    verification residualVerification {
        doc /* Method: test. Auto-added residual verification covering all requirements. */
        subject testSubject : SmartCarParkSystem;
        objective {
            verify spaceOccupancyDetection;
            verify levelFreeSpaceDisplay;
            verify licencePlateCapture;
            verify entryBarrierControl;
            verify driverFreeSpaceView;
            verify parkingDurationTransmission;
            verify occupancyUpdateDelay;
            verify plateRecognitionRate;
            verify sensorOperatingTemperature;
            verify plateDataRetention;
        }
    }
}
```