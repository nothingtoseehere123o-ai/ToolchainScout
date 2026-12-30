"""Command-line interface."""
from __future__ import annotations

import argparse
import json
import sys

from toolchain_scout import __version__
from toolchain_scout.checks import check_tools
from toolchain_scout.engine import scan_project


def _print_doctor() -> int:
    checks = check_tools()
    print("Toolchain Scout — developer environment")
    print("=" * 42)
    for item in checks:
        status = "FOUND" if item.available else "MISSING"
        version = f" — {item.version}" if item.version else ""
        print(f"{status:7} {item.name}{version}")
    found = sum(item.available for item in checks)
    print(f"\nDetected {found}/{len(checks)} tools on PATH.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="toolchain-scout", description="Read-only developer diagnostics")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="check common developer tools")
    scan = sub.add_parser("scan", help="inspect project markers and prerequisite tools")
    scan.add_argument("path", nargs="?", default=".")
    scan.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    if args.command == "doctor":
        return _print_doctor()

    try:
        result = scan_project(args.path)
    except (OSError, ValueError) as exc:
        print(f"toolchain-scout: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0

    print(f"Toolchain Scout scan: {result['path']}")
    print(f"Detected ecosystems: {', '.join(result['ecosystems']) or 'none'}")
    print(f"Project markers: {', '.join(m['file'] for m in result['markers']) or 'none'}")
    print(f"Required tools: {', '.join(result['required_tools']) or 'none inferred'}")
    if result["status"] == "no-supported-project-markers":
        print("Status: no supported project markers found")
    elif result["missing_tools"]:
        print(f"Missing tools: {', '.join(result['missing_tools'])}")
        print("Status: needs attention")
    else:
        print("Status: ready for review (not a build or test result)")
    print("\nNo project files were changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
