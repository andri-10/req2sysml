# Case study: Smart Classroom (synthetic)

[`requirements.md`](requirements.md) is a **synthetic** requirements specification written
for this project. It is *not* the Smart Classroom document cited in the literature, which
was not available. It contains 18 requirements (SC-F01…F10 functional, SC-N01…N08
non-functional), including two deliberately vague ones (SC-N05 "usable without training",
SC-N08 "should be easy to maintain"). It is also a **dev**-split benchmark case
(`benchmarks/cases/smart_classroom.yaml`).

## Generated output

[`output/`](output/) is the complete, unedited run directory of one agentic run:

```bash
req2sysml generate examples/smart_classroom/requirements.md -o examples/smart_classroom/output \
    -p claude-cli -m claude-sonnet-5-5 -s agentic
```

| | |
|---|---|
| LLM | Claude Sonnet 5.5 via Claude Code CLI, 4 calls, 25.0k input / 28.3k output tokens, $0.37 (CLI-reported), 172 s |
| Requirements extracted | 18 / 18, all IDs from the source; F/NF and NFR subtypes match the reference for all 18 |
| Ambiguity | SC-N05, SC-N07 and SC-N08 flagged (shown in the traceability matrix) |
| Model | [`output/model.sysml`](output/model.sysml): 452 lines; 17 part definitions and 17 part usages, 13 port and 13 interface definitions, 18 ID-carrying requirement usages, 14 verification cases |
| Validation (OMG pilot 0.64.0) | **valid on the first attempt**: 0 errors, 9 warnings ("Bound features should have conforming types"), so 0 repairs were needed |
| Coverage (parsed model) | satisfaction 18/18, verification 18/18 |
| Against the provisional reference | satisfaction P 0.56 / R 0.78 (19 of 34 links agree); verification P 0.94 / R 1.00 |

Coverage only means that every requirement has a resolved `satisfy` and `verify`
link. It does not mean the links are right. Most of the 15 (requirement, component) pairs
that disagree with the reference are on SC-N08 ("easy to maintain"), which the model
allocated to every component, and on SC-N06 (availability). For both, the reference
expects a central classroom controller, which this architecture does not have: it uses
separate lighting and climate controllers. The rest are SC-F08 (ventilation allocated to
the HVAC unit, not a separate ventilation controller), SC-N02 (temperature tolerance also
allocated to the sensor) and the `configurationGateway`,
which matches none of the reference aliases for the configuration service. These are
design or naming differences, not necessarily errors. They show why the satisfaction
metrics are reported as agreement with *one* reference allocation.

Excerpt (requirement, satisfaction, verification), as the parser sees it:

```sysml
requirement <'SC-F02'> lightingSwitching {
    doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
    subject lc : LightingController;
    attribute delayLimit : DurationValue = 10 [min];
    require constraint { lc.unoccupiedDelay == delayLimit }
}
satisfy lightingSwitching by smartClassroomSystem.lightingController;
satisfy lightingSwitching by smartClassroomSystem.luminaires;

verification verifyLightingLogic {
    doc /* Method: test. Check on at occupancy, off after 10 min vacancy, and intensity versus simulated daylight levels. */
    subject testSubject : SmartClassroomSystem;
    objective { verify lightingSwitching; verify daylightAdjustment; }
}
```

Files: [`report.md`](output/report.md) (run report) and
[`traceability_matrix.md`](output/traceability_matrix.md) (also `.csv` and `.json`).
[`requirements.json`](output/requirements.json) holds the requirements with their source
lines, [`architecture.json`](output/architecture.json) the proposed architecture and its
assumptions, and [`llm/`](output/llm/) every prompt and raw response.

The traceability matrix was regenerated after the run with `req2sysml trace` (same model,
same requirements) to include the ambiguity column added afterwards. Everything else is
unchanged.

A run with Haiku and an *initially invalid* model that the loop repaired can be found in
the experiment's raw runs (`results/runs/`, see the main README).
