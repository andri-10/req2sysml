```sysml
package SmartClassroomModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def OccupancyStatus;
    item def IlluminanceReading;
    item def LightCommand;
    item def TemperatureSetpoint;
    item def TemperatureReading;
    item def HvacCommand;
    item def CO2Reading;
    item def VentilationCommand;
    item def CardRead;
    item def AttendanceRecord;
    item def ProjectorCommand;
    item def RoomStatus;
    item def SystemConfiguration;
    item def ConfigurationRequest;

    // ---------------- Port definitions ----------------
    // Port definitions are declared from the "in" perspective; outputs use the conjugate (~).
    port def OccupancyPort {
        in item occupancy : OccupancyStatus;
    }
    port def DaylightPort {
        in item illuminance : IlluminanceReading;
    }
    port def LightingCommandPort {
        in item lightCommand : LightCommand;
    }
    port def ClimateSetpointPort {
        in item setpoint : TemperatureSetpoint;
    }
    port def TemperaturePort {
        in item reading : TemperatureReading;
    }
    port def HvacPort {
        in item hvacCommand : HvacCommand;
    }
    port def CO2Port {
        in item co2Reading : CO2Reading;
    }
    port def VentilationPort {
        in item ventilationCommand : VentilationCommand;
    }
    port def CardReaderPort {
        in item card : CardRead;
    }
    port def AttendancePort {
        in item attendance : AttendanceRecord;
    }
    port def IdentityPort {
        inout item attendance : AttendanceRecord;
    }
    port def ProjectorCommandPort {
        in item projectorCommand : ProjectorCommand;
    }
    port def ProjectorDevicePort {
        in item projectorCommand : ProjectorCommand;
    }
    port def RoomStatusPort {
        in item status : RoomStatus;
    }
    port def ConfigurationPort {
        in item config : SystemConfiguration;
    }
    port def ManagementPort {
        inout item request : ConfigurationRequest;
    }

    // ---------------- Component part definitions ----------------
    part def OccupancySensor {
        port occupancyOut : ~OccupancyPort;
    }

    part def LightingControl {
        port occupancyIn : OccupancyPort;
        port daylightIn : DaylightPort;
        port lightCommandOut : ~LightingCommandPort;
        attribute unoccupiedTimeout : DurationValue = 10 [min];
        attribute responseTimeLimit : DurationValue = 2 [s];
    }

    part def ClimateControl {
        port setpointIn : ClimateSetpointPort;
        port temperatureIn : TemperaturePort;
        port temperatureOut : ~TemperaturePort;
        port hvacCommandOut : ~HvacPort;
        // Tolerance in degrees Celsius (°C); unit not predefined, so stored as Real.
        attribute temperatureTolerance : Real = 1;
    }

    part def AirQualityControl {
        port co2In : CO2Port;
        port co2Out : ~CO2Port;
        port ventilationOut : ~VentilationPort;
        // Threshold in ppm; unit not predefined, so stored as Real.
        attribute co2Threshold : Real = 1000;
    }

    part def AttendanceRecorder {
        port cardIn : CardReaderPort;
        port attendanceOut : ~AttendancePort;
        attribute encryptionAtRest : Boolean = true;
    }

    part def AttendanceSync {
        port attendanceIn : AttendancePort;
        port identityLink : IdentityPort;
        attribute encryptionInTransit : Boolean = true;
    }

    part def ProjectorControl {
        port commandIn : ProjectorCommandPort;
        port projectorOut : ~ProjectorDevicePort;
    }

    part def LecternPanel {
        // Architecture names this port LecternPort; it is typed with the projector command
        // port so that the lectern-to-projector connection is type-compatible.
        port lecternCommandOut : ~ProjectorCommandPort;
        port statusIn : RoomStatusPort;
    }

    part def RoomController {
        port occupancyIn : OccupancyPort;
        port temperatureIn : TemperaturePort;
        port co2In : CO2Port;
        port statusOut : ~RoomStatusPort;
        port configIn : ConfigurationPort;
        // Availability target in percent (%); unit not predefined, so stored as Real.
        attribute availabilityTarget : Real = 99.5;
    }

    part def ConfigurationService {
        port managementIn : ManagementPort;
        port configOut : ~ConfigurationPort;
        port setpointOut : ~ClimateSetpointPort;
        attribute authenticationRequired : Boolean = true;
    }

    // External elements (outside the system boundary), modelled as parts of the system context.
    part def CampusIdentityService {
        port identityIn : IdentityPort;
    }

    part def FacilityManager {
        port managementPort : ManagementPort;
    }

    // ---------------- System ----------------
    part def SmartClassroomSystem {
        part occupancySensor : OccupancySensor;
        part lightingControl : LightingControl;
        part climateControl : ClimateControl;
        part airQualityControl : AirQualityControl;
        part attendanceRecorder : AttendanceRecorder;
        part attendanceSync : AttendanceSync;
        part projectorControl : ProjectorControl;
        part lecternPanel : LecternPanel;
        part roomController : RoomController;
        part configurationService : ConfigurationService;

        // External elements (outside the system boundary)
        part campusIdentityService : CampusIdentityService;
        part facilityManager : FacilityManager;

        connect occupancySensor.occupancyOut to lightingControl.occupancyIn;
        connect occupancySensor.occupancyOut to roomController.occupancyIn;
        connect configurationService.setpointOut to climateControl.setpointIn;
        connect climateControl.temperatureOut to roomController.temperatureIn;
        connect airQualityControl.co2Out to roomController.co2In;
        connect configurationService.configOut to roomController.configIn;
        connect roomController.statusOut to lecternPanel.statusIn;
        connect lecternPanel.lecternCommandOut to projectorControl.commandIn;
        connect attendanceRecorder.attendanceOut to attendanceSync.attendanceIn;
        connect attendanceSync.identityLink to campusIdentityService.identityIn;
        connect facilityManager.managementPort to configurationService.managementIn;
    }

    part smartClassroom : SmartClassroomSystem;

    // ---------------- Requirements ----------------
    requirement <'SC-F01'> occupancyDetectionReq {
        doc /* The system shall detect whether the classroom is occupied using presence sensors. */
    }

    requirement <'SC-F02'> lightSwitchingReq {
        doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
        subject lightingUnit : LightingControl;
        attribute timeoutLimit : DurationValue = 10 [min];
        require constraint { lightingUnit.unoccupiedTimeout == timeoutLimit }
    }

    requirement <'SC-F03'> daylightDimmingReq {
        doc /* The system shall adjust the light intensity according to the measured daylight level. */
    }

    requirement <'SC-F04'> temperatureRegulationReq {
        doc /* The system shall regulate the room temperature to the set point configured by the facility manager. */
    }

    requirement <'SC-F05'> attendanceCaptureReq {
        doc /* The system shall record student attendance by reading student ID cards at the classroom entrance. */
    }

    requirement <'SC-F06'> attendanceTransferReq {
        doc /* The system shall send attendance records to the campus identity management service at the end of each lecture. */
    }

    requirement <'SC-F07'> lecternProjectorControlReq {
        doc /* The lecturer shall be able to start the projector and select the video input from the lectern control panel. */
    }

    requirement <'SC-F08'> co2VentilationReq {
        doc /* The system shall measure the CO2 concentration and increase ventilation when it exceeds 1000 ppm. */
        subject airUnit : AirQualityControl;
        attribute co2Limit : Real = 1000;
        require constraint { airUnit.co2Threshold == co2Limit }
    }

    requirement <'SC-F09'> roomStatusDisplayReq {
        doc /* The system shall display the current room status (occupancy, temperature, CO2) on the lectern control panel. */
    }

    requirement <'SC-F10'> remoteConfigurationReq {
        doc /* The system shall allow the facility manager to configure schedules and set points remotely. */
    }

    requirement <'SC-N01'> lightingResponseTimeReq {
        doc /* The lights shall respond to an occupancy change within 2 seconds. */
        subject lightingUnit : LightingControl;
        attribute maxResponse : DurationValue = 2 [s];
        require constraint { lightingUnit.responseTimeLimit <= maxResponse }
    }

    requirement <'SC-N02'> temperatureToleranceReq {
        doc /* The room temperature shall be kept within ±1 °C of the set point during lectures. */
        subject climateUnit : ClimateControl;
        attribute toleranceLimit : Real = 1;
        require constraint { climateUnit.temperatureTolerance <= toleranceLimit }
    }

    requirement <'SC-N03'> attendanceEncryptionReq {
        doc /* Attendance data shall be encrypted in transit and at rest. */
    }

    requirement <'SC-N04'> configurationAuthenticationReq {
        doc /* Only authenticated facility managers shall be able to change configuration settings. */
    }

    requirement <'SC-N05'> lecternUsabilityReq {
        doc /* The lectern control panel shall be usable by a first-time lecturer without training. */
    }

    requirement <'SC-N06'> availabilityReq {
        doc /* The system shall be available 99.5 % of the time during teaching hours. */
        subject roomUnit : RoomController;
        attribute minAvailability : Real = 99.5;
        require constraint { roomUnit.availabilityTarget >= minAvailability }
    }

    requirement <'SC-N07'> offlineLightingReq {
        doc /* The system shall continue basic lighting control if the network connection to the campus services is lost. */
    }

    requirement <'SC-N08'> maintainabilityReq {
        doc /* The system should be easy to maintain. */
    }

    // ---------------- Satisfaction ----------------
    satisfy occupancyDetectionReq by smartClassroom.occupancySensor;
    satisfy lightSwitchingReq by smartClassroom.lightingControl;
    satisfy daylightDimmingReq by smartClassroom.lightingControl;
    satisfy temperatureRegulationReq by smartClassroom.climateControl;
    satisfy attendanceCaptureReq by smartClassroom.attendanceRecorder;
    satisfy attendanceTransferReq by smartClassroom.attendanceSync;
    satisfy lecternProjectorControlReq by smartClassroom.projectorControl;
    satisfy lecternProjectorControlReq by smartClassroom.lecternPanel;
    satisfy co2VentilationReq by smartClassroom.airQualityControl;
    satisfy roomStatusDisplayReq by smartClassroom.lecternPanel;
    satisfy roomStatusDisplayReq by smartClassroom.roomController;
    satisfy remoteConfigurationReq by smartClassroom.configurationService;
    satisfy lightingResponseTimeReq by smartClassroom.lightingControl;
    satisfy temperatureToleranceReq by smartClassroom.climateControl;
    satisfy attendanceEncryptionReq by smartClassroom.attendanceRecorder;
    satisfy attendanceEncryptionReq by smartClassroom.attendanceSync;
    satisfy configurationAuthenticationReq by smartClassroom.configurationService;
    satisfy lecternUsabilityReq by smartClassroom.lecternPanel;
    satisfy availabilityReq by smartClassroom.roomController;
    satisfy offlineLightingReq by smartClassroom.lightingControl;
    satisfy maintainabilityReq by smartClassroom.roomController;

    // ---------------- Verification ----------------
    verification verifyOccupancyDetection {
        doc /* Method: test. Enter and leave the room with the presence sensor and confirm the occupancy status changes accordingly. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify occupancyDetectionReq;
        }
    }

    verification verifyLightSwitchingAndTiming {
        doc /* Method: test. Measure light switch-on within 2 s of occupancy and switch-off after 10 minutes of vacancy, using timed occupancy stimuli. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify lightSwitchingReq;
            verify lightingResponseTimeReq;
        }
    }

    verification verifyDaylightDimming {
        doc /* Method: test. Vary the daylight level and verify the luminaire intensity follows it. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify daylightDimmingReq;
        }
    }

    verification verifyTemperatureRegulation {
        doc /* Method: test. Set a set point, run a simulated lecture thermal load, and verify temperature stays within ±1 °C of the set point. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify temperatureRegulationReq;
            verify temperatureToleranceReq;
        }
    }

    verification verifyAttendanceCapture {
        doc /* Method: demonstration. Present student ID cards at the entrance and confirm each read produces an attendance record. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceCaptureReq;
        }
    }

    verification verifyAttendanceTransferAndEncryption {
        doc /* Method: test. Confirm records are sent to the identity service at lecture end, and inspect that records are encrypted in transit and at rest. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify attendanceTransferReq;
            verify attendanceEncryptionReq;
        }
    }

    verification verifyProjectorControl {
        doc /* Method: demonstration. Have first-time lecturers without training start the projector and select a video input from the lectern panel. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify lecternProjectorControlReq;
            verify lecternUsabilityReq;
        }
    }

    verification verifyVentilationResponse {
        doc /* Method: test. Inject CO2 values above and below 1000 ppm and verify ventilation increases only above the threshold. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify co2VentilationReq;
        }
    }

    verification verifyRoomStatusDisplay {
        doc /* Method: inspection. Inspect the lectern panel display and confirm occupancy, temperature and CO2 values are shown and match the sensor readings. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify roomStatusDisplayReq;
        }
    }

    verification verifyRemoteConfiguration {
        doc /* Method: test. Change schedules and set points remotely as an authenticated facility manager, and confirm unauthenticated or unauthorised changes are rejected. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify remoteConfigurationReq;
            verify configurationAuthenticationReq;
        }
    }

    verification verifyAvailability {
        doc /* Method: analysis. Compute expected availability from component MTBF/MTTR and redundancy, and confirm it meets 99.5 % during teaching hours; validate with operational monitoring data. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify availabilityReq;
        }
    }

    verification verifyOfflineLighting {
        doc /* Method: test. Disconnect the campus network and confirm occupancy-based and daylight-based lighting control still operates. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify offlineLightingReq;
        }
    }

    verification verifyMaintainability {
        doc /* Method: inspection. Review the architecture and documentation to confirm components are modular, interfaces are documented, and configuration is centralised. */
        subject testSubject : SmartClassroomSystem;
        objective {
            verify maintainabilityReq;
        }
    }
}
```