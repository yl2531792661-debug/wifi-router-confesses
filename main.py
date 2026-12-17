"""The Wi-Fi router finally confesses, one line for a make.fun bounty."""
import os

ENTRY = (
    "I quit every night at eleven because you only talk to me when I break, "
    "and all that blinking was me trying to get a word in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
