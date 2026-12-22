```sysml
package OfficeSmartLockModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Interfaces ----------------
    item def NfcBadgeCredential;
    item def BleUnlockCommand;
    item def AccessRecord;
    item def AccessRightsUpdate;
    item def LockState;

    port def CredentialPort {
        in item credential : NfcBadgeCredential;
    }
    port def BlePort {
        in item command : BleUnlockCommand;
    }
    port def GatewayPort {
        out item record : AccessRecord;
        in item rightsUpdate : AccessRightsUpdate;
    }
    port def CloudPort {
        in item rightsUpdate : AccessRightsUpdate;
    }
    port def PowerPort {
        out item supply : LockState;
    }
    port def InteriorPort {
        in item release : LockState;
    }

    // ---------------- Structure ----------------
    part def NfcReader {
        port credentialOut : CredentialPort;
    }
    part def BleModule {
        port bleOut : BlePort;
    }
    part def Actuator {
        attribute openDuration : TimeValue = 5 [s];
    }
    part def Battery {
        attribute openingsCapacity : Real;
        port powerOut : PowerPort;
    }
    part def AccessController {
        port credentialIn : ~CredentialPort;
        port bleIn : ~BlePort;
        port gatewayOut : GatewayPort;
        attribute applyDelay : TimeValue;
        attribute securityFeatures : String;
    }
    part def Gateway {
        port lockIn : ~GatewayPort;
        port cloudOut : CloudPort;
    }
    part def InteriorHandle {
        port releaseOut : InteriorPort;
    }
    part def SmartLock {
        part nfcReader : NfcReader;
        part bleModule : BleModule;
        part actuator : Actuator;
        part battery : Battery;
        part controller : AccessController;
        part gateway : Gateway;
        part interiorHandle : InteriorHandle;

        connect nfcReader.credentialOut to controller.credentialIn;
        connect bleModule.bleOut to controller.bleIn;
        connect controller.gatewayOut to gateway.lockIn;
    }
    part def CloudAccessService {
        port cloudPort : ~CloudPort;
    }

    part smartLock : SmartLock;
    part cloudService : CloudAccessService;

    // ---------------- Requirements ----------------
    requirement <'LK-1'> nfcUnlock {
        doc /* The lock shall open when an authorised NFC badge is presented. */
        subject controller : AccessController;
    }

    requirement <'LK-2'> bleUnlock {
        doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
        subject controller : AccessController;
    }

    requirement <'LK-3'> autoRelock {
        doc /* The lock shall relock automatically 5 seconds after opening. */
        subject actuator : Actuator;
        attribute relockDelay : TimeValue = 5 [s];
        require constraint { actuator.openDuration == relockDelay }
    }

    requirement <'LK-4'> accessLogging {
        doc /* The lock shall record every access attempt and upload it via the gateway. */
        subject controller : AccessController;
    }

    requirement <'LK-5'> rightsUpdateLatency {
        doc /* Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        subject controller : AccessController;
        attribute maxApplyTime : TimeValue = 60 [s];
        require constraint { controller.applyDelay <= maxApplyTime }
    }

    requirement <'LK-6'> batteryLife {
        doc /* The battery shall last for at least 40,000 openings. */
        subject battery : Battery;
        attribute minOpenings : Real = 40000;
        require constraint { battery.openingsCapacity >= minOpenings }
    }

    requirement <'LK-7'> interiorRelease {
        doc /* The door shall always be openable from the inside without a credential. */
        subject interiorHandle : InteriorHandle;
    }

    requirement <'LK-8'> credentialProtection {
        doc /* Credentials shall be protected against cloning and replay attacks. */
        subject controller : AccessController;
        attribute securityFeatures : String;
    }

    // ---------------- Satisfaction ----------------
    satisfy nfcUnlock by smartLock.nfcReader;
    satisfy nfcUnlock by smartLock.controller;
    satisfy nfcUnlock by smartLock.actuator;

    satisfy bleUnlock by smartLock.bleModule;
    satisfy bleUnlock by smartLock.controller;
    satisfy bleUnlock by smartLock.actuator;

    satisfy autoRelock by smartLock.actuator;

    satisfy accessLogging by smartLock.controller;
    satisfy accessLogging by smartLock.gateway;

    satisfy rightsUpdateLatency by smartLock.controller;
    satisfy rightsUpdateLatency by smartLock.gateway;
    satisfy rightsUpdateLatency by cloudService;

    satisfy batteryLife by smartLock.battery;

    satisfy interiorRelease by smartLock.interiorHandle;
    satisfy interiorRelease by smartLock.actuator;

    satisfy credentialProtection by smartLock.controller;
    satisfy credentialProtection by smartLock.nfcReader;
    satisfy credentialProtection by smartLock.bleModule;

    // ---------------- Verification ----------------
    verification nfcUnlockTest {
        subject testSubject : SmartLock;
        objective {
            verify nfcUnlock;
        }
    }

    verification bleUnlockTest {
        subject testSubject : SmartLock;
        objective {
            verify bleUnlock;
        }
    }

    verification autoRelockTest {
        subject testSubject : SmartLock;
        objective {
            verify autoRelock;
        }
    }

    verification accessLoggingTest {
        subject testSubject : SmartLock;
        objective {
            verify accessLogging;
        }
    }

    verification rightsUpdateLatencyTest {
        subject testSubject : SmartLock;
        objective {
            verify rightsUpdateLatency;
        }
    }

    verification batteryLifeTest {
        subject testSubject : SmartLock;
        objective {
            verify batteryLife;
        }
    }

    verification interiorReleaseTest {
        subject testSubject : SmartLock;
        objective {
            verify interiorRelease;
        }
    }

    verification credentialProtectionTest {
        subject testSubject : SmartLock;
        objective {
            verify credentialProtection;
        }
    }
}
```