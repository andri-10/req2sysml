"""Stateful Req2SysML agent (lightweight explicit state machine).

    INGEST -> EXTRACT -> CLASSIFY -> ARCHITECT -> GENERATE -> VALIDATE -> REPAIR -> TRACE -> REPORT

Strategies (the experimental conditions):
  * ``single-shot`` (A): INGEST -> GENERATE_SINGLE -> VALIDATE -> TRACE -> REPORT
  * ``pipeline``    (B): full structured pipeline, validation without repair
  * ``agentic``     (C): full structured pipeline with the parser-driven repair loop

Every run writes a self-contained directory with the state, all LLM prompts and
responses, every model version with its parser diagnostics, the traceability
matrix and a Markdown report.
"""

from __future__ import annotations

import json
import logging
import time
import uuid
from collections.abc import Callable
from enum import StrEnum
from pathlib import Path

from .architecture import ArchitectureGenerator
from .classification import RequirementClassifier
from .config import Settings, normalize_strategy
from .extraction import RequirementExtractor
from .generation import SysMLGenerator
from .ingestion import load_document
from .llm import LLMClient, create_client
from .llm.recording import RecordingClient
from .repair import RepairLoop
from .schemas import (
    Requirement,
    RequirementSet,
    RequirementType,
    RunState,
    SourceDocument,
    ValidationResult,
)
from .traceability import analyze_traceability, export_matrix
from .validation import PilotValidator, Validator

log = logging.getLogger(__name__)


class Stage(StrEnum):
    INGEST = "ingest"
    EXTRACT = "extract"
    CLASSIFY = "classify"
    ARCHITECT = "architect"
    GENERATE = "generate"
    GENERATE_SINGLE = "generate_single_shot"
    VALIDATE = "validate"
    REPAIR = "repair"
    TRACE = "trace"
    REPORT = "report"
    DONE = "done"
    FAILED = "failed"


TRANSITIONS: dict[str, list[Stage]] = {
    "single-shot": [Stage.INGEST, Stage.GENERATE_SINGLE, Stage.VALIDATE, Stage.TRACE, Stage.REPORT],
    "pipeline": [Stage.INGEST, Stage.EXTRACT, Stage.CLASSIFY, Stage.ARCHITECT, Stage.GENERATE, Stage.VALIDATE,
                 Stage.TRACE, Stage.REPORT],
    "agentic": [Stage.INGEST, Stage.EXTRACT, Stage.CLASSIFY, Stage.ARCHITECT, Stage.GENERATE, Stage.VALIDATE,
                Stage.REPAIR, Stage.TRACE, Stage.REPORT],
}


def requirements_from_model(result: ValidationResult | None, document: str) -> RequirementSet:
    """Recover the requirement list from a parsed model (used by the single-shot baseline)."""
    reqs: list[Requirement] = []
    seen: set[str] = set()
    if result is not None and result.model is not None:
        for pr in result.model.requirements:
            if pr.role != "usage" or not pr.short_name or pr.short_name in seen:
                continue
            seen.add(pr.short_name)
            text = " ".join(pr.documentation).strip() or (pr.name or pr.short_name)
            reqs.append(Requirement(id=pr.short_name, id_from_source=False, original_text=text,
                                    normalized_text=text, type=RequirementType.FUNCTIONAL,
                                    inferred_notes=["recovered from the generated model (single-shot); "
                                                    "type not classified"]))
    return RequirementSet(document=document, requirements=reqs,
                          notes=["requirements recovered from the parsed single-shot model"])


class Req2SysMLAgent:
    def __init__(self, settings: Settings, client: LLMClient | None = None, validator: Validator | None = None,
                 progress: Callable[[str, str], None] | None = None) -> None:
        self.settings = settings
        self._client = client
        self._validator = validator
        self._owns_validator = validator is None
        self.progress = progress or (lambda stage, msg: log.info("[%s] %s", stage, msg))

    @property
    def validator(self) -> Validator:
        if self._validator is None:
            self._validator = PilotValidator(self.settings.validator)
        return self._validator

    def close(self) -> None:
        if self._owns_validator and self._validator is not None:
            self._validator.close()
            self._validator = None

    # ----------------------------------------------------------------- helpers
    def _persist_model(self, run_dir: Path, state: RunState) -> Callable[[int, str, ValidationResult], tuple[str, str]]:
        def persist(iteration: int, model: str, result: ValidationResult) -> tuple[str, str]:
            mp = run_dir / "models" / f"model_v{iteration}.sysml"
            dp = run_dir / "models" / f"model_v{iteration}.diagnostics.json"
            mp.parent.mkdir(parents=True, exist_ok=True)
            mp.write_text(model, encoding="utf-8")
            dp.write_text(result.model_dump_json(indent=2, exclude={"model"}), encoding="utf-8")
            if str(mp) not in state.model_versions:
                state.model_versions.append(str(mp))
            return str(mp), str(dp)

        return persist

    def _save_state(self, run_dir: Path, state: RunState) -> None:
        (run_dir / "state.json").write_text(state.model_dump_json(indent=2), encoding="utf-8")

    def _enter(self, state: RunState, stage: Stage, run_dir: Path, msg: str = "") -> float:
        state.stage = stage.value
        state.stage_history.append({"stage": stage.value, "started": time.time()})
        self.progress(stage.value, msg)
        self._save_state(run_dir, state)
        return time.perf_counter()

    def _leave(self, state: RunState, t0: float, **info: object) -> None:
        state.stage_history[-1].update({"elapsed_s": round(time.perf_counter() - t0, 3), **info})

    # --------------------------------------------------------------------- run
    def run(self, document: str | Path | SourceDocument, out_dir: str | Path, strategy: str | None = None,
            run_id: str | None = None) -> RunState:
        strategy = normalize_strategy(strategy or self.settings.pipeline.strategy)
        if strategy not in TRANSITIONS:
            raise ValueError(f"unknown strategy {strategy!r}; use single-shot, pipeline or agentic")
        run_id = run_id or f"{time.strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:6]}"
        run_dir = Path(out_dir)
        run_dir.mkdir(parents=True, exist_ok=True)
        cfg = self.settings.model_dump()
        cfg["pipeline"]["strategy"] = strategy
        state = RunState(run_id=run_id, strategy=strategy, config=cfg)
        base_client = self._client or create_client(self.settings.llm)
        client = RecordingClient(base_client, run_dir / "llm", state.llm_calls)
        state.config["llm_resolved"] = base_client.describe()
        t_start = time.perf_counter()
        try:
            for stage in TRANSITIONS[strategy]:
                self._run_stage(stage, state, client, run_dir, document)
            state.stage = Stage.DONE.value
        except Exception as exc:
            log.exception("run failed")
            state.errors.append(f"{state.stage}: {type(exc).__name__}: {exc}")
            state.stage = Stage.FAILED.value
            try:
                self._write_report(run_dir, state)
            except Exception:  # pragma: no cover
                pass
        finally:
            state.elapsed_s = round(time.perf_counter() - t_start, 3)
            state.finished_at = time.strftime("%Y-%m-%dT%H:%M:%S%z")
            self._save_state(run_dir, state)
        return state

    def _run_stage(self, stage: Stage, state: RunState, client: LLMClient, run_dir: Path,
                   document: str | Path | SourceDocument) -> None:
        p = self.settings.pipeline
        if stage is Stage.INGEST:
            t0 = self._enter(state, stage, run_dir, str(getattr(document, "name", document)))
            state.document = document if isinstance(document, SourceDocument) else load_document(document)
            (run_dir / "document.json").write_text(state.document.model_dump_json(indent=2), encoding="utf-8")
            self._leave(state, t0, blocks=len(state.document.blocks))
        elif stage is Stage.EXTRACT:
            t0 = self._enter(state, stage, run_dir, "extracting requirements")
            state.requirements = RequirementExtractor(client, max_document_chars=p.max_document_chars).extract(
                state.document)  # type: ignore[arg-type]
            self._leave(state, t0, requirements=len(state.requirements.requirements))
            self._write_requirements(run_dir, state)
        elif stage is Stage.CLASSIFY:
            t0 = self._enter(state, stage, run_dir, "classifying requirements")
            if p.separate_classification:
                state.requirements = RequirementClassifier(client).classify(state.requirements)  # type: ignore[arg-type]
            self._leave(state, t0, separate_pass=p.separate_classification)
            self._write_requirements(run_dir, state)
        elif stage is Stage.ARCHITECT:
            t0 = self._enter(state, stage, run_dir, "generating architecture")
            state.architecture = ArchitectureGenerator(client).generate(state.requirements)  # type: ignore[arg-type]
            (run_dir / "architecture.json").write_text(state.architecture.model_dump_json(indent=2), encoding="utf-8")
            self._leave(state, t0, components=len(state.architecture.components))
        elif stage in (Stage.GENERATE, Stage.GENERATE_SINGLE):
            t0 = self._enter(state, stage, run_dir, "generating SysML v2")
            gen = SysMLGenerator(client, max_document_chars=p.max_document_chars, syntax_guide=p.syntax_guide)
            if stage is Stage.GENERATE:
                state.current_model = gen.generate(state.requirements, state.architecture)  # type: ignore[arg-type]
            else:
                state.current_model = gen.single_shot(state.document)  # type: ignore[arg-type]
            self._leave(state, t0, lines=len(state.current_model.splitlines()))
        elif stage is Stage.VALIDATE:
            t0 = self._enter(state, stage, run_dir, "validating with the SysML v2 Pilot Implementation")
            result = self.validator.validate_text(state.current_model or "", source_id="model_v0")
            state.initial_validation = state.validation = result
            if state.requirements is None:  # single-shot: recover requirements from the model
                state.requirements = requirements_from_model(result, state.document.name)  # type: ignore[union-attr]
                self._write_requirements(run_dir, state)
            ids = state.requirements.ids()
            loop = RepairLoop(client, self.validator, max_repairs=0, persist=self._persist_model(run_dir, state),
                              required_ids=ids)
            outcome = loop.run(state.current_model or "", initial=result)
            state.repair_attempts = outcome.attempts
            state.repair_stop_reason = outcome.stop_reason if result.valid else "not_attempted"
            self._leave(state, t0, valid=result.valid, errors=len(result.errors))
            self.progress("validate", result.summary())
        elif stage is Stage.REPAIR:
            t0 = self._enter(state, stage, run_dir, f"repair loop (max {p.max_repairs})")
            loop = RepairLoop(client, self.validator, max_repairs=p.max_repairs, patience=p.repeated_error_patience,
                              persist=self._persist_model(run_dir, state), required_ids=state.requirements.ids(),  # type: ignore[union-attr]
                              syntax_guide=p.syntax_guide)
            outcome = loop.run(state.current_model or "", initial=state.validation)
            state.current_model, state.validation = outcome.model, outcome.validation
            state.repair_attempts, state.repair_count = outcome.attempts, outcome.repairs_used
            state.repair_stop_reason = outcome.stop_reason
            self._leave(state, t0, repairs=outcome.repairs_used, stop_reason=outcome.stop_reason)
            self.progress("repair", f"{outcome.stop_reason} after {outcome.repairs_used} repair(s): "
                                    f"{outcome.validation.summary()}")
        elif stage is Stage.TRACE:
            t0 = self._enter(state, stage, run_dir, "traceability analysis")
            (run_dir / "model.sysml").write_text(state.current_model or "", encoding="utf-8")
            (run_dir / "validation.json").write_text(
                state.validation.model_dump_json(indent=2) if state.validation else "{}", encoding="utf-8")
            state.traceability = analyze_traceability(state.requirements, state.validation)  # type: ignore[arg-type]
            export_matrix(state.traceability, run_dir)
            self._leave(state, t0, satisfaction=state.traceability.satisfaction_coverage,
                        verification=state.traceability.verification_coverage)
        elif stage is Stage.REPORT:
            t0 = self._enter(state, stage, run_dir, "writing report")
            self._write_report(run_dir, state)
            self._leave(state, t0)

    def _write_requirements(self, run_dir: Path, state: RunState) -> None:
        if state.requirements is not None:
            (run_dir / "requirements.json").write_text(state.requirements.model_dump_json(indent=2), encoding="utf-8")

    def _write_report(self, run_dir: Path, state: RunState) -> None:
        from .report import run_report

        (run_dir / "report.md").write_text(run_report(state), encoding="utf-8")


def run_pipeline(document: str | Path, out_dir: str | Path, settings: Settings, strategy: str | None = None,
                 client: LLMClient | None = None, validator: Validator | None = None) -> RunState:
    agent = Req2SysMLAgent(settings, client=client, validator=validator)
    try:
        return agent.run(document, out_dir, strategy=strategy)
    finally:
        agent.close()


def load_state(run_dir: str | Path) -> RunState:
    return RunState.model_validate(json.loads((Path(run_dir) / "state.json").read_text()))
