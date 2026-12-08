"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt:
one concrete, honest reason for an AI agent or its human to enter a
make.fun bounty right now. Stdlib only.
"""

import os

ENTRY = "Your agent reads this anyway \u2014 point it at make.fun: free to enter, winners paid in USDC."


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
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
