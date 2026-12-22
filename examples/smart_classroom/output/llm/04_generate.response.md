```sysml
package SmartClassroomSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def OccupancyReading;
    item def DaylightReading;
    item def LightingCommand;
    item def EnvironmentReading;
    item def HvacCommand;
    item def IdCardCredential;
    item def CardRead;
    item def AttendanceRecordBatch;
    item def PanelCommand;
    item def StatusDisplay;
    item def ProjectorCommand;
    item def RoomStatus;
    item def OccupancyStatus :> RoomStatus;
    item def ClimateStatus :> RoomStatus;
    item def ConfigurationRequest;
    item def ConfigurationResponse;
    item def ConfigurationData;

    // ---------------- Port definitions ----------------
    port def OccupancyPort { out item reading : OccupancyReading; }
    port def DaylightPort { out item reading : DaylightReading; }
    port def LightingCommandPort { out item command : LightingCommand; }
    port def EnvironmentPort { out item reading : EnvironmentReading; }
    port def HvacCommandPort { out item command : HvacCommand; }
    port def CardPresentationPort { out item credential : IdCardCredential; }
    port def CardReadPort { out item cardRead : CardRead; }
    port def AttendanceUploadPort { out item batch : AttendanceRecordBatch; }
    port def UserInteractionPort {
        inout item panelCommand : PanelCommand;
        inout item statusDisplay : StatusDisplay;
    }
    port def ProjectorCommandPort { out item command : ProjectorCommand; }
    port def RoomStatusPort { out item status : RoomStatus; }
    port def RemoteAccessPort {
        inout item request : ConfigurationRequest;
        inout item response : ConfigurationResponse;
    }
    port def ConfigurationPort { out item configuration : ConfigurationData; }

    // ---------------- Interface definitions ----------------
    interface def OccupancyInterface {
        end providerEnd : OccupancyPort;
        end consumerEnd : ~OccupancyPort;
    }
    interface def DaylightInterface {
        end providerEnd : DaylightPort;
        end consumerEnd : ~DaylightPort;
    }
    interface def LightingCommandInterface {
        end providerEnd : LightingCommandPort;
        end consumerEnd : ~LightingCommandPort;
    }
    interface def EnvironmentInterface {
        end providerEnd : EnvironmentPort;
        end consumerEnd : ~EnvironmentPort;
    }
    interface def HvacCommandInterface {
        end providerEnd : HvacCommandPort;
        end consumerEnd : ~HvacCommandPort;
    }
    interface def CardPresentationInterface {
        end providerEnd : CardPresentationPort;
        end consumerEnd : ~CardPresentationPort;
    }
    interface def CardReadInterface {
        end providerEnd : CardReadPort;
        end consumerEnd : ~CardReadPort;
    }
    interface def AttendanceUploadInterface {
        end providerEnd : AttendanceUploadPort;
        end consumerEnd : ~AttendanceUploadPort;
    }
    interface def LecturerInteractionInterface {
        end lecturerEnd : UserInteractionPort;
        end panelEnd : ~UserInteractionPort;
    }
    interface def ProjectorCommandInterface {
        end providerEnd : ProjectorCommandPort;
        end consumerEnd : ~ProjectorCommandPort;
    }
    interface def RoomStatusInterface {
        end providerEnd : RoomStatusPort;
        end consumerEnd : ~RoomStatusPort;
    }
    interface def RemoteAccessInterface {
        end managerEnd : RemoteAccessPort;
        end gatewayEnd : ~RemoteAccessPort;
    }
    interface def ConfigurationDistributionInterface {
        end providerEnd : ConfigurationPort;
        end consumerEnd : ~ConfigurationPort;
    }

    // ---------------- Component definitions ----------------
    part def OccupancySensor {
        port occupancyOut : OccupancyPort;
    }
    part def DaylightSensor {
        port daylightOut : DaylightPort;
    }
    part def Luminaire {
        port lightingCmdIn : ~LightingCommandPort;
    }
    part def LightingController {
        port occupancyIn : ~OccupancyPort;
        port daylightIn : ~DaylightPort;
        port lightingCmdOut : LightingCommandPort;
        port configIn : ~ConfigurationPort;
        port statusOut : RoomStatusPort;
        attribute unoccupiedDelay : DurationValue = 10 [min];
        attribute maxLightingResponseTime : DurationValue = 2 [s];
        attribute measuredLightingResponse : DurationValue;
        attribute availabilityTarget : Real = 99.5;
    }
    part def EnvironmentSensorUnit {
        port environmentOut : EnvironmentPort;
    }
    part def ClimateController {
        port environmentIn : ~EnvironmentPort;
        port hvacCmdOut : HvacCommandPort;
        port configIn : ~ConfigurationPort;
        port statusOut : RoomStatusPort;
        attribute temperatureSetPoint : Real;
        attribute temperatureTolerance : Real = 1;
        attribute temperatureDeviation : Real;
        attribute co2VentilationThreshold : Real = 1000;
        attribute availabilityTarget : Real = 99.5;
    }
    part def HvacActuatorInterface {
        port hvacCmdIn : ~HvacCommandPort;
    }
    part def IdCardReader {
        port cardPresentationIn : ~CardPresentationPort;
        port cardReadOut : CardReadPort;
    }
    part def AttendanceRecorder {
        port cardReadIn : ~CardReadPort;
        port configIn : ~ConfigurationPort;
        port attendanceOut : AttendanceUploadPort;
        attribute encryptionEnabled : Boolean = true;
    }
    part def LecternControlPanel {
        port userInterface : ~UserInteractionPort;
        port projectorCmdOut : ProjectorCommandPort;
        port lightingStatusIn : ~RoomStatusPort;
        port climateStatusIn : ~RoomStatusPort;
    }
    part def ConfigurationGateway {
        port managerAccess : ~RemoteAccessPort;
        port lightingConfigOut : ConfigurationPort;
        port climateConfigOut : ConfigurationPort;
        port attendanceConfigOut : ConfigurationPort;
    }

    // External actors / systems (outside the system boundary)
    part def FacilityManager {
        port remoteAccess : RemoteAccessPort;
    }
    part def Lecturer {
        port panelInteraction : UserInteractionPort;
    }
    part def Student {
        port cardPresentationOut : CardPresentationPort;
    }
    part def CampusIdentityService {
        port attendanceIn : ~AttendanceUploadPort;
    }
    part def Projector {
        port projectorCmdIn : ~ProjectorCommandPort;
    }

    // ---------------- System ----------------
    part def SmartClassroomSystem {
        part occupancySensor : OccupancySensor [1..*];
        part daylightSensor : DaylightSensor;
        part luminaires : Luminaire [1..*];
        part lightingController : LightingController;
        part environmentSensor : EnvironmentSensorUnit;
        part climateController : ClimateController;
        part hvacUnit : HvacActuatorInterface;
        part cardReader : IdCardReader;
        part attendanceRecorder : AttendanceRecorder;
        part lecternPanel : LecternControlPanel;
        part configurationGateway : ConfigurationGateway;

        // external actors and equipment (outside boundary, modeled for interfaces)
        part facilityManager : FacilityManager;
        part lecturer : Lecturer;
        part student : Student [0..*];
        part campusIdentityService : CampusIdentityService;
        part projector : Projector;

        interface occupancyToLighting : OccupancyInterface connect
            providerEnd ::> occupancySensor.occupancyOut to consumerEnd ::> lightingController.occupancyIn;
        interface daylightToLighting : DaylightInterface connect
            providerEnd ::> daylightSensor.daylightOut to consumerEnd ::> lightingController.daylightIn;
        interface lightingToLuminaires : LightingCommandInterface connect
            providerEnd ::> lightingController.lightingCmdOut to consumerEnd ::> luminaires.lightingCmdIn;
        interface environmentToClimate : EnvironmentInterface connect
            providerEnd ::> environmentSensor.environmentOut to consumerEnd ::> climateController.environmentIn;
        interface climateToHvac : HvacCommandInterface connect
            providerEnd ::> climateController.hvacCmdOut to consumerEnd ::> hvacUnit.hvacCmdIn;
        interface studentToReader : CardPresentationInterface connect
            providerEnd ::> student.cardPresentationOut to consumerEnd ::> cardReader.cardPresentationIn;
        interface readerToRecorder : CardReadInterface connect
            providerEnd ::> cardReader.cardReadOut to consumerEnd ::> attendanceRecorder.cardReadIn;
        interface recorderToCampus : AttendanceUploadInterface connect
            providerEnd ::> attendanceRecorder.attendanceOut to consumerEnd ::> campusIdentityService.attendanceIn;
        interface lecturerToPanel : LecturerInteractionInterface connect
            lecturerEnd ::> lecturer.panelInteraction to panelEnd ::> lecternPanel.userInterface;
        interface panelToProjector : ProjectorCommandInterface connect
            providerEnd ::> lecternPanel.projectorCmdOut to consumerEnd ::> projector.projectorCmdIn;
        interface lightingStatusToPanel : RoomStatusInterface connect
            providerEnd ::> lightingController.statusOut to consumerEnd ::> lecternPanel.lightingStatusIn;
        interface climateStatusToPanel : RoomStatusInterface connect
            providerEnd ::> climateController.statusOut to consumerEnd ::> lecternPanel.climateStatusIn;
        interface managerToGateway : RemoteAccessInterface connect
            managerEnd ::> facilityManager.remoteAccess to gatewayEnd ::> configurationGateway.managerAccess;
        interface configToLighting : ConfigurationDistributionInterface connect
            providerEnd ::> configurationGateway.lightingConfigOut to consumerEnd ::> lightingController.configIn;
        interface configToClimate : ConfigurationDistributionInterface connect
            providerEnd ::> configurationGateway.climateConfigOut to consumerEnd ::> climateController.configIn;
        interface configToAttendance : ConfigurationDistributionInterface connect
            providerEnd ::> configurationGateway.attendanceConfigOut to consumerEnd ::> attendanceRecorder.configIn;
    }

    part smartClassroomSystem : SmartClassroomSystem;

    // ---------------- Requirements ----------------
    requirement <'SC-F01'> occupancyDetection {
        doc /* The system shall detect whether the classroom is occupied using presence sensors. */
    }
    requirement <'SC-F02'> lightingSwitching {
        doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
        subject lc : LightingController;
        attribute delayLimit : DurationValue = 10 [min];
        require constraint { lc.unoccupiedDelay == delayLimit }
    }
    requirement <'SC-F03'> daylightAdjustment {
        doc /* The system shall adjust the light intensity according to the measured daylight level. */
    }
    requirement <'SC-F04'> temperatureRegulation {
        doc /* The system shall regulate the room temperature to the set point configured by the facility manager. */
    }
    requirement <'SC-F05'> attendanceRecording {
        doc /* The system shall record student attendance by reading student ID cards at the classroom entrance. */
    }
    requirement <'SC-F06'> attendanceTransmission {
        doc /* The system shall send attendance records to the campus identity management service at the end of each lecture. */
    }
    requirement <'SC-F07'> projectorControl {
        doc /* The lecturer shall be able to start the projector and select the video input from the lectern control panel. */
    }
    requirement <'SC-F08'> co2Ventilation {
        doc /* The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm. */
        subject cc : ClimateController;
        attribute co2Limit : Real = 1000;
        require constraint { cc.co2VentilationThreshold == co2Limit }
    }
    requirement <'SC-F09'> roomStatusDisplay {
        doc /* The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. */
    }
    requirement <'SC-F10'> remoteConfiguration {
        doc /* The system shall allow the facility manager to configure schedules and set points remotely. */
    }
    requirement <'SC-N01'> lightingResponseTime {
        doc /* The lights shall respond to an occupancy change within 2 seconds. */
        subject lc : LightingController;
        attribute maxResponse : DurationValue = 2 [s];
        require constraint { lc.measuredLightingResponse <= maxResponse }
    }
    requirement <'SC-N02'> temperatureAccuracy {
        doc /* The room temperature shall be kept within ±1 °C of the set point during lectures. */
        subject cc : ClimateController;
        attribute toleranceLimit : Real = 1;
        require constraint { cc.temperatureDeviation <= toleranceLimit }
    }
    requirement <'SC-N03'> attendanceEncryption {
        doc /* Attendance data shall be encrypted in transit and at rest. */
        subject ar : AttendanceRecorder;
        require constraint { ar.encryptionEnabled == true }
    }
    requirement <'SC-N04'> configurationAccessControl {
        doc /* Only authenticated facility managers shall be able to change configuration settings. */
    }
    requirement <'SC-N05'> lecternUsability {
        doc /* The lectern control panel shall be usable by a first-time lecturer without training. */
    }
    requirement <'SC-N06'> systemAvailability {
        doc /* The system shall be available 99.5 % of the time during teaching hours. */
        subject lc : LightingController;
        attribute minAvailability : Real = 99.5;
        require constraint { lc.availabilityTarget >= minAvailability }
    }
    requirement <'SC-N07'> offlineLighting {
        doc /* The system shall continue basic lighting control if the network connection to the campus services is lost. */
    }
    requirement <'SC-N08'> maintainability {
        doc /* The system should be easy to maintain. */
    }

    // ---------------- Satisfaction ----------------
    satisfy occupancyDetection by smartClassroomSystem.occupancySensor;

    satisfy lightingSwitching by smartClassroomSystem.lightingController;
    satisfy lightingSwitching by smartClassroomSystem.luminaires;

    satisfy daylightAdjustment by smartClassroomSystem.daylightSensor;
    satisfy daylightAdjustment by smartClassroomSystem.lightingController;
    satisfy daylightAdjustment by smartClassroomSystem.luminaires;

    satisfy temperatureRegulation by smartClassroomSystem.climateController;
    satisfy temperatureRegulation by smartClassroomSystem.environmentSensor;
    satisfy temperatureRegulation by smartClassroomSystem.hvacUnit;

    satisfy attendanceRecording by smartClassroomSystem.cardReader;
    satisfy attendanceRecording by smartClassroomSystem.attendanceRecorder;

    satisfy attendanceTransmission by smartClassroomSystem.attendanceRecorder;

    satisfy projectorControl by smartClassroomSystem.lecternPanel;

    satisfy co2Ventilation by smartClassroomSystem.environmentSensor;
    satisfy co2Ventilation by smartClassroomSystem.climateController;
    satisfy co2Ventilation by smartClassroomSystem.hvacUnit;

    satisfy roomStatusDisplay by smartClassroomSystem.lecternPanel;

    satisfy remoteConfiguration by smartClassroomSystem.configurationGateway;

    satisfy lightingResponseTime by smartClassroomSystem.occupancySensor;
    satisfy lightingResponseTime by smartClassroomSystem.lightingController;

    satisfy temperatureAccuracy by smartClassroomSystem.climateController;
    satisfy temperatureAccuracy by smartClassroomSystem.environmentSensor;
    satisfy temperatureAccuracy by smartClassroomSystem.hvacUnit;

    satisfy attendanceEncryption by smartClassroomSystem.attendanceRecorder;
    satisfy attendanceEncryption by smartClassroomSystem.cardReader;

    satisfy configurationAccessControl by smartClassroomSystem.configurationGateway;

    satisfy lecternUsability by smartClassroomSystem.lecternPanel;

    satisfy systemAvailability by smartClassroomSystem.lightingController;
    satisfy systemAvailability by smartClassroomSystem.climateController;
    satisfy systemAvailability by smartClassroomSystem.lecternPanel;

    satisfy offlineLighting by smartClassroomSystem.lightingController;

    satisfy maintainability by smartClassroomSystem.occupancySensor;
    satisfy maintainability by smartClassroomSystem.daylightSensor;
    satisfy maintainability by smartClassroomSystem.luminaires;
    satisfy maintainability by smartClassroomSystem.lightingController;
    satisfy maintainability by smartClassroomSystem.environmentSensor;
    satisfy maintainability by smartClassroomSystem.climateController;
    satisfy maintainability by smartClassroomSystem.hvacUnit;
    satisfy maintainability by smartClassroomSystem.cardReader;
    satisfy maintainability by smartClassroomSystem.attendanceRecorder;
    satisfy maintainability by smartClassroomSystem.lecternPanel;
    satisfy maintainability by smartClassroomSystem.configurationGateway;

    // ---------------- Verification ----------------
    verification verifyOccupancyDetection {
        doc /* Method: test. Enter/leave the room and check that occupancy state changes accordingly. */
        subject testSubject : SmartClassroomSystem;
        objective { verify occupancyDetection; }
    }
    verification verifyLightingLogic {
        doc /* Method: test. Check on at occupancy, off after 10 min vacancy, and intensity versus simulated daylight levels. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify lightingSwitching;
            verify daylightAdjustment;
        }
    }
    verification verifyLightingResponseTime {
        doc /* Method: test. Measure delay from occupancy change to light switching; require 2 s or less. */
        subject testSubject : SmartClassroomSystem;
        objective { verify lightingResponseTime; }
    }
    verification verifyTemperatureControl {
        doc /* Method: test. Configure set points and log room temperature during a lecture; check deviation within ±1 °C. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify temperatureRegulation;
            verify temperatureAccuracy;
        }
    }
    verification verifyCo2Ventilation {
        doc /* Method: test. Inject CO2 above 1000 ppm and check that ventilation increases. */
        subject testSubject : SmartClassroomSystem;
        objective { verify co2Ventilation; }
    }
    verification verifyAttendanceCapture {
        doc /* Method: demonstration. Present test cards, end the lecture and check records arrive at a campus service stub. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceRecording;
            verify attendanceTransmission;
        }
    }
    verification verifyAttendanceEncryption {
        doc /* Method: analysis. Review cryptographic design and inspect stored and transmitted data for encryption. */
        subject testSubject : SmartClassroomSystem;
        objective { verify attendanceEncryption; }
    }
    verification verifyLecternFunctions {
        doc /* Method: demonstration. Start the projector, select the input and check the status display against reference values. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify projectorControl;
            verify roomStatusDisplay;
        }
    }
    verification verifyLecternUsability {
        doc /* Method: test. Usability test with first-time lecturers without training; measure task completion. */
        subject testSubject : SmartClassroomSystem;
        objective { verify lecternUsability; }
    }
    verification verifyRemoteConfiguration {
        doc /* Method: test. Change schedules and set points remotely and check that controllers apply them. */
        subject testSubject : SmartClassroomSystem;
        objective { verify remoteConfiguration; }
    }
    verification verifyConfigurationAccessControl {
        doc /* Method: test. Attempt configuration changes with and without valid facility-manager credentials. */
        subject testSubject : SmartClassroomSystem;
        objective { verify configurationAccessControl; }
    }
    verification verifyAvailability {
        doc /* Method: analysis. Reliability analysis and field monitoring of uptime during teaching hours against 99.5 %. */
        subject testSubject : SmartClassroomSystem;
        objective { verify systemAvailability; }
    }
    verification verifyOfflineLighting {
        doc /* Method: test. Disconnect the campus network and check that occupancy-based lighting still works. */
        subject testSubject : SmartClassroomSystem;
        objective { verify offlineLighting; }
    }
    verification verifyMaintainability {
        doc /* Method: inspection. Inspect modularity, interface documentation and replacement procedures. */
        subject testSubject : SmartClassroomSystem;
        objective { verify maintainability; }
    }
}
```