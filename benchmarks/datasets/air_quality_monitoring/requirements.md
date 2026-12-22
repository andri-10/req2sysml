# Urban Air Quality Monitoring Network - Requirements

A network of solar-powered sensor stations measures air pollutants across a city and publishes the data on an open-data portal. The national environment agency receives official reports and is external.

## 1. Background

The city plans 40 stations in the first phase.

## 2. Functional requirements

- **AQ-01**: Each station shall measure NO2 and O3 concentrations.
- **AQ-02**: Each station shall measure PM2.5 and PM10 concentrations.
- **AQ-03**: Stations shall transmit 10-minute averages to the data platform.
- **AQ-04**: The data platform shall flag measurements that fail plausibility checks.
- **AQ-05**: Validated hourly values shall be published on the open-data portal.
- **AQ-06**: The platform shall alert the operator when a PM10 daily mean exceeds 50 µg/m³.

## 3. Non-functional requirements

- **AQ-07**: Stations shall operate autonomously on solar power for at least 5 days without sunshine.
- **AQ-08**: Measurement uncertainty shall not exceed 25 % for NO2 at the hourly limit value.
- **AQ-09**: Stations shall buffer at least 7 days of data locally when the mobile network is unavailable.
- **AQ-10**: Data exports shall follow the INSPIRE data specification for environmental monitoring facilities.
