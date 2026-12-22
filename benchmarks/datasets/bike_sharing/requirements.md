# Station-Based E-Bike Sharing System - Requirements

The e-bike sharing system offers 500 electric bicycles at 50 docking stations. Payments are processed by an external payment service provider (PSP).

## 1. Background

The service is operated by the municipal transport company.

## 2. Functional requirements

- **BS-01**: Users shall be able to unlock a bike with the app or with a contactless card at the station terminal.
- **BS-02**: The system shall end a rental when the bike is locked into any docking point.
- **BS-03**: Docking stations shall charge the battery of each docked e-bike.
- **BS-04**: The app shall show the number of available bikes and free docks at each station in real time.
- **BS-05**: The system shall charge the user through the PSP at the end of each rental.

## 3. Non-functional requirements

- **BS-06**: A bike shall be released within 3 seconds after a valid unlock request.
- **BS-07**: A fully charged e-bike shall provide at least 50 km of assisted range.
- **BS-08**: Payment card data shall never be stored by the operator's systems.
- **BS-09**: Stations and bikes shall be weatherproof to IP65.
