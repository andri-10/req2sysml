```sysml
package SmartHomeAutomationHubModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items and interfaces ----------------
    item def LightCommand;
    item def HeatingSetPoint;
    item def DoorLockCommand;
    item def PushNotification;
    item def VideoClip;
    item def MotionEvent;
    item def AppCommand;
    item def PowerDraw;

    port def LightControlPort {
        out item command : LightCommand;
    }
    port def HeatingPort {
        out item setPoint : HeatingSetPoint;
    }
    port def LockControlPort {
        out item command : DoorLockCommand;
    }
    port def NotificationPort {
        out item notification : PushNotification;
    }
    port def VideoPort {
        out item clip : VideoClip;
    }
    port def MotionEventPort {
        out item event : MotionEvent;
    }
    port def AppCommandPort {
        out item command : AppCommand;
    }
    port def AppCommandInPort {
        in item command : AppCommand;
    }
    port def LocalNetworkPort {
        out item command : AppCommand;
    }

    // ---------------- Structure ----------------
    part def MobileApp {
        port commandOut : AppCommandPort;
        attribute platform : String;
        attribute usabilityScore : Real;
    }

    part def Hub {
        port appCommandIn : ~AppCommandPort;
        port lightOut : LightControlPort;
        port heatingOut : HeatingPort;
        port lockOut : LockControlPort;
        port notificationOut : NotificationPort;
        port motionIn : ~MotionEventPort;
        attribute commandLatency : DurationValue;
        attribute powerConsumption : PowerValue;
        attribute internetAvailable : Boolean;
        attribute localAutomationsRunning : Boolean;
    }

    part def LightingController {
        port commandIn : ~LightControlPort;
        port hubIn : ~LightControlPort;
        attribute switchedOn : Boolean;
    }

    part def HeatingController {
        port setPointIn : ~HeatingPort;
        attribute setPointTemperature : TemperatureValue;
    }

    part def DoorLockController {
        port commandIn : ~LockControlPort;
        attribute awayModeActive : Boolean;
    }

    part def NotificationService {
        port notificationIn : ~NotificationPort;
    }

    part def SecurityCamera {
        port motionOut : MotionEventPort;
        port clipOut : VideoPort;
        attribute clipDuration : DurationValue;
    }

    part def AwayModeManager {
        port commandIn : ~AppCommandInPort;
        port motionIn : ~MotionEventPort;
        port notificationOut : NotificationPort;
        attribute awayModeActive : Boolean;
    }

    part def AutomationScheduler {
        port lightOut : LightControlPort;
        attribute sunsetTriggerEnabled : Boolean;
        attribute hallwayLightOffTime : TimeValue;
    }

    part def SmartHomeSystem {
        part mobileApp : MobileApp;
        part hub : Hub;
        part lighting : LightingController;
        part heating : HeatingController;
        part doorLocks : DoorLockController;
        part notifications : NotificationService;
        part cameras : SecurityCamera;
        part awayMode : AwayModeManager;
        part scheduler : AutomationScheduler;

        connect mobileApp.commandOut to hub.appCommandIn;
        connect hub.lightOut to lighting.commandIn;
        connect hub.heatingOut to heating.setPointIn;
        connect hub.lockOut to doorLocks.commandIn;
        connect hub.notificationOut to notifications.notificationIn;
        connect hub.motionIn to cameras.motionOut;
        connect cameras.clipOut to hub.motionIn;
        connect scheduler.lightOut to lighting.hubIn;
    }

    part smartHome : SmartHomeSystem;

    // ---------------- Requirements ----------------
    requirement <'SH-01'> lightSwitchFromApp {
        doc /* The resident shall be able to switch any light on or off from the mobile app. */
    }

    requirement <'SH-02'> roomTemperatureSetPoint {
        doc /* The system shall maintain each room at the temperature set point defined in the heating schedule. */
    }

    requirement <'SH-03'> lockExternalDoorsOnAwayMode {
        doc /* The system shall lock all external doors when the resident activates away mode. */
    }

    requirement <'SH-04'> motionNotificationInAwayMode {
        doc /* The system shall send a push notification to the resident when motion is detected while away mode is active. */
    }

    requirement <'SH-05'> motionVideoClip {
        doc /* The system shall record a video clip of at least 30 seconds when a security camera detects motion. */
        subject camera : SecurityCamera;
        attribute minClipDuration : DurationValue = 30 [s];
        require constraint { camera.clipDuration >= minClipDuration }
    }

    requirement <'SH-06'> hallwayLightSchedule {
        doc /* The system shall turn on the hallway lights at sunset and turn them off at 23:00. */
    }

    requirement <'SH-07'> appCommandLatency {
        doc /* Commands issued from the mobile app shall take effect within 1 second on the local network. */
        subject hub : Hub;
        attribute maxLatency : DurationValue = 1 [s];
        require constraint { hub.commandLatency <= maxLatency }
    }

    requirement <'SH-08'> tlsEncryption {
        doc /* All communication between the mobile app and the hub shall be encrypted using TLS 1.3. */
    }

    requirement <'SH-09'> localAutomationOffline {
        doc /* The hub shall continue executing local automations when the internet connection is unavailable. */
        subject hub : Hub;
        require constraint { hub.localAutomationsRunning == true }
    }

    requirement <'SH-10'> elderlyFriendlyApp {
        doc /* The mobile app shall be intuitive for elderly residents. */
    }

    requirement <'SH-11'> hubPowerConsumption {
        doc /* The hub shall consume less than 5 W in normal operation. */
        subject hub : Hub;
        attribute maxPower : PowerValue = 5 [W];
        require constraint { hub.powerConsumption < maxPower }
    }

    // ---------------- Satisfaction ----------------
    satisfy lightSwitchFromApp by smartHome.mobileApp;
    satisfy lightSwitchFromApp by smartHome.lighting;
    satisfy roomTemperatureSetPoint by smartHome.heating;
    satisfy lockExternalDoorsOnAwayMode by smartHome.doorLocks;
    satisfy lockExternalDoorsOnAwayMode by smartHome.awayMode;
    satisfy motionNotificationInAwayMode by smartHome.awayMode;
    satisfy motionNotificationInAwayMode by smartHome.notifications;
    satisfy motionVideoClip by smartHome.cameras;
    satisfy hallwayLightSchedule by smartHome.scheduler;
    satisfy hallwayLightSchedule by smartHome.lighting;
    satisfy appCommandLatency by smartHome.hub;
    satisfy tlsEncryption by smartHome.hub;
    satisfy tlsEncryption by smartHome.mobileApp;
    satisfy localAutomationOffline by smartHome.hub;
    satisfy elderlyFriendlyApp by smartHome.mobileApp;
    satisfy hubPowerConsumption by smartHome.hub;

    // ---------------- Verification ----------------
    verification def LightingVerificationTest {
        subject testSubject : SmartHomeSystem;
        objective {
            verify lightSwitchFromApp;
            verify hallwayLightSchedule;
        }
    }
    verification lightingVerificationTest : LightingVerificationTest;

    verification heatingVerificationTest {
        subject testSubject : SmartHomeSystem;
        objective {
            verify roomTemperatureSetPoint;
        }
    }

    verification securityVerificationTest {
        subject testSubject : SmartHomeSystem;
        objective {
            verify lockExternalDoorsOnAwayMode;
            verify motionNotificationInAwayMode;
            verify motionVideoClip;
        }
    }

    verification networkAndPowerVerificationTest {
        subject testSubject : SmartHomeSystem;
        objective {
            verify appCommandLatency;
            verify tlsEncryption;
            verify localAutomationOffline;
            verify hubPowerConsumption;
        }
    }

    verification usabilityVerificationTest {
        subject testSubject : SmartHomeSystem;
        objective {
            verify elderlyFriendlyApp;
        }
    }
}
```