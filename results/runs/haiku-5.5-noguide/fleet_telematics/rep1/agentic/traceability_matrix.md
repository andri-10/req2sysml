# Requirements Traceability Matrix

- Analysis basis: `parser_semantic_model`
- Requirements: 10
- Requirement elements present: 100%
- Satisfaction coverage: 0%
- Verification coverage: 0%

> Coverage measures the *existence* of well-formed, resolved links in the parsed model. It does not establish that a link is semantically correct, and a modeled verification case does not mean the real system has passed verification.

| Requirement ID | Requirement text | Classification | Satisfying component(s) | Verification case(s) | Satisfaction status | Verification status | Identified issues |
|---|---|---|---|---|---|---|---|
| FT-01 | The truck shall report its position to the fleet backend every 60 seconds while the ignition is on. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-02 | The system shall log the cargo temperature every 2 minutes. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-03 | The system shall alert the dispatcher when the cargo temperature leaves the range set for the shipment. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-04 | The system shall display all trucks to dispatchers on a live map. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-05 | The system shall deliver new transport orders to drivers on the in-cab tablet. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-06 | The system shall download driving and rest times from the digital tachograph. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-07 | The system shall forward delivery confirmations to the customer TMS. | functional | - | - | missing | missing | unsatisfied; unverified |
| FT-08 | The telematics unit shall store data for up to 30 days while out of network coverage. | non-functional (reliability) | - | - | missing | missing | unsatisfied; unverified |
| FT-09 | The system shall not make driver location data outside working hours visible to dispatchers. | non-functional (privacy) | - | - | missing | missing | unsatisfied; unverified |
| FT-10 | The backend shall provide a REST API for integration with third-party TMS products. | functional | - | - | missing | missing | unsatisfied; unverified |

## Model-level findings

- **satisfy_declares_new_requirement**: line 168: 'satisfy requirement <'FT-01'> by telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 169: 'satisfy requirement <'FT-02'> by telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 170: 'satisfy requirement <'FT-03'> by temperatureAlertService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 171: 'satisfy requirement <'FT-04'> by dispatcherConsole;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 172: 'satisfy requirement <'FT-04'> by fleetDataService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 173: 'satisfy requirement <'FT-05'> by transportOrderService;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 174: 'satisfy requirement <'FT-05'> by driverTablet;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 175: 'satisfy requirement <'FT-06'> by telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 176: 'satisfy requirement <'FT-07'> by deliveryConfirmationForwarder;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 177: 'satisfy requirement <'FT-08'> by telematicsUnit;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 178: 'satisfy requirement <'FT-09'> by locationVisibilityFilter;' declares a new requirement instead of referencing an existing one
- **satisfy_declares_new_requirement**: line 179: 'satisfy requirement <'FT-10'> by tmsRestApi;' declares a new requirement instead of referencing an existing one
- **dangling_verify**: line 233: verify 'requirement <'FT-01'>;' does not resolve to a requirement
- **dangling_verify**: line 239: verify 'requirement <'FT-02'>;' does not resolve to a requirement
- **dangling_verify**: line 245: verify 'requirement <'FT-03'>;' does not resolve to a requirement
- **dangling_verify**: line 251: verify 'requirement <'FT-04'>;' does not resolve to a requirement
- **dangling_verify**: line 257: verify 'requirement <'FT-05'>;' does not resolve to a requirement
- **dangling_verify**: line 263: verify 'requirement <'FT-06'>;' does not resolve to a requirement
- **dangling_verify**: line 269: verify 'requirement <'FT-07'>;' does not resolve to a requirement
- **dangling_verify**: line 275: verify 'requirement <'FT-08'>;' does not resolve to a requirement
- **dangling_verify**: line 281: verify 'requirement <'FT-09'>;' does not resolve to a requirement
- **dangling_verify**: line 287: verify 'requirement <'FT-10'>;' does not resolve to a requirement
