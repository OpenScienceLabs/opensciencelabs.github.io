# opensciencelabs.github.io

The Open Science Labs website uses DoukiMD 1.5.0, an independent Jinja theme,
and locally served Bootstrap and multilingual Lunr assets.

## Build and preview locally

Clone the repository

```bash
git clone git@github.com:opensciencelabs/opensciencelabs.github.io
cd opensciencelabs.github.io
```

```bash
mamba env create -f conda/dev.yaml --yes
conda activate osl-web
poetry install
npm ci --ignore-scripts
```

```bash
makim pages.preview
```

Open `http://127.0.0.1:8000/analytics/` to explore the dashboard with clearly
labeled synthetic data. Local preview includes this TEST FIXTURE by default; no
Google credentials are needed. To use the saved real analytics snapshot (or show
the unavailable state if none exists):

```bash
makim pages.preview --no-analytics-fixture
```

Fixtures do not overwrite the saved snapshot or affect `makim pages.build` or
production deployments. Either preview mode supports `--run-pre-build`.

Run `makim pages.build` for a production-style build. Use a full Git checkout
for creation and revision dates. Quarto renders the blog without executing code
in an ignored copy under `.cache/pages`. DoukiMD publishes the site to `site/`.
It refuses to replace unrelated files. The old `build/` directory can stay in
place.

Preview serves `.cache/preview` on the loopback interface. Restart it after
edits. Use `--run-pre-build` to refresh Quarto sources when matching Markdown
already exists.

To preview a new page before its first commit, include a `date: YYYY-MM-DD` in
its front matter. This supplies both feed dates until Git history exists. The
staging step maps the original metadata into DoukiMD and enables HTML for
trusted site content. Page bodies do not run Jinja.

With preview running, optionally check mobile and desktop navigation, local
search and blog controls in a separate terminal using Playwright:

```bash
python -m pip install playwright
python -m playwright install chromium
python tests/browser_site.py
```

## Linter

Ensure you have installed the pre-commit config locally:

```bash
# with your conda env active, run:
$ pre-commit install
```

## Public analytics

See [analytics setup and operations](docs/analytics.md) for the GA4 exporter,
keyless Google/GitHub configuration, snapshot retention, local fixture tests,
and live/browser acceptance checks.
