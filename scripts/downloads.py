"""Keep the existing sitemap archive and public Quarto source downloads."""

import gzip

from pathlib import Path

from doukimd.plugins import (
    GeneratedArtifact,
    PluginContribution,
    PluginInput,
    hookimpl,
)
from doukimd.publishing import generate_sitemap


@hookimpl
def doukimd_contribute(input: PluginInput) -> PluginContribution:
    """Publish only catalog-backed article sources and the matching sitemap."""
    files = []
    for post in input.collections["posts"]:
        if not post.origin or not post.origin.endswith(".qmd"):
            continue
        source = Path(post.origin)
        key = source.relative_to("pages")
        files.append(
            GeneratedArtifact(
                key.as_posix(), (input.root / source).read_bytes()
            )
        )
    sitemap = generate_sitemap(input.config.sitemap, input.catalog)
    if sitemap:
        files.append(
            GeneratedArtifact(
                sitemap.path + ".gz", gzip.compress(sitemap.content, mtime=0)
            )
        )
    return PluginContribution({}, tuple(files))
