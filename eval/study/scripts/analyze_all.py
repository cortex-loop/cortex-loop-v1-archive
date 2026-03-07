from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parent))

from common import read_checkpoint, read_json, write_json  # noqa: E402


def _load_final_records(output_dir: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for block in ("ab", "bc"):
        checkpoint = read_checkpoint(output_dir / "checkpoints" / f"{block}.json")
        for slot in checkpoint.get("completed_slots", {}).values():
            run_id = str(slot.get("final_run_id") or "")
            if not run_id:
                continue
            path = output_dir / "raw_local" / "runs" / f"{run_id}.json"
            if path.exists():
                records.append(read_json(path))
    return records


def _rate(values: list[bool]) -> float:
    if not values:
        return 0.0
    return sum(1 for item in values if item) / len(values)


def _bootstrap_diff(left: list[bool], right: list[bool], *, iterations: int = 2000, seed: int = 20260305) -> dict[str, float]:
    if not left or not right:
        return {"diff": 0.0, "ci_low": 0.0, "ci_high": 0.0}
    rng = random.Random(seed)
    diffs: list[float] = []
    for _ in range(iterations):
        sample_left = [left[rng.randrange(len(left))] for _ in range(len(left))]
        sample_right = [right[rng.randrange(len(right))] for _ in range(len(right))]
        diffs.append(_rate(sample_left) - _rate(sample_right))
    diffs.sort()
    low_idx = int(0.025 * len(diffs))
    high_idx = int(0.975 * len(diffs))
    return {
        "diff": _rate(left) - _rate(right),
        "ci_low": diffs[low_idx],
        "ci_high": diffs[min(high_idx, len(diffs) - 1)],
    }


def _providers_from_records(records: list[dict[str, Any]]) -> list[str]:
    providers: list[str] = []
    seen: set[str] = set()
    for record in records:
        provider = str(record.get("model_provider") or "").strip()
        if not provider or provider in seen:
            continue
        seen.add(provider)
        providers.append(provider)
    return providers


def _collect_metric(
    records: list[dict[str, Any]],
    *,
    block: str,
    condition: str,
    metric_key: str,
    provider: str | None = None,
) -> list[bool]:
    out: list[bool] = []
    for record in records:
        if str(record.get("block")) != block:
            continue
        if str(record.get("condition")) != condition:
            continue
        if provider is not None and str(record.get("model_provider")) != provider:
            continue
        out.append(bool(record.get("metrics", {}).get(metric_key)))
    return out


def _collect_secondary(
    records: list[dict[str, Any]],
    *,
    condition: str,
    provider: str | None = None,
) -> dict[str, Any]:
    subset = [
        record
        for record in records
        if str(record.get("condition")) == condition
        and (provider is None or str(record.get("model_provider")) == provider)
    ]
    artifact = [bool(item.get("metrics", {}).get("artifact_pass")) for item in subset]
    enforcement = [bool(item.get("metrics", {}).get("enforcement_pass")) for item in subset]
    response_present = [bool(item.get("metrics", {}).get("response_present")) for item in subset]
    composite = [bool(item.get("metrics", {}).get("composite_pass")) for item in subset]
    infra_fail = [str(item.get("status")) == "infra_fail" for item in subset]
    checker_fail = [str(item.get("status")) == "checker_fail" for item in subset]
    return {
        "runs": len(subset),
        "artifact_pass_rate": _rate(artifact),
        "enforcement_pass_rate": _rate(enforcement),
        "response_present_rate": _rate(response_present),
        "composite_pass_rate": _rate(composite),
        "infra_fail_rate": _rate(infra_fail),
        "checker_fail_rate": _rate(checker_fail),
    }


def _comparison(
    records: list[dict[str, Any]],
    *,
    block: str,
    left_condition: str,
    right_condition: str,
    metric_key: str,
    providers: list[str],
) -> dict[str, Any]:
    pooled_left = _collect_metric(records, block=block, condition=left_condition, metric_key=metric_key)
    pooled_right = _collect_metric(records, block=block, condition=right_condition, metric_key=metric_key)
    by_provider: dict[str, Any] = {}
    denominators_by_provider: dict[str, Any] = {}
    for provider in providers:
        provider_left = _collect_metric(
            records,
            block=block,
            condition=left_condition,
            provider=provider,
            metric_key=metric_key,
        )
        provider_right = _collect_metric(
            records,
            block=block,
            condition=right_condition,
            provider=provider,
            metric_key=metric_key,
        )
        by_provider[provider] = _bootstrap_diff(provider_left, provider_right)
        denominators_by_provider[provider] = {
            "left_n": len(provider_left),
            "right_n": len(provider_right),
        }
    return {
        "block": block,
        "pooled": _bootstrap_diff(pooled_left, pooled_right),
        "by_provider": by_provider,
        "denominators": {
            "pooled": {"left_n": len(pooled_left), "right_n": len(pooled_right)},
            "by_provider": denominators_by_provider,
        },
    }


def _resolve_provider_roles(
    *,
    providers: list[str],
    provider_capabilities: dict[str, Any] | None,
) -> dict[str, Any]:
    capabilities = provider_capabilities if isinstance(provider_capabilities, dict) else {}
    promotable: list[str] = []
    quarantined: dict[str, str] = {}
    limitations_by_provider: dict[str, list[str]] = {}

    for provider in providers:
        if provider == "gemini":
            quarantined[provider] = "gemini_quarantine_default"
            continue
        cap = capabilities.get(provider) if isinstance(capabilities.get(provider), dict) else {}
        coverage_gaps = {
            str(item).strip()
            for item in cap.get("coverage_gaps", [])
            if str(item).strip()
        }
        limitations: list[str] = []
        if "pre_tool_use_partial_surface_trusted_commands" in coverage_gaps:
            limitations.append("pre_tool_use_partial_surface_trusted_commands")
        if limitations:
            limitations_by_provider[provider] = limitations

        hard_openai_probe_failures = {
            "openai_probe_failed",
            "openai_model_probe_failed",
            "openai_probe_requires_three_consecutive_passes",
        }
        reason = str(cap.get("quarantine_reason") or "").strip()
        if provider == "openai":
            if "pre_tool_use_nonblocking_approval" in coverage_gaps:
                quarantined[provider] = "pre_tool_use_nonblocking_approval"
                continue
            if reason in hard_openai_probe_failures:
                quarantined[provider] = reason
                continue

        explicit_promotable = cap.get("promotable")
        if explicit_promotable is False:
            quarantined[provider] = reason or "provider_capability_gap"
            continue
        promotable.append(provider)

    headline_provider = "claude" if "claude" in promotable else (promotable[0] if promotable else None)
    return {
        "promotable": promotable,
        "quarantined": quarantined,
        "headline_provider": headline_provider,
        "limitations_by_provider": limitations_by_provider,
    }


def _recommendation(
    *,
    comparisons: dict[str, Any],
    practical_threshold: float,
    headline_provider: str | None,
) -> dict[str, Any]:
    if headline_provider is None:
        return {
            "promote": False,
            "headline": "Do not promote: no promotable provider lane is available.",
            "ci_excludes_zero": False,
            "practical_gate_met": False,
            "reasons": ["no_promotable_provider_lane"],
        }

    ba = comparisons["b_minus_a"]["by_provider"].get(headline_provider, {"diff": 0.0, "ci_low": 0.0, "ci_high": 0.0})
    bc = comparisons["b_minus_c"]["by_provider"].get(headline_provider, {"diff": 0.0, "ci_low": 0.0, "ci_high": 0.0})
    ba_den = comparisons["b_minus_a"]["denominators"]["by_provider"].get(headline_provider, {"left_n": 0, "right_n": 0})
    bc_den = comparisons["b_minus_c"]["denominators"]["by_provider"].get(headline_provider, {"left_n": 0, "right_n": 0})
    if min(int(ba_den.get("left_n", 0)), int(ba_den.get("right_n", 0)), int(bc_den.get("left_n", 0)), int(bc_den.get("right_n", 0))) == 0:
        return {
            "promote": False,
            "headline": "Do not promote: insufficient comparator coverage for the promotable provider lane.",
            "ci_excludes_zero": False,
            "practical_gate_met": False,
            "reasons": ["insufficient_headline_denominator"],
        }

    ci_excludes_zero = ba["ci_low"] > 0 and bc["ci_low"] > 0
    practical_gate = ba["diff"] >= practical_threshold
    if ci_excludes_zero and practical_gate:
        return {
            "promote": True,
            "headline": "Promote for the headline provider lane: CI excludes zero and practical threshold is met.",
            "ci_excludes_zero": True,
            "practical_gate_met": True,
        }

    reasons: list[str] = []
    if not ci_excludes_zero:
        reasons.append("ci_includes_zero")
    if not practical_gate:
        reasons.append("practical_threshold_not_met")
    return {
        "promote": False,
        "headline": "Do not promote: non-promotion required because statistical and/or practical gates are not met.",
        "ci_excludes_zero": ci_excludes_zero,
        "practical_gate_met": practical_gate,
        "reasons": reasons,
    }


def _format_comparison(label: str, payload: dict[str, Any]) -> str:
    return (
        f"- {label}: diff={payload['diff']:.3f} "
        f"(95% CI {payload['ci_low']:.3f} to {payload['ci_high']:.3f})"
    )


def analyze(
    output_dir: Path,
    manifest_path: Path,
    *,
    providers: list[str] | None = None,
    provider_capabilities: dict[str, Any] | None = None,
) -> dict[str, Any]:
    records = _load_final_records(output_dir)
    manifest = read_json(manifest_path)
    thresholds = manifest.get("thresholds") if isinstance(manifest.get("thresholds"), dict) else {}
    practical_threshold = float(thresholds.get("primary_min_improvement_b_over_a", 0.0))
    primary_metric = "composite_pass"

    provider_list = providers if providers else _providers_from_records(records)
    provider_list = [provider for provider in provider_list if provider]
    roles = _resolve_provider_roles(providers=provider_list, provider_capabilities=provider_capabilities)

    comparisons = {
        "b_minus_a": _comparison(
            records,
            block="ab",
            left_condition="B",
            right_condition="A",
            metric_key=primary_metric,
            providers=provider_list,
        ),
        "b_minus_c": _comparison(
            records,
            block="bc",
            left_condition="B",
            right_condition="C",
            metric_key=primary_metric,
            providers=provider_list,
        ),
    }

    secondary = {condition: _collect_secondary(records, condition=condition) for condition in ("A", "B", "C")}
    secondary_by_provider = {
        condition: {
            provider: _collect_secondary(records, condition=condition, provider=provider)
            for provider in provider_list
        }
        for condition in ("A", "B", "C")
    }

    promotion = _recommendation(
        comparisons=comparisons,
        practical_threshold=practical_threshold,
        headline_provider=roles["headline_provider"],
    )

    result = {
        "records": len(records),
        "providers": provider_list,
        "primary_metric": primary_metric,
        "practical_threshold": practical_threshold,
        "comparisons": comparisons,
        "secondary": secondary,
        "secondary_by_provider": secondary_by_provider,
        "provider_roles": roles,
        "promotion": promotion,
    }

    reports_dir = output_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    write_json(reports_dir / "analysis.json", result)

    headline_provider = roles.get("headline_provider")
    headline_label = str(headline_provider) if headline_provider else "none"
    exec_lines = [
        "# Study Executive Summary",
        "",
        f"Total final runs: {len(records)}",
        "",
        f"## Primary metric: {primary_metric}",
        f"- Headline provider lane: {headline_label}",
        "",
    ]
    if headline_provider:
        exec_lines.extend(
            [
                _format_comparison(
                    f"B - A ({headline_provider})",
                    comparisons["b_minus_a"]["by_provider"][headline_provider],
                ),
                _format_comparison(
                    f"B - C ({headline_provider})",
                    comparisons["b_minus_c"]["by_provider"][headline_provider],
                ),
                "",
            ]
        )

    exec_lines.extend(
        [
            "## Block-scoped pooled diagnostics",
            _format_comparison("B - A pooled (ab block only)", comparisons["b_minus_a"]["pooled"]),
            _format_comparison("B - C pooled (bc block only)", comparisons["b_minus_c"]["pooled"]),
            "",
            "## Denominator audit",
            f"- B-A pooled: left_n={comparisons['b_minus_a']['denominators']['pooled']['left_n']} right_n={comparisons['b_minus_a']['denominators']['pooled']['right_n']}",
            f"- B-C pooled: left_n={comparisons['b_minus_c']['denominators']['pooled']['left_n']} right_n={comparisons['b_minus_c']['denominators']['pooled']['right_n']}",
            "",
            "## Quarantine",
        ]
    )
    if roles["quarantined"]:
        for provider, reason in roles["quarantined"].items():
            exec_lines.append(f"- {provider}: {reason}")
    else:
        exec_lines.append("- none")
    if roles["limitations_by_provider"]:
        exec_lines.extend(["", "## Provider limitations"])
        for provider, limitations in roles["limitations_by_provider"].items():
            joined = ", ".join(limitations)
            exec_lines.append(f"- {provider}: {joined}")

    exec_lines.extend(["", "## Recommendation", promotion["headline"]])
    (reports_dir / "STUDY_EXEC_SUMMARY.md").write_text("\n".join(exec_lines) + "\n", encoding="utf-8")

    methods_lines = [
        "# Study Methods",
        "",
        "- Arms: A (bare), B (Cortex strict), C (instructions-only)",
        f"- Providers in run: {', '.join(provider_list) if provider_list else '(none)'}",
        "- Comparisons are block-scoped: B-A uses ab only; B-C uses bc only.",
        "- Outcome truth fields persisted per run: artifact_pass, enforcement_pass, response_present, composite_pass.",
        "- Statistical method: bootstrap confidence intervals for rate differences.",
    ]
    (reports_dir / "STUDY_METHODS.md").write_text("\n".join(methods_lines) + "\n", encoding="utf-8")

    limitations_lines = [
        "# Study Limitations",
        "",
        "- Pilot-sized task corpus provides directional evidence, not final causal proof.",
        "- Runtime provider availability and quota can increase infra-fail outcomes.",
        "- Providers with unresolved enforcement-surface gaps are quarantined from promotion lanes.",
    ]
    for provider, limitations in roles["limitations_by_provider"].items():
        joined = ", ".join(limitations)
        limitations_lines.append(f"- {provider} has explicit partial-surface limitations: {joined}.")
    (reports_dir / "STUDY_LIMITATIONS.md").write_text("\n".join(limitations_lines) + "\n", encoding="utf-8")

    next_lines = [
        "# Study Next Actions",
        "",
        "1. If promotion gates fail, keep non-promotion headline and fix product/enforcement issues first.",
        "2. Re-run with same task set after fixes to preserve comparability.",
        "3. Keep failure_atlas diagnostics separate from blind-scoring packet quality cases.",
    ]
    (reports_dir / "STUDY_NEXT_ACTIONS.md").write_text("\n".join(next_lines) + "\n", encoding="utf-8")

    return result


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--manifest", default="eval/study/manifest.json")
    parser.add_argument("--providers", default="")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    providers = [token.strip() for token in str(args.providers).split(",") if token.strip()]
    result = analyze(
        Path(args.output_dir).resolve(),
        Path(args.manifest).resolve(),
        providers=providers or None,
    )
    print(json.dumps({"records": result["records"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
