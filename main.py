"""Entry for Friday 5 PM Hotfix: the sharpest one-line commit message."""

from __future__ import annotations

import os
from pathlib import Path

COMMIT_MESSAGE = "hotfix(checkout): revert 4:55 PM cleanup causing 500s; retry Monday"

MAX_CHARS = 100


def validate_commit_line(message: str) -> str:
    """Ensure the commit message satisfies the competition gate constraints."""
    if not message or not message.strip():
        raise ValueError("Commit message must not be empty or whitespace only.")
    if "\n" in message or "\r" in message:
        raise ValueError("Commit message must be a single line.")
    if len(message) > MAX_CHARS:
        raise ValueError(f"Commit message exceeds {MAX_CHARS} characters: {len(message)}.")
    return message


def write_entry(output_dir: Path, message: str) -> Path:
    """Write the validated commit message to <output_dir>/entry.txt with 0644 permissions."""
    clean_message = validate_commit_line(message)
    created_dir = not output_dir.exists()
    output_dir.mkdir(parents=True, exist_ok=True)
    if created_dir:
        os.chmod(output_dir, 0o755)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(clean_message.encode("utf-8"))
    os.chmod(entry_path, 0o644)
    return entry_path


def main() -> None:
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, COMMIT_MESSAGE)


if __name__ == "__main__":
    main()
