"""Optional independent correctness review before completion."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
import subprocess


@dataclass(frozen=True)
class ReviewVerdict:
    """Structured outcome from an independent correctness review."""

    approved: bool
    decision: str
    findings: list[str] = field(default_factory=list)


def parse_review_decision(output: str) -> ReviewVerdict:
    """Parse an explicit approve/request-changes decision from reviewer output."""
    text = output.strip()
    if not text:
        return ReviewVerdict(approved=False, decision="invalid", findings=["Empty reviewer output."])

    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        lowered = text.lower()
        if "request-changes" in lowered or "request_changes" in lowered:
            return ReviewVerdict(approved=False, decision="request-changes", findings=[text])
        if "approve" in lowered:
            return ReviewVerdict(approved=True, decision="approve")
        return ReviewVerdict(approved=False, decision="invalid", findings=["Missing explicit review decision."])

    decision = str(payload.get("decision", "")).strip().lower()
    raw_findings = payload.get("findings", [])
    findings = [str(item) for item in raw_findings] if isinstance(raw_findings, list) else [str(raw_findings)]
    if decision == "approve":
        return ReviewVerdict(approved=True, decision="approve", findings=findings)
    if decision in {"request-changes", "request_changes"}:
        return ReviewVerdict(approved=False, decision="request-changes", findings=findings)
    return ReviewVerdict(approved=False, decision="invalid", findings=findings or ["Invalid review decision."])


def run_independent_review(command: list[str], cwd: Path, gate_passed: bool) -> ReviewVerdict:
    """Run an independent reviewer session; deterministic gate failures cannot be overridden."""
    if not gate_passed:
        return ReviewVerdict(
            approved=False,
            decision="blocked",
            findings=["Deterministic gate failed; reviewer approval cannot override failed checks."],
        )

    try:
        proc = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)
    except OSError as exc:
        return ReviewVerdict(approved=False, decision="error", findings=[str(exc)])

    if proc.returncode != 0:
        detail = proc.stderr.strip() or proc.stdout.strip() or f"Reviewer exited with code {proc.returncode}."
        return ReviewVerdict(approved=False, decision="error", findings=[detail])

    return parse_review_decision(proc.stdout)
