#Unit tests for input validation.

import pytest

from validation import validate_ports, validate_target, validate_timeout


@pytest.mark.parametrize(
    "target",
    [
        "127.0.0.1",
        "192.168.1.10",
        "10.0.0.1",
    ],
)
def test_valid_target(target):
    assert validate_target(target) == target


@pytest.mark.parametrize(
    "target",
    [
        "999.999.999.999",
        "localhost",
        "",
        "192.168.1.0/24",
        "::1",
    ],
)
def test_invalid_target(target):
    with pytest.raises(ValueError, match="Invalid IPv4 address"):
        validate_target(target)


def test_target_with_whitespace():
    assert validate_target(" 127.0.0.1 ") == "127.0.0.1"


def test_valid_ports():
    assert validate_ports("22,80,443") == [22, 80, 443]


def test_duplicate_and_unsorted_ports():
    assert validate_ports("443,22,80,22") == [22, 80, 443]


def test_ports_with_whitespace():
    assert validate_ports("22, 80, 443") == [22, 80, 443]


def test_port_boundaries():
    assert validate_ports("1,65535") == [1, 65535]


@pytest.mark.parametrize(
    "ports",
    [
        "0",
        "70000",
        "-1",
        "22,http",
        "",
        "22,",
    ],
)
def test_invalid_ports(ports):
    with pytest.raises(ValueError):
        validate_ports(ports)


@pytest.mark.parametrize("timeout", [1, 60, 3600])
def test_valid_timeout(timeout):
    assert validate_timeout(timeout) == timeout


@pytest.mark.parametrize("timeout", [0, -1, 3601])
def test_invalid_timeout(timeout):
    with pytest.raises(ValueError, match="Timeout must be"):
        validate_timeout(timeout)
