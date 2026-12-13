"""Validate external Markdown links and report actionable failures."""

from __future__ import annotations

import ast
import subprocess
import sys

# Some services block automated checks even when the URL works in a browser.
EXCEPTION_URLS = ("https://www.linkedin.com/",)
SERVER_ERROR_MIN = 500
HTTP_SUCCESS_MIN = 200
HTTP_SUCCESS_MAX = 300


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
    for raw_line in (result.stdout + "\n" + result.stderr).splitlines():
        line = raw_line.strip()
        if not line.startswith("("):
            continue
        try:
            _source, url, status = ast.literal_eval(line)
        except (ValueError, SyntaxError, TypeError):
            if "ClientConnectorDNSError(" in line:
                # Temporary DNS resolution failures are not evidence of a 404.
                print(f"[WW] Inconclusive DNS lookup failure: {line}")
                continue
            failures.append(line)
            continue
        if any(exception in url for exception in EXCEPTION_URLS):
            continue
        if (
            isinstance(status, int)
            and HTTP_SUCCESS_MIN <= status < HTTP_SUCCESS_MAX
        ):
            # Successful responses include 202 Accepted and other 2xx codes.
            continue
        if status in (403, 429) or (
            isinstance(status, int) and status >= SERVER_ERROR_MIN
        ):
            # Remote services may block bots, rate-limit, or fail temporarily.
            print(f"[WW] Inconclusive remote response ({status}): {url}")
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
