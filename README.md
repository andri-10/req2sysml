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

<!-- EXAMPLE -->

<!-- RESULTS -->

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
