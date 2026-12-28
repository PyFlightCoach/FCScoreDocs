"""List or clear the coming-soon flags (hooks/coming_soon.py).

    uv run python scripts/coming_soon.py list          # every flagged page, with the flagged lines
    uv run python scripts/coming_soon.py list --check  # the same, and exit 1 if there are any
    uv run python scripts/coming_soon.py clear         # remove them all, at a release

Clear on `dev` when the client's dev release goes to main, commit, then merge `dev` into `main`.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))

from coming_soon import STATUS_LINE, TOKEN, clear, is_flagged  # noqa: E402


def flagged_pages(docs: Path):
    for path in sorted(docs.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if is_flagged(text):
            yield path, text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["list", "clear"])
    parser.add_argument("--check", action="store_true", help="with list: exit 1 if anything is flagged")
    parser.add_argument("--docs", type=Path, default=ROOT / "docs")
    args = parser.parse_args()

    pages = list(flagged_pages(args.docs))
    for path, text in pages:
        rel = path.relative_to(args.docs)
        if args.action == "clear":
            path.write_text(clear(text), encoding="utf-8")
            print(f"cleared {rel}")
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if TOKEN in line or STATUS_LINE.match(line + "\n"):
                print(f"{rel}:{n}: {line.strip()[:100]}")
    if args.action == "list":
        print(f"{len(pages)} flagged page(s)")
    return 1 if args.check and pages else 0


if __name__ == "__main__":
    sys.exit(main())
