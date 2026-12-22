# Req2SysML benchmark (v1.1)

24 requirements documents with 260 requirements in total. Each document comes with a
**frozen, provisional** reference annotation. The authoritative index is
`benchmarks/manifest.json`, which holds file hashes, features and the split.

> **Annotation status.** The reference annotations were written by the Req2SysML
> developers with AI assistance, and were committed before any experiment was run
> (commit `dfb07fb`). They have **not** been validated by independent human domain
> experts. Read them as a reasonable, documented reference, not as ground truth.
> The 1.0 → 1.1 corrections are listed in [`benchmarks/CHANGELOG.md`](../benchmarks/CHANGELOG.md).
> They were made on the dev split, before any test-split experiment.

## Cases

| Split | Cases |
|---|---|
| **dev** (5) – used to develop prompts, matching rules and the pipeline | smart_classroom, smart_home, library_management, air_quality_monitoring, bike_sharing |
| **test** (19) – held out, used only for the reported experiment | adaptive_cruise_control, cubesat_eps, drone_monitoring, elevator_control, ertms_excerpt, ev_charging, fleet_telematics, greenhouse_climate, home_battery_storage, hospital_scheduling, industrial_robot_cell, insulin_pump, smart_irrigation, smart_lock, smart_parking, themas_excerpt, traffic_intersection, warehouse_agv, water_treatment |

**Sources.**

* 22 cases are **synthetic**. The Req2SysML authors wrote them for this benchmark and
  release them under CC BY 4.0.
* The **Smart Classroom** case (`examples/smart_classroom/requirements.md`) is also
  synthetic. It is labelled as such and is *not* taken from a published dataset.
* `ertms_excerpt` (13 requirements) and `themas_excerpt` (14) are **public**. They are
  verbatim excerpts from the PURE dataset (Ferrari, Spagnolo, Gnesi, *PURE: a Dataset
  of Public Requirements Documents*, RE 2017; Zenodo record 1414117, CC BY 4.0).
  Only their reference annotations were written here.

**Diversity.** The cases cover 24 domains: automotive, medical, space, railway,
energy, agriculture, logistics, building automation, healthcare IT and others.

* **Formats:** Markdown, plain text, DOCX (`warehouse_agv`) and PDF (`elevator_control`).
* **Document styles:** sectioned, table, prose paragraphs, numbered, and verbatim file excerpts.
* **Content:** documents with and without requirement IDs; 8–18 requirements and 5–13
  reference components each.
* **Deliberate difficulty:** some requirements are ambiguous or not verifiable,
  e.g. "*shall be easy to use*" (`n_ambiguous`, `n_non_verifiable` in the manifest).
* **Complexity score** = requirements + components + interfaces (manifest
  `features.complexity`). It ranges from 17 to 39.

## Case file format (`benchmarks/cases/<id>.yaml`)

```yaml
id: insulin_pump
domain: Medical devices
split: test                    # dev | test
format: markdown               # markdown | text | docx | pdf
style: sectioned               # sectioned | table | prose | numbered | file
ids: true                      # whether requirement IDs appear in the document
source: synthetic              # synthetic | public
intro: ...                     # document introduction
components:                    # reference components and accepted aliases
  pump_controller: [pump controller, main controller, controller, ...]
interfaces: [[pump_controller, delivery_mechanism], ...]
requirements:
  - {id: IP-01, type: F, by: [pump_controller, delivery_mechanism],
     verifiable: true, method: test, text: "The pump shall deliver basal insulin ..."}
  - {id: IP-06, type: N, subtype: safety, by: [...], verifiable: true, method: test, text: "..."}
```

* `type`: `F` (functional) or `N` (non-functional). `subtype` (NFRs only) is one of
  performance, security, usability, reliability, availability, safety,
  maintainability, portability, interoperability, compliance, environmental, physical,
  privacy or other.
* `by`: **all acceptable** satisfying components. Any one of them counts as a correct
  satisfaction link. This reflects the fact that a requirement can legitimately be
  allocated in more than one way.
* `verifiable: false` marks a requirement that, as written, has no observable or
  measurable acceptance criterion.

## Building and checking

```bash
python scripts/build_benchmark.py            # render documents, references, manifest
python scripts/build_benchmark.py --check    # verify committed files are up to date (CI)
```

DOCX and PDF binaries are not byte-reproducible across library versions, so they are
kept unless you pass `--force`. Their text content is checked instead.

## Using the benchmark

```bash
req2sysml benchmark -c configs/experiment.yaml              # all models x strategies, test split
req2sysml benchmark -c configs/experiment_dev.yaml          # dev split
req2sysml benchmark -c configs/experiment.yaml --cases insulin_pump,smart_lock
req2sysml report -r results/runs -d benchmarks              # re-validate + score + tables + plots
```

`report` **re-validates every saved model file** with the pilot implementation. Validity
in the tables therefore never depends on numbers recorded during the run.
