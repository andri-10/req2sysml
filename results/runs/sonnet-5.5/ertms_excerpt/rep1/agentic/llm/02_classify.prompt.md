# SYSTEM

[stage:classify] You are a requirements engineering expert who classifies requirements as functional
or non-functional (with an ISO/IEC 25010-style quality subtype) and returns strict JSON.


# USER

Classify each requirement below. Functional requirements describe behaviour/functions the system
performs. Non-functional requirements describe qualities or constraints (performance, security,
usability, reliability, availability, safety, maintainability, portability, interoperability,
compliance, environmental, physical, privacy, other). A requirement that states a function *with* a
performance limit (e.g. "shall respond within 2 s") is non-functional/performance when the limit is its
main point, otherwise functional.

<requirements>
- 4.9.5.1: The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS
- 4.9.5.4: The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary.
- 4.9.9.1: The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area
- 4.9.10.1: It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train.
- 4.9.10.2: The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC.
- 4.9.10.3: The new target location shall be checked for acceptance by the on board.
- 4.9.10.4: If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location.
- 4.9.12.1: The train shall be able to automatically pass from one RBC area to another without driver intervention.
- 4.9.12.2: If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed).
- 4.9.12.3: If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty.
- 5.2.1.1: If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop.
- 5.2.1.2a: The occurrence of a failure shall be displayed on the DMI.
- 5.2.1.2c: In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC.
</requirements>

Return ONLY JSON: {"classifications": [{"id": "...", "type": "functional|non-functional",
"subtype": "null or subtype", "rationale": "short"}]}

