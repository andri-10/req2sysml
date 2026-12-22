```sysml
package OfficeSmartLock {

	import ScalarValues::*;

	// ---------- Items exchanged across interfaces ----------
	item def Credential;
	item def UnlockCommand;
	item def AccessEvent;
	item def AccessRightsUpdate;
	item def ManualReleaseSignal;

	// ---------- Port definitions ----------
	port def CredentialPort {
		out item credential : Credential;
	}

	port def BlePort {
		out item command : UnlockCommand;
	}

	port def GatewayLinkPort {
		out item accessEvent : AccessEvent;
		in item rightsUpdate : AccessRightsUpdate;
	}

	port def CloudLinkPort {
		in item rightsUpdate : AccessRightsUpdate;
	}

	port def ManualReleasePort {
		out item release : ManualReleaseSignal;
	}

	// ---------- Part definitions: system elements ----------
	part def SmartLock {
		attribute nfcUnlockEnabled : Boolean;
		attribute bleUnlockEnabled : Boolean;
		attribute relockDelaySeconds : Real;
		attribute openingsCapacity : Integer;
		attribute rightsUpdateLatencySeconds : Real;
		attribute accessRecordingEnabled : Boolean;
		attribute insideReleaseWithoutCredential : Boolean;
		attribute cloneAndReplayProtected : Boolean;

		port credentialIn : ~CredentialPort;
		port bleIn : ~BlePort;
		port gatewayLink : GatewayLinkPort;
		port manualReleaseIn : ~ManualReleasePort;

		part nfcReader : NfcReader;
		part bleModule : BleModule;
		part controller : LockController;
		part lockMechanism : LockMechanism;
		part battery : Battery;
		part accessLogger : AccessLogger;
		part insideHandle : InsideHandle;
	}

	part def NfcReader;
	part def BleModule;
	part def LockController;
	part def LockMechanism;
	part def InsideHandle;
	part def AccessLogger;

	part def Battery {
		attribute ratedOpenings : Integer;
	}

	// ---------- Part definitions: external actors and services ----------
	part def BuildingGateway {
		port lockLink : ~GatewayLinkPort;
		port cloudLink : CloudLinkPort;
	}

	part def CloudAccessControlService {
		port gatewayLink : ~CloudLinkPort;
	}

	part def NfcBadge {
		port credentialOut : CredentialPort;
	}

	part def Smartphone {
		port bleOut : BlePort;
	}

	part def Occupant {
		port releaseOut : ManualReleasePort;
	}

	// ---------- System ----------
	part def OfficeSmartLockSystem {

		part smartLock : SmartLock {
			attribute :>> nfcUnlockEnabled = true;
			attribute :>> bleUnlockEnabled = true;
			attribute :>> relockDelaySeconds = 5.0;
			attribute :>> openingsCapacity = 40000;
			attribute :>> rightsUpdateLatencySeconds = 30.0;
			attribute :>> accessRecordingEnabled = true;
			attribute :>> insideReleaseWithoutCredential = true;
			attribute :>> cloneAndReplayProtected = true;
		}

		part gateway : BuildingGateway;
		part cloud : CloudAccessControlService;
		part badge : NfcBadge;
		part phone : Smartphone;
		part occupant : Occupant;

		connect badge.credentialOut to smartLock.credentialIn;
		connect phone.bleOut to smartLock.bleIn;
		connect occupant.releaseOut to smartLock.manualReleaseIn;
		connect smartLock.gatewayLink to gateway.lockLink;
		connect gateway.cloudLink to cloud.gatewayLink;

		// Satisfaction relationships
		satisfy requirement lk1OpenOnNfcBadge by smartLock.nfcReader;
		satisfy requirement lk2OpenOnBleCommand by smartLock.bleModule;
		satisfy requirement lk3RelockAfter5Seconds by smartLock.controller;
		satisfy requirement lk4RecordAndUploadAccess by smartLock.accessLogger;
		satisfy requirement lk5RightsUpdateWithin1Minute by smartLock.controller;
		satisfy requirement lk6BatteryOpenings40000 by smartLock.battery;
		satisfy requirement lk7InsideOpenWithoutCredential by smartLock.insideHandle;
		satisfy requirement lk8CredentialAntiCloning by smartLock.controller;
	}

	// ---------- Requirements ----------
	requirement <'LK-1'> lk1OpenOnNfcBadge {
		doc /* The lock shall open when an authorised NFC badge is presented. */
		subject smartLock : SmartLock;
		require constraint { smartLock.nfcUnlockEnabled == true }
	}

	requirement <'LK-2'> lk2OpenOnBleCommand {
		doc /* The lock shall open when an authorised smartphone sends an unlock command via Bluetooth Low Energy. */
		subject smartLock : SmartLock;
		require constraint { smartLock.bleUnlockEnabled == true }
	}

	requirement <'LK-3'> lk3RelockAfter5Seconds {
		doc /* The lock shall relock automatically 5 seconds after opening. */
		subject smartLock : SmartLock;
		require constraint { smartLock.relockDelaySeconds == 5.0 }
	}

	requirement <'LK-4'> lk4RecordAndUploadAccess {
		doc /* The lock shall record every access attempt and upload it via the gateway. */
		subject smartLock : SmartLock;
		require constraint { smartLock.accessRecordingEnabled == true }
	}

	requirement <'LK-5'> lk5RightsUpdateWithin1Minute {
		doc /* Updated access rights shall be applied to the lock within 1 minute of a change in the cloud service. */
		subject smartLock : SmartLock;
		require constraint { smartLock.rightsUpdateLatencySeconds <= 60.0 }
	}

	requirement <'LK-6'> lk6BatteryOpenings40000 {
		doc /* The battery shall last for at least 40,000 openings. */
		subject smartLock : SmartLock;
		require constraint { smartLock.openingsCapacity >= 40000 }
	}

	requirement <'LK-7'> lk7InsideOpenWithoutCredential {
		doc /* The door shall always be openable from the inside without a credential. */
		subject smartLock : SmartLock;
		require constraint { smartLock.insideReleaseWithoutCredential == true }
	}

	requirement <'LK-8'> lk8CredentialAntiCloning {
		doc /* Credentials shall be protected against cloning and replay attacks. */
		subject smartLock : SmartLock;
		require constraint { smartLock.cloneAndReplayProtected == true }
	}

	// ---------- Verification cases (one per requirement) ----------
	verification vcLK1 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk1OpenOnNfcBadge;
		}
	}

	verification vcLK2 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk2OpenOnBleCommand;
		}
	}

	verification vcLK3 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk3RelockAfter5Seconds;
		}
	}

	verification vcLK4 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk4RecordAndUploadAccess;
		}
	}

	verification vcLK5 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk5RightsUpdateWithin1Minute;
		}
	}

	verification vcLK6 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk6BatteryOpenings40000;
		}
	}

	verification vcLK7 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk7InsideOpenWithoutCredential;
		}
	}

	verification vcLK8 {
		subject testedSystem : OfficeSmartLockSystem;
		objective {
			verify requirement lk8CredentialAntiCloning;
		}
	}
}
```