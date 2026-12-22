# SYSTEM

[stage:repair] You are an expert SysML v2 modeler fixing a model so that it is accepted by the OMG
SysML v2 Pilot Implementation parser and validator. You make targeted, minimal corrections: you keep
all requirement identifiers (`<'ID'>` short names), requirement texts, satisfy/verify relationships
and every element that is already valid. You never delete a requirement, satisfy or verify statement
to silence an error unless it cannot be fixed, and you never switch to SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

The SysML v2 model below was rejected by the official SysML v2 parser/validator.
This is repair attempt 1 of 5.

## Parser diagnostics (line:column refer to the numbered model below)
[ERROR syntax] line 168:17: no viable alternative at input '<'
[ERROR syntax] line 168:27: no viable alternative at input 'by'
[ERROR syntax] line 169:17: no viable alternative at input '<'
[ERROR syntax] line 169:27: no viable alternative at input 'by'
[ERROR syntax] line 170:17: no viable alternative at input '<'
[ERROR syntax] line 170:27: no viable alternative at input 'by'
[ERROR syntax] line 171:17: no viable alternative at input '<'
[ERROR syntax] line 171:27: no viable alternative at input 'by'
[ERROR syntax] line 172:17: no viable alternative at input '<'
[ERROR syntax] line 172:27: no viable alternative at input 'by'
[ERROR syntax] line 173:17: no viable alternative at input '<'
[ERROR syntax] line 173:27: no viable alternative at input 'by'
[ERROR syntax] line 174:17: no viable alternative at input '<'
[ERROR syntax] line 174:27: no viable alternative at input 'by'
[ERROR syntax] line 175:17: no viable alternative at input '<'
[ERROR syntax] line 175:27: no viable alternative at input 'by'
[ERROR syntax] line 176:17: no viable alternative at input '<'
[ERROR syntax] line 176:27: no viable alternative at input 'by'
[ERROR syntax] line 177:17: no viable alternative at input '<'
[ERROR syntax] line 177:27: no viable alternative at input 'by'
[ERROR syntax] line 178:17: no viable alternative at input '<'
[ERROR syntax] line 178:27: no viable alternative at input 'by'
[ERROR syntax] line 179:17: no viable alternative at input '<'
[ERROR syntax] line 179:27: no viable alternative at input 'by'
[ERROR unresolved_reference] line 14:31: Couldn't resolve reference to Type 'Real'.
[ERROR unresolved_reference] line 15:26: Couldn't resolve reference to Type 'String'.
[ERROR unresolved_reference] line 75:44: Couldn't resolve reference to Type 'String'.
[ERROR semantic] line 14:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 15:9: An attribute must be typed by attribute definitions.
[ERROR semantic] line 19:35: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 20:38: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 21:32: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 22:31: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 23:28: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 24:26: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 25:34: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 26:35: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 27:41: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 28:32: Owned usages of a port definition (other than ports) must be referential.
[ERROR semantic] line 30:9: Owned usages of a port definition (other than ports) must be referential.
... and 8 more errors

## Requirement IDs that MUST remain in the model
FT-01, FT-02, FT-03, FT-04, FT-05, FT-06, FT-07, FT-08, FT-09, FT-10

## Current model (line numbers added for reference only; do NOT include them in your answer)
   1 | package FleetTelematicsModel {
   2 | 
   3 |     // ---------- Items ----------
   4 |     item def PositionReport;
   5 |     item def TemperatureReading;
   6 |     item def TachographRecord;
   7 |     item def TransportOrder;
   8 |     item def DeliveryConfirmation;
   9 |     item def ShipmentTemperatureRange;
  10 |     item def TemperatureAlert;
  11 | 
  12 |     // ---------- Value types ----------
  13 |     attribute def DurationValue {
  14 |         attribute magnitude : Real;
  15 |         attribute unit : String;
  16 |     }
  17 | 
  18 |     // ---------- Port definitions ----------
  19 |     port def PositionReportPort { item positionReport : PositionReport; }
  20 |     port def TemperatureReportPort { item temperatureReading : TemperatureReading; }
  21 |     port def CargoSensorPort { item sensorReading : TemperatureReading; }
  22 |     port def TachographPort { item tachographRecord : TachographRecord; }
  23 |     port def MapFeedPort { item mapPosition : PositionReport; }
  24 |     port def AlertPort { item alert : TemperatureAlert; }
  25 |     port def ShipmentRangePort { item shipmentRange : ShipmentTemperatureRange; }
  26 |     port def TransportOrderPort { item transportOrder : TransportOrder; }
  27 |     port def DeliveryConfirmationPort { item deliveryConfirmation : DeliveryConfirmation; }
  28 |     port def CustomerTmsPort { item confirmation : DeliveryConfirmation; }
  29 |     port def RestApiPort {
  30 |         item apiTransportOrder : TransportOrder;
  31 |         item apiDeliveryConfirmation : DeliveryConfirmation;
  32 |     }
  33 | 
  34 |     // ---------- Part definitions (inside boundary) ----------
  35 |     part def TelematicsUnit {
  36 |         doc /* Truck-mounted unit that reports position, logs cargo temperature, downloads tachograph data, and buffers data during loss of network coverage. */
  37 |         port positionOut : PositionReportPort;
  38 |         port temperatureOut : TemperatureReportPort;
  39 |         port sensorIn : CargoSensorPort;
  40 |         port tachographIn : TachographPort;
  41 | 
  42 |         attribute positionReportInterval : DurationValue {
  43 |             :>> magnitude = 60;
  44 |             :>> unit = "s";
  45 |         }
  46 |         attribute cargoLogInterval : DurationValue {
  47 |             :>> magnitude = 2;
  48 |             :>> unit = "min";
  49 |         }
  50 |         attribute offlineRetentionLimit : DurationValue {
  51 |             :>> magnitude = 30;
  52 |             :>> unit = "d";
  53 |         }
  54 |     }
  55 | 
  56 |     part def FleetDataService {
  57 |         doc /* Backend service that ingests position and temperature data from trucks, stores it, and supplies it to the alerting, filtering, and map functions. */
  58 |         port positionIn : PositionReportPort;
  59 |         port temperatureIn : TemperatureReportPort;
  60 |         port positionOut : MapFeedPort;
  61 |         port temperatureOut : TemperatureReportPort;
  62 |     }
  63 | 
  64 |     part def TemperatureAlertService {
  65 |         doc /* Compares each cargo temperature reading with the range set for the shipment and raises an alert to the dispatcher when the range is left. */
  66 |         port temperatureIn : TemperatureReportPort;
  67 |         port rangeIn : ShipmentRangePort;
  68 |         port alertOut : AlertPort;
  69 |     }
  70 | 
  71 |     part def LocationVisibilityFilter {
  72 |         doc /* Removes driver location data recorded outside working hours before it is made available to dispatchers. */
  73 |         port positionIn : MapFeedPort;
  74 |         port filteredOut : MapFeedPort;
  75 |         attribute workingHoursDefinition : String;
  76 |     }
  77 | 
  78 |     part def TransportOrderService {
  79 |         doc /* Manages transport orders, including the shipment temperature range, and sends new orders to drivers' tablets and to the REST API. */
  80 |         port orderOut : TransportOrderPort;
  81 |         port rangeOut : ShipmentRangePort;
  82 |         port apiIn : RestApiPort;
  83 |     }
  84 | 
  85 |     part def DriverTablet {
  86 |         doc /* In-cab tablet application that receives transport orders for the driver and captures delivery confirmations. */
  87 |         port orderIn : TransportOrderPort;
  88 |         port confirmationOut : DeliveryConfirmationPort;
  89 |     }
  90 | 
  91 |     part def DeliveryConfirmationForwarder {
  92 |         doc /* Receives delivery confirmations from drivers and forwards them to the customer TMS. */
  93 |         port confirmationIn : DeliveryConfirmationPort;
  94 |         port tmsOut : CustomerTmsPort;
  95 |     }
  96 | 
  97 |     part def TmsRestApi {
  98 |         doc /* REST API exposed by the backend so that third-party TMS products can integrate with transport orders and delivery data. */
  99 |         port requestIn : RestApiPort;
 100 |         port serviceOut : RestApiPort;
 101 |     }
 102 | 
 103 |     part def DispatcherConsole {
 104 |         doc /* Dispatcher web interface that displays all trucks on a live map and shows temperature alerts. */
 105 |         port mapIn : MapFeedPort;
 106 |         port alertIn : AlertPort;
 107 |     }
 108 | 
 109 |     // ---------- Part definitions (outside boundary) ----------
 110 |     part def CargoTemperatureSensor {
 111 |         doc /* External sensor that measures cargo temperature inside the trailer. */
 112 |         port readingOut : CargoSensorPort;
 113 |     }
 114 | 
 115 |     part def Tachograph {
 116 |         doc /* External digital tachograph that holds driving and rest time records. */
 117 |         port recordOut : TachographPort;
 118 |     }
 119 | 
 120 |     part def CustomerTms {
 121 |         doc /* External transport management system of the customer that receives delivery confirmations. */
 122 |         port confirmationIn : CustomerTmsPort;
 123 |     }
 124 | 
 125 |     part def ThirdPartyTms {
 126 |         doc /* External third-party TMS product that integrates through the REST API. */
 127 |         port requestOut : RestApiPort;
 128 |     }
 129 | 
 130 |     // ---------- System ----------
 131 |     part def FleetTelematicsSystem {
 132 |         doc /* FleetTelematicsSystem collects position, cargo temperature, and tachograph data from trucks, stores and shares it through a fleet backend, and supports dispatch and customer integration. */
 133 | 
 134 |         // Inside boundary
 135 |         part telematicsUnit : TelematicsUnit;
 136 |         part fleetDataService : FleetDataService;
 137 |         part temperatureAlertService : TemperatureAlertService;
 138 |         part locationVisibilityFilter : LocationVisibilityFilter;
 139 |         part transportOrderService : TransportOrderService;
 140 |         part driverTablet : DriverTablet;
 141 |         part deliveryConfirmationForwarder : DeliveryConfirmationForwarder;
 142 |         part tmsRestApi : TmsRestApi;
 143 |         part dispatcherConsole : DispatcherConsole;
 144 | 
 145 |         // Outside boundary
 146 |         part cargoTemperatureSensor : CargoTemperatureSensor;
 147 |         part tachograph : Tachograph;
 148 |         part customerTms : CustomerTms;
 149 |         part thirdPartyTms : ThirdPartyTms;
 150 | 
 151 |         // Connections
 152 |         connection cargoSensorLink connect cargoTemperatureSensor.readingOut to telematicsUnit.sensorIn;
 153 |         connection tachographLink connect tachograph.recordOut to telematicsUnit.tachographIn;
 154 |         connection truckPositionFeed connect telematicsUnit.positionOut to fleetDataService.positionIn;
 155 |         connection truckTemperatureFeed connect telematicsUnit.temperatureOut to fleetDataService.temperatureIn;
 156 |         connection temperatureToAlert connect fleetDataService.temperatureOut to temperatureAlertService.temperatureIn;
 157 |         connection shipmentRangeLink connect transportOrderService.rangeOut to temperatureAlertService.rangeIn;
 158 |         connection alertToDispatcher connect temperatureAlertService.alertOut to dispatcherConsole.alertIn;
 159 |         connection positionToFilter connect fleetDataService.positionOut to locationVisibilityFilter.positionIn;
 160 |         connection filteredMapFeed connect locationVisibilityFilter.filteredOut to dispatcherConsole.mapIn;
 161 |         connection orderToTablet connect transportOrderService.orderOut to driverTablet.orderIn;
 162 |         connection confirmationFromTablet connect driverTablet.confirmationOut to deliveryConfirmationForwarder.confirmationIn;
 163 |         connection confirmationToCustomerTms connect deliveryConfirmationForwarder.tmsOut to customerTms.confirmationIn;
 164 |         connection thirdPartyRequests connect thirdPartyTms.requestOut to tmsRestApi.requestIn;
 165 |         connection restApiToOrders connect tmsRestApi.serviceOut to transportOrderService.apiIn;
 166 | 
 167 |         // Allocations (requirement satisfaction)
 168 |         satisfy <'FT-01'> by telematicsUnit;
 169 |         satisfy <'FT-02'> by telematicsUnit;
 170 |         satisfy <'FT-03'> by temperatureAlertService;
 171 |         satisfy <'FT-04'> by dispatcherConsole;
 172 |         satisfy <'FT-04'> by fleetDataService;
 173 |         satisfy <'FT-05'> by transportOrderService;
 174 |         satisfy <'FT-05'> by driverTablet;
 175 |         satisfy <'FT-06'> by telematicsUnit;
 176 |         satisfy <'FT-07'> by deliveryConfirmationForwarder;
 177 |         satisfy <'FT-08'> by telematicsUnit;
 178 |         satisfy <'FT-09'> by locationVisibilityFilter;
 179 |         satisfy <'FT-10'> by tmsRestApi;
 180 |     }
 181 | 
 182 |     // ---------- Requirements ----------
 183 |     requirement <'FT-01'> reqPositionReporting {
 184 |         doc /* Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). */
 185 |         subject unit : TelematicsUnit;
 186 |         require constraint { unit.positionReportInterval.magnitude == 60 }
 187 |     }
 188 | 
 189 |     requirement <'FT-02'> reqCargoTemperatureLogging {
 190 |         doc /* The system shall log the cargo temperature every 2 minutes (FT-02). */
 191 |         subject unit : TelematicsUnit;
 192 |         require constraint { unit.cargoLogInterval.magnitude == 2 }
 193 |     }
 194 | 
 195 |     requirement <'FT-03'> reqTemperatureExcursionAlert {
 196 |         doc /* The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03). */
 197 |     }
 198 | 
 199 |     requirement <'FT-04'> reqLiveFleetMap {
 200 |         doc /* Dispatchers shall see all trucks on a live map (FT-04). */
 201 |     }
 202 | 
 203 |     requirement <'FT-05'> reqTransportOrderDelivery {
 204 |         doc /* Drivers shall receive new transport orders on the in-cab tablet (FT-05). */
 205 |     }
 206 | 
 207 |     requirement <'FT-06'> reqTachographDownload {
 208 |         doc /* The system shall download driving and rest times from the digital tachograph (FT-06). */
 209 |     }
 210 | 
 211 |     requirement <'FT-07'> reqDeliveryConfirmationForwarding {
 212 |         doc /* Delivery confirmations shall be forwarded to the customer TMS (FT-07). */
 213 |     }
 214 | 
 215 |     requirement <'FT-08'> reqOfflineDataRetention {
 216 |         doc /* The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). */
 217 |         subject unit : TelematicsUnit;
 218 |         require constraint { unit.offlineRetentionLimit.magnitude <= 30 }
 219 |     }
 220 | 
 221 |     requirement <'FT-09'> reqDriverLocationPrivacy {
 222 |         doc /* Driver location data outside working hours shall not be visible to dispatchers (FT-09). */
 223 |     }
 224 | 
 225 |     requirement <'FT-10'> reqTmsRestApi {
 226 |         doc /* The backend shall provide a REST API for integration with third-party TMS products (FT-10). */
 227 |     }
 228 | 
 229 |     // ---------- Verification cases ----------
 230 |     verification verifyPositionReportingInterval {
 231 |         doc /* Method: test. With ignition on, log position messages over several hours and confirm a 60-second period, and no reports with ignition off. */
 232 |         subject sut : FleetTelematicsSystem;
 233 |         objective { verify requirement <'FT-01'>; }
 234 |     }
 235 | 
 236 |     verification verifyCargoTemperatureLogging {
 237 |         doc /* Method: test. Connect a simulated cargo sensor and confirm log entries at 2-minute intervals. */
 238 |         subject sut : FleetTelematicsSystem;
 239 |         objective { verify requirement <'FT-02'>; }
 240 |     }
 241 | 
 242 |     verification verifyTemperatureExcursionAlert {
 243 |         doc /* Method: test. Inject readings inside and outside the shipment range and confirm alerts reach the dispatcher console only for out-of-range values. */
 244 |         subject sut : FleetTelematicsSystem;
 245 |         objective { verify requirement <'FT-03'>; }
 246 |     }
 247 | 
 248 |     verification demonstrateLiveFleetMap {
 249 |         doc /* Method: demonstration. Operate simulated trucks and show all trucks appear on the dispatcher live map with current positions. */
 250 |         subject sut : FleetTelematicsSystem;
 251 |         objective { verify requirement <'FT-04'>; }
 252 |     }
 253 | 
 254 |     verification verifyOrderDeliveryToTablet {
 255 |         doc /* Method: test. Create a transport order and confirm it appears on the target driver tablet. */
 256 |         subject sut : FleetTelematicsSystem;
 257 |         objective { verify requirement <'FT-05'>; }
 258 |     }
 259 | 
 260 |     verification verifyTachographDownload {
 261 |         doc /* Method: test. Connect a tachograph test card or simulator and confirm records are downloaded and available in the backend. */
 262 |         subject sut : FleetTelematicsSystem;
 263 |         objective { verify requirement <'FT-06'>; }
 264 |     }
 265 | 
 266 |     verification verifyDeliveryConfirmationForwarding {
 267 |         doc /* Method: test. Submit a delivery confirmation and confirm receipt by the customer TMS test endpoint. */
 268 |         subject sut : FleetTelematicsSystem;
 269 |         objective { verify requirement <'FT-07'>; }
 270 |     }
 271 | 
 272 |     verification analyzeOfflineRetention {
 273 |         doc /* Method: analysis. Verify buffer capacity and purge policy support at least 30-day retention for the worst-case reporting rate, and test an outage-and-recovery scenario. */
 274 |         subject sut : FleetTelematicsSystem;
 275 |         objective { verify requirement <'FT-08'>; }
 276 |     }
 277 | 
 278 |     verification inspectWorkingHoursFilter {
 279 |         doc /* Method: inspection. Review filter logic and run tests with positions inside and outside working hours, confirming out-of-hours positions never reach the dispatcher console. */
 280 |         subject sut : FleetTelematicsSystem;
 281 |         objective { verify requirement <'FT-09'>; }
 282 |     }
 283 | 
 284 |     verification verifyRestApiIntegration {
 285 |         doc /* Method: test. Run a reference third-party TMS client against the REST API and confirm it can exchange transport orders and delivery data. */
 286 |         subject sut : FleetTelematicsSystem;
 287 |         objective { verify requirement <'FT-10'>; }
 288 |     }
 289 | }

Fix every error. Return ONLY the complete corrected model in a single ```sysml code block.

