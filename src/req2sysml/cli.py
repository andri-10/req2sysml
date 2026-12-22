"""Command-line interface: ``req2sysml``."""

from __future__ import annotations

import json
import logging
import shutil
import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from . import __version__
from .config import load_settings, normalize_strategy

app = typer.Typer(add_completion=False, no_args_is_help=True,
                  help="Req2SysML: natural-language requirements -> validated, traceable SysML v2 models.")
console = Console(stderr=True)


def _setup_logging(level: str) -> None:
    logging.basicConfig(level=getattr(logging, level.upper(), logging.INFO),
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s", stream=sys.stderr)


def _fail(msg: str, code: int = 2) -> None:
    console.print(f"[bold red]error:[/] {msg}")
    raise typer.Exit(code)


@app.callback()
def main(log_level: str = typer.Option("WARNING", "--log-level", help="DEBUG, INFO, WARNING, ERROR")) -> None:
    _setup_logging(log_level)


@app.command()
def version() -> None:
    """Print the version."""
    typer.echo(f"req2sysml {__version__}")


@app.command("setup-parser")
def setup_parser(config: Path | None = typer.Option(None, "--config", "-c"),
                 force: bool = typer.Option(False, help="Re-download even if installed.")) -> None:
    """Download (checksum-verified) and prepare the OMG SysML v2 Pilot Implementation."""
    from .validation import PilotToolchain

    tc = PilotToolchain(load_settings(config).validator)
    jar = tc.install(force=force)
    classes = tc.compile_bridge()
    console.print(f"[green]Pilot Implementation {tc.version} ready[/]\n  jar: {jar}\n  library: {tc.library}\n"
                  f"  bridge: {classes}")


@app.command()
def doctor(config: Path | None = typer.Option(None, "--config", "-c")) -> None:
    """Check Java, the parser installation and LLM provider prerequisites."""
    import os

    from .validation import PilotToolchain

    s = load_settings(config)
    tc = PilotToolchain(s.validator)
    checks = [
        ("java", bool(shutil.which(s.validator.java)), shutil.which(s.validator.java) or "not found"),
        ("javac", bool(shutil.which(s.validator.javac)), shutil.which(s.validator.javac) or "not found"),
        ("pilot jar", tc.jar.exists(), str(tc.jar)),
        ("sysml.library", tc.library.exists(), str(tc.library)),
        ("provider", True, f"{s.llm.provider} / {s.llm.model}"),
        ("ANTHROPIC_API_KEY", bool(os.environ.get("ANTHROPIC_API_KEY")), "set" if os.environ.get("ANTHROPIC_API_KEY") else "unset"),
        ("OPENAI_API_KEY", bool(os.environ.get("OPENAI_API_KEY")), "set" if os.environ.get("OPENAI_API_KEY") else "unset"),
        ("claude CLI", bool(shutil.which("claude")), shutil.which("claude") or "not found"),
    ]
    t = Table("check", "ok", "detail")
    for name, ok, detail in checks:
        t.add_row(name, "[green]yes[/]" if ok else "[yellow]no[/]", detail)
    Console().print(t)


@app.command()
def generate(
    document: Path = typer.Argument(..., exists=True, dir_okay=False, help="Requirements document (.txt/.md/.pdf/.docx)"),
    output: Path = typer.Option(Path("outputs"), "--output", "-o", help="Output directory for this run"),
    model: str | None = typer.Option(None, "--model", "-m", help="LLM model name"),
    provider: str | None = typer.Option(None, "--provider", "-p", help="mock | anthropic | openai | claude-cli"),
    strategy: str | None = typer.Option(None, "--strategy", "-s", help="single-shot | pipeline | agentic"),
    max_repairs: int | None = typer.Option(None, "--max-repairs", help="Repair attempts (agentic strategy)"),
    base_url: str | None = typer.Option(None, "--base-url", help="OpenAI-compatible base URL (e.g. Ollama)"),
    config: Path | None = typer.Option(None, "--config", "-c", help="YAML configuration file"),
    json_out: bool = typer.Option(False, "--json", help="Print a machine-readable summary to stdout"),
) -> None:
    """Convert a requirements document into a validated, traceable SysML v2 model."""
    from .agent import run_pipeline
    from .validation import ValidatorUnavailable

    s = load_settings(config).with_overrides(**{
        "llm.model": model, "llm.provider": provider, "llm.base_url": base_url,
        "pipeline.strategy": normalize_strategy(strategy) if strategy else None, "pipeline.max_repairs": max_repairs,
    })
    console.print(f"[bold]Req2SysML[/] {document.name} -> {output}  "
                  f"(strategy={s.pipeline.strategy}, llm={s.llm.provider}/{s.llm.model})")
    try:
        state = run_pipeline(document, output, s)
    except ValidatorUnavailable as exc:
        _fail(f"SysML v2 parser unavailable: {exc}\nRun `req2sysml setup-parser` first.")
        return
    summary = _summary(state, output)
    if json_out:
        typer.echo(json.dumps(summary, indent=2))
    else:
        _print_summary(summary)
    if state.stage == "failed":
        raise typer.Exit(1)


def _summary(state, output: Path) -> dict:
    v0, v = state.initial_validation, state.validation
    t = state.traceability
    return {
        "run_id": state.run_id, "strategy": state.strategy, "stage": state.stage, "output_dir": str(output),
        "model_file": str(output / "model.sysml"), "requirements": len(state.requirements.requirements)
        if state.requirements else 0,
        "initial_valid": v0.valid if v0 else None, "final_valid": v.valid if v else None,
        "initial_errors": len(v0.errors) if v0 else None, "final_errors": len(v.errors) if v else None,
        "repairs": state.repair_count, "repair_stop_reason": state.repair_stop_reason,
        "satisfaction_coverage": t.satisfaction_coverage if t else None,
        "verification_coverage": t.verification_coverage if t else None,
        "usage": state.usage_totals(), "elapsed_s": state.elapsed_s, "errors": state.errors,
    }


def _print_summary(s: dict) -> None:
    t = Table(title="Req2SysML result", show_header=False)
    for k in ["stage", "requirements", "initial_valid", "initial_errors", "repairs", "repair_stop_reason",
              "final_valid", "final_errors", "satisfaction_coverage", "verification_coverage", "elapsed_s",
              "model_file"]:
        val = s[k]
        if isinstance(val, float) and k.endswith("coverage"):
            val = f"{val:.0%}"
        t.add_row(k, str(val))
    u = s["usage"]
    t.add_row("llm calls / tokens", f"{u['llm_calls']} / in {u['input_tokens'] + u['cache_read_tokens'] + u['cache_write_tokens']} out {u['output_tokens']}")
    t.add_row("cost (USD)", "unknown" if u["cost_usd"] is None else f"{u['cost_usd']:.4f}")
    Console().print(t)
    for e in s["errors"]:
        console.print(f"[red]{e}[/]")


@app.command()
def validate(
    models: list[Path] = typer.Argument(..., exists=True, dir_okay=False, help=".sysml file(s)"),
    config: Path | None = typer.Option(None, "--config", "-c"),
    json_out: bool = typer.Option(False, "--json", help="Print full JSON results"),
    include_model: bool = typer.Option(False, "--include-model", help="Include the extracted semantic model"),
) -> None:
    """Validate SysML v2 files with the OMG SysML v2 Pilot Implementation (real parser)."""
    from .validation import PilotValidator, ValidatorUnavailable

    s = load_settings(config)
    try:
        with PilotValidator(s.validator) as v:
            results = [(p, v.validate_file(p)) for p in models]
    except ValidatorUnavailable as exc:
        _fail(f"SysML v2 parser unavailable: {exc}\nRun `req2sysml setup-parser` first.")
        return
    if json_out:
        typer.echo(json.dumps([{"file": str(p), **r.model_dump(mode="json", exclude=None if include_model else {"model"})}
                               for p, r in results], indent=2))
    else:
        for p, r in results:
            colour = "green" if r.valid else "red"
            Console().print(f"[{colour}]{p}[/]: {r.summary()}")
            for d in r.diagnostics:
                Console().print(f"  {d.render()}")
    if not all(r.valid for _, r in results):
        raise typer.Exit(1)


@app.command()
def trace(
    model: Path = typer.Argument(..., exists=True, dir_okay=False, help=".sysml model"),
    requirements: Path = typer.Option(..., "--requirements", "-r", exists=True, help="requirements.json"),
    output: Path = typer.Option(Path("."), "--output", "-o", help="Directory for the traceability matrix"),
    config: Path | None = typer.Option(None, "--config", "-c"),
) -> None:
    """Analyse requirements traceability of a model against extracted requirements."""
    from .schemas import RequirementSet
    from .traceability import analyze_traceability, export_matrix, matrix_markdown
    from .validation import PilotValidator, ValidatorUnavailable

    data = json.loads(requirements.read_text())
    if isinstance(data, list):
        data = {"document": requirements.name, "requirements": data}
    reqs = RequirementSet.model_validate(data)
    try:
        with PilotValidator(load_settings(config).validator) as v:
            result = v.validate_file(model)
    except ValidatorUnavailable as exc:
        _fail(f"SysML v2 parser unavailable: {exc}")
        return
    report = analyze_traceability(reqs, result)
    paths = export_matrix(report, output)
    typer.echo(matrix_markdown(report))
    console.print(f"parser: {result.summary()}")
    console.print("written: " + ", ".join(str(p) for p in paths.values()))


@app.command()
def benchmark(
    dataset: Path = typer.Option(Path("benchmarks"), "--dataset", "-d", help="Benchmark root (with manifest.json)"),
    config: Path = typer.Option(Path("configs/experiment.yaml"), "--config", "-c", exists=True),
    output: Path | None = typer.Option(None, "--output", "-o", help="Results directory (default from config)"),
    split: str | None = typer.Option(None, "--split", help="dev | test | all (default from config)"),
    cases: str | None = typer.Option(None, "--cases", help="Comma-separated case IDs to run"),
    resume: bool = typer.Option(True, help="Skip runs whose state.json already exists"),
    workers: int | None = typer.Option(None, "--workers", help="Parallel runs"),
) -> None:
    """Run the reproducible benchmark (strategies x models x cases x repetitions)."""
    from .evaluation.runner import run_benchmark

    out = run_benchmark(dataset, config, output_dir=output, split=split,
                        case_filter=cases.split(",") if cases else None, resume=resume, workers=workers,
                        progress=lambda m: console.print(m))
    console.print(f"[green]benchmark finished[/]: {out}")


@app.command()
def report(results: Path = typer.Option(Path("results"), "--results", "-r", exists=True, file_okay=False),
           dataset: Path = typer.Option(Path("benchmarks"), "--dataset", "-d")) -> None:
    """Score benchmark runs against frozen references and write tables + plots."""
    from .evaluation.report import build_report

    paths = build_report(results, dataset)
    for name, p in paths.items():
        console.print(f"{name}: {p}")


@app.command()
def extract(document: Path = typer.Argument(..., exists=True, dir_okay=False),
            output: Path = typer.Option(Path("requirements.json"), "--output", "-o"),
            model: str | None = typer.Option(None, "--model", "-m"),
            provider: str | None = typer.Option(None, "--provider", "-p"),
            config: Path | None = typer.Option(None, "--config", "-c")) -> None:
    """Only extract and classify requirements to JSON."""
    from .classification import RequirementClassifier
    from .extraction import RequirementExtractor
    from .ingestion import load_document
    from .llm import create_client

    s = load_settings(config).with_overrides(**{"llm.model": model, "llm.provider": provider})
    client = create_client(s.llm)
    reqs = RequirementExtractor(client).extract(load_document(document))
    if s.pipeline.separate_classification:
        reqs = RequirementClassifier(client).classify(reqs)
    output.write_text(reqs.model_dump_json(indent=2))
    console.print(f"{len(reqs.requirements)} requirements written to {output}")


if __name__ == "__main__":  # pragma: no cover
    app()
