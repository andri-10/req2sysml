```sysml
package AGVFleetDistributionWarehouse {

	import ScalarValues::*;

	// ---------- Items exchanged across interfaces ----------

	item def TransportOrder {
		attribute orderId : String;
		attribute pickUpLocation : String;
		attribute dropOffLocation : String;
	}

	item def OrderCompletion {
		attribute orderId : String;
	}

	item def StatusMessage {
		attribute agvId : String;
		attribute batteryLevelPct : Real;
	}

	// ---------- Port definitions ----------

	// Fleet manager perspective: receives orders from WMS, reports completions to WMS
	port def WMSLink {
		in item transportOrder : TransportOrder;
		out item orderCompletion : OrderCompletion;
	}

	// Fleet manager perspective: sends assignments to AGV, receives status from AGV
	port def FleetCommLink {
		out item assignment : TransportOrder;
		in item status : StatusMessage;
	}

	// ---------- Part definitions ----------

	part def AGV {
		attribute palletStandard : String = "EUR";
		attribute maxLoadKg : Real = 1000;
		attribute maxSpeedUnloadedMps : Real = 2.0;
		attribute maxSpeedLoadedMps : Real = 1.2;
		attribute batteryLevelPct : Real;
		attribute chargeThresholdPct : Real = 20;
		attribute personDetectionDistanceM : Real = 1.0;
		attribute positioningToleranceMm : Real = 10;

		port commPort : ~FleetCommLink;
	}

	part def ChargingStation {
	}

	part def FleetManager {
		attribute throughputPalletMovesPerHour : Real = 120;

		port wmsPort : WMSLink;
		port agvLink1 : FleetCommLink;
		port agvLink2 : FleetCommLink;
	}

	part def AGVFleetSystem {
		part fleetManager : FleetManager;
		part agv1 : AGV;
		part agv2 : AGV;
		part chargingStations[2] : ChargingStation;

		connect fleetManager.agvLink1 to agv1.commPort;
		connect fleetManager.agvLink2 to agv2.commPort;
	}

	part def WMS {
		port fleetPort : ~WMSLink;
	}

	part def WarehouseContext {
		attribute floorAreaM2 : Real = 18000;

		part wms : WMS;
		part agvFleet : AGVFleetSystem;

		connect wms.fleetPort to agvFleet.fleetManager.wmsPort;
	}

	part warehouseContext : WarehouseContext;

	// ---------- Requirements ----------

	requirement <'AGV-01'> fleetOrderAssignment {
		doc /* The fleet manager shall receive transport orders from the WMS and assign each order to an available AGV. Priority: M */
		subject fleetManager : FleetManager;
	}

	requirement <'AGV-02'> agvNavigation {
		doc /* Each AGV shall navigate to pick-up and drop-off locations without physical guide lines. Priority: M */
		subject agv : AGV;
	}

	requirement <'AGV-03'> palletLiftAndLower {
		doc /* Each AGV shall lift and lower standard EUR pallets with a load of up to 1,000 kg. Priority: M */
		subject agv : AGV;
		require constraint { agv.maxLoadKg >= 1000 }
	}

	requirement <'AGV-04'> aisleSegmentDirectionControl {
		doc /* The fleet manager shall prevent two AGVs from entering the same aisle segment in opposite directions. Priority: M */
		subject fleetManager : FleetManager;
	}

	requirement <'AGV-05'> lowBatteryCharging {
		doc /* An AGV shall drive to a free charging station when its battery level falls below 20 %. Priority: M */
		subject agv : AGV;
		require constraint { agv.chargeThresholdPct == 20 }
	}

	requirement <'AGV-06'> orderCompletionReporting {
		doc /* The fleet manager shall report the completion of each transport order to the WMS. Priority: M */
		subject fleetManager : FleetManager;
	}

	requirement <'AGV-07'> personDetectionStop {
		doc /* An AGV shall stop before contact when a person is detected within 1 m in its direction of travel. Priority: M */
		subject agv : AGV;
		require constraint { agv.personDetectionDistanceM >= 1.0 }
	}

	requirement <'AGV-08'> speedLimits {
		doc /* AGVs shall travel at a maximum speed of 2 m/s when unloaded and 1.2 m/s when loaded. Priority: M */
		subject agv : AGV;
		require constraint { agv.maxSpeedUnloadedMps <= 2.0 and agv.maxSpeedLoadedMps <= 1.2 }
	}

	requirement <'AGV-09'> fleetThroughput {
		doc /* The fleet shall handle at least 120 pallet movements per hour. Priority: M */
		subject fleetManager : FleetManager;
		require constraint { fleetManager.throughputPalletMovesPerHour >= 120 }
	}

	requirement <'AGV-10'> dropOffPositioningAccuracy {
		doc /* AGVs shall position pallets at drop-off locations with an accuracy of ±10 mm. Priority: M */
		subject agv : AGV;
		require constraint { agv.positioningToleranceMm <= 10 }
	}

	requirement <'AGV-11'> commLossSafeStop {
		doc /* If communication with the fleet manager is lost, an AGV shall stop safely and wait for reconnection. Priority: M */
		subject agv : AGV;
	}

	// ---------- Satisfaction relationships ----------

	satisfy fleetOrderAssignment by warehouseContext.agvFleet.fleetManager;
	satisfy agvNavigation by warehouseContext.agvFleet.agv1;
	satisfy palletLiftAndLower by warehouseContext.agvFleet.agv1;
	satisfy aisleSegmentDirectionControl by warehouseContext.agvFleet.fleetManager;
	satisfy lowBatteryCharging by warehouseContext.agvFleet.agv1;
	satisfy orderCompletionReporting by warehouseContext.agvFleet.fleetManager;
	satisfy personDetectionStop by warehouseContext.agvFleet.agv1;
	satisfy speedLimits by warehouseContext.agvFleet.agv1;
	satisfy fleetThroughput by warehouseContext.agvFleet.fleetManager;
	satisfy dropOffPositioningAccuracy by warehouseContext.agvFleet.agv1;
	satisfy commLossSafeStop by warehouseContext.agvFleet.agv1;

	// ---------- Verification cases ----------

	verification vcAGV01 {
		doc /* Method: Test. Inject transport orders from a simulated WMS and confirm assignment to available AGVs. */
		subject sut : AGVFleetSystem;
		objective { verify requirement fleetOrderAssignment; }
	}

	verification vcAGV02 {
		doc /* Method: Test. Run AGV navigation between pick-up and drop-off points with no guide lines present. */
		subject sut : AGV;
		objective { verify requirement agvNavigation; }
	}

	verification vcAGV03 {
		doc /* Method: Test. Lift and lower a standard EUR pallet loaded to 1,000 kg. */
		subject sut : AGV;
		objective { verify requirement palletLiftAndLower; }
	}

	verification vcAGV04 {
		doc /* Method: Test. Command two AGVs toward the same aisle segment in opposite directions and confirm one is held. */
		subject sut : AGVFleetSystem;
		objective { verify requirement aisleSegmentDirectionControl; }
	}

	verification vcAGV05 {
		doc /* Method: Test. Drain battery below 20 % and confirm routing to a free charging station. */
		subject sut : AGV;
		objective { verify requirement lowBatteryCharging; }
	}

	verification vcAGV06 {
		doc /* Method: Test. Complete transport orders and confirm a completion report reaches the WMS for each one. */
		subject sut : AGVFleetSystem;
		objective { verify requirement orderCompletionReporting; }
	}

	verification vcAGV07 {
		doc /* Method: Test. Place a person within 1 m in the direction of travel and confirm the AGV stops before contact. */
		subject sut : AGV;
		objective { verify requirement personDetectionStop; }
	}

	verification vcAGV08 {
		doc /* Method: Test. Measure maximum speed unloaded and loaded against the 2 m/s and 1.2 m/s limits. */
		subject sut : AGV;
		objective { verify requirement speedLimits; }
	}

	verification vcAGV09 {
		doc /* Method: Analysis. Confirm by simulation that the fleet sustains at least 120 pallet movements per hour. */
		subject sut : AGVFleetSystem;
		objective { verify requirement fleetThroughput; }
	}

	verification vcAGV10 {
		doc /* Method: Test. Measure drop-off position error and confirm it is within ±10 mm. */
		subject sut : AGV;
		objective { verify requirement dropOffPositioningAccuracy; }
	}

	verification vcAGV11 {
		doc /* Method: Test. Interrupt fleet manager communication and confirm the AGV stops safely and waits for reconnection. */
		subject sut : AGV;
		objective { verify requirement commLossSafeStop; }
	}
}
```