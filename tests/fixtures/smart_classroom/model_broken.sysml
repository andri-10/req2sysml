package SmartClassroomSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def OccupancyState;
    item def EnvironmentReading;
    item def LightCommand;
    item def ClimateCommand;
    item def VentilationCommand;
    item def AttendanceEvent;
    item def AttendanceRecord;
    item def ProjectorCommand;
    item def RoomStatus;
    item def ConfigurationSet;

    // ---------------- Port definitions ----------------
    port def OccupancyPort {
        out item occupancy : OccupancyState;
    }
    port def EnvironmentReadingPort {
        out item reading : EnvironmentReading;
    }
    port def LightCommandPort {
        out item lightCommand : LightCommand;
    }
    port def ClimateCommandPort {
        out item climateCommand : ClimateCommand;
    }
    port def VentilationCommandPort {
        out item ventilationCommand : VentilationCommand;
    }
    port def CardReadPort {
        out item attendanceEvent : AttendanceEvent;
    }
    port def AttendanceUploadPort {
        out item attendanceRecord : AttendanceRecord;
    }
    port def ProjectorCommandPort {
        out item projectorCommand : ProjectorCommand;
    }
    port def StatusPort {
        out item roomStatus : RoomStatus;
    }
    port def ConfigPort {
        out item configuration : ConfigurationSet;
    }

    // ---------------- Component part definitions ----------------
    part def PresenceSensorArray {
        port occupancyOut : OccupancyPort;
    }

    part def EnvironmentSensorUnit {
        port readingOut : EnvironmentReadingPort;
    }

    part def LightingController {
        port occupancyIn : ~OccupancyPort;
        port daylightIn : ~EnvironmentReadingPort;
        port lightCmdOut : LightCommandPort;
        attribute unoccupiedTimeout : DurationValue = 10 [min];
        attribute occupancyResponseLimit : DurationValue = 2000 [ms];
    }

    part def HvacController {
        port readingIn : ~EnvironmentReadingPort;
        port setPointIn : ~ConfigPort;
        port climateCmdOut : ClimateCommandPort;
        // Unit: deg C (tolerance around set point)
        attribute temperatureTolerance : Real = 1;
    }

    part def VentilationController {
        port readingIn : ~EnvironmentReadingPort;
        port ventCmdOut : VentilationCommandPort;
        // Unit: ppm
        attribute co2ThresholdPpm : Real = 1000;
    }

    part def AttendanceReader {
        port cardOut : CardReadPort;
    }

    part def AttendanceManager {
        port scanIn : ~CardReadPort;
        port recordOut : AttendanceUploadPort;
    }

    part def LecternControlPanel {
        port projectorCmdOut : ProjectorCommandPort;
        port statusIn : ~StatusPort
    }

    part def ProjectorController {
        port projCmdIn : ~ProjectorCommandPort;
    }

    part def RoomConfigurationService {
        port managerIn : ~ConfigPort;
        port configOut : ConfigPort;
    }

    part def RoomEdgeController {
        port occupancyIn : ~OccupancyPort;
        port readingIn : ~EnvironmentReadingPort;
        port configIn : ~ConfigPort;
        port setPointOut : ConfigPort;
        port statusOut : StatusPort;
        // Unit: percent
        attribute availabilityTarget : Real = 99.5;
    }

    // ---------------- System structure ----------------
    part def SmartClassroomSystem {
        part presenceSensorArray : PresenceSensorArray;
        part environmentSensorUnit : EnvironmentSensorUnit;
        part lightingController : LightingController;
        part hvacController : HvacController;
        part ventilationController : VentilationController;
        part attendanceReader : AttendanceReader;
        part attendanceManager : AttendanceManager;
        part lecternControlPanel : LecternControlPanel;
        part projectorController : ProjectorController;
        part roomConfigurationService : RoomConfigurationService;
        part roomEdgeController : RoomEdgeController;

        connect presenceSensorArray.occupancyOut to lightingController.occupancyIn;
        connect presenceSensorArray.occupancyOut to roomEdgeController.occupancyIn;
        connect environmentSensorUnit.readingOut to lightingController.daylightIn;
        connect environmentSensorUnit.readingOut to hvacController.readingIn;
        connect environmentSensorUnit.readingOut to ventilationController.readingIn;
        connect environmentSensorUnit.readingOut to roomEdgeController.readingIn;
        connect attendanceReader.cardOut to attendanceManager.scanIn;
        connect lecternControlPanel.projectorCmdOut to projectorController.projCmdIn;
        connect roomEdgeController.statusOut to lecternControlPanel.statusIn;
        connect roomConfigurationService.configOut to roomEdgeController.configIn;
        connect roomEdgeController.setPointOut to hvacController.setPointIn;
    }

    part smartClassroomSystem : SmartClassroomSystem;

    // ---------------- Requirements ----------------
    requirement <'SC-F01'> occupancyDetection {
        doc /* The system shall detect whether the classroom is occupied using presence sensors. */
    }

    requirement <'SC-F02'> lightSwitching {
        doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
        subject lightingController : LightingController;
        attribute unoccupiedLimit : DurationValue = 10 [min];
        require constraint { lightingController.unoccupiedTimeout == unoccupiedLimit }
    }

    requirement <'SC-F03'> daylightDimming {
        doc /* The system shall adjust the light intensity according to the measured daylight level. */
    }

    requirement <'SC-F04'> temperatureRegulation {
        doc /* The system shall regulate the room temperature to the set point configured by the facility manager. */
    }

    requirement <'SC-F05'> attendanceCapture {
        doc /* The system shall record student attendance by reading student ID cards at the classroom entrance. */
    }

    requirement <'SC-F06'> attendanceUpload {
        doc /* The system shall send attendance records to the campus identity management service at the end of each lecture. */
    }

    requirement <'SC-F07'> projectorControl {
        doc /* The lecturer shall be able to start the projector and select the video input from the lectern control panel. */
    }

    requirement <'SC-F08'> ventilationControl {
        doc /* The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm. */
        subject ventilationController : VentilationController;
        attribute co2Threshold : Real = 1000;
        require constraint { ventilationController.co2ThresholdPpm == co2Threshold }
    }

    requirement <'SC-F09'> roomStatusDisplay {
        doc /* The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. */
    }

    requirement <'SC-F10'> remoteConfiguration {
        doc /* The system shall allow the facility manager to configure schedules and set points remotely. */
    }

    requirement <'SC-N01'> lightResponseTime {
        doc /* The lights shall respond to an occupancy change within 2 seconds. */
        subject lightingController : LightingController;
        attribute maxResponseTime : DurationValue = 2 [s];
        require constraint { lightingController.occupancyResponseLimit <= maxResponseTime }
    }

    requirement <'SC-N02'> temperatureDeviationLimit {
        doc /* The room temperature shall be kept within ±1 °C of the set point during lectures. */
        subject hvacController : HvacController;
        attribute maxDeviation : Real = 1;
        require constraint { hvacController.temperatureTolerance <= maxDeviation }
    }

    requirement <'SC-N03'> attendanceEncryption {
        doc /* Attendance data shall be encrypted in transit and at rest. */
    }

    requirement <'SC-N04'> configurationAuthentication {
        doc /* Only authenticated facility managers shall be able to change configuration settings. */
    }

    requirement <'SC-N05'> lecternUsability {
        doc /* The lectern control panel shall be usable by a first-time lecturer without training. */
    }

    requirement <'SC-N06'> roomAvailability {
        doc /* The system shall be available 99.5 % of the time during teaching hours. */
        subject roomEdgeController : RoomEdgeController;
        attribute minAvailability : Real = 99.5;
        require constraint { roomEdgeController.availabilityTarget >= minAvailability }
    }

    requirement <'SC-N07'> offlineLighting {
        doc /* The system shall continue basic lighting control if the network connection to the campus services is lost. */
    }

    requirement <'SC-N08'> maintainability {
        doc /* The system should be easy to maintain. */
    }

    // ---------------- Satisfaction ----------------
    satisfy occupancyDetection by smartClassroomSystem.presenceSensorArray;

    satisfy lightSwitching by smartClassroomSystem.lightController;

    satisfy daylightDimming by smartClassroomSystem.lightingController;

    satisfy temperatureRegulation by smartClassroomSystem.hvacController;

    satisfy attendanceCapture by smartClassroomSystem.attendanceReader;

    satisfy attendanceUpload by smartClassroomSystem.attendanceManager;

    satisfy projectorControl by smartClassroomSystem.lecternControlPanel;
    satisfy projectorControl by smartClassroomSystem.projectorController;

    satisfy ventilationControl by smartClassroomSystem.ventilationController;
    satisfy ventilationControl by smartClassroomSystem.environmentSensorUnit;

    satisfy roomStatusDisplay by smartClassroomSystem.lecternControlPanel;
    satisfy roomStatusDisplay by smartClassroomSystem.roomEdgeController;

    satisfy remoteConfiguration by smartClassroomSystem.roomConfigurationService;

    satisfy lightResponseTime by smartClassroomSystem.lightingController;

    satisfy temperatureDeviationLimit by smartClassroomSystem.hvacController;

    satisfy attendanceEncryption by smartClassroomSystem.attendanceManager;

    satisfy configurationAuthentication by smartClassroomSystem.roomConfigurationService;

    satisfy lecternUsability by smartClassroomSystem.lecternControlPanel;

    satisfy roomAvailability by smartClassroomSystem.roomEdgeController;

    satisfy offlineLighting by smartClassroomSystem.lightingController;

    satisfy maintainability by smartClassroomSystem.roomEdgeController;

    // ---------------- Verification ----------------
    // Method: test
    verification verifyOccupancyDetection {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify occupancyDetection;
        }
    }

    // Method: test
    verification verifyLightingSwitching {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify lightSwitching;
            verify lightResponseTime;
        }
    }

    // Method: test
    verification verifyDaylightDimming {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify daylightDimming;
        }
    }

    // Method: test
    verification verifyTemperatureRegulation {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify temperatureRegulation;
            verify temperatureDeviationLimit;
        }
    }

    // Method: demonstration
    verification verifyAttendanceCapture {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceCapture;
        }
    }

    // Method: test
    verification verifyAttendanceUpload {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceUpload;
            verify attendanceEncryption;
        }
    }

    // Method: demonstration
    verification verifyProjectorControl {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify projectorControl;
        }
    }

    // Method: test
    verification verifyVentilationControl {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify ventilationControl;
        }
    }

    // Method: demonstration
    verification verifyRoomStatusDisplay {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify roomStatusDisplay;
        }
    }

    // Method: test
    verification verifyRemoteConfiguration {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify remoteConfiguration;
            verify configurationAuthentication;
        }
    }

    // Method: demonstration
    verification verifyLecternUsability {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify lecternUsability;
        }
    }

    // Method: analysis
    verification verifyAvailability {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify roomAvailability;
        }
    }

    // Method: test
    verification verifyOfflineLighting {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify offlineLighting;
        }
    }

    // Method: inspection
    verification verifyMaintainability {
        subject testSubject : SmartClassroomSystem;
        objective {
            verify maintainability;
        }
    }
}
