#Input validation for the Network Reconnaissance Tool.

import ipaddress


def validate_target(target: str) -> str:
    """Validate and return an IPv4 address."""
    try:
        return str(ipaddress.IPv4Address(target.strip()))
    except ipaddress.AddressValueError as error:
        raise ValueError("Invalid IPv4 address.") from error


def validate_ports(ports: str) -> list[int]:
    """Validate and return a list of unique TCP ports."""
    try:
        port_list = [int(port.strip()) for port in ports.split(",")]
    except ValueError as error:
        raise ValueError("Ports must be comma-separated integers.") from error

    if not port_list or any(port < 1 or port > 65535 for port in port_list):
        raise ValueError("Ports must be between 1 and 65535.")

    return sorted(set(port_list))


def validate_timeout(timeout: int) -> int:
    #Validate the scan timeout in seconds.
    if not 1 <= timeout <= 3600:
        raise ValueError("Timeout must be between 1 and 3600 seconds.")

    return timeout
