
import csv
import json

import pytest

from reporting import ReportError, format_text, parse_results, save_report

# Sample Nmap XML output
SAMPLE_XML = """
<nmaprun>
    <host>
        <address addr="127.0.0.1" addrtype="ipv4"/>
        <ports>
            <port protocol="tcp" portid="22">
                <state state="closed" reason="conn-refused"/>
                <service name="ssh"/>
            </port>
            <port protocol="tcp" portid="8080">
                <state state="open" reason="syn-ack"/>
                <service name="http"
                         product="SimpleHTTPServer"
                         version="0.6"/>
            </port>
        </ports>
    </host>
</nmaprun>
"""


@pytest.fixture
def results():
    return parse_results(SAMPLE_XML)


# XML processing tests
def test_parse_results(results):
    assert len(results) == 2
    assert results[0]["target"] == "127.0.0.1"
    assert results[0]["port"] == 22
    assert results[0]["state"] == "closed"
    assert results[1]["port"] == 8080
    assert results[1]["state"] == "open"
    assert results[1]["service"] == "http"
    assert results[1]["product"] == "SimpleHTTPServer"
    assert results[1]["version"] == "0.6"


def test_invalid_xml():
    with pytest.raises(ReportError, match="Invalid Nmap XML"):
        parse_results("<invalid>")


def test_empty_xml():
    assert parse_results("<nmaprun/>") == []


def test_host_without_ipv4():
    xml = """
    <nmaprun>
        <host>
            <address addr="::1" addrtype="ipv6"/>
        </host>
    </nmaprun>
    """
    assert parse_results(xml) == []


def test_missing_service():
    xml = """
    <nmaprun>
        <host>
            <address addr="127.0.0.1" addrtype="ipv4"/>
            <ports>
                <port protocol="tcp" portid="80">
                    <state state="closed"/>
                </port>
            </ports>
        </host>
    </nmaprun>
    """
    result = parse_results(xml)[0]

    assert result["service"] == ""
    assert result["product"] == ""
    assert result["version"] == ""


# Report formatting tests
def test_format_text(results):
    report = format_text(results)

    assert "Network Reconnaissance Report" in report
    assert "127.0.0.1" in report
    assert "22/tcp" in report
    assert "8080/tcp" in report
    assert "SimpleHTTPServer 0.6" in report
    assert "Reported Port Summary" in report
    assert "Open:      1" in report
    assert "Closed:    1" in report


def test_format_empty_results():
    assert "No individual port results returned." in format_text([])


def test_additional_port_state(results):
    results[0]["state"] = "open|filtered"

    report = format_text(results)

    assert "Open|filtered: 1" in report


# Report export tests
def test_txt_export(results, tmp_path):
    output = save_report(results, "scan", "txt", tmp_path)

    assert output.name == "scan.txt"
    assert output.read_text(encoding="utf-8") == format_text(results)


def test_json_export(results, tmp_path):
    output = save_report(results, "scan", "json", tmp_path)

    assert output.name == "scan.json"

    data = json.loads(output.read_text(encoding="utf-8"))

    assert data == results


def test_csv_export(results, tmp_path):
    output = save_report(results, "scan", "csv", tmp_path)

    assert output.name == "scan.csv"

    with output.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[1]["port"] == "8080"
    assert rows[1]["state"] == "open"
    assert rows[1]["product"] == "SimpleHTTPServer"


def test_existing_extension(results, tmp_path):
    output = save_report(results, "scan.json", "json", tmp_path)

    assert output.name == "scan.json"


# File protection and error handling tests
def test_overwrite_protection(results, tmp_path):
    output = save_report(results, "scan", "txt", tmp_path)
    original = output.read_bytes()

    with pytest.raises(ReportError, match="Report already exists"):
        save_report([], "scan", "txt", tmp_path)

    assert output.read_bytes() == original


def test_unsupported_format(results, tmp_path):
    with pytest.raises(ReportError, match="Unsupported report format"):
        save_report(results, "scan", "pdf", tmp_path)


@pytest.mark.parametrize(
    "filename",
    ["../scan", "/tmp/scan", "", ".", ".."],
)
def test_invalid_filename(results, tmp_path, filename):
    with pytest.raises(ReportError, match="Provide a filename"):
        save_report(results, filename, "txt", tmp_path)


def test_report_filesystem_error(results, tmp_path):
    invalid_directory = tmp_path / "invalid"
    invalid_directory.write_text("test", encoding="utf-8")

    with pytest.raises(ReportError, match="Unable to save report"):
        save_report(results, "scan", "txt", invalid_directory / "reports")

# Grouped port processing tests
def test_grouped_ports():
    xml = """
    <nmaprun>
        <host>
            <address addr="127.0.0.1" addrtype="ipv4"/>
            <ports>
                <extraports state="closed" count="5">
                    <extrareasons reason="conn-refused"
                                  count="5"
                                  proto="tcp"
                                  ports="1-3,5,7"/>
                </extraports>
            </ports>
        </host>
    </nmaprun>
    """

    results = parse_results(xml)

    assert len(results) == 5
    assert [result["port"] for result in results] == [1, 2, 3, 5, 7]
    assert all(result["state"] == "closed" for result in results)
    assert all(result["protocol"] == "tcp" for result in results)
    assert all(result["reason"] == "conn-refused" for result in results)
    assert all(result["service"] == "" for result in results)


@pytest.mark.parametrize(
    ("ports", "message"),
    [
        ("0-5", "Invalid grouped port range"),
        ("5-1", "Invalid grouped port range"),
        ("1-65536", "Invalid grouped port range"),
        ("70000", "Invalid grouped port number"),
        ("http", "Invalid grouped port data"),
    ],
)
def test_invalid_grouped_ports(ports, message):
    xml = f"""
    <nmaprun>
        <host>
            <address addr="127.0.0.1" addrtype="ipv4"/>
            <ports>
                <extraports state="closed" count="1">
                    <extrareasons reason="conn-refused"
                                  proto="tcp"
                                  ports="{ports}"/>
                </extraports>
            </ports>
        </host>
    </nmaprun>
    """

    with pytest.raises(ReportError, match=message):
        parse_results(xml)


def test_duplicate_grouped_ports():
    xml = """
    <nmaprun>
        <host>
            <address addr="127.0.0.1" addrtype="ipv4"/>
            <ports>
                <extraports state="closed" count="3">
                    <extrareasons reason="conn-refused"
                                  proto="tcp"
                                  ports="1-3"/>
                    <extrareasons reason="conn-refused"
                                  proto="tcp"
                                  ports="2-3"/>
                </extraports>
            </ports>
        </host>
    </nmaprun>
    """

    assert len(parse_results(xml)) == 3


def test_incomplete_grouped_ports():
    xml = """
    <nmaprun>
        <host>
            <address addr="127.0.0.1" addrtype="ipv4"/>
            <ports>
                <extraports state="closed" count="10">
                    <extrareasons reason="conn-refused"
                                  count="10"/>
                </extraports>
            </ports>
        </host>
    </nmaprun>
    """

    with pytest.raises(ReportError, match="Grouped port details are incomplete"):
        parse_results(xml)


def test_empty_grouped_port_items():
    from reporting import expand_ports

    assert expand_ports("1,,2,") == [1, 2]
