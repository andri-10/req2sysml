# Benchmark changelog

## Evaluation rule note (2026-12-22, during the test run; no annotation changed)
- Shared aliases: when the best-matching alias of a satisfying element is listed under several
  reference components (only in the dev cases `smart_classroom` and `air_quality_monitoring`, e.g.
  a combined "environment sensor unit"), the link is credited if *any* of those components is
  acceptable. Previously the first listed component was taken. No test-split reference has a shared
  alias, so test-split scores are unaffected by construction; the committed dev scores did not change.

## 1.1 (2026-12-22) — before any TEST-split experiment
Corrections found while debugging the pipeline on the **dev** split (no test case changed):
- `bike_sharing` BS-01: added `station_terminal` as acceptable satisfier (the requirement text names
  the station terminal explicitly; omission in 1.0).
- `smart_home` SH-07: added `mobile_app` as acceptable satisfier (the case's own annotation note
  states that app, hub and lighting module are acceptable; omission in 1.0).

Evaluation-rule changes made on the dev split at the same time (see `docs/methodology.md`):
- component matching no longer credits a link to the system-of-interest's name when falling back to
  parent path segments (bug: `EBikeSharingSystem::rentalService` matched the `e-bike` component);
- head-noun synonym classes (analyser/monitor/detector/probe ~ sensor, control/ecu ~ controller).

## 1.0 (2026-12-22)
Initial frozen release: 24 cases (5 dev, 19 test), 260 requirements.
