#Network Reconnaissance Tool v2.0.

import argparse
import logging
from pathlib import Path

from reporting import ReportError, format_text, parse_results, save_report
from scanner import ScanError, run_scan
from validation import validate_ports, validate_target, validate_timeout

VERSION = "2.0.0"

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    #Configure the command-line interface.

    parser = argparse.ArgumentParser(
        description="Network Reconnaissance Tool",
        epilog="Use only against systems you own or are authorised to scan.",
    )

    parser.add_argument(
        "target",
        help="Target IPv4 address",
    )

    parser.add_argument(
        "-p", "--ports",
        default="22,80,443",
        help="Comma-separated TCP ports (default: 22,80,443)",
    )

    parser.add_argument(
        "-o", "--output",
        help="Output report filename",
    )

    parser.add_argument(
        "-f", "--format",
        choices=["txt", "json", "csv"],
        default="txt",
        help="Report format (default: txt)",
    )

    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=60,
        help="Scan timeout in seconds (default: 60)",
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )

    return parser


def main() -> int:
    #Validate arguments, execute Nmap and generate reports.

    parser = build_parser()
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    try:
        target = validate_target(args.target)
        ports = validate_ports(args.ports)
        timeout = validate_timeout(args.timeout)

    except ValueError as error:
        parser.error(str(error))

    if args.output and (
        Path(args.output).name != args.output
        or args.output in ("", ".", "..")
    ):
        parser.error("Provide a filename without a directory path.")

    try:
        xml_data = run_scan(target, ports, timeout)
        results = parse_results(xml_data)

        print(f"=== Network Reconnaissance Tool v{VERSION} ===")
        print()
        print(format_text(results), end="")

        if args.output:
            reports_dir = Path(__file__).resolve().parent / "reports"

            output_file = save_report(
                results,
                args.output,
                args.format,
                reports_dir,
            )

            print(f"Report saved to: {output_file}")

    except (ScanError, ReportError) as error:
        logger.error("%s", error)
        return 1

    except KeyboardInterrupt:
        logger.warning("Scan interrupted by user.")
        return 130

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

