# Evaluation methodology

## Research questions

* **RQ1 – Validity.** How often do LLM-generated SysML v2 models pass the OMG SysML v2
  Pilot Implementation's parser and validator, with and without decomposition into
  stages, and with and without parser-driven repair?
* **RQ2 – Repair.** How much does the parser-driven repair loop improve validity? How
  many iterations does it need, and what does it cost?
* **RQ3 – Fidelity.** Do generated models keep the requirements, and do their
  `satisfy` and `verify` relations agree with a reference allocation?
* **RQ4 – Robustness.** How do results vary with the LLM, the document format and
  style, and case complexity?

## Experimental conditions

| ID | Strategy | Description |
|---|---|---|
| **A** | `single-shot` | One LLM call: document → complete SysML v2 model. Validated, not repaired. |
| **B** | `pipeline` | extract → classify → architecture → generate. Validated, **not** repaired. |
| **C** | `agentic` | B followed by the parser-driven repair loop (max 5 iterations, stop on valid / unchanged output / the same errors twice in a row / LLM error). |

Every condition uses the same SysML v2 syntax guide in its prompts
(`prompts/sysml_guide.md`, generated around a validated example model).

**Paired design for B and C.** B and C share all stages up to and including
generation. B is therefore scored on `model_v0.sysml` (the model *before* repair) of
the same C run, rather than on a separate run. This removes LLM sampling variance from
the B-vs-C comparison: any difference between B and C is caused by the repair loop
alone. B's cost and time are the C run's cost and time minus the repair stage.
`paired_pipeline: false` in the configuration runs B independently instead.

**Models.** Claude Haiku 5.5 (`claude-haiku-5-5`) and Claude Sonnet 5.5
(`claude-sonnet-5-5`), both through the Claude Code CLI provider (`claude -p` with all
tools disabled). Temperature cannot be set through the CLI, so the model default is
used. Each configuration runs once per case (`repetitions: 1`); see *Threats*.

**Syntax-guide ablation.** On the dev split, Haiku's very first models were already
valid in 100 % of the B/C runs, so the repair loop was never exercised. The main
experiment therefore adds a second configuration of each model *without* the detailed
syntax guide: only a two-sentence reminder (`prompting.MINIMAL_GUIDE`: "write SysML v2, not v1; use the requirement ID as short name"), selected
with `syntax_guide: false`. This configuration is reported separately (labels
`*-noguide`). It is an ablation that answers two questions: how much the guide
contributes, and how well repair works when the first model is more often invalid.
It is not presented as the main configuration.

**Splits.** All prompts, evaluation rules and fixes were developed on the 5 **dev**
cases. The 19 **test** cases were run exactly once, with the code and configuration
of the commit recorded in `results/runs/experiment_*.json`. That file also stores the
git commit, the SHA-256 of every prompt file, the models and the parameters.

## Validity (RQ1, RQ2)

* **Initial validity:** the first generated model (A's only model; B/C `model_v0`) has
  no diagnostic of severity *error* from the pilot implementation. Warnings are
  allowed.
* **Final validity:** the model the run returns (C: the best model found).
* Error categories (from the parser): `syntax` (Xtext syntax errors),
  `unresolved_reference` (linking errors such as "Couldn't resolve reference to …"),
  `semantic` (other validator errors), `internal` (timeouts and crashes).
* **All validity numbers are recomputed by `req2sysml report`**: it runs every saved
  model file through the pilot implementation again. Nothing recorded during the run is
  trusted. The 95 % confidence intervals are Wilson score intervals over runs.
* Repair: mean and median number of iterations, success rate among runs whose initial
  model was invalid, stop reasons, extra cost and time of the repair stage.

## Fidelity (RQ3)

All links are read from the **semantic model exported by the parser**
(`SatisfyRequirementUsage`, `RequirementVerificationMembership`, and requirement
usages with short-name IDs). Text-level pattern matching is never used for this.

### Mapping model elements to the reference

1. **Requirements.** First by normalized ID (case, spaces, `-`, `_` and leading zeros removed, so
   `SC-F01` = `sc_f1`). Otherwise by text similarity ≥ 0.55 between the requirement's
   `doc` text and the reference text, using a token-sequence ratio or token containment.
   Matching is one-to-one and greedy by score.
2. **Satisfying elements.** The qualified name of the `by` target (e.g.
   `CruiseSystem::radarUnit`) and its types are tokenized: camelCase and snake_case are
   split, stop words are dropped, and head nouns are normalized with a small synonym
   table (analyser/analyzer/monitor/detector/probe → sensor; control/ecu → controller;
   application → app). The tokens are then compared with every alias of every reference
   component. Score 1.0 for equal token sequences, 0.9 when all alias tokens are
   contained, otherwise Jaccard similarity. The match threshold is 0.6. If the best alias
   is listed under several components (a shared alias such as a combined "environment
   sensor unit"), the link counts as correct if any of them is acceptable. If the element
   itself does not match, its parent path segments are tried. The package and the
   system-of-interest are excluded, since they would match everything.
3. A link whose target is not a structural element (a part or port usage or
   definition) is not counted as a satisfaction link.

These rules were fixed on the dev split before the test run. One later change, the
shared-alias rule, can only affect cases that have shared aliases, and none of the test
cases does. The two dev-split
changes (the system-of-interest exclusion and the synonym table) are listed in
`benchmarks/CHANGELOG.md`.

### Metrics

* **Extraction precision/recall/F1** over requirement matches.
* **F/NF accuracy** and **NFR subtype accuracy** over matched requirements. These
  are B/C only, because A has no separate classification.
* **Missing requirement elements:** reference requirements without a requirement
  usage in the model.
* **Satisfaction precision** = correct (requirement, component) pairs ÷ predicted
  pairs. A pair is correct if the component is in the requirement's `by` set.
* **Satisfaction recall** = reference requirements with ≥ 1 correct link ÷ reference
  requirements. Requirement-level recall is used because the reference lists all
  *acceptable* components, not a required set.
* **Verification precision/recall:** requirements referenced by a `verify` in a
  verification case, compared with the reference requirements marked `verifiable`.
* **Coverage:** share of reference requirements with any satisfy (verify) link,
  whether correct or not.
* **Incorrect satisfaction links** and **dangling references** (satisfy/verify
  references that do not resolve).
* Link metrics are **micro-averaged** across all runs of a condition, i.e. counts are
  pooled before dividing.

**Strict vs. valid-only.** In the *strict* view, an invalid model contributes no
links: its recall terms count, but nothing is credited. This is the headline view,
because an invalid model is not a usable artefact. The *valid-only* view computes the
same metrics only over valid models, to separate link quality from validity.

### Efficiency

Wall time, number of LLM calls, input/output tokens, and cost per run. Cost is the
`total_cost_usd` reported by the Claude CLI. The Anthropic and OpenAI providers
estimate cost from `llm/pricing.py`, which only contains prices that were configured
explicitly and never guesses. Output-token counts include any tokens the model spends
on reasoning, as reported by the provider.

## Threats to validity

* **Provisional references.** The developers wrote the reference annotations with AI
  assistance, and no independent experts validated them (see `docs/benchmark.md`).
  Allocation in particular is a design decision, so several answers can be right.
  The `by` sets list all acceptable components, but some acceptable allocations may
  still be missing. Satisfaction metrics should be read as agreement with one
  reasonable reference, not as correctness.
* **Synthetic documents.** 22 of the 24 documents were written for this benchmark.
  They are cleaner and shorter than industrial specifications. The two PURE excerpts
  are real, but short.
* **One run per configuration** and no temperature control. LLM outputs vary between
  runs, so per-case differences should not be over-interpreted. The paired B/C design
  removes this variance for the repair comparison only.
* **Self-developed matcher.** Alias and similarity matching can produce false positives
  and false negatives. The rules were fixed on dev before the test run, and the
  matching code is unit-tested (`tests/unit/test_metrics.py`).
* **Same model family.** Both LLMs are Claude models. The architecture supports other
  providers (OpenAI-compatible, Ollama: `configs/experiment_local.yaml`), but those were
  not part of the reported experiment.
* **Validator scope.** The pilot implementation checks syntax, name resolution and the
  language's semantic constraints. It does not check that a model is a *good* design.
  "Valid" here means *accepted by the reference implementation*, nothing more.

## Reproducing

```bash
pip install -e ".[dev]"
req2sysml setup-parser                       # downloads + verifies the pilot implementation
req2sysml benchmark -c configs/experiment.yaml
req2sysml report -r results/runs -d benchmarks
```

The raw run directories (all prompts, responses, models, diagnostics, state) of the
reported experiment are committed under `results/runs/`. `req2sysml report` alone
reproduces every table and plot from them without calling an LLM.
