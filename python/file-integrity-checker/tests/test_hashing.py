#Tests for file hashing and integrity verification.

import hashlib

import pytest

from hashing import calculate_hash, verify_hash


@pytest.mark.parametrize(
    "algorithm", ["sha256", "sha512", "sha1", "md5"]
)
def test_calculate_hash(tmp_path, algorithm):
    file_path = tmp_path / "evidence.txt"
    content = b"Digital forensic evidence"
    file_path.write_bytes(content)

    expected = hashlib.new(algorithm, content).hexdigest()

    assert calculate_hash(file_path, algorithm) == expected


def test_verify_correct_hash(tmp_path):
    file_path = tmp_path / "evidence.txt"
    file_path.write_text("Original evidence")

    expected = calculate_hash(file_path)

    assert verify_hash(file_path, expected) is True


def test_verify_modified_file(tmp_path):
    file_path = tmp_path / "evidence.txt"
    file_path.write_text("Original evidence")

    expected = calculate_hash(file_path)

    file_path.write_text("Modified evidence")

    assert verify_hash(file_path, expected) is False


def test_unsupported_algorithm(tmp_path):
    file_path = tmp_path / "evidence.txt"
    file_path.write_text("Test evidence")

    with pytest.raises(ValueError):
        calculate_hash(file_path, "invalid")


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        calculate_hash(tmp_path / "missing.txt")