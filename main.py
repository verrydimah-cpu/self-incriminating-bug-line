"""Self-incriminating bug-report subject line.

Tournament note: 20 distinct candidates were generated and run through a
pairwise tournament judged on self-incrimination clarity, specificity, and
punchline speed. The triple-Delete line beat the empty-backup line in the
final for its familiar confirmation-dialog escalation in one breath, then
was revised twice: first to raise the stakes with a specific file, then to
add a deadpan demand that exposes the reporter's blind spot.
"""

import os

ENTRY = "[Bug] App deleted my only thesis copy after I clicked Delete, confirmed Delete, then typed DELETE to be sure — please restore it, I followed every prompt exactly"


def main() -> None:
    assert isinstance(ENTRY, str) and ENTRY.strip(), "ENTRY must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert len(ENTRY) <= 200, f"ENTRY is {len(ENTRY)} chars, over the 200 limit"

    out_path = os.environ.get("ENTRY_TXT_PATH") or "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
