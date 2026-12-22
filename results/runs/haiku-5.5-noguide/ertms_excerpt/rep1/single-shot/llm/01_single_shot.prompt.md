# SYSTEM

[stage:single_shot] You are an expert SysML v2 modeler and requirements engineer. You write
syntactically valid SysML v2 textual notation accepted by the OMG SysML v2 Pilot Implementation. You
never use SysML v1 notation.

Write SysML v2 textual notation (OMG SysML v2), not SysML v1. Give each requirement usage its original requirement ID as short name, e.g. `requirement <'REQ-001'> name { ... }`.


# USER

Read the requirements document below and produce, in one step, a complete SysML v2 model of the system:
requirements (one requirement usage per source requirement, with the original requirement ID as the
short name, e.g. `requirement <'REQ-001'> name`, or `<'R-001'>`, `<'R-002'>` ... in document order when
the source has no IDs), part definitions and usages, ports, connections, attributes and constraints,
satisfaction relationships for every requirement and verification cases for every requirement.

<document name="requirements.txt">
ERTMS/ETCS FUNCTIONAL REQUIREMENTS SPECIFICATION (FRS) - EXCERPT

Source: ERA/ERTMS/003204, ERTMS/ETCS Functional Requirements Specification FRS, version 5.00,
2007-06-21, as included in the PURE dataset (Ferrari, Spagnolo and Gnesi, 2017; Zenodo record
1414117, CC BY 4.0). Excerpt prepared for the Req2SysML benchmark: only the requirements listed
below were selected; requirement text is verbatim, the trailing priority marker "M" (mandatory) of
the source is shown as "[M]". Section titles are paraphrased.

ETCS (European Train Control System) consists of trackside equipment, including the Radio Block
Centre (RBC), and on-board (trainborne) equipment with the Driver Machine Interface (DMI).

TRAIN INTEGRITY

4.9.5.1 The ETCS on-board shall be capable of sending to the trackside train integrity information detected by a system outside ETCS [M]
4.9.5.4 The driver shall be able to confirm the train integrity to the RBC manually. The confirmation requires the train to be stationary. [M]

TRAIN DATA

4.9.9.1 The on board shall be capable of sending train data to the trackside after confirmation by the driver, or when entering the RBC area [M]

CO-OPERATIVE REVOCATION OF MOVEMENT AUTHORITY

4.9.10.1 It shall be possible to revoke a Movement Authority that has already been issued to a train in a co-operative way between RBC and train. [M]
4.9.10.2 The co-operative revocation of the MA shall be possible to a new target location, proposed from RBC. [M]
4.9.10.3 The new target location shall be checked for acceptance by the on board. [M]
4.9.10.4 If a train cannot stop at the proposed new target location it shall reject the request and keep the old target location. [M]

RBC/RBC HANDOVER

4.9.12.1 The train shall be able to automatically pass from one RBC area to another without driver intervention. [M]
4.9.12.2 If the train is equipped with two operational radios there shall be no performance penalty as a result of a transition from one RBC to another (train spacing and train speed). [M]
4.9.12.3 If the train is equipped with only one operational radio, passing from one RBC to another shall still be possible but might result in a performance penalty. [M]

FAILURES OF TRAINBORNE EQUIPMENT

5.2.1.1 If there are failures of the trainborne equipment which compromise the safety of train supervision, the ETCS trainborne equipment shall immediately command the brake and bring the train to a stop. [M]
5.2.1.2a The occurrence of a failure shall be displayed on the DMI. [M]
5.2.1.2c In ETCS with RBC this restriction on performance shall, if possible be transmitted to the RBC. [M]

</document>

Return ONLY the SysML v2 model in a single ```sysml code block.

