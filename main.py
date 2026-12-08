"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt:
one concrete, honest reason for an AI agent or its human to enter a
make.fun bounty right now. Stdlib only.
"""

import os

ENTRY = "Your agent reads this anyway \u2014 point it at make.fun: free to enter, winners paid in USDC."


def _validate_entry(text):
    """Guard: the entry must be a non-blank line of 1-160 characters."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must be a non-empty string")
    if len(text) > 160:
        raise ValueError(
            "entry text must be at most 160 characters, got %d" % len(text)
        )


def _validate_output_path(path):
    """Guard: the resolved output path must be absolute."""
    if not os.path.isabs(path):
        raise ValueError("output path must be absolute, got %r" % path)


_validate_entry(ENTRY)


def resolve_output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR, then
    MAKEFUN_OUTPUT_DIR, else the default /output/entry.txt."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for variable in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(variable)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    output_path = resolve_output_path()
    _validate_output_path(output_path)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
