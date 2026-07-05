from __future__ import annotations

import argparse
import sys
from typing import Sequence

from .checker import NoUtilsFilenameChecker


def _build_parser() -> argparse.ArgumentParser:
    """Build and return the command-line parser for the noutils hook."""
    parser = argparse.ArgumentParser(
        prog="noutils",
        description="Prevent generic utility filenames in Python projects.",
    )
    parser.add_argument(
        "--ban",
        action="append",
        default=[],
        help=(
            "Set banned keyword(s). Supports repeated flags or comma-separated values, "
            "for example '--ban util --ban helper,common'. If omitted, defaults to util,helper."
        ),
    )
    parser.add_argument(
        "--exception",
        action="append",
        default=[],
        help=(
            "Define temporary exception files. Supports repeated flags "
            "or comma-separated values, and accepts either a basename or full relative path."
        ),
    )
    parser.add_argument(
        "--extensions",
        action="append",
        default=[],
        help=(
            "Set file extension(s) to check. Supports repeated flags or comma-separated values, "
            "for example '--extensions py --extensions ts,tsx'. If omitted, defaults to py."
        ),
    )
    parser.add_argument(
        "filenames",
        nargs="*",
        help="File paths passed by pre-commit.",
    )
    return parser


def _parse_csv_flags(raw_values: list[str]) -> set[str]:
    """Parse repeated/comma-separated flag values into a deduplicated set."""
    values: set[str] = set()
    for raw_value in raw_values:
        for part in raw_value.split(","):
            value = part.strip()
            if value:
                values.add(value)
    return values


def main(argv: Sequence[str] | None = None) -> int:
    """Run noutils against the provided filenames and return an exit code."""
    parser = _build_parser()
    parsed_argv = list(argv) if argv is not None else sys.argv[1:]

    if not parsed_argv:
        parser.print_help()
        return 0

    args = parser.parse_args(parsed_argv)
    default_keywords = NoUtilsFilenameChecker.DEFAULT_BANNED_KEYWORDS
    configured_keywords = {value.lower() for value in _parse_csv_flags(args.ban)}
    exception_paths = _parse_csv_flags(args.exception)
    configured_extensions = _parse_csv_flags(args.extensions)

    selected_keywords = (
        configured_keywords if configured_keywords else set(default_keywords)
    )

    checker = NoUtilsFilenameChecker(
        banned_keywords=selected_keywords,
        exception_paths=exception_paths,
        file_extensions=configured_extensions if configured_extensions else None,
    )
    violations = checker.find_violations(args.filenames)

    if not violations:
        return 0

    print(
        "noutils blocked commit: rename broad utility-style files to specific module names "
        f"(active banned keywords: {', '.join(sorted(selected_keywords))})."
    )
    if exception_paths:
        print(f"temporary exceptions active: {len(exception_paths)}")
    for violation in violations:
        print(
            f"- {violation.path}: {violation.reason}. "
            "Rename to a domain-specific module name (for example image_processing.py, "
            "billing_rates.py, torch_inference.py). If this is intentional for now, add it to "
            "the hook exception list (--exception)."
        )

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
