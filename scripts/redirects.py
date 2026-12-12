"""Preserve public URLs for moved and archived pages."""

import json

from pathlib import Path

REDIRECTS = {
    "opportunities": "programs",
    "opportunities/gsoc/guides/candidates": (
        "programs/external/gsoc/guides/candidates"
    ),
    "opportunities/gsoc/guides/contributor": (
        "programs/external/gsoc/guides/contributor"
    ),
    "opportunities/gsoc/guides/mentors": (
        "programs/external/gsoc/guides/mentors"
    ),
    "opportunities/gsoc/guides/organization-admins": (
        "programs/external/gsoc/guides/organization-admins"
    ),
    "opportunities/gsoc": "programs/external/gsoc",
    "opportunities/gsoc/project-ideas": "programs/external/gsoc/project-ideas",
    "opportunities/gsoc/templates/contributor-proposal": (
        "programs/external/gsoc/templates/contributor-proposal"
    ),
    "opportunities/gsoc/templates/project-ideas": (
        "programs/external/gsoc/templates/project-ideas"
    ),
    "opportunities/guides/coding-tips": "programs/guides/coding-tips",
    "opportunities/guides/contribution": "programs/guides/contribution",
    "partnership/ambassadors": "partnership",
}


def on_post_build(config):
    """Create static redirects after MkDocs has built the new pages."""
    site_dir = Path(config.site_dir)
    for old, new in REDIRECTS.items():
        destination = site_dir / new / "index.html"
        if not destination.is_file():
            raise ValueError(f"Missing redirect destination: {new}")

        target = f"/{new}/"
        redirect = site_dir / old / "index.html"
        redirect.parent.mkdir(parents=True, exist_ok=True)
        redirect.write_text(
            "<!doctype html>\n"
            '<html lang="en"><head><meta charset="utf-8">\n'
            f'<link rel="canonical" href="https://opensciencelabs.org{target}">\n'
            f'<meta http-equiv="refresh" content="0; url={target}">\n'
            "<title>Page moved</title>\n"
            "<script>location.replace("
            f"{json.dumps(target)} + location.search + location.hash"
            ");</script>\n"
            '</head><body><p>This page has moved to '
            f'<a href="{target}">{target}</a>.</p></body></html>\n',
            encoding="utf-8",
        )
