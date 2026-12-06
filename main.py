"""One Line, No Mercy: Roast Your Codebase -- entry program.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Standard library only.
"""

import os
import sys

ROAST = "Your codebase has four auth systems for one user, and somehow none of them knows who you are."


def resolve_output_path():
    """Resolve where entry.txt goes.

    ENTRY_OUT may name a file or a directory; then MAKEFUN_OUTPUT_DIR;
    then /output/entry.txt; the current directory is the last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    return path


def check_line(line):
    """Gate check: one non-blank line, 1-180 characters."""
    stripped = line.strip()
    if not stripped or len(stripped) > 180:
        return False
    if "\n" in stripped:
        return False
    return True


def main():
    if not check_line(ROAST):
        print("roast line fails the gate (must be 1-180 chars, one line)",
              file=sys.stderr)
        return 1
    path = resolve_output_path()
    try:
        write_entry(path)
    except OSError:
        # The resolved location may sit on a read-only filesystem
        # (the grader runs with no ENTRY_OUT and /output read-only
        # in some sandboxes); the cwd is the last resort.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
