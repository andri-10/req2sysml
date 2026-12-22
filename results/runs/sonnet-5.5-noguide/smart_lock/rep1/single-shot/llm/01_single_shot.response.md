```sysml
package OfficeSmartLockSystem {
    private import ScalarValues::*;
    private import ISQ::*;
    private import SI::*;

    // ===== Domain items and signals =====
    item def Credential;
    item def NFCBadge :> Credential;
    item def SmartphoneCredential :> Credential;
    item def UnlockCommand;
    item def AccessRights;
    item def AccessEvent;

    attribute def Duration :> ScalarValues::Real;

    // ===== Port definitions =====
    port def NFCPort { in item badge : NFCBadge; }
    port def BLEPort { in item command : UnlockCommand; }
    port def GatewayLinkPort {
        out item accessEvents : AccessEvent;
        in item rightsUpdate : AccessRights;
    }
    port def CloudServicePort {
        in item events : AccessEvent;
        out item rights : AccessRights;
    }
    port def InsideHandlePort { in item operate : Boolean; }
    port def LatchPort { out item actuate : Boolean; }

    // ===== Part definitions =====
    part def SmartLock {
        attribute relockDelay : Real;            // seconds
        attribute rightsUpdateTime : Real;       // seconds
        attribute batteryOpeningsCapacity : Integer;
        attribute credentialsEncrypted : Boolean;
        attribute replayProtected : Boolean;
        attribute cloningProtected : Boolean;
        attribute insideOpenWithoutCredential : Boolean;

        port nfc : NFCPort;
        port ble : BLEPort;
        port gatewayLink : GatewayLinkPort;
        port insideHandle : InsideHandlePort;
        port latchCmd : LatchPort;

        part nfcReader : NFCReader;
        part bleModule : BLEModule;
        part controller : LockController;
        part latch : DoorLatch;
        part battery : Battery;
        part accessLog : AccessLog;
        part insideHandleMech : InsideHandle;
    }
    part def NFCReader { port nfc : NFCPort; }
    part def BLEModule { port ble : BLEPort; }
    part def LockController {
        attribute relockDelay : Real;
        port latchCmd : LatchPort;
        port gatewayLink : GatewayLinkPort;
    }
    part def DoorLatch { port cmd : LatchPort; }
    part def Battery {
        attribute openingsCapacity : Integer;
    }
    part def AccessLog { attribute recordedAttempts : Integer; }
    part def InsideHandle { port handle : InsideHandlePort; }
    part def Gateway {
        port lockSide : GatewayLinkPort;
        port cloudSide : CloudServicePort;
    }
    part def CloudAccessControlService {
        port gatewaySide : CloudServicePort;
    }
    part def OfficeSmartLockSystem {
        part lock : SmartLock;
        part gateway : Gateway;
        part cloud : CloudAccessControlService;   // external
        connection lockToGateway connect lock.gatewayLink to gateway.lockSide;
        connection gatewayToCloud connect gateway.cloudSide to cloud.gatewaySide;
    }

    part officeSmartLockSystem : OfficeSmartLockSystem;

    // ===== Requirements =====
    requirement def LockRequirement { doc /* Base requirement definition. */ }

    requirement <'LK-1'> openOnNFC : LockRequirement {
        doc /* The lock shall open when an authorised NFC badge is presented. */
    }
    requirement <'LK-2'> openOnBLE : LockRequirement {
        doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
    }
    requirement <'LK-3'> autoRelock : LockRequirement {
        doc /* The lock shall relock automatically 5 seconds after opening. */
        attribute relockDelay : Real;
        require constraint { relockDelay == 5.0 }
    }
    requirement <'LK-4'> recordAndUpload : LockRequirement {
        doc /* The lock shall record every access attempt and upload it via the gateway. */
    }
    requirement <'LK-5'> rightsUpdate : LockRequirement {
        doc /* Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        attribute rightsUpdateTime : Real;
        require constraint { rightsUpdateTime <= 60.0 }
    }
    requirement <'LK-6'> batteryLife : LockRequirement {
        doc /* The battery shall last for at least 40,000 openings. */
        attribute openingsCapacity : Integer;
        require constraint { openingsCapacity >= 40000 }
    }
    requirement <'LK-7'> insideEgress : LockRequirement {
        doc /* The door shall always be openable from the inside without a credential. */
        attribute insideOpenWithoutCredential : Boolean;
        require constraint { insideOpenWithoutCredential == true }
    }
    requirement <'LK-8'> credentialProtection : LockRequirement {
        doc /* Credentials shall be protected against cloning and replay attacks. */
        attribute cloningProtected : Boolean;
        attribute replayProtected : Boolean;
        require constraint { cloningProtected and replayProtected }
    }

    // ===== Satisfaction =====
    satisfy <'LK-1'> by officeSmartLockSystem.lock.nfcReader;
    satisfy <'LK-2'> by officeSmartLockSystem.lock.bleModule;
    satisfy <'LK-3'> by officeSmartLockSystem.lock.controller;
    satisfy <'LK-4'> by officeSmartLockSystem.lock.accessLog;
    satisfy <'LK-5'> by officeSmartLockSystem.gateway;
    satisfy <'LK-6'> by officeSmartLockSystem.lock.battery;
    satisfy <'LK-7'> by officeSmartLockSystem.lock.insideHandleMech;
    satisfy <'LK-8'> by officeSmartLockSystem.lock;

    // ===== Verification =====
    part def TestSystem;

    verification def VerifyLK1 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-1'>; }
    }
    verification def VerifyLK2 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-2'>; }
    }
    verification def VerifyLK3 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-3'>; }
    }
    verification def VerifyLK4 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-4'>; }
    }
    verification def VerifyLK5 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-5'>; }
    }
    verification def VerifyLK6 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-6'>; }
    }
    verification def VerifyLK7 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-7'>; }
    }
    verification def VerifyLK8 {
        subject lockUnderTest : SmartLock;
        objective { verify <'LK-8'>; }
    }

    verification verifyLK1 : VerifyLK1;
    verification verifyLK2 : VerifyLK2;
    verification verifyLK3 : VerifyLK3;
    verification verifyLK4 : VerifyLK4;
    verification verifyLK5 : VerifyLK5;
    verification verifyLK6 : VerifyLK6;
    verification verifyLK7 : VerifyLK7;
    verification verifyLK8 : VerifyLK8;
}
```