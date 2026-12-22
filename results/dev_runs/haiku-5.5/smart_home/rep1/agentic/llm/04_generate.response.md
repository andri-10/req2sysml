```sysml
package SmartHomeSystemModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def ApplicationCommand;
    item def Command;
    item def SwitchCommand :> Command;
    item def SetPointCommand :> Command;
    item def LockCommand :> Command;
    item def MotionEvent;
    item def VideoClip;
    item def PushNotification;

    // ---------------- Ports and interfaces ----------------
    port def SecureAppPort {
        inout item appCommand : ApplicationCommand;
    }
    port def CommandPort {
        out item command : Command;
    }
    port def EventPort {
        out item motionEvent : MotionEvent;
    }
    port def VideoRecordPort {
        inout item clip : VideoClip;
    }
    port def NotificationPort {
        out item notification : PushNotification;
    }

    interface def LocalNetworkInterface {
        end mobileEnd : SecureAppPort;
        end hubEnd : ~SecureAppPort;
    }

    // ---------------- Structure ----------------
    part def SmartHomeHub {
        port appPort : ~SecureAppPort;
        port lightingPort : CommandPort;
        port heatingPort : CommandPort;
        port lockPort : CommandPort;
        port motionPort : ~EventPort;
        port cameraPort : VideoRecordPort;
        port pushPort : NotificationPort;

        attribute maxCommandLatency : DurationValue = 1 [s];
        attribute hallwayLightsOffTime : String = "23:00";
        attribute powerLimit : PowerValue = 5 [W];
        attribute powerDraw : PowerValue;
        attribute awayModeActive : Boolean = false;
    }

    part def ResidentMobileApp {
        port hubPort : SecureAppPort;

        attribute commandEffectLatency : DurationValue = 1 [s];
    }

    part def LightingController {
        port commandPort : ~CommandPort;
    }

    part def HeatingController {
        port commandPort : ~CommandPort;
    }

    part def DoorLock {
        port commandPort : ~CommandPort;
    }

    part def MotionSensor {
        port eventPort : EventPort;
    }

    part def SecurityCamera {
        port videoPort : ~VideoRecordPort;

        attribute minClipDuration : DurationValue = 30 [s];
    }

    part def PushNotificationService {
        port inPort : ~NotificationPort;
    }

    part def SmartHomeSystem {
        part hub : SmartHomeHub;
        part mobileApp : ResidentMobileApp;
        part lightingController : LightingController;   // multiplicity 1..*
        part heatingController : HeatingController;     // multiplicity 1..*
        part doorLock : DoorLock;                       // multiplicity 1..*
        part motionSensor : MotionSensor;               // multiplicity 1..*
        part securityCamera : SecurityCamera;           // multiplicity 1..*
        part pushNotificationService : PushNotificationService; // external

        interface appLink : LocalNetworkInterface connect
            mobileEnd ::> mobileApp.hubPort to hubEnd ::> hub.appPort;
        connect hub.lightingPort to lightingController.commandPort;
        connect hub.heatingPort to heatingController.commandPort;
        connect hub.lockPort to doorLock.commandPort;
        connect motionSensor.eventPort to hub.motionPort;
        connect securityCamera.videoPort to hub.cameraPort;
        connect hub.pushPort to pushNotificationService.inPort;
    }

    part smartHome : SmartHomeSystem;

    // ---------------- Requirements ----------------
    requirement <'SH-01'> lightSwitchingFromApp {
        doc /* The resident shall be able to switch any light on or off from the mobile app. */
    }

    requirement <'SH-02'> heatingSetPointMaintenance {
        doc /* The system shall maintain each room at the temperature set point defined in the heating schedule. */
    }

    requirement <'SH-03'> awayModeLocksDoors {
        doc /* The system shall lock all external doors when the resident activates away mode. */
    }

    requirement <'SH-04'> motionAlertInAwayMode {
        doc /* The system shall send a push notification to the resident when motion is detected while away mode is active. */
    }

    requirement <'SH-05'> clipRecordingOnMotion {
        doc /* The system shall record a video clip of at least 30 seconds when a security camera detects motion. */
        subject camera : SecurityCamera;
        attribute minDuration : DurationValue = 30 [s];
        require constraint { camera.minClipDuration >= minDuration }
    }

    requirement <'SH-06'> hallwayLightSchedule {
        doc /* The system shall turn on the hallway lights at sunset and turn them off at 23:00. */
        subject hub : SmartHomeHub;
        attribute offTime : String = "23:00";
        require constraint { hub.hallwayLightsOffTime == offTime }
    }

    requirement <'SH-07'> commandLatency {
        doc /* Commands issued from the mobile app shall take effect within 1 second on the local network. */
        subject mobileApp : ResidentMobileApp;
        attribute maxLatency : DurationValue = 1 [s];
        require constraint { mobileApp.commandEffectLatency <= maxLatency }
    }

    requirement <'SH-08'> appLinkEncryption {
        doc /* All communication between the mobile app and the hub shall be encrypted using TLS 1.3. */
    }

    requirement <'SH-09'> offlineAutomation {
        doc /* The hub shall continue executing local automations when the internet connection is unavailable. */
    }

    requirement <'SH-10'> elderlyUsability {
        doc /* The mobile app shall be intuitive for elderly residents. */
    }

    requirement <'SH-11'> hubPowerConsumption {
        doc /* The hub shall consume less than 5 W in normal operation. */
        subject hub : SmartHomeHub;
        attribute maxPower : PowerValue = 5 [W];
        require constraint { hub.powerDraw < maxPower }
    }

    // ---------------- Satisfaction ----------------
    satisfy lightSwitchingFromApp by smartHome.mobileApp;
    satisfy lightSwitchingFromApp by smartHome.lightingController;

    satisfy heatingSetPointMaintenance by smartHome.heatingController;

    satisfy awayModeLocksDoors by smartHome.hub;
    satisfy awayModeLocksDoors by smartHome.doorLock;

    satisfy motionAlertInAwayMode by smartHome.motionSensor;
    satisfy motionAlertInAwayMode by smartHome.hub;

    satisfy clipRecordingOnMotion by smartHome.securityCamera;

    satisfy hallwayLightSchedule by smartHome.hub;
    satisfy hallwayLightSchedule by smartHome.lightingController;

    satisfy commandLatency by smartHome.hub;
    satisfy commandLatency by smartHome.mobileApp;

    satisfy appLinkEncryption by smartHome.hub;
    satisfy appLinkEncryption by smartHome.mobileApp;

    satisfy offlineAutomation by smartHome.hub;

    satisfy elderlyUsability by smartHome.mobileApp;

    satisfy hubPowerConsumption by smartHome.hub;

    // ---------------- Verification ----------------
    verification verifyLightSwitching {
        subject testSubject : SmartHomeSystem;
        objective {
            verify lightSwitchingFromApp;
        }
    }

    verification verifyHeatingSetPoint {
        subject testSubject : SmartHomeSystem;
        objective {
            verify heatingSetPointMaintenance;
        }
    }

    verification verifyAwayModeLocking {
        subject testSubject : SmartHomeSystem;
        objective {
            verify awayModeLocksDoors;
        }
    }

    verification verifyMotionAlertInAwayMode {
        subject testSubject : SmartHomeSystem;
        objective {
            verify motionAlertInAwayMode;
        }
    }

    verification verifyClipRecording {
        subject testSubject : SmartHomeSystem;
        objective {
            verify clipRecordingOnMotion;
        }
    }

    verification verifyHallwayLightSchedule {
        subject testSubject : SmartHomeSystem;
        objective {
            verify hallwayLightSchedule;
        }
    }

    verification verifyCommandLatency {
        subject testSubject : SmartHomeSystem;
        objective {
            verify commandLatency;
        }
    }

    verification verifyTls13Encryption {
        subject testSubject : SmartHomeSystem;
        objective {
            verify appLinkEncryption;
        }
    }

    verification verifyOfflineAutomation {
        subject testSubject : SmartHomeSystem;
        objective {
            verify offlineAutomation;
        }
    }

    verification verifyElderlyUsability {
        subject testSubject : SmartHomeSystem;
        objective {
            verify elderlyUsability;
        }
    }

    verification verifyHubPowerDraw {
        subject testSubject : SmartHomeSystem;
        objective {
            verify hubPowerConsumption;
        }
    }
}
```