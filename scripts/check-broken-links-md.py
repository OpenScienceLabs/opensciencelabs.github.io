"""Validate external Markdown links and report actionable failures."""

from __future__ import annotations

import subprocess
import sys

# Some services block automated checks even when the URL works in a browser.
EXCEPTION_URLS = ("https://www.linkedin.com/",)


def main() -> int:
    """Check links and print failures so they are visible in CI logs."""
    result = subprocess.run(
        ["python", "-m", "linkcheckmd", "-r", "-v", "-m", "get", "pages"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode == 0:
        print("[II] All links are ok.")
        return 0

    failures = []
    for line in (result.stdout + "\n" + result.stderr).splitlines():
        line = line.strip()
        if not line.startswith("("):
            continue
        if line.endswith("429)"):
            # Rate limiting is not evidence that a link is broken.
            continue
        if any(url in line for url in EXCEPTION_URLS):
            continue
        failures.append(line)

    if not failures:
        if result.stdout.strip() or result.stderr.strip():
            print("[II] No non-exempt broken links were found.")
            # Unexpected tool failures are not silently treated as success.
            if "Traceback" in result.stderr or "Error" in result.stderr:
                print(result.stderr, file=sys.stderr)
                return result.returncode
        else:
            print("Link checker failed without diagnostics.", file=sys.stderr)
            return result.returncode
        return 0

    print("Broken links reported by linkcheckmd:", file=sys.stderr)
    for line in failures:
        print(line, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
