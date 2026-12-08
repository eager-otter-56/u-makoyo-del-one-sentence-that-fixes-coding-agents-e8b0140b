import os
import stat

ENTRY = (
    "After every edit, run the full test suite and the failing test from the "
    "bug report, and do not say done until both pass in your output, not just "
    "in your head."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Gate checks, per kit: UTF-8 text, 1-200 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(path, "rb") as f:
        raw = f.read()
    read_back = raw.decode("utf-8")
    assert read_back == ENTRY, "read-back mismatch"
    assert len(raw) == len(ENTRY.encode("utf-8")), "byte length mismatch"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be one sentence"
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
