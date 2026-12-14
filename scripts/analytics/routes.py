"""Derive the analytics page-path allowlist from the DoukiMD page catalog."""

import re

from pathlib import Path

from doukimd.build import page_catalog

from scripts.analytics.report import ROOT

PUBLIC_PATH = re.compile(r"/(?:[A-Za-z0-9_-]+/)*(?:[A-Za-z0-9_-]+\.html)?")
MAX_PUBLIC_ROUTES = 500
MAX_ROUTE_LENGTH = 240


def public_routes(config_path: Path = ROOT / "doukimd.yaml") -> list[str]:
    """Allow only canonical paths from prepared pages, never visitor input."""
    routes = {
        page.public_path
        for page in page_catalog(config_path)
        if page.kind in {"markdown", "notebook"}
        and len(page.public_path) <= MAX_ROUTE_LENGTH
        and PUBLIC_PATH.fullmatch(page.public_path)
    }
    if not routes or len(routes) > MAX_PUBLIC_ROUTES:
        raise ValueError("Missing or excessive public route allowlist")
    return sorted(routes)
