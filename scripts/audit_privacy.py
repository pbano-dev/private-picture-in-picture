#!/usr/bin/env python3
"""Fail closed when the extension's privacy boundary expands."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
MANIFEST_PATH = SRC / "manifest.json"

ALLOWED_PERMISSIONS = {"activeTab", "scripting"}
FORBIDDEN_MANIFEST_KEYS = {
    "host_permissions",
    "optional_host_permissions",
    "optional_permissions",
    "content_scripts",
    "externally_connectable",
    "web_accessible_resources",
    "oauth2",
    "key",
    "update_url",
}
EXPECTED_RUNTIME_JS = {"background.js", "script.js"}
FORBIDDEN_SOURCE_PATTERNS = {
    "fetch": r"\bfetch\s*\(",
    "XMLHttpRequest": r"\bXMLHttpRequest\b",
    "WebSocket": r"\bWebSocket\b",
    "EventSource": r"\bEventSource\b",
    "sendBeacon": r"\bsendBeacon\s*\(",
    "extension storage": r"\bchrome\.storage\b",
    "DOM storage": r"\b(?:localStorage|sessionStorage|indexedDB)\b",
    "cookies": r"\b(?:document\.cookie|chrome\.cookies)\b",
    "dynamic code": r"\b(?:eval|Function)\s*\(",
    "dynamic import": r"\bimport\s*\(",
    "runtime messaging": r"\bchrome\.runtime\.(?:sendMessage|connect)\b",
    "native messaging": r"\bchrome\.runtime\.(?:connectNative|sendNativeMessage)\b",
    "declarative network access": r"\bchrome\.declarativeNetRequest\b",
    "web request access": r"\bchrome\.webRequest\b",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    permissions = set(manifest.get("permissions", []))
    if permissions != ALLOWED_PERMISSIONS:
        fail(
            "permissions must be exactly "
            f"{sorted(ALLOWED_PERMISSIONS)}, got {sorted(permissions)}"
        )

    present_forbidden = sorted(FORBIDDEN_MANIFEST_KEYS.intersection(manifest))
    if present_forbidden:
        fail(f"forbidden manifest keys present: {present_forbidden}")

    if manifest.get("incognito") != "not_allowed":
        fail('manifest must set "incognito": "not_allowed"')

    service_worker = manifest.get("background", {}).get("service_worker")
    if service_worker != "background.js":
        fail("unexpected or missing background service worker")

    runtime_js = {path.name for path in SRC.glob("*.js")}
    if runtime_js != EXPECTED_RUNTIME_JS:
        fail(
            "runtime JavaScript files must be exactly "
            f"{sorted(EXPECTED_RUNTIME_JS)}, got {sorted(runtime_js)}"
        )

    for path in sorted(SRC.glob("*.js")):
        source = path.read_text(encoding="utf-8")
        for label, pattern in FORBIDDEN_SOURCE_PATTERNS.items():
            if re.search(pattern, source):
                fail(f"{label} detected in {path.relative_to(ROOT)}")

    print("PASS: privacy boundary unchanged")
    print("  permissions: activeTab, scripting")
    print("  persistent host access: none")
    print("  persistent content scripts: none")
    print("  network/storage/telemetry APIs: none detected")
    print("  runtime JavaScript: background.js, script.js")


if __name__ == "__main__":
    main()
