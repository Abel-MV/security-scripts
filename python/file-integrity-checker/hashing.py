#File hashing and integrity verification utilities.

import hashlib
import hmac
from pathlib import Path

SUPPORTED_ALGORITHMS = ("sha256", "sha512", "sha1", "md5")
DEFAULT_ALGORITHM = "sha256"


def calculate_hash(
    file_path: Path,
    algorithm: str = DEFAULT_ALGORITHM,
) -> str:
    """Calculate the hash of a file using the selected algorithm."""
    algorithm = algorithm.lower()

    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    with file_path.open("rb") as file:
        return hashlib.file_digest(file, algorithm).hexdigest()


def verify_hash(
    file_path: Path,
    expected_hash: str,
    algorithm: str = DEFAULT_ALGORITHM,
) -> bool:
    """Verify a file against a known hash."""
    current_hash = calculate_hash(file_path, algorithm)

    return hmac.compare_digest(
        current_hash.lower(),
        expected_hash.strip().lower(),
    )