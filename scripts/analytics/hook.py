"""Render the page and JSON from one validated snapshot; never call Google."""

import os

from pathlib import Path

from doukimd.plugins import (
    GeneratedArtifact,
    PluginContribution,
    PluginInput,
    hookimpl,
)

from scripts.analytics.presentation import dashboard
from scripts.analytics.report import (
    SNAPSHOT,
    is_stale,
    read_snapshot,
    serialize_snapshot,
)


@hookimpl
def doukimd_contribute(input: PluginInput) -> PluginContribution:
    """Load aggregates with a guarded opt-in for local fixture previews."""
    fixture = os.environ.get("ANALYTICS_PREVIEW_FIXTURE")
    if fixture and (os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS")):
        raise ValueError("Analytics fixture previews are forbidden in CI")
    if fixture and input.config.output_dir != ".cache/preview":
        raise ValueError("Fixtures require the local preview output directory")
    report = read_snapshot(
        Path(fixture) if fixture else SNAPSHOT, allow_fixture=bool(fixture)
    )
    if fixture and report["data_kind"] != "fixture":
        raise ValueError("Preview input must be explicitly labeled fixture")
    return PluginContribution(
        context={
            "report": report,
            "stale": is_stale(report),
            "view": dashboard(report),
        },
        artifacts=(
            GeneratedArtifact(
                "analytics/data.json",
                serialize_snapshot(report, allow_fixture=bool(fixture)),
            ),
        ),
    )
