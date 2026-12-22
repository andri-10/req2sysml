# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 2 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 3:5: mismatched input 'import' expecting '}'
[ERROR syntax] line 3:24: no viable alternative at input '::'
[ERROR syntax] line 291:1: extraneous input '}' expecting EOF
[ERROR unresolved_reference] line 16:31: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 17:26: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 77:44: Couldn't resolve reference to Type 'String'.
[ERROR semantic] line 16:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 17:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 45:13: A usage must be typed by definitions.
[ERROR semantic] line 46:13: A usage must be typed by definitions.
[ERROR semantic] line 49:13: A usage must be typed by definitions.
[ERROR semantic] line 50:13: A usage must be typed by definitions.
[ERROR semantic] line 53:13: A usage must be typed by definitions.
[ERROR semantic] line 54:13: A usage must be typed by definitions.
[ERROR semantic] line 77:9: An attribute must be typed by attribute definitions.

## Previous attempts
- attempt 1: 48 -> 15 errors

## Requirement IDs that MUST remain in the model
FT-01, FT-02, FT-03, FT-04, FT-05, FT-06, FT-07, FT-08, FT-09, FT-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package FleetTelematicsModel {
   2 | 
   3 |     import ScalarValues::*;
   4 | 
   5 |     // ---------- Items ----------
   6 |     item def PositionReport;
   7 |     item def TemperatureReading;
   8 |     item def TachographRecord;
   9 |     item def TransportOrder;
  10 |     item def DeliveryConfirmation;
  11 |     item def ShipmentTemperatureRange;
  12 |     item def TemperatureAlert;
  13 | 
  14 |     // ---------- Value types ----------
  15 |     attribute def DurationValue {
  16 |         attribute magnitude : Real;
  17 |         attribute unit : String;
  18 |     }
  19 | 
  20 |     // ---------- Port definitions ----------
  21 |     port def PositionReportPort { ref item positionReport : PositionReport; }
  22 |     port def TemperatureReportPort { ref item temperatureReading : TemperatureReading; }
  23 |     port def CargoSensorPort { ref item sensorReading : TemperatureReading; }
  24 |     port def TachographPort { ref item tachographRecord : TachographRecord; }
  25 |     port def MapFeedPort { ref item mapPosition : PositionReport; }
  26 |     port def AlertPort { ref item alert : TemperatureAlert; }
  27 |     port def ShipmentRangePort { ref item shipmentRange : ShipmentTemperatureRange; }
  28 |     port def TransportOrderPort { ref item transportOrder : TransportOrder; }
  29 |     port def DeliveryConfirmationPort { ref item deliveryConfirmation : DeliveryConfirmation; }
  30 |     port def CustomerTmsPort { ref item confirmation : DeliveryConfirmation; }
  31 |     port def RestApiPort {
  32 |         ref item apiTransportOrder : TransportOrder;
  33 |         ref item apiDeliveryConfirmation : DeliveryConfirmation;
  34 |     }
  35 | 
  36 |     // ---------- Part definitions (inside boundary) ----------
  37 |     part def TelematicsUnit {
  38 |         doc /* Truck-mounted unit that reports position, logs cargo temperature, downloads tachograph data, and buffers data during loss of network coverage. */
  39 |         port positionOut : PositionReportPort;
  40 |         port temperatureOut : TemperatureReportPort;
  41 |         port sensorIn : CargoSensorPort;
  42 |         port tachographIn : TachographPort;
  43 | 
  44 |         attribute positionReportInterval : DurationValue {
  45 |             :>> magnitude = 60;
  46 |             :>> unit = "s";
  47 |         }
  48 |         attribute cargoLogInterval : DurationValue {
  49 |             :>> magnitude = 2;
  50 |             :>> unit = "min";
  51 |         }
  52 |         attribute offlineRetentionLimit : DurationValue {
  53 |             :>> magnitude = 30;
  54 |             :>> unit = "d";
  55 |         }
  56 |     }
  57 | 
  58 |     part def FleetDataService {
  59 |         doc /* Backend service that ingests position and temperature data from trucks, stores it, and supplies it to the alerting, filtering, and map functions. */
  60 |         port positionIn : PositionReportPort;
  61 |         port temperatureIn : TemperatureReportPort;
  62 |         port positionOut : MapFeedPort;
  63 |         port temperatureOut : TemperatureReportPort;
  64 |     }
  65 | 
  66 |     part def TemperatureAlertService {
  67 |         doc /* Compares each cargo temperature reading with the range set for the shipment and raises an alert to the dispatcher when the range is left. */
  68 |         port temperatureIn : TemperatureReportPort;
  69 |         port rangeIn : ShipmentRangePort;
  70 |         port alertOut : AlertPort;
  71 |     }
  72 | 
  73 |     part def LocationVisibilityFilter {
  74 |         doc /* Removes driver location data recorded outside working hours before it is made available to dispatchers. */
  75 |         port positionIn : MapFeedPort;
  76 |         port filteredOut : MapFeedPort;
  77 |         attribute workingHoursDefinition : String;
  78 |     }
  79 | 
  80 |     part def TransportOrderService {
  81 |         doc /* Manages transport orders, including the shipment temperature range, and sends new orders to drivers' tablets and to the REST API. */
  82 |         port orderOut : TransportOrderPort;
  83 |         port rangeOut : ShipmentRangePort;
  84 |         port apiIn : RestApiPort;
  85 |     }
  86 | 
  87 |     part def DriverTablet {
  88 |         doc /* In-cab tablet application that receives transport orders for the driver and captures delivery confirmations. */
  89 |         port orderIn : TransportOrderPort;
  90 |         port confirmationOut : DeliveryConfirmationPort;
  91 |     }
  92 | 
  93 |     part def DeliveryConfirmationForwarder {
  94 |         doc /* Receives delivery confirmations from drivers and forwards them to the customer TMS. */
  95 |         port confirmationIn : DeliveryConfirmationPort;
  96 |         port tmsOut : CustomerTmsPort;
  97 |     }
  98 | 
  99 |     part def TmsRestApi {
 100 |         doc /* REST API exposed by the backend so that third-party TMS products can integrate with transport orders and delivery data. */
 101 |         port requestIn : RestApiPort;
 102 |         port serviceOut : RestApiPort;
 103 |     }
 104 | 
 105 |     part def DispatcherConsole {
 106 |         doc /* Dispatcher web interface that displays all trucks on a live map and shows temperature alerts. */
 107 |         port mapIn : MapFeedPort;
 108 |         port alertIn : AlertPort;
 109 |     }
 110 | 
 111 |     // ---------- Part definitions (outside boundary) ----------
 112 |     part def CargoTemperatureSensor {
 113 |         doc /* External sensor that measures cargo temperature inside the trailer. */
 114 |         port readingOut : CargoSensorPort;
 115 |     }
 116 | 
 117 |     part def Tachograph {
 118 |         doc /* External digital tachograph that holds driving and rest time records. */
 119 |         port recordOut : TachographPort;
 120 |     }
 121 | 
 122 |     part def CustomerTms {
 123 |         doc /* External transport management system of the customer that receives delivery confirmations. */
 124 |         port confirmationIn : CustomerTmsPort;
 125 |     }
 126 | 
 127 |     part def ThirdPartyTms {
 128 |         doc /* External third-party TMS product that integrates through the REST API. */
 129 |         port requestOut : RestApiPort;
 130 |     }
 131 | 
 132 |     // ---------- System ----------
 133 |     part def FleetTelematicsSystem {
 134 |         doc /* FleetTelematicsSystem collects position, cargo temperature, and tachograph data from trucks, stores and shares it through a fleet backend, and supports dispatch and customer integration. */
 135 | 
 136 |         // Inside boundary
 137 |         part telematicsUnit : TelematicsUnit;
 138 |         part fleetDataService : FleetDataService;
 139 |         part temperatureAlertService : TemperatureAlertService;
 140 |         part locationVisibilityFilter : LocationVisibilityFilter;
 141 |         part transportOrderService : TransportOrderService;
 142 |         part driverTablet : DriverTablet;
 143 |         part deliveryConfirmationForwarder : DeliveryConfirmationForwarder;
 144 |         part tmsRestApi : TmsRestApi;
 145 |         part dispatcherConsole : DispatcherConsole;
 146 | 
 147 |         // Outside boundary
 148 |         part cargoTemperatureSensor : CargoTemperatureSensor;
 149 |         part tachograph : Tachograph;
 150 |         part customerTms : CustomerTms;
 151 |         part thirdPartyTms : ThirdPartyTms;
 152 | 
 153 |         // Connections
 154 |         connection cargoSensorLink connect cargoTemperatureSensor.readingOut to telematicsUnit.sensorIn;
 155 |         connection tachographLink connect tachograph.recordOut to telematicsUnit.tachographIn;
 156 |         connection truckPositionFeed connect telematicsUnit.positionOut to fleetDataService.positionIn;
 157 |         connection truckTemperatureFeed connect telematicsUnit.temperatureOut to fleetDataService.temperatureIn;
 158 |         connection temperatureToAlert connect fleetDataService.temperatureOut to temperatureAlertService.temperatureIn;
 159 |         connection shipmentRangeLink connect transportOrderService.rangeOut to temperatureAlertService.rangeIn;
 160 |         connection alertToDispatcher connect temperatureAlertService.alertOut to dispatcherConsole.alertIn;
 161 |         connection positionToFilter connect fleetDataService.positionOut to locationVisibilityFilter.positionIn;
 162 |         connection filteredMapFeed connect locationVisibilityFilter.filteredOut to dispatcherConsole.mapIn;
 163 |         connection orderToTablet connect transportOrderService.orderOut to driverTablet.orderIn;
 164 |         connection confirmationFromTablet connect driverTablet.confirmationOut to deliveryConfirmationForwarder.confirmationIn;
 165 |         connection confirmationToCustomerTms connect deliveryConfirmationForwarder.tmsOut to customerTms.confirmationIn;
 166 |         connection thirdPartyRequests connect thirdPartyTms.requestOut to tmsRestApi.requestIn;
 167 |         connection restApiToOrders connect tmsRestApi.serviceOut to transportOrderService.apiIn;
 168 | 
 169 |         // Allocations (requirement satisfaction)
 170 |         satisfy requirement <'FT-01'> by telematicsUnit;
 171 |         satisfy requirement <'FT-02'> by telematicsUnit;
 172 |         satisfy requirement <'FT-03'> by temperatureAlertService;
 173 |         satisfy requirement <'FT-04'> by dispatcherConsole;
 174 |         satisfy requirement <'FT-04'> by fleetDataService;
 175 |         satisfy requirement <'FT-05'> by transportOrderService;
 176 |         satisfy requirement <'FT-05'> by driverTablet;
 177 |         satisfy requirement <'FT-06'> by telematicsUnit;
 178 |         satisfy requirement <'FT-07'> by deliveryConfirmationForwarder;
 179 |         satisfy requirement <'FT-08'> by telematicsUnit;
 180 |         satisfy requirement <'FT-09'> by locationVisibilityFilter;
 181 |         satisfy requirement <'FT-10'> by tmsRestApi;
 182 |     }
 183 | 
 184 |     // ---------- Requirements ----------
 185 |     requirement <'FT-01'> reqPositionReporting {
 186 |         doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
 187 |         subject unit : TelematicsUnit;
 188 |         require constraint { unit.positionReportInterval.magnitude == 60 }
 189 |     }
 190 | 
 191 |     requirement <'FT-02'> reqCargoTemperatureLogging {
 192 |         doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
 193 |         subject unit : TelematicsUnit;
 194 |         require constraint { unit.cargoLogInterval.magnitude == 2 }
 195 |     }
 196 | 
 197 |     requirement <'FT-03'> reqTemperatureExcursionAlert {
 198 |         doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
 199 |     }
 200 | 
 201 |     requirement <'FT-04'> reqLiveFleetMap {
 202 |         doc /* Dispatchers shall see all trucks on a live map (FT-04). */
 203 |     }
 204 | 
 205 |     requirement <'FT-05'> reqTransportOrderDelivery {
 206 |         doc /* Drivers shall receive new transport orders on the in-cab tablet (FT-05). */
 207 |     }
 208 | 
 209 |     requirement <'FT-06'> reqTachographDownload {
 210 |         doc /* The system shall download driving and rest times from the digital tachograph (FT-06). */
 211 |     }
 212 | 
 213 |     requirement <'FT-07'> reqDeliveryConfirmationForwarding {
 214 |         doc /* Delivery confirmations shall be forwarded to the customer TMS (FT-07). */
 215 |     }
 216 | 
 217 |     requirement <'FT-08'> reqOfflineDataRetention {
 218 |         doc /* The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). */
 219 |         subject unit : TelematicsUnit;
 220 |         require constraint { unit.offlineRetentionLimit.magnitude <= 30 }
 221 |     }
 222 | 
 223 |     requirement <'FT-09'> reqDriverLocationPrivacy {
 224 |         doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
 225 |     }
 226 | 
 227 |     requirement <'FT-10'> reqTmsRestApi {
 228 |         doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
 229 |     }
 230 | 
 231 |     // ---------- Verification cases ----------
 232 |     verification verifyPositionReportingInterval {
 233 |         doc /* Method: test. With ignition on, log position messages over several hours and confirm a 60-second period, and no reports with ignition off. */
 234 |         subject sut : FleetTelematicsSystem;
 235 |         objective { verify requirement <'FT-01'>; }
 236 |     }
 237 | 
 238 |     verification verifyCargoTemperatureLogging {
 239 |         doc /* Method: test. Connect a simulated cargo sensor and confirm log entries at 2-minute intervals. */
 240 |         subject sut : FleetTelematicsSystem;
 241 |         objective { verify requirement <'FT-02'>; }
 242 |     }
 243 | 
 244 |     verification verifyTemperatureExcursionAlert {
 245 |         doc /* Method: test. Inject readings inside and outside the shipment range and confirm alerts reach the dispatcher console only for out-of-range values. */
 246 |         subject sut : FleetTelematicsSystem;
 247 |         objective { verify requirement <'FT-03'>; }
 248 |     }
 249 | 
 250 |     verification demonstrateLiveFleetMap {
 251 |         doc /* Method: demonstration. Operate simulated trucks and show all trucks appear on the dispatcher live map with current positions. */
 252 |         subject sut : FleetTelematicsSystem;
 253 |         objective { verify requirement <'FT-04'>; }
 254 |     }
 255 | 
 256 |     verification verifyOrderDeliveryToTablet {
 257 |         doc /* Method: test. Create a transport order and confirm it appears on the target driver tablet. */
 258 |         subject sut : FleetTelematicsSystem;
 259 |         objective { verify requirement <'FT-05'>; }
 260 |     }
 261 | 
 262 |     verification verifyTachographDownload {
 263 |         doc /* Method: test. Connect a tachograph test card or simulator and confirm records are downloaded and available in the backend. */
 264 |         subject sut : FleetTelematicsSystem;
 265 |         objective { verify requirement <'FT-06'>; }
 266 |     }
 267 | 
 268 |     verification verifyDeliveryConfirmationForwarding {
 269 |         doc /* Method: test. Submit a delivery confirmation and confirm receipt by the customer TMS test endpoint. */
 270 |         subject sut : FleetTelematicsSystem;
 271 |         objective { verify requirement <'FT-07'>; }
 272 |     }
 273 | 
 274 |     verification analyzeOfflineRetention {
 275 |         doc /* Method: analysis. Verify buffer capacity and purge policy support at least 30-day retention for the worst-case reporting rate, and test an outage-and-recovery scenario. */
 276 |         subject sut : FleetTelematicsSystem;
 277 |         objective { verify requirement <'FT-08'>; }
 278 |     }
 279 | 
 280 |     verification inspectWorkingHoursFilter {
 281 |         doc /* Method: inspection. Review filter logic and run tests with positions inside and outside working hours, confirming out-of-hours positions never reach the dispatcher console. */
 282 |         subject sut : FleetTelematicsSystem;
 283 |         objective { verify requirement <'FT-09'>; }
 284 |     }
 285 | 
 286 |     verification verifyRestApiIntegration {
 287 |         doc /* Method: test. Run a reference third-party TMS client against the REST API and confirm it can exchange transport orders and delivery data. */
 288 |         subject sut : FleetTelematicsSystem;
 289 |         objective { verify requirement <'FT-10'>; }
 290 |     }
 291 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

