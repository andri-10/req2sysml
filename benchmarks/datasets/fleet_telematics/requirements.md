# Truck Fleet Telematics System - Requirements

The telematics system tracks a fleet of 200 refrigerated trucks and supports dispatchers and drivers. The customer's transport management system (TMS) is external.

## 1. Description of the required behaviour

Each truck shall report its position to the fleet backend every 60 seconds while the ignition is on (FT-01). Trucks operate across the EU. The system shall log the cargo temperature every 2 minutes (FT-02). The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment (FT-03).

Dispatchers shall see all trucks on a live map (FT-04). Drivers shall receive new transport orders on the in-cab tablet (FT-05). The system shall download driving and rest times from the digital tachograph (FT-06).

Delivery confirmations shall be forwarded to the customer TMS (FT-07). The telematics unit shall store up to 30 days of data while out of network coverage (FT-08). Driver location data outside working hours shall not be visible to dispatchers (FT-09).

The backend shall provide a REST API for integration with third-party TMS products (FT-10).
