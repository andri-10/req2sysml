# Architecture

Req2SysML is a Python package (`src/req2sysml/`) with one Java component: a small
bridge around the **OMG SysML v2 Pilot Implementation**. The bridge parses and
validates models and exports their semantic model. The agent's own architecture is
modelled in SysML v2 in [`architecture.sysml`](architecture.sysml), and that file
passes the same validator (`req2sysml validate docs/architecture.sysml`, also run in CI).

## Workflow

The agent is an explicit state machine (`req2sysml.agent`). Each stage reads typed
inputs (Pydantic models in `schemas.py`) and writes typed outputs. After every stage
the whole `RunState` is written to `state.json`, so a run can be inspected step by
step. Transitions per strategy are declared in `agent.TRANSITIONS`:

```mermaid
flowchart LR
    I[ingest] --> E[extract]
    E --> C[classify]
    C --> A[architecture]
    A --> G[generate]
    G --> V[validate<br/>OMG pilot parser]
    V -- "invalid and repairs left" --> R[repair<br/>LLM + diagnostics]
    R --> V
    V -- "valid, or stop condition" --> T[trace<br/>on parsed model]
    T --> P[report]
```

| Strategy | Stages |
|---|---|
| `single-shot` (A) | ingest → single_shot (document → SysML in one LLM call) → validate → trace → report |
| `pipeline` (B) | ingest → extract → classify → architecture → generate → validate → trace → report |
| `agentic` (C) | as B, plus validate ⇄ repair until the model is valid or a stop condition fires |

### Stage responsibilities

| Stage | Module | LLM? | What it does |
|---|---|---|---|
| ingest | `ingestion/loader.py` | no | Reads TXT/MD/PDF (pypdf)/DOCX (python-docx). Segments the text into blocks (headings, list items, table rows, ID-prefixed lines) and keeps the source location of each block (page, line, paragraph). |
| extract | `extraction/extractor.py` | yes | Turns the line-numbered document into structured requirements: ID, title, original text, actor, condition, action, constraints, priority, rationale, source location. **Then checks each one against the source**: it locates the source block, keeps only IDs that occur in the document, and assigns `R-xxx` IDs to unnumbered requirements. Requirements that cannot be traced to the text are flagged with `verified_in_source=false`. |
| classify | `classification/classifier.py` | yes | A separate pass for functional vs. non-functional, NFR subtype, ambiguity, verifiability and the verification method (test/analysis/inspection/demonstration). |
| architecture | `architecture/generator.py` | yes | Proposes the system, components, ports, interfaces, attributes, constraints, allocations and verification cases. Names are sanitised into SysML identifiers. Requirements without an allocation are added to a residual allocation, and residual verification cases are added. Every such deterministic fix is recorded in `assumptions`. |
| generate | `generation/generator.py` | yes | Writes SysML v2 textual notation from the architecture: part definitions and usages, ports, connections, attributes, requirement definitions and usages with `doc` text and IDs as short names, `satisfy … by …`, and verification cases with `verify` objectives. |
| validate | `validation/` | no | Runs the model through the OMG pilot parser and validator (see below). Diagnostics are classified as `syntax`, `unresolved_reference`, `semantic` or `internal`. |
| repair | `repair/loop.py` | yes | Sends the model (with line numbers) and the parser diagnostics back to the LLM and re-validates the result. Stops on `valid`, `max_repairs_reached`, `unchanged_output`, `repeated_errors` (the same error signatures *patience* times in a row) or `llm_error`. Keeps the **best** model seen (fewest errors) and records requirement IDs lost by a repair. |
| trace | `traceability/analyzer.py` | no | Builds the requirement traceability matrix from the **parsed semantic model**, not from text. Lists unsatisfied and unverified requirements, satisfy/verify references that do not resolve, links to non-structural elements, and requirements the model dropped. Exports CSV, JSON and Markdown. |
| report | `report.py` | no | Writes a per-run Markdown report: requirements, validation history, repairs, RTM, issues, usage and cost. |

### Run directory

`req2sysml generate` writes everything it produces:

```
<output>/
  state.json                    full RunState (all stages, history, usage)
  document.json                 ingested blocks with source locations
  requirements.json             extracted + classified requirements
  architecture.json             architecture proposal (incl. assumptions)
  models/model_v0.sysml         first generated model
  models/model_v0.diagnostics.json
  models/model_vN.sysml ...     one file per repair iteration
  model.sysml                   final (best) model
  validation.json               final validation result incl. exported semantic model
  traceability_matrix.{csv,json,md}
  report.md
  llm/NN_<stage>.prompt.md      every prompt sent ...
  llm/NN_<stage>.response.md    ... and every raw response received
```

## Validator integration

`validation/pilot.py` together with `java/src/Req2SysMLBridge.java`:

* `req2sysml setup-parser` downloads the pilot implementation's Jupyter kernel
  release (0.64.0, 2026-10, EPL-2.0) from GitHub, checks the SHA-256, and compiles
  the bridge against the kernel's fat jar. The `sysml.library` standard library
  ships in the same archive.
* The bridge uses `org.omg.sysml.interactive.SysMLInteractive`, the same class that
  drives the official Jupyter kernel. It parses with the real Xtext grammar, runs the
  pilot's full validator (syntax, name resolution/linking, semantic checks against
  the standard library), and walks the resulting EMF model. From that walk it exports
  requirements (with short-name IDs and `doc` text), parts, ports,
  `SatisfyRequirementUsage` and `RequirementVerificationMembership`.
* It runs as a **persistent JSON-lines server**: loading the standard library takes
  about 3 s once, after which each model validates in milliseconds. A request that
  exceeds the timeout yields an `internal` diagnostic and the model is reported invalid,
  never valid. A crashed bridge process is restarted automatically.
* No regular expression or LLM ever decides whether a model is valid. If the parser
  is not installed, `validate` fails with an explicit error and never reports success.

## LLM layer

`llm/` defines a single `LLMClient.complete(system, user, …)` interface with these
implementations:

| Provider | Class | Notes |
|---|---|---|
| `anthropic` | `AnthropicClient` | official SDK; `ANTHROPIC_API_KEY` |
| `openai` | `OpenAICompatibleClient` | OpenAI or any OpenAI-compatible server (Ollama, vLLM, LM Studio) via `--base-url` |
| `claude-cli` | `ClaudeCLIClient` | runs `claude -p` with all tools, MCP servers, settings and session persistence disabled. It reads the token usage and the cost (`total_cost_usd`) reported by the CLI. Used for the experiments. |
| `mock` | `MockLLMClient` | scripted responses per stage, so tests and CI need no credentials |

Structured stages call `structured.complete_json`: it extracts the JSON, validates it
against the Pydantic schema, and on failure sends the validation error back for up to
two correction attempts. `RecordingClient` stores every prompt and response in the run
directory. Prompts are versioned files in `prompts/`; their SHA-256 hashes are stored
in each experiment's metadata.

## Interfaces

* **CLI** (`cli.py`, Typer): `generate`, `validate`, `trace`, `benchmark`, `report`,
  `extract`, `setup-parser`, `doctor`, `version`.
* **MCP server** (`mcp_server.py`, stdio or `--http`): the tools
  `extract_requirements`, `generate_sysml_model`, `validate_sysml_model`,
  `repair_sysml_model`, `check_traceability` and `run_complete_pipeline`.
* **Python API**: `req2sysml.agent.run_pipeline(path, settings, output_dir)`.

## Rendered model diagram

[`architecture_tree.svg`](architecture_tree.svg) is the tree view of
`Req2SysMLArchitecture::Req2SysMLAgent`. It was rendered by the pilot
implementation's own PlantUML visualizer (the engine behind `%viz` in the Jupyter
kernel) from the parsed model:

```bash
J=~/.cache/req2sysml/pilot-0.64.0/kernel/sysml/jupyter-sysml-kernel-0.64.0-all.jar
L=~/.cache/req2sysml/pilot-0.64.0/kernel/sysml/sysml.library
java -cp $J scripts/java/RenderSysMLDiagram.java $L docs/architecture.sysml \
     docs/architecture_tree.svg Req2SysMLArchitecture::Req2SysMLAgent Tree LR
```

The script uses PlantUML's bundled Smetana layout engine, so Graphviz is not required.
Smetana lays out the *Tree* view correctly. Its *Interconnection* layout is unreadable
for this model, so the port-level wiring is shown as the Mermaid flow chart above. It
mirrors the `connect` statements in `architecture.sysml`.

![Req2SysML agent – tree view rendered by the SysML v2 pilot implementation](architecture_tree.svg)

## Agent requirements (AG-01 … AG-10)

`architecture.sysml` also states the agent's own requirements. Each has `satisfy`
links to the components that implement it and verification cases that point to the
tests checking it. For example, AG-06 *"The agent shall validate models with a real
SysML v2 parser and report structured diagnostics"* is satisfied by `validator` and
`bridge`. Its verification case corresponds to `tests/integration/test_pilot_validator.py`.
