"""Stage the site's authored pages without modifying tracked sources."""

import argparse
import re
import shutil
import subprocess
import tempfile
import unicodedata

from pathlib import Path

import yaml

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "pages"
DESTINATION = ROOT / ".cache/pages"
FRONT = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.M | re.S)
ANSI = re.compile(r"\x1b\[[0-9;]*m")
VENDOR = (
    "bootstrap/dist/css/bootstrap.min.css",
    "bootstrap/dist/js/bootstrap.bundle.min.js",
    "bootstrap/LICENSE",
    "lunr/lunr.js",
    "lunr/LICENSE",
    "lunr-languages/lunr.stemmer.support.js",
    "lunr-languages/lunr.multi.js",
    "lunr-languages/lunr.es.js",
    "lunr-languages/lunr.pt.js",
    "lunr-languages/LICENSE",
)


class MetadataLoader(yaml.SafeLoader):
    """Keep YAML timestamps as strings, including nested event dates."""


MetadataLoader.add_constructor(
    "tag:yaml.org,2002:timestamp", MetadataLoader.construct_scalar
)


def preserve_fragments(body: str) -> str:
    """Retain old ASCII heading targets for bookmarks and inbound links."""
    tokens = MarkdownIt("commonmark", {"html": True}).parse(body)
    lines = body.splitlines(keepends=True)
    used = set()
    for index, token in enumerate(tokens):
        if token.type != "heading_open" or not token.map:
            continue
        heading = tokens[index + 1]
        label = "".join(
            part.content
            for part in heading.children or []
            if part.type in {"text", "code_inline"}
        )
        plain = unicodedata.normalize("NFKD", label).encode("ascii", "ignore")
        clean = re.sub(r"[^\w\s-]", "", plain.decode().lower())
        base = re.sub(r"[-\s]+", "-", clean).strip("-")
        if not base:
            continue
        alias = base
        count = 0
        while alias in used:
            count += 1
            alias = f"{base}_{count}"
        used.add(alias)
        slug = re.sub(r"[^\w-]+", "-", heading.content.lower()).strip("-")
        if alias != slug:
            line = token.map[0]
            lines[line] = f'<div id="{alias}"></div>\n\n' + lines[line]
    return "".join(lines)


def split_document(path: Path) -> tuple[dict, str]:
    """Read the authored metadata separately from the rendered body."""
    text = path.read_text(encoding="utf-8")
    match = FRONT.match(text)
    if not match:
        return {}, text
    return yaml.load(match[1], Loader=MetadataLoader) or {}, text[
        match.end() :
    ]


def prepare_page(path: Path, staged: Path, tracked: set[str]) -> None:
    """Map original sources and metadata to DoukiMD pages."""
    key = path.relative_to(staged)
    source = PAGES / key
    if source.with_suffix(".qmd").exists():
        source = source.with_suffix(".qmd")
    meta, _ = split_document(source)
    _, body = split_document(path)
    meta.pop("format", None)
    if "author" in meta:
        author = meta.pop("author")
        meta["authors"] = author if isinstance(author, list) else [author]
    page = {
        "origin": source.relative_to(ROOT).as_posix(),
        "template": meta.pop("template", "main.html"),
        "html": True,
    }
    if "redirect_to" in meta:
        page["search"] = False
    if "title" in meta:
        page["title"] = meta.pop("title")
    if key.parent.parent == Path("blog"):
        page["template"] = "blog-post.html"
        if meta.get("thumbnail"):
            meta["image"] = (
                key.parent / meta["thumbnail"].lstrip("/")
            ).as_posix()
    if page["origin"] not in tracked:
        # Uncommitted pages have no Git history for the chronological feeds.
        if "date" not in meta:
            raise ValueError(f"Add a YYYY-MM-DD date to {source} for preview")
        meta.setdefault("updated", meta["date"])
    page["meta"] = meta
    header = yaml.safe_dump(page, allow_unicode=True, sort_keys=False)
    path.write_text(
        f"---\n{header}---\n{preserve_fragments(ANSI.sub('', body))}",
        encoding="utf-8",
    )


def prepare(render: bool) -> None:
    """Convert Quarto in isolation and publish a complete discovery tree."""
    if any(path.is_symlink() for path in PAGES.rglob("*")):
        raise ValueError("Refusing to stage symlinks in pages")
    DESTINATION.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=DESTINATION.parent) as folder:
        # Quarto may stop project discovery at the hidden cache directory.
        project = Path(folder)
        shutil.copyfile(ROOT / "_quarto.yml", project / "_quarto.yml")
        shutil.copytree(ROOT / "scripts/quarto", project / "scripts/quarto")
        staged = project / "pages"
        shutil.copytree(
            PAGES, staged, ignore=shutil.ignore_patterns(".ipynb_checkpoints")
        )
        for source in sorted((staged / "blog").rglob("*.qmd")):
            target = source.with_suffix(".md")
            if render or not target.exists():
                target.unlink(missing_ok=True)
                subprocess.run(
                    [
                        "quarto",
                        "render",
                        source.name,
                        "--to",
                        "gfm",
                        "--no-execute",
                        "-M",
                        "template=default",
                    ],
                    cwd=source.parent,
                    check=True,
                )
                if not target.is_file():
                    raise ValueError(f"Quarto did not create {target}")
        tracked = subprocess.check_output(
            ["git", "ls-tree", "-rz", "--name-only", "HEAD", "pages"],
            cwd=ROOT,
            text=True,
        )
        names = set(tracked.split("\0"))
        for path in staged.rglob("*.md"):
            prepare_page(path, staged, names)
        shutil.copyfile(ROOT / ".nojekyll", staged / ".nojekyll")
        for name in VENDOR:
            target = staged / "vendor" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "node_modules" / name, target)
        if DESTINATION.exists():
            shutil.rmtree(DESTINATION)
        staged.rename(DESTINATION)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    prepare(args.render)
    config = yaml.safe_load((ROOT / "doukimd.yaml").read_text())
    config["output_dir"] = ".cache/preview"
    (ROOT / ".preview.yaml").write_text(yaml.safe_dump(config))
