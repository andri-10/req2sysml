```sysml
package SmartLockModel {
    import ScalarValues::*;
    import ISQ::*;
    import SI::*;

    // ---------------- Items ----------------
    item def NfcFrame;
    item def BleFrame;
    item def CredentialPresentation;
    item def UnlockCommand;
    item def AccessRights;
    item def OpenGrant;
    item def OpenCommand;
    item def MechanicalRelease;
    item def PowerFeed;
    item def AccessEvent;
    item def AccessRecord;

    // ---------------- Port definitions ----------------
    port def NfcPort {
        inout item nfcFrame : NfcFrame;
    }
    port def BlePort {
        inout item bleFrame : BleFrame;
    }
    port def CredentialPort {
        inout item credentialPresentation : CredentialPresentation;
        inout item unlockCommand : UnlockCommand;
    }
    port def ControlPort {
        inout item openGrant : OpenGrant;
    }
    port def ActuationPort {
        inout item openCommand : OpenCommand;
    }
    port def ReleasePort {
        inout item mechanicalRelease : MechanicalRelease;
    }
    port def PowerPort {
        inout item powerFeed : PowerFeed;
    }
    port def LogPort {
        inout item accessEvent : AccessEvent;
        inout item accessRecord : AccessRecord;
    }
    port def RightsPort {
        inout item accessRights : AccessRights;
    }
    port def GatewayPort {
        inout item accessRecord : AccessRecord;
        inout item accessRights : AccessRights;
    }

    // ---------------- Part definitions (internal) ----------------
    part def NfcReader {
        inout port nfcLink : NfcPort;
        out port credentialOut : CredentialPort;
    }

    part def BleReceiver {
        inout port bleLink : BlePort;
        out port unlockOut : CredentialPort;
    }

    part def CredentialVerifier {
        in port credentialIn : CredentialPort;
        in port unlockIn : CredentialPort;
        in port rightsIn : RightsPort;
        out port grantOut : ControlPort;
        out port eventOut : LogPort;
    }

    part def LockController {
        attribute relockDelay : TimeValue = 5 [s];
        in port grantIn : ControlPort;
        out port openOut : ActuationPort;
    }

    part def LockActuator {
        in port openIn : ActuationPort;
        in port releaseIn : ReleasePort;
        in port powerIn : PowerPort;
    }

    part def InsideRelease {
        out port releaseOut : ReleasePort;
    }

    part def AccessRightsStore {
        attribute rightsUpdateLatency : TimeValue = 60 [s];
        in port rightsIn : RightsPort;
        out port rightsOut : RightsPort;
    }

    part def AccessLogger {
        in port eventIn : LogPort;
        out port recordOut : LogPort;
    }

    part def GatewayLink {
        in port recordIn : LogPort;
        inout port uplinkOut : GatewayPort;
        out port rightsOut : RightsPort;
    }

    part def BatteryPack {
        attribute openingLife : Integer = 40000;
        out port powerOut : PowerPort;
    }

    // ---------------- Part definitions (external) ----------------
    part def NfcBadge {
        inout port radioPort : NfcPort;
    }

    part def Smartphone {
        inout port blePort : BlePort;
    }

    part def Gateway {
        inout port lockPort : GatewayPort;
        inout port cloudPort : GatewayPort;
    }

    part def CloudAccessService {
        inout port gatewayPort : GatewayPort;
    }

    // ---------------- System ----------------
    part def SmartLockSystem {
        part nfcReader : NfcReader;
        part bleReceiver : BleReceiver;
        part credentialVerifier : CredentialVerifier;
        part lockController : LockController;
        part lockActuator : LockActuator;
        part insideRelease : InsideRelease;
        part accessRightsStore : AccessRightsStore;
        part accessLogger : AccessLogger;
        part gatewayLink : GatewayLink;
        part batteryPack : BatteryPack;

        connect nfcReader.credentialOut to credentialVerifier.credentialIn;
        connect bleReceiver.unlockOut to credentialVerifier.unlockIn;
        connect credentialVerifier.grantOut to lockController.grantIn;
        connect lockController.openOut to lockActuator.openIn;
        connect insideRelease.releaseOut to lockActuator.releaseIn;
        connect batteryPack.powerOut to lockActuator.powerIn;
        connect credentialVerifier.eventOut to accessLogger.eventIn;
        connect accessLogger.recordOut to gatewayLink.recordIn;
        connect gatewayLink.rightsOut to accessRightsStore.rightsIn;
        connect accessRightsStore.rightsOut to credentialVerifier.rightsIn;
    }

    // ---------------- System context (boundary + allocations) ----------------
    part def SmartLockContext {
        part smartLock : SmartLockSystem;
        part nfcBadge : NfcBadge;
        part smartphone : Smartphone;
        part gateway : Gateway;
        part cloudAccessService : CloudAccessService;

        connect nfcBadge.radioPort to smartLock.nfcReader.nfcLink;
        connect smartphone.blePort to smartLock.bleReceiver.bleLink;
        connect smartLock.gatewayLink.uplinkOut to gateway.lockPort;
        connect gateway.cloudPort to cloudAccessService.gatewayPort;

        // LK-1 allocations
        satisfy LK1_NfcUnlock by smartLock.nfcReader;
        satisfy LK1_NfcUnlock by smartLock.credentialVerifier;
        satisfy LK1_NfcUnlock by smartLock.lockActuator;

        // LK-2 allocations
        satisfy LK2_BleUnlock by smartLock.bleReceiver;
        satisfy LK2_BleUnlock by smartLock.credentialVerifier;
        satisfy LK2_BleUnlock by smartLock.lockActuator;

        // LK-3 allocation
        satisfy LK3_RelockDelay by smartLock.lockController;

        // LK-4 allocations
        satisfy LK4_AccessRecordUpload by smartLock.accessLogger;
        satisfy LK4_AccessRecordUpload by smartLock.gatewayLink;

        // LK-5 allocations
        satisfy LK5_RightsUpdateLatency by smartLock.accessRightsStore;
        satisfy LK5_RightsUpdateLatency by smartLock.gatewayLink;

        // LK-6 allocation
        satisfy LK6_BatteryOpenings by smartLock.batteryPack;

        // LK-7 allocation
        satisfy LK7_InsideOpenWithoutCredential by smartLock.insideRelease;

        // LK-8 allocation
        satisfy LK8_CredentialProtection by smartLock.credentialVerifier;
    }

    // ---------------- Requirements ----------------
    requirement <'LK-1'> LK1_NfcUnlock {
        doc /* LK-1: The lock shall open when an authorised NFC badge is presented. */
        subject sut : SmartLockSystem;
    }

    requirement <'LK-2'> LK2_BleUnlock {
        doc /* LK-2: The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
        subject sut : SmartLockSystem;
    }

    requirement <'LK-3'> LK3_RelockDelay {
        doc /* LK-3: The lock shall relock automatically 5 seconds after opening. */
        subject lockController : LockController;
        require constraint { lockController.relockDelay == 5 [s] }
    }

    requirement <'LK-4'> LK4_AccessRecordUpload {
        doc /* LK-4: The lock shall record every access attempt and upload it via the gateway. */
        subject sut : SmartLockSystem;
    }

    requirement <'LK-5'> LK5_RightsUpdateLatency {
        doc /* LK-5: Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
        subject accessRightsStore : AccessRightsStore;
        // 1 minute expressed in seconds
        require constraint { accessRightsStore.rightsUpdateLatency <= 60 [s] }
    }

    requirement <'LK-6'> LK6_BatteryOpenings {
        doc /* LK-6: The battery shall last for at least 40,000 openings. */
        subject batteryPack : BatteryPack;
        require constraint { batteryPack.openingLife >= 40000 }
    }

    requirement <'LK-7'> LK7_InsideOpenWithoutCredential {
        doc /* LK-7: The door shall always be openable from the inside without a credential. */
        subject sut : SmartLockSystem;
    }

    requirement <'LK-8'> LK8_CredentialProtection {
        doc /* LK-8: Credentials shall be protected against cloning and replay attacks. */
        subject sut : SmartLockSystem;
    }

    // ---------------- Verification cases ----------------
    verification nfcBadgeAuthorisationTest {
        doc /* Method: test. Present authorised and unauthorised badges at the reader and confirm the lock opens only for authorised badges. */
        subject sut : SmartLockSystem;
        objective { verify LK1_NfcUnlock; }
    }

    verification bleUnlockCommandTest {
        doc /* Method: test. Send unlock commands from authorised and unauthorised smartphones over BLE and confirm the lock responds correctly. */
        subject sut : SmartLockSystem;
        objective { verify LK2_BleUnlock; }
    }

    verification relockDelayMeasurement {
        doc /* Method: test. Measure the time from opening to automatic relock and confirm it is 5 seconds. */
        subject sut : SmartLockSystem;
        objective { verify LK3_RelockDelay; }
    }

    verification accessRecordUploadTest {
        doc /* Method: test. Generate granted and denied attempts and confirm each record appears at the cloud service via the gateway. */
        subject sut : SmartLockSystem;
        objective { verify LK4_AccessRecordUpload; }
    }

    verification rightsUpdateLatencyTest {
        doc /* Method: test. Change access rights in the cloud and measure the time until the lock enforces the change; it must be no more than 1 minute. */
        subject sut : SmartLockSystem;
        objective { verify LK5_RightsUpdateLatency; }
    }

    verification batteryEnduranceTest {
        doc /* Method: test. Run an accelerated open/close cycle until end of life and confirm at least 40,000 openings, or use an analysis of battery capacity and energy per opening. */
        subject sut : SmartLockSystem;
        objective { verify LK6_BatteryOpenings; }
    }

    verification insideReleaseDemonstration {
        doc /* Method: demonstration. Demonstrate opening from the inside with no credential, with the electronics unpowered and with a flat battery. */
        subject sut : SmartLockSystem;
        objective { verify LK7_InsideOpenWithoutCredential; }
    }

    verification credentialSecurityAnalysis {
        doc /* Method: analysis. Analyse the credential protocol for cloning and replay resistance, and test replayed and cloned credentials against the verifier. */
        subject sut : SmartLockSystem;
        objective { verify LK8_CredentialProtection; }
    }
}
```