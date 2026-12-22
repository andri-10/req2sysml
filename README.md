# Req2SysML

**Autonomous requirements-to-SysML v2 modeling agent.** Req2SysML reads a natural-language
requirements document (TXT, Markdown, PDF, DOCX) and produces a **SysML v2 textual model**
that is checked by the **official OMG SysML v2 Pilot Implementation**. When the parser
rejects the model, an LLM repairs it from the parser's diagnostics and the model is
validated again. Traceability (which requirements are satisfied and verified, and by
what) is analysed on the **parsed semantic model**, not on text.

```
requirements.pdf ──► ingest ─► extract ─► classify ─► architecture ─► generate ─► validate ─┬─► trace ─► report
                                                                                (OMG pilot) │
                                                                    repair (LLM + diagnostics) ◄┘ while invalid
```

* Real parser, no substitute: the models are parsed and validated by the pilot
  implementation's Xtext grammar and validator (through `SysMLInteractive`, the engine
  behind the official Jupyter kernel). A regular expression or an LLM is never used to
  decide validity.
* Explicit, inspectable workflow: a state machine with typed (Pydantic) stage outputs.
  Every prompt, response, model version and diagnostic is saved in the run directory.
* Provider-independent: Anthropic API, OpenAI or any OpenAI-compatible server
  (Ollama, vLLM), the Claude Code CLI, or a scripted mock for offline tests.
* Reproducible benchmark: 24 cases with 260 requirements, a dev/test split, and frozen
  provisional references. The experiment compares single-shot, pipeline and agentic
  generation on two LLMs, plus a syntax-guide ablation. The raw runs are committed.
* CLI, MCP server, Docker image, and CI that runs the real parser without paid
  credentials.

## Contents

- [Quick start](#quick-start)
- [Usage](#usage)
- [Example: Smart Classroom](#example-smart-classroom)
- [Experimental results](#experimental-results)
- [How it works](#how-it-works)
- [Benchmark](#benchmark)
- [Project layout](#project-layout)
- [Testing](#testing)
- [Limitations](#limitations)
- [License](#license)

## Quick start

Requirements: Python ≥ 3.11, a Java 21+ JDK (the pilot implementation is built for Java 21;
`javac` compiles the small bridge once), and
credentials for one LLM provider.

```bash
git clone https://github.com/andri-10/req2sysml.git && cd req2sysml
python -m venv .venv && source .venv/bin/activate
pip install -e ".[all]"          # or: pip install -e .  plus the extra you need: [anthropic] [openai] [mcp]
req2sysml setup-parser           # downloads OMG SysML v2 Pilot Implementation 0.64.0 (~126 MB, SHA-256 checked)
req2sysml doctor                 # checks Java, parser, provider configuration
```

Configure a provider. Keys are only ever read from the environment:

```bash
cp .env.example .env             # then fill in ONE of:
# ANTHROPIC_API_KEY=...          (provider: anthropic)
# OPENAI_API_KEY=...             (provider: openai)
# or use a local model:          REQ2SYSML_PROVIDER=openai REQ2SYSML_BASE_URL=http://localhost:11434/v1
# or the Claude Code CLI:        REQ2SYSML_PROVIDER=claude-cli (uses your logged-in `claude`)
```

Run the agent on the case study:

```bash
req2sysml generate examples/smart_classroom/requirements.md -o outputs/smart_classroom
```

Docker (the parser is installed in the image):

```bash
docker build -t req2sysml .
docker run --rm -v "$PWD:/work" -w /work --env-file .env req2sysml \
    generate examples/smart_classroom/requirements.md -o outputs/smart_classroom -p anthropic -m claude-sonnet-5-5
docker run --rm -v "$PWD:/work" -w /work req2sysml validate docs/architecture.sysml
```

## Usage

```bash
# full agentic run (default strategy), with model / provider overrides
req2sysml generate spec.pdf -o outputs/spec --provider anthropic --model claude-sonnet-5-5 --max-repairs 5
req2sysml generate spec.docx -o outputs/spec --provider openai --model qwen2.5-coder:32b --base-url http://localhost:11434/v1
req2sysml generate spec.md --strategy single-shot     # or: pipeline (no repair), agentic

# validate any SysML v2 file with the real parser (exit code 1 if invalid)
req2sysml validate model.sysml
req2sysml validate model.sysml --json --include-model  # diagnostics + exported semantic model

# traceability matrix of a model against extracted requirements
req2sysml trace model.sysml -r outputs/spec/requirements.json -o outputs/spec/rtm

# benchmark and report
req2sysml benchmark -c configs/experiment.yaml          # see docs/benchmark.md
req2sysml report -r results/runs -d benchmarks          # re-validates every model, writes tables + plots

req2sysml extract spec.md                               # extraction + classification only
```

Configuration is layered: built-in defaults, then `configs/default.yaml` or `--config FILE`,
then `REQ2SYSML_*` environment variables, then command-line options. See
[`configs/default.yaml`](configs/default.yaml).

### Output of a run

```
outputs/spec/
  model.sysml                    final (best) SysML v2 model
  validation.json                parser result: diagnostics + exported semantic model
  traceability_matrix.{md,csv,json}
  report.md                      human-readable run report
  requirements.json, architecture.json, document.json
  models/model_v0.sysml …        every model version with its .diagnostics.json
  llm/NN_<stage>.{prompt,response}.md   every prompt and raw response
  state.json                     complete workflow state (stage history, usage, cost)
```

### MCP server

```bash
pip install -e ".[mcp]"
req2sysml-mcp                    # stdio transport;  req2sysml-mcp --http  for streamable HTTP
```

Tools: `extract_requirements`, `generate_sysml_model`, `validate_sysml_model`,
`repair_sysml_model`, `check_traceability`, `run_complete_pipeline`. To register the
server with an MCP client, for example Claude Code:

```bash
claude mcp add req2sysml -- req2sysml-mcp
```

## Example: Smart Classroom

[`examples/smart_classroom/`](examples/smart_classroom/) contains a **synthetic** 18-requirement
specification and the complete, unedited output of one agentic run (Claude Sonnet 5.5):

* All 18 requirements were extracted with their source IDs, and all were classified
  correctly. The vague ones (SC-N05, SC-N07, SC-N08) are flagged in the traceability
  matrix.
* [`model.sysml`](examples/smart_classroom/output/model.sysml) (452 lines) passed the
  pilot implementation on the first attempt: 0 errors, 9 warnings, no repair needed.
* Every requirement has a resolved `satisfy` and `verify` link. Against the provisional
  reference, satisfaction P 0.56 / R 0.78 and verification P 0.94 / R 1.00. The
  [case-study README](examples/smart_classroom/README.md) explains the disagreements.
  Most come from a different, defensible architecture: separate controllers instead of
  one central classroom controller.

```sysml
requirement <'SC-F02'> lightingSwitching {
    doc /* The system shall switch the lights on when the classroom becomes occupied and switch them off when it has been unoccupied for 10 minutes. */
    subject lc : LightingController;
    attribute delayLimit : DurationValue = 10 [min];
    require constraint { lc.unoccupiedDelay == delayLimit }
}
satisfy lightingSwitching by smartClassroomSystem.lightingController;
```

## Experimental results

The held-out **test split** has 19 cases (201 requirements). Strategies: **A** single-shot,
**B** pipeline without repair, and **C** agentic with parser-driven repair (≤ 5
iterations). Models: Claude Haiku 5.5 and Claude Sonnet 5.5 via the Claude Code CLI,
each **with** the syntax guide (main configuration) and **without** it (ablation). That
is 152 LLM runs, 3.9 h of run time and **US $14.61** (CLI-reported) in total. B is scored on
C's pre-repair model (paired design, see [methodology](docs/methodology.md)).

* Every validity number below comes from re-running the OMG pilot implementation on the
  saved model files (`req2sysml report`).
* Each configuration was run **once**. The 95 % intervals are Wilson intervals over
  19 cases.
* The traceability metrics measure agreement with **provisional** references.

Full tables: [`results/results.md`](results/results.md). Raw runs (every prompt,
response, model version and diagnostic): [`results/runs/`](results/runs/).

| Model | Strategy | Initial valid | Final valid (95% CI) | Sat. F1 | Ver. F1 | Avg. repairs | Cost / run |
|---|---|---|---|---|---|---|---|
| Haiku 5.5 | A single-shot | 78.9% | 78.9% [0.57, 0.91] | 0.53 | 0.87 | – | $0.005 |
| Haiku 5.5 | B pipeline | 47.4% | 47.4% [0.27, 0.68] | 0.44 | 0.67 | – | $0.018 |
| Haiku 5.5 | **C agentic** | 47.4% | **100% [0.83, 1.00]** | **0.63** | **0.98** | 0.53 | $0.020 |
| Sonnet 5.5 | A single-shot | 78.9% | 78.9% [0.57, 0.91] | 0.60 | 0.86 | – | $0.049 |
| Sonnet 5.5 | B pipeline | 73.7% | 73.7% [0.51, 0.88] | 0.58 | 0.82 | – | $0.259 |
| Sonnet 5.5 | **C agentic** | 73.7% | **100% [0.83, 1.00]** | **0.65** | **0.98** | 0.26 | $0.282 |
| Haiku 5.5, no guide | A single-shot | 0.0% | 0.0% [0.00, 0.17] | 0.00 | 0.00 | – | $0.009 |
| Haiku 5.5, no guide | B pipeline | 21.1% | 21.1% [0.09, 0.43] | 0.24 | 0.35 | – | $0.022 |
| Haiku 5.5, no guide | **C agentic** | 21.1% | **94.7% [0.75, 0.99]** | **0.61** | **0.89** | 1.26 | $0.028 |
| Sonnet 5.5, no guide | A single-shot | 21.1% | 21.1% [0.09, 0.43] | 0.24 | 0.32 | – | $0.054 |
| Sonnet 5.5, no guide | B pipeline | 21.1% | 21.1% [0.09, 0.43] | 0.17 | 0.33 | – | $0.248 |
| Sonnet 5.5, no guide | **C agentic** | 21.1% | **100% [0.83, 1.00]** | **0.61** | **0.98** | 0.79 | $0.323 |

Sat./Ver. F1 are *strict*: an invalid model contributes no links. Requirement
extraction F1 was ≥ 98.8 % in every condition, F/NF classification accuracy 94–96 %, and
NFR subtype accuracy 78–87 %.

![Parse success before and after repair](results/plots/parse_success_before_after_repair.png)

**Findings**

1. **Parser-driven repair is what makes the output reliably valid.** In C, 75 of 76 runs
   ended valid, against 31/76 for the same models before repair (B, same runs). Every
   initially invalid model in the main configuration was fixed in **exactly one**
   iteration (10/10 Haiku, 5/5 Sonnet). Without the guide, 29 of 30 were fixed (mean 1.3
   iterations). The one failure (Haiku, no guide, `greenhouse_climate`) oscillated
   between 4 and 5 errors around misplaced `verify` statements until the cap. Repair
   added little cost: +$0.002 (Haiku) and +$0.023 (Sonnet) per run on average. No
   repair removed a requirement (`lost_requirement_ids` was empty in all 54
   iterations).
2. **Decomposition alone did not improve validity.** With the guide, single-shot A was
   valid more often than pipeline B (79 % vs 47 % for Haiku, 79 % vs 74 % for Sonnet).
   The staged models are larger, with verification cases for every requirement, ports,
   interfaces and constraints, which gives more room for errors. Haiku's B errors were
   mostly syntax errors around `require`/constraint expressions and misplaced closing braces. The pipeline pays
   off only together with repair: C reaches the highest strict satisfaction F1 (0.63 and
   0.65) and verification F1 (0.98).
3. **The syntax guide matters a great deal for first attempts, and repair largely
   compensates when it is missing.** Without it, initial validity drops to 0–21 %.
   The most frequent errors were attributes typed by non-attribute definitions,
   `Real` used without importing `ScalarValues`, and non-referential usages inside port
   definitions. Repair still brings final
   validity to 95–100 %, at roughly twice the repair iterations.
4. **Repair fixes form, not allocation.** On valid models, satisfaction F1 is similar
   with and without repair (Sonnet: B 0.69 on its 14 valid runs, C 0.65 on all 19).
   C's gain in strict F1 comes from turning invalid models into usable ones. Agreement
   with the reference allocation stays around 0.6. The reference is one reasonable
   design among several; see the [Smart Classroom](examples/smart_classroom/README.md)
   case.
5. **Robustness.** Final validity of C did not depend on case complexity (97–100 % in
   every tercile) or on input format (MD/TXT/DOCX/PDF). The DOCX and PDF cases are only
   two runs each per model, too few to conclude anything. On the two public PURE
   excerpts, C was valid in 4/4 runs, but mean per-run satisfaction F1 was lower (0.43 vs 0.67
   on synthetic cases): plausibly because these real
   requirements name the responsible components less explicitly (2 cases only).
6. **Cost.** Sonnet costs 10–15× more per run than Haiku here, for similar validity
   after repair and +0.02 satisfaction F1. Haiku + C is the cost-effective configuration
   in this benchmark.

| | |
|---|---|
| ![Traceability by strategy](results/plots/traceability_by_strategy.png) | ![Repair iterations](results/plots/repair_iterations.png) |
| ![Cost vs. quality](results/plots/cost_vs_quality.png) | ![Complexity vs. success](results/plots/complexity_vs_success.png) |

The experiment ran with the pipeline code of commit `026cbcb` (recorded in
`results/runs/experiment_*.json`). Later commits changed only scoring and reporting:
the shared-alias rule, which does not affect test cases, and plot layout. All tables
above were regenerated from the committed raw runs with the current code. The results
for the dev split (5 cases, Haiku, guide) are in [`results/dev_runs/`](results/dev_runs/results.md).

## How it works

Details: [`docs/architecture.md`](docs/architecture.md). The agent's own architecture is
modelled in SysML v2 in [`docs/architecture.sysml`](docs/architecture.sysml). CI checks
that the model passes the validator, and the pilot implementation renders it as a
diagram ([`docs/architecture_tree.svg`](docs/architecture_tree.svg)).

1. **Ingest:** reads the text, segments it into blocks and keeps source locations
   (page, line, paragraph).
2. **Extract:** LLM extraction into a validated schema (ID, text, actor, condition,
   action, constraints, priority, rationale, source). Each requirement is then checked
   against the source text: invented IDs are replaced, and requirements that cannot be
   found are flagged.
3. **Classify:** a separate LLM pass for functional/non-functional, NFR subtype,
   ambiguity, verifiability and verification method.
4. **Architecture:** the LLM proposes parts, ports, interfaces, attributes, constraints,
   allocations and verification cases. Deterministic fixes (identifiers, missing
   allocations) are recorded as assumptions.
5. **Generate:** SysML v2 textual notation with `doc` text, IDs as short names
   (`requirement <'SC-F01'> …`), `satisfy … by …`, and verification cases with
   `verify` objectives.
6. **Validate:** the OMG pilot implementation, run as a persistent JVM server. It
   loads the standard library once, then validates each model in milliseconds.
   Diagnostics are categorized as syntax, unresolved reference, semantic or internal.
7. **Repair:** the LLM receives the line-numbered model and the diagnostics. The loop
   is bounded and stops early on unchanged output or the same errors repeated. It
   keeps the best model and records requirements lost by a repair.
8. **Trace:** requirement traceability matrix, plus unsatisfied, unverified and
   dangling-link reports, all computed from the parser's semantic model.

## Benchmark

24 cases with 260 requirements across 24 domains, in four formats (MD, TXT, DOCX, PDF)
and five document styles. Cases with and without IDs are included, as are ambiguous
and non-verifiable requirements. Two cases are verbatim excerpts from the public PURE
dataset (ERTMS, THEMAS; CC BY 4.0). The split is 5 dev / 19 test cases. The Smart
Classroom case is **synthetic** and part of dev. The reference annotations are
**provisional**: the developers wrote them with AI assistance before any experiment,
and they are **not** validated by independent experts. See
[`docs/benchmark.md`](docs/benchmark.md) and [`docs/methodology.md`](docs/methodology.md).

## Project layout

```
src/req2sysml/
  agent.py              state machine + run directory
  ingestion/  extraction/  classification/  architecture/  generation/
  validation/           OMG pilot integration (setup, JVM server, diagnostics)
  repair/  traceability/
  llm/                  providers: anthropic, openai(-compatible), claude-cli, mock
  evaluation/           dataset, matching, metrics, runner, report/plots
  cli.py  mcp_server.py report.py schemas.py config.py prompting.py
java/src/Req2SysMLBridge.java   headless bridge to the pilot implementation
prompts/                versioned prompt templates + validated syntax guide
configs/                default + experiment configurations
benchmarks/             cases (YAML), rendered documents, frozen references, manifest
results/                committed raw runs, scores, tables and plots
docs/                   architecture (.md/.sysml/.svg), methodology, benchmark, limitations
examples/smart_classroom/   synthetic case study input + generated output
tests/                  unit + integration (real parser, mocked LLM), opt-in real-LLM tests
```

## Testing

```bash
pip install -e ".[dev,mcp]"
req2sysml setup-parser
pytest -q                                   # unit + integration with the real parser, mocked LLM
REQ2SYSML_REAL_LLM_TESTS=1 pytest -q -m real_llm   # opt-in, calls a real LLM (costs money)
ruff check src tests scripts
python scripts/build_benchmark.py --check   # benchmark files match their sources
```

CI (GitHub Actions) runs lint, parser setup, the benchmark check, validation of the
architecture model and the full test suite on Python 3.11 and 3.12. It also builds the
Docker image and smoke-tests it. No API credentials are needed.

## Limitations

The most important ones (full list: [`docs/limitations.md`](docs/limitations.md)):

* "Valid" means *accepted by the OMG SysML v2 Pilot Implementation*. It says nothing
  about design quality. Generated models are LLM proposals and need review by an engineer.
* The benchmark references are provisional and were not expert-validated. 22 of the
  24 documents are synthetic, short and clean.
* Each configuration was run once, with two LLMs from one vendor.
* No chunking for very long specifications. PDF ingestion reads the text layer only.

## License

MIT, see [LICENSE](LICENSE). The OMG SysML v2 Pilot Implementation is downloaded at
setup time and is distributed under EPL-2.0. It is not included in this repository.
The benchmark documents are CC BY 4.0. The PURE excerpts keep their original
attribution (Ferrari et al., Zenodo 1414117).
