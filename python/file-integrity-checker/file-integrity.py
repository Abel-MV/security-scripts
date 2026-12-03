#!/usr/bin/env python3
"""File Integrity Checker v2.0."""

import argparse
import logging
from pathlib import Path

from baseline import compare_baseline, create_baseline
from hashing import (
    DEFAULT_ALGORITHM,
    SUPPORTED_ALGORITHMS,
    calculate_hash,
    verify_hash,
)
from reporting import export_csv, export_json

VERSION = "2.0.0"

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Configure the command-line interface."""
    parser = argparse.ArgumentParser(
        description="File Integrity Checker - Hashing and integrity monitoring"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed logging",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    hash_parser = subparsers.add_parser(
        "hash", help="Calculate or verify a file hash"
    )
    hash_parser.add_argument("file", type=Path)
    hash_parser.add_argument(
        "--algorithm",
        choices=SUPPORTED_ALGORITHMS,
        default=DEFAULT_ALGORITHM,
    )
    hash_parser.add_argument(
        "--verify",
        help="Expected hash for comparison",
    )

    baseline_parser = subparsers.add_parser(
        "baseline", help="Create a directory integrity baseline"
    )
    baseline_parser.add_argument("directory", type=Path)
    baseline_parser.add_argument(
        "--output", type=Path, required=True
    )
    baseline_parser.add_argument(
        "--algorithm",
        choices=SUPPORTED_ALGORITHMS,
        default=DEFAULT_ALGORITHM,
    )

    verify_parser = subparsers.add_parser(
        "verify", help="Compare a directory against a baseline"
    )
    verify_parser.add_argument("directory", type=Path)
    verify_parser.add_argument(
        "--baseline", type=Path, required=True
    )
    verify_parser.add_argument("--json", type=Path)
    verify_parser.add_argument("--csv", type=Path)

    return parser


def main() -> int:
    """Execute the selected integrity operation."""
    parser = build_parser()
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    print(f"=== File Integrity Checker v{VERSION} ===")

    try:
        if args.command == "hash":
            logger.info("Analysing file: %s", args.file)

            current_hash = calculate_hash(
                args.file, args.algorithm
            )

            print(f"File: {args.file}")
            print(f"Algorithm: {args.algorithm.upper()}")
            print(f"Hash: {current_hash}")

            if args.verify is not None:
                if verify_hash(
                    args.file, args.verify, args.algorithm
                ):
                    print("Integrity: PASS - Hash matches")
                    return 0

                print("Integrity: FAIL - Hash mismatch")
                return 1

        elif args.command == "baseline":
            logger.info("Scanning directory: %s", args.directory)

            baseline = create_baseline(
                args.directory,
                args.output,
                args.algorithm,
            )

            print(f"Directory: {args.directory}")
            print(f"Algorithm: {args.algorithm.upper()}")
            print(f"Files recorded: {len(baseline['files'])}")
            print(f"Baseline saved: {args.output}")

        elif args.command == "verify":
            logger.info("Comparing directory against baseline")

            results = compare_baseline(
                args.directory,
                args.baseline,
            )

            print("\nIntegrity verification results")
            print("-" * 40)

            for status, files in results.items():
                print(f"\n{status.upper()} ({len(files)})")

                for file_path in files:
                    print(f"  {file_path}")

            if args.json:
                export_json(results, args.json)
                print(f"\nJSON report: {args.json}")

            if args.csv:
                export_csv(results, args.csv)
                print(f"CSV report: {args.csv}")

            if any(
                results[status]
                for status in ("new", "deleted", "modified")
            ):
                print("\nIntegrity: FAIL - Changes detected")
                return 1

            print("\nIntegrity: PASS - No changes detected")

        return 0

    except (OSError, ValueError, KeyError, TypeError) as error:
        logger.error("%s", error)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())