```sysml
package OfficeSmartLockModel {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ---------------- Items ----------------
    item def NfcCredential;
    item def BleUnlockCommand;
    item def UnlockSignal;
    item def AccessEvent;
    item def AccessRightsUpdate;
    item def InsideRequest;

    // ---------------- Ports ----------------
    port def NfcPort {
        out item credential : NfcCredential;
    }
    port def BlePort {
        out item command : BleUnlockCommand;
    }
    port def ActuatorPort {
        out item unlock : UnlockSignal;
    }
    port def EventPort {
        out item event : AccessEvent;
    }
    port def RightsPort {
        out item update : AccessRightsUpdate;
    }
    port def InsidePort {
        out item request : InsideRequest;
    }

    // ---------------- Structure ----------------
    part def NfcReader {
        port credentialOut : NfcPort;
    }
    part def BleModule {
        port commandOut : BlePort;
        port rightsIn : ~RightsPort;
    }
    part def AccessController {
        port credentialIn : ~NfcPort;
        port commandIn : ~BlePort;
        port unlockOut : ActuatorPort;
        port eventOut : EventPort;
        port rightsIn : ~RightsPort;
        attribute relockDelay : DurationValue;
        attribute rightsUpdateTime : DurationValue;
        attribute credentialProtected : Boolean;
        attribute antiReplayEnabled : Boolean;
        attribute logsAllAttempts : Boolean;
    }
    part def LockActuator {
        port unlockIn : ~ActuatorPort;
        port insideIn : ~InsidePort;
        attribute autoRelock : Boolean;
        attribute relockDelay : DurationValue;
    }
    part def InsideHandle {
        port requestOut : InsidePort;
        attribute openableWithoutCredential : Boolean;
    }
    part def Battery {
        attribute openingsCapacity : Integer;
    }
    part def Gateway {
        port eventIn : ~EventPort;
        port rightsOut : RightsPort;
    }
    part def SmartLock {
        part nfcReader : NfcReader;
        part bleModule : BleModule;
        part controller : AccessController;
        part actuator : LockActuator;
        part insideHandle : InsideHandle;
        part battery : Battery;
        part gateway : Gateway;

        connect nfcReader.credentialOut to controller.credentialIn;
        connect bleModule.commandOut to controller.commandIn;
        connect controller.unlockOut to actuator.unlockIn;
        connect controller.eventOut to gateway.eventIn;
        connect gateway.rightsOut to controller.rightsIn;
        connect insideHandle.requestOut to actuator.insideIn;
    }

    part smartLock : SmartLock;

    // ---------------- Requirements ----------------
    requirement <'LK-1'> openOnNfcBadge {
        doc /* The lock shall open when an authorised NFC badge is presented. */
    }
    requirement <'LK-2'> openOnBleCommand {
        doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
    }
    requirement <'LK-3'> autoRelock {
        doc /* The lock shall relock automatically 5 seconds after opening. */
        subject actuator : LockActuator;
        attribute relockTime : DurationValue = 5 [s];
        require constraint { actuator.relockDelay == relockTime }
    }
    requirement <'LK-4'> recordAndUploadAccessAttempts {
        doc /* The lock shall record every access attempt and upload it via the gateway. */
        subject controller : AccessController;
        require constraint { controller.logsAllAttempts == true }
    }
    requirement <'LK-5'> applyAccessRightsUpdates {
        doc /* Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        subject controller : AccessController;
        attribute maxUpdateTime : DurationValue = 1 [min];
        require constraint { controller.rightsUpdateTime <= maxUpdateTime }
    }
    requirement <'LK-6'> batteryLife {
        doc /* The battery shall last for at least 40,000 openings. */
        subject battery : Battery;
        attribute minOpenings : Integer = 40000;
        require constraint { battery.openingsCapacity >= minOpenings }
    }
    requirement <'LK-7'> insideOpenWithoutCredential {
        doc /* The door shall always be openable from the inside without a credential. */
        subject handle : InsideHandle;
        require constraint { handle.openableWithoutCredential == true }
    }
    requirement <'LK-8'> credentialProtection {
        doc /* Credentials shall be protected against cloning and replay attacks. */
        subject controller : AccessController;
        require constraint { controller.credentialProtected == true and controller.antiReplayEnabled == true }
    }

    // ---------------- Satisfaction ----------------
    satisfy openOnNfcBadge by smartLock.nfcReader;
    satisfy openOnNfcBadge by smartLock.controller;
    satisfy openOnNfcBadge by smartLock.actuator;
    satisfy openOnBleCommand by smartLock.bleModule;
    satisfy openOnBleCommand by smartLock.controller;
    satisfy openOnBleCommand by smartLock.actuator;
    satisfy autoRelock by smartLock.actuator;
    satisfy recordAndUploadAccessAttempts by smartLock.controller;
    satisfy recordAndUploadAccessAttempts by smartLock.gateway;
    satisfy applyAccessRightsUpdates by smartLock.gateway;
    satisfy applyAccessRightsUpdates by smartLock.controller;
    satisfy batteryLife by smartLock.battery;
    satisfy insideOpenWithoutCredential by smartLock.insideHandle;
    satisfy insideOpenWithoutCredential by smartLock.actuator;
    satisfy credentialProtection by smartLock.controller;
    satisfy credentialProtection by smartLock.nfcReader;
    satisfy credentialProtection by smartLock.bleModule;

    // ---------------- Verification ----------------
    verification def LockVerificationCase {
        subject testSubject : SmartLock;
    }

    verification nfcOpenTest {
        subject testSubject : SmartLock;
        objective {
            verify openOnNfcBadge;
        }
    }
    verification bleOpenTest {
        subject testSubject : SmartLock;
        objective {
            verify openOnBleCommand;
        }
    }
    verification relockTest {
        subject testSubject : SmartLock;
        objective {
            verify autoRelock;
        }
    }
    verification accessLoggingTest {
        subject testSubject : SmartLock;
        objective {
            verify recordAndUploadAccessAttempts;
        }
    }
    verification rightsUpdateTest {
        subject testSubject : SmartLock;
        objective {
            verify applyAccessRightsUpdates;
        }
    }
    verification batteryLifeTest {
        subject testSubject : SmartLock;
        objective {
            verify batteryLife;
        }
    }
    verification insideOpenTest {
        subject testSubject : SmartLock;
        objective {
            verify insideOpenWithoutCredential;
        }
    }
    verification credentialSecurityTest {
        subject testSubject : SmartLock;
        objective {
            verify credentialProtection;
        }
    }
}
```