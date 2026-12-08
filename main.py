"""One line of advice for someone starting over.

Writes the line to /output/entry.txt and checks it against its pinned
hash and byte count first, so a changed line fails loudly here instead
of reaching the judge silently.
"""

import hashlib
import os

LINE = "Fix one small thing you can see from where you sit; momentum begins within arm's reach."
EXPECTED_SHA256 = "b4e5b3540739fc167e81259e44dcbc68b961971361f2d5f23dd3d63d5cbc7aa6"
EXPECTED_BYTES = 87


def main():
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"byte count changed: {len(data)} != {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sha256 changed: line no longer matches its pin")
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise SystemExit("line fails the 1-120 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("read-back mismatch: /output/entry.txt differs from the pinned line")
    print(f"wrote /output/entry.txt ({len(data)} bytes, {len(LINE)} chars)")


if __name__ == "__main__":
    main()
