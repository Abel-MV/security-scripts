
import csv
import json
import logging
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

logger = logging.getLogger(__name__)


class ReportError(Exception):
    pass


# Expand port numbers and ranges from Nmap XML
def expand_ports(port_spec: str) -> list[int]:
    ports = set()

    for item in port_spec.split(","):
        item = item.strip()

        if not item:
            continue

        if "-" in item:
            start, end = map(int, item.split("-", 1))

            if not 1 <= start <= end <= 65535:
                raise ReportError("Invalid grouped port range.")

            ports.update(range(start, end + 1))

        else:
            port = int(item)

            if not 1 <= port <= 65535:
                raise ReportError("Invalid grouped port number.")

            ports.add(port)

    return sorted(ports)


# Extract individual and grouped port results
def parse_results(xml_data: str) -> list[dict]:
    try:
        root = ET.fromstring(xml_data)
    except ET.ParseError as error:
        raise ReportError("Invalid Nmap XML output.") from error

    results = []

    for host in root.findall("host"):
        address = host.find("address[@addrtype='ipv4']")

        if address is None:
            continue

        target = address.get("addr", "")
        host_results = []

        for port in host.findall("ports/port"):
            state = port.find("state")
            service = port.find("service")

            host_results.append({
                "target": target,
                "port": int(port.get("portid", "0")),
                "protocol": port.get("protocol", ""),
                "state": state.get("state", "") if state is not None else "",
                "reason": state.get("reason", "") if state is not None else "",
                "service": service.get("name", "") if service is not None else "",
                "product": service.get("product", "") if service is not None else "",
                "version": service.get("version", "") if service is not None else "",
            })

        for group in host.findall("ports/extraports"):
            group_state = group.get("state", "")
            recovered = set()

            for reason in group.findall("extrareasons"):
                protocol = reason.get("proto", "")
                port_spec = reason.get("ports", "")

                if not port_spec or not protocol:
                    continue

                try:
                    grouped_ports = expand_ports(port_spec)
                except ValueError as error:
                    raise ReportError("Invalid grouped port data.") from error

                for port_number in grouped_ports:
                    key = (protocol, port_number)

                    if key in recovered:
                        continue

                    recovered.add(key)

                    host_results.append({
                        "target": target,
                        "port": port_number,
                        "protocol": protocol,
                        "state": group_state,
                        "reason": reason.get("reason", ""),
                        "service": "",
                        "product": "",
                        "version": "",
                    })

            expected = int(group.get("count", "0"))

            if len(recovered) != expected:
                raise ReportError(
                    "Grouped port details are incomplete. "
                    "Unable to generate an accurate report."
                )

        results.extend(host_results)

    return sorted(
        results,
        key=lambda result: (
            result["target"],
            result["protocol"],
            result["port"],
        ),
    )


# Generate a compact text report
def format_text(results: list[dict]) -> str:
    lines = ["=== Network Reconnaissance Report ===", ""]

    if not results:
        lines.append("No individual port results returned.")
        return "\n".join(lines) + "\n"

    targets = sorted({result["target"] for result in results})

    lines.extend([
        f"Target: {', '.join(targets)}",
        f"Reported ports: {len(results)}",
        "",
    ])

    headers = ("PORT", "STATE", "SERVICE", "REASON", "VERSION")

    rows = [
        (
            f"{result['port']}/{result['protocol']}",
            result["state"],
            result["service"] or "-",
            result["reason"] or "-",
            " ".join(
                value for value in (
                    result["product"],
                    result["version"],
                ) if value
            ) or "-",
        )
        for result in results
    ]

    widths = [
        max(len(value) for value in column)
        for column in zip(headers, *rows, strict=True)
    ]

    def format_row(row: tuple) -> str:
        return "  ".join(
            value.ljust(width)
            for value, width in zip(row, widths, strict=True)
        ).rstrip()

    lines.append(format_row(headers))
    lines.append("-" * (sum(widths) + 2 * (len(headers) - 1)))

    for row in rows:
        lines.append(format_row(row))

    counts = Counter(result["state"] for result in results)

    lines.extend([
        "",
        "=== Reported Port Summary ===",
        f"Open:      {counts.pop('open', 0)}",
        f"Closed:    {counts.pop('closed', 0)}",
        f"Filtered:  {counts.pop('filtered', 0)}",
    ])

    for state, count in sorted(counts.items()):
        lines.append(f"{state.capitalize()}: {count}")

    return "\n".join(lines) + "\n"


# Export reports without overwriting existing files
def save_report(
    results: list[dict],
    filename: str,
    report_format: str,
    reports_dir: Path,
) -> Path:
    report_format = report_format.lower()

    if report_format not in ("txt", "json", "csv"):
        raise ReportError("Unsupported report format.")

    if Path(filename).name != filename or filename in ("", ".", ".."):
        raise ReportError("Provide a filename without a directory path.")

    extension = f".{report_format}"

    if not filename.endswith(extension):
        filename += extension

    output_file = reports_dir / filename

    try:
        reports_dir.mkdir(parents=True, exist_ok=True)

        with output_file.open("x", encoding="utf-8", newline="") as file:

            if report_format == "txt":
                file.write(format_text(results))

            elif report_format == "json":
                json.dump(results, file, indent=4)

            elif report_format == "csv":
                fields = [
                    "target",
                    "port",
                    "protocol",
                    "state",
                    "reason",
                    "service",
                    "product",
                    "version",
                ]

                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(results)

    except FileExistsError as error:
        raise ReportError("Report already exists.") from error

    except OSError as error:
        raise ReportError(f"Unable to save report: {error}") from error

    logger.info("Report saved to %s", output_file)

    return output_file

