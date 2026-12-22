"""Score benchmark runs and produce tables (CSV/Markdown) and plots.

Every model file is re-validated with the real SysML v2 parser at scoring time, so the
reported numbers never rely on cached validation claims.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import pandas as pd

from ..config import load_settings
from ..schemas import RequirementSet, RunState
from ..validation import PilotValidator
from .dataset import load_cases
from .metrics import score_model

STRATEGY_LABEL = {"single-shot": "A single-shot", "pipeline": "B pipeline (no repair)",
                  "agentic": "C agentic (repair)"}
STRATEGY_ORDER = ["single-shot", "pipeline", "agentic"]
# validated categorical slots 1-3 (dataviz default palette, light surface)
COLORS = {"single-shot": "#257de0", "pipeline": "#f47230", "agentic": "#00b894"}
INK, INK2 = "#191919", "#666666"


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def _usage(state: RunState, exclude_stages: set[str] | None = None) -> dict:
    calls = [c for c in state.llm_calls if not exclude_stages or c.stage not in exclude_stages]
    costs = [c.cost_usd for c in calls if c.cost_usd is not None]
    return {
        "llm_calls": len(calls),
        "input_tokens": sum(c.input_tokens + c.cache_read_tokens + c.cache_write_tokens for c in calls),
        "output_tokens": sum(c.output_tokens for c in calls),
        "cost_usd": sum(costs) if costs else None,
        "llm_time_s": sum(c.latency_s for c in calls),
    }


def collect(results: Path, dataset: Path) -> pd.DataFrame:
    cases = {c.id: c for c in load_cases(dataset, split="all")}
    refs = {cid: c.reference() for cid, c in cases.items()}
    rows: list[dict] = []
    settings = load_settings()
    with PilotValidator(settings.validator) as validator:
        for state_path in sorted(results.glob("*/*/rep*/*/state.json")):
            run_dir = state_path.parent
            label, case_id, rep, strategy = run_dir.parts[-4:]
            if case_id not in cases:
                continue
            state = RunState.model_validate(json.loads(state_path.read_text()))
            ref = refs[case_id]
            base = {"model": label, "case": case_id, "rep": int(rep[3:]), "split": cases[case_id].split,
                    "domain": cases[case_id].domain, "source": cases[case_id].source,
                    "complexity": cases[case_id].features["complexity"],
                    "n_ref_requirements": cases[case_id].features["n_requirements"],
                    "llm_model_id": state.config.get("llm_resolved", {}).get("model"),
                    "stage": state.stage, "run_error": "; ".join(state.errors) or None}
            req_path = run_dir / "requirements.json"
            predicted = (RequirementSet.model_validate(json.loads(req_path.read_text())) if req_path.exists()
                         else RequirementSet(document=case_id))
            final_path, v0_path = run_dir / "model.sysml", run_dir / "models" / "model_v0.sysml"
            final = validator.validate_file(final_path) if final_path.exists() else None
            initial = validator.validate_file(v0_path) if v0_path.exists() else final

            def row(strategy_name: str, result, init, repairs: int, stop: str | None, usage: dict, elapsed: float,
                    classified: bool, case_id=case_id, ref=ref, predicted=predicted, base=base) -> dict:
                sc = score_model(case_id, ref, predicted, result, classified=classified).flat()
                return {**base, "strategy": strategy_name, **sc,
                        "initial_valid": bool(init and init.valid), "initial_errors": len(init.errors) if init else None,
                        "final_valid": bool(result and result.valid), "repairs": repairs, "repair_stop_reason": stop,
                        **usage, "elapsed_s": elapsed}

            if strategy == "agentic":
                repair_elapsed = sum(h.get("elapsed_s", 0) for h in state.stage_history if h["stage"] == "repair")
                full = _usage(state)
                rows.append(row("agentic", final, initial, state.repair_count, state.repair_stop_reason, full,
                                state.elapsed_s, True) | {
                    "repair_cost_usd": (full["cost_usd"] or 0) - (_usage(state, {"repair"})["cost_usd"] or 0),
                    "repair_time_s": repair_elapsed, "paired": False})
                if state.stage == "done" or initial is not None:
                    # paired B: the same run before the repair loop
                    rows.append(row("pipeline", initial, initial, 0, None, _usage(state, {"repair"}),
                                    state.elapsed_s - repair_elapsed, True) | {"repair_cost_usd": 0.0,
                                                                               "repair_time_s": 0.0, "paired": True})
            elif strategy == "pipeline":
                rows.append(row("pipeline", final, initial, 0, None, _usage(state), state.elapsed_s, True)
                            | {"repair_cost_usd": 0.0, "repair_time_s": 0.0, "paired": False})
            else:
                rows.append(row("single-shot", final, final, 0, None, _usage(state), state.elapsed_s, False)
                            | {"repair_cost_usd": 0.0, "repair_time_s": 0.0, "paired": False})
    return pd.DataFrame(rows)


def _micro(df: pd.DataFrame, prefix: str) -> tuple[float, float, float]:
    tp, pred = df[f"{prefix}_correct_pairs"].sum(), df[f"{prefix}_pred_pairs"].sum()
    hit, ref = df[f"{prefix}_ref_reqs_hit"].sum(), df[f"{prefix}_ref_reqs"].sum()
    p = tp / pred if pred else float("nan")
    r = hit / ref if ref else float("nan")
    f = 2 * p * r / (p + r) if p == p and r == r and (p + r) else (0.0 if pred or ref else float("nan"))
    return p, r, f


def aggregate(df: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    out = []
    for keys, g in df.groupby(by, sort=False):
        keys = keys if isinstance(keys, tuple) else (keys,)
        n = len(g)
        k0, k1 = int(g["initial_valid"].sum()), int(g["final_valid"].sum())
        lo, hi = wilson(k1, n)
        valid = g[g["final_valid"]]
        sp, sr, sf = _micro(g, "sat")
        vp, vr, vf = _micro(g, "ver")
        sp_v, sr_v, sf_v = _micro(valid, "sat") if len(valid) else (float("nan"),) * 3
        vp_v, vr_v, vf_v = _micro(valid, "ver") if len(valid) else (float("nan"),) * 3
        ep = g["n_matched_requirements"].sum() / max(1, g["n_pred_requirements"].sum())
        er = g["n_matched_requirements"].sum() / max(1, g["n_ref_requirements"].sum())
        initially_invalid = g[~g["initial_valid"]]
        cost = g["cost_usd"].dropna()
        out.append({
            **dict(zip(by, keys, strict=True)), "runs": n,
            "initial_parse_success": k0 / n, "final_parse_success": k1 / n,
            "final_parse_ci95": f"[{lo:.2f}, {hi:.2f}]", "improvement_pp": 100 * (k1 - k0) / n,
            "syntax_ok_rate": g["syntax_ok"].mean(),
            "mean_repairs": g["repairs"].mean(), "median_repairs": g["repairs"].median(),
            "mean_repairs_if_needed": initially_invalid["repairs"].mean() if len(initially_invalid) else float("nan"),
            "repair_success_rate": (initially_invalid["final_valid"].mean() if len(initially_invalid) else float("nan")),
            "remaining_errors_mean": g["n_errors"].mean(),
            "extraction_precision": ep, "extraction_recall": er,
            "extraction_f1": 2 * ep * er / (ep + er) if ep + er else 0.0,
            "classification_accuracy": g["classification_accuracy"].mean(),
            "subtype_accuracy": g["subtype_accuracy"].mean(),
            "sat_precision": sp, "sat_recall": sr, "sat_f1": sf,
            "ver_precision": vp, "ver_recall": vr, "ver_f1": vf,
            "sat_f1_valid_only": sf_v, "ver_f1_valid_only": vf_v, "n_valid": len(valid),
            "sat_coverage": g["sat_coverage"].mean(), "ver_coverage": g["ver_coverage"].mean(),
            "sat_coverage_as_parsed": g["sat_parsed_coverage"].mean(),
            "missing_requirements": g["missing_requirements"].sum(),
            "incorrect_satisfy_links": g["incorrect_satisfy"].sum(),
            "dangling_references": g["dangling_references"].sum(),
            "mean_time_s": g["elapsed_s"].mean(), "mean_llm_calls": g["llm_calls"].mean(),
            "mean_input_tokens": g["input_tokens"].mean(), "mean_output_tokens": g["output_tokens"].mean(),
            "mean_cost_usd": cost.mean() if len(cost) else float("nan"),
            "total_cost_usd": cost.sum() if len(cost) else float("nan"),
            "mean_repair_cost_usd": g["repair_cost_usd"].mean(), "mean_repair_time_s": g["repair_time_s"].mean(),
        })
    return pd.DataFrame(out)


def _fmt(v, pct: bool = False, digits: int = 2) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "n/a"
    if pct:
        return f"{100 * v:.1f}%"
    if isinstance(v, float):
        return f"{v:.{digits}f}"
    return str(v)


def results_table(agg: pd.DataFrame) -> str:
    lines = ["| Model | Strategy | Runs | Initial Parse Success | Final Parse Success (95% CI) | Satisfaction F1 | "
             "Verification F1 | Avg. Repairs | Avg. Cost (USD) |", "|---|---|---|---|---|---|---|---|---|"]
    for _, r in agg.iterrows():
        lines.append(f"| {r['model']} | {STRATEGY_LABEL[r['strategy']]} | {r['runs']} | "
                     f"{_fmt(r['initial_parse_success'], True)} | {_fmt(r['final_parse_success'], True)} "
                     f"{r['final_parse_ci95']} | {_fmt(r['sat_f1'])} | {_fmt(r['ver_f1'])} | "
                     f"{_fmt(r['mean_repairs'])} | {_fmt(r['mean_cost_usd'], digits=4)} |")
    return "\n".join(lines)


def _digits(col: str) -> int:
    if "cost" in col:
        return 4
    if "tokens" in col:
        return 0
    return 2


def detail_tables(agg: pd.DataFrame) -> str:
    sections = []

    def table(title: str, cols: list[tuple[str, str, bool]]) -> None:
        head = "| Model | Strategy | " + " | ".join(c[1] for c in cols) + " |"
        sep = "|---|---|" + "---|" * len(cols)
        body = [f"| {r['model']} | {STRATEGY_LABEL[r['strategy']]} | " +
                " | ".join(_fmt(r[c[0]], c[2], _digits(c[0])) for c in cols) + " |" for _, r in agg.iterrows()]
        sections.append(f"### {title}\n\n" + "\n".join([head, sep, *body]))

    table("Syntactic and semantic validity (OMG SysML v2 Pilot Implementation)", [
        ("initial_parse_success", "Initial valid", True), ("final_parse_success", "Final valid", True),
        ("improvement_pp", "Improvement (pp)", False), ("syntax_ok_rate", "No syntax errors", True),
        ("mean_repairs", "Mean repairs", False), ("median_repairs", "Median repairs", False),
        ("mean_repairs_if_needed", "Mean repairs (initially invalid)", False),
        ("repair_success_rate", "Repair success (initially invalid)", True),
        ("remaining_errors_mean", "Remaining errors / run", False)])
    table("Requirement extraction and classification", [
        ("extraction_precision", "Precision", True), ("extraction_recall", "Recall", True),
        ("extraction_f1", "F1", True), ("classification_accuracy", "F/NF accuracy", True),
        ("subtype_accuracy", "NFR subtype accuracy", True), ("missing_requirements", "Missing req. elements", False)])
    table("Traceability - strict (invalid models contribute no links; denominator = all runs)", [
        ("sat_precision", "Sat. P", True), ("sat_recall", "Sat. R", True), ("sat_f1", "Sat. F1", True),
        ("ver_precision", "Ver. P", True), ("ver_recall", "Ver. R", True), ("ver_f1", "Ver. F1", True),
        ("sat_coverage", "Sat. coverage", True), ("ver_coverage", "Ver. coverage", True),
        ("incorrect_satisfy_links", "Incorrect sat. links (as parsed)", False),
        ("dangling_references", "Dangling refs (as parsed)", False)])
    table("Traceability - valid models only (denominator = valid runs)", [
        ("n_valid", "Valid runs", False), ("sat_f1_valid_only", "Sat. F1", True), ("ver_f1_valid_only", "Ver. F1", True)])
    table("Efficiency (per run)", [
        ("mean_time_s", "Time (s)", False), ("mean_llm_calls", "LLM calls", False),
        ("mean_input_tokens", "Input tokens", False), ("mean_output_tokens", "Output tokens", False),
        ("mean_cost_usd", "Cost (USD)", False), ("mean_repair_cost_usd", "Repair cost (USD)", False),
        ("mean_repair_time_s", "Repair time (s)", False), ("total_cost_usd", "Total cost (USD)", False)])
    return "\n\n".join(sections)


# ------------------------------------------------------------------------------- plots

def _style(ax, title: str, ylabel: str | None = None) -> None:
    ax.set_title(title, loc="left", fontsize=11, color=INK)
    if ylabel:
        ax.set_ylabel(ylabel, color=INK2)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#cccccc")
    ax.spines["bottom"].set_color("#cccccc")
    ax.tick_params(colors=INK2)
    ax.yaxis.grid(True, color="#eeeeee", linewidth=0.8)
    ax.set_axisbelow(True)


def _tick(model: str) -> str:
    return model.replace("-noguide", "\n(no guide)")


def _bars(ax, agg: pd.DataFrame, metric: str, models: list[str], pct: bool = True) -> None:
    import numpy as np

    strategies = [s for s in STRATEGY_ORDER if s in set(agg["strategy"])]
    width = 0.8 / max(1, len(strategies))
    x = np.arange(len(models))
    for i, s in enumerate(strategies):
        vals = [agg[(agg["model"] == m) & (agg["strategy"] == s)][metric].mean() for m in models]
        bars = ax.bar(x + (i - (len(strategies) - 1) / 2) * width, vals, width * 0.92, color=COLORS[s],
                      label=STRATEGY_LABEL[s])
        for b, v in zip(bars, vals, strict=True):
            if v == v:
                ax.annotate(f"{100 * v:.0f}%" if pct else f"{v:.2f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                            ha="center", va="bottom", fontsize=8, color=INK, xytext=(0, 2), textcoords="offset points")
    ax.set_xticks(x, [_tick(m) for m in models])
    if pct:
        ax.set_ylim(0, 1.12)
        ax.yaxis.set_major_formatter(__import__("matplotlib.ticker", fromlist=["PercentFormatter"]).PercentFormatter(1.0))


def plots(df: pd.DataFrame, agg: pd.DataFrame, out: Path) -> dict[str, Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out.mkdir(parents=True, exist_ok=True)
    models = list(dict.fromkeys(agg["model"]))
    paths: dict[str, Path] = {}

    # 1. parse success before vs after repair
    fig, ax = plt.subplots(figsize=(7.5, 4))
    import numpy as np

    groups = [("single-shot", "final_parse_success", "A single-shot"),
              ("agentic", "initial_parse_success", "B / C before repair"),
              ("agentic", "final_parse_success", "C after repair")]
    colors = [COLORS["single-shot"], COLORS["pipeline"], COLORS["agentic"]]
    x = np.arange(len(models))
    w = 0.8 / len(groups)
    for i, ((s, metric, lab), col) in enumerate(zip(groups, colors, strict=True)):
        vals = [agg[(agg["model"] == m) & (agg["strategy"] == s)][metric].mean() for m in models]
        bars = ax.bar(x + (i - 1) * w, vals, w * 0.92, color=col, label=lab)
        for b, v in zip(bars, vals, strict=True):
            if v == v:
                ax.annotate(f"{100 * v:.0f}%", (b.get_x() + b.get_width() / 2, b.get_height()), ha="center",
                            va="bottom", fontsize=8, color=INK, xytext=(0, 2), textcoords="offset points")
    ax.set_xticks(x, [_tick(m) for m in models])
    ax.set_ylim(0, 1.15)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    _style(ax, "Models accepted by the SysML v2 Pilot Implementation", "valid models (no errors)")
    ax.legend(frameon=False, fontsize=8, loc="upper left", ncol=3)
    fig.tight_layout()
    paths["parse_success"] = out / "parse_success_before_after_repair.png"
    fig.savefig(paths["parse_success"], dpi=150)
    plt.close(fig)

    # 2. complexity vs success (final validity per complexity tercile)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    d = df.copy()
    try:
        d["cx_bin"] = pd.qcut(d["complexity"], 3, labels=["low", "medium", "high"], duplicates="drop")
    except ValueError:
        d["cx_bin"] = "all"
    for s in STRATEGY_ORDER:
        g = d[d["strategy"] == s].groupby("cx_bin", observed=True)["final_valid"].mean()
        if len(g):
            ax.plot(list(g.index.astype(str)), g.values, marker="o", markersize=7, linewidth=2, color=COLORS[s],
                    label=STRATEGY_LABEL[s])
    ax.set_ylim(0, 1.08)
    ax.set_xlabel("complexity tercile (requirements + components + interfaces)", color=INK2)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    _style(ax, "Final validity by case complexity (all model configurations pooled)", "valid models")
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    paths["complexity"] = out / "complexity_vs_success.png"
    fig.savefig(paths["complexity"], dpi=150)
    plt.close(fig)

    # 3. traceability by strategy
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    _bars(axes[0], agg, "sat_f1", models)
    _style(axes[0], "Satisfaction-link F1 (strict)", "F1")
    _bars(axes[1], agg, "ver_f1", models)
    _style(axes[1], "Verification-link F1 (strict)")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")
    fig.tight_layout()
    paths["traceability"] = out / "traceability_by_strategy.png"
    fig.savefig(paths["traceability"], dpi=150)
    plt.close(fig)

    # 4. repair iteration distribution (agentic): one panel per model configuration
    ag = df[df["strategy"] == "agentic"]
    maxr = int(ag["repairs"].max()) if len(ag) else 5
    bins = list(range(0, max(5, maxr) + 1))
    fig, axes = plt.subplots(1, max(1, len(models)), figsize=(2.6 * max(1, len(models)), 3.4), sharey=True,
                             squeeze=False)
    ymax = 1
    for ax, m in zip(axes[0], models, strict=True):
        counts = [int((ag[ag["model"] == m]["repairs"] == b).sum()) for b in bins]
        ymax = max(ymax, *counts)
        bars = ax.bar(bins, counts, 0.7, color=COLORS["agentic"])
        for bar, c in zip(bars, counts, strict=True):
            if c:
                ax.annotate(str(c), (bar.get_x() + bar.get_width() / 2, c), ha="center", va="bottom", fontsize=8,
                            color=INK, xytext=(0, 2), textcoords="offset points")
        ax.set_xticks(bins)
        ax.set_xlabel("repair iterations", color=INK2, fontsize=8)
        _style(ax, m.replace("-noguide", " (no guide)"), "runs" if ax is axes[0][0] else None)
    axes[0][0].set_ylim(0, ymax * 1.18)
    fig.suptitle("Repair iterations used by strategy C (cap = 5)", x=0.01, ha="left", fontsize=11, color=INK)
    fig.tight_layout()
    paths["repairs"] = out / "repair_iterations.png"
    fig.savefig(paths["repairs"], dpi=150)
    plt.close(fig)

    # 5. cost vs quality
    fig, ax = plt.subplots(figsize=(8.5, 4))
    markers = ["o", "s", "D", "^"]
    for _, r in agg.iterrows():
        if r["mean_cost_usd"] != r["mean_cost_usd"]:
            continue
        mi = models.index(r["model"]) % len(markers)
        ax.scatter(r["mean_cost_usd"], r["final_parse_success"], s=70, color=COLORS[r["strategy"]],
                   marker=markers[mi], edgecolors="white", linewidths=2, zorder=3)
    ax.set_xlabel("mean cost per run (USD, as reported by the provider)", color=INK2)
    ax.set_ylim(0, 1.08)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    _style(ax, "Cost vs. final validity (colour = strategy, marker = model)", "valid models")
    from matplotlib.lines import Line2D

    strat_handles = [Line2D([], [], marker="o", linestyle="", markersize=8, color=COLORS[st], label=STRATEGY_LABEL[st])
                     for st in STRATEGY_ORDER if st in set(agg["strategy"])]
    model_handles = [Line2D([], [], marker=markers[i % len(markers)], linestyle="", markersize=8, color=INK2,
                            label=m.replace("-noguide", " (no guide)")) for i, m in enumerate(models)]
    leg = ax.legend(handles=strat_handles, frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.72),
                    title="strategy", title_fontsize=8)
    ax.add_artist(leg)
    ax.legend(handles=model_handles, frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.25),
              title="model", title_fontsize=8)
    fig.tight_layout()
    paths["cost_quality"] = out / "cost_vs_quality.png"
    fig.savefig(paths["cost_quality"], dpi=150)
    plt.close(fig)
    return paths


def build_report(results: str | Path, dataset: str | Path, out_dir: str | Path | None = None) -> dict[str, Path]:
    results, dataset = Path(results), Path(dataset)
    out = Path(out_dir) if out_dir else results.parent if results.name == "runs" else results
    df = collect(results, dataset)
    if df.empty:
        raise SystemExit(f"no runs found under {results}")
    df.to_csv(out / "per_run_scores.csv", index=False)
    by = ["model", "strategy"]
    order = {s: i for i, s in enumerate(STRATEGY_ORDER)}
    sections = ["# Req2SysML benchmark results", "",
                "_Generated by `req2sysml report`. All validity numbers come from re-running the OMG SysML v2 Pilot "
                "Implementation on the saved model files. Reference annotations are provisional (see "
                "docs/methodology.md)._", ""]
    paths: dict[str, Path] = {"per_run": out / "per_run_scores.csv"}
    for split in ["test", "dev"]:
        part = df[df["split"] == split]
        if part.empty:
            continue
        agg = aggregate(part, by)
        agg = agg.sort_values(by=["model", "strategy"], key=lambda c: c.map(order) if c.name == "strategy" else c)
        agg.to_csv(out / f"summary_{split}.csv", index=False)
        paths[f"summary_{split}"] = out / f"summary_{split}.csv"
        n_cases = part["case"].nunique()
        sections += [f"## {split.upper()} split ({n_cases} cases)", "", results_table(agg), "", detail_tables(agg), ""]
        if split == "test":
            paths.update(plots(part, agg, out / "plots"))
            dom = aggregate(part, ["model", "strategy", "domain"])
            dom.to_csv(out / "per_domain_test.csv", index=False)
            paths["per_domain"] = out / "per_domain_test.csv"
    md = out / "results.md"
    md.write_text("\n".join(sections) + "\n", encoding="utf-8")
    paths["results_md"] = md
    return paths
