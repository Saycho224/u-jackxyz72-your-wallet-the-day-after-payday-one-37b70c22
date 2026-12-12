#!/usr/bin/env python3
"""Write the one-line entry for the wallet-after-payday bounty."""

import hashlib
from pathlib import Path

ENTRY = (
    "Yesterday I held a whole salary; today I hold a Rp180.000 "
    "'groceries' receipt that was mostly Indomie, kopi sachet, "
    "and one durian he called an investment."
)


def output_path():
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        # Probe writability without truncating a previous good run.
        probe = primary.parent / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path.cwd() / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> int:
    """Write the entry, verify its length, and report path + digest."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-200 chars")
    target = output_path()
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(ENTRY)} chars, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
