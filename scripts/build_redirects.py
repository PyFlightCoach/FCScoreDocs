"""Turn a built site into the redirects that replace it at its old address.

The docs moved from GitHub Pages to the FCScore server. Installed copies of the app, older
clients, posts and bookmarks still point at the old address, so each page there forwards to
the same page (and #anchor) under the new one. help/*.md stay as files: clients fetch them as
raw Markdown, which cannot redirect.

    uv run python scripts/build_redirects.py site/ redirects/ https://flightcoach.org/documentation/

The Pages workflow runs it when the repository variable DOCS_MOVED_TO is set.
"""

import argparse
import html
import json
from pathlib import Path
import shutil
from urllib.parse import quote, urlsplit

STUB = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The documentation has moved</title>
<link rel="canonical" href="{href}">
<script>location.replace({target} + location.search + location.hash);</script>
<noscript><meta http-equiv="refresh" content="0; url={href}"></noscript>
</head>
<body>
<p>This page has moved to <a href="{href}">{href}</a>.</p>
</body>
</html>
"""

# Any other old address: keep the path after the old site's folder.
NOT_FOUND = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The documentation has moved</title>
<script>
location.replace({base} + location.pathname.replace(/^\\/FCScoreDocs\\//i, '').replace(/^\\/+/, '')
    + location.search + location.hash);
</script>
</head>
<body>
<p>The documentation has moved to <a href="{href}">{href}</a>.</p>
</body>
</html>
"""


def stub(base: str, page: str) -> str:
    """The redirect for one built page; page is its path within the site."""
    path = page.removesuffix("index.html")
    target = base + quote(path)
    return STUB.format(href=html.escape(target), target=json.dumps(target))


def build(site: Path, out: Path, base: str) -> int:
    parts = urlsplit(base)
    if parts.scheme != "https" or not parts.netloc or parts.query or parts.fragment:
        raise ValueError(f"the new address must be an https URL: {base!r}")
    base = base.rstrip("/") + "/"
    pages = [p for p in sorted(site.rglob("*.html")) if p.relative_to(site).as_posix() != "404.html"]
    if not pages:
        raise ValueError(f"no built pages in {site}")
    if out.exists():
        shutil.rmtree(out)
    for page in pages:
        relative = page.relative_to(site).as_posix()
        target = out / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(stub(base, relative), encoding="utf-8")
    (out / "404.html").write_text(NOT_FOUND.format(base=json.dumps(base), href=html.escape(base)), encoding="utf-8")
    shutil.copytree(site / "help", out / "help", ignore=shutil.ignore_patterns("*.html"), dirs_exist_ok=True)
    return len(pages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("base", help="the new address")
    args = parser.parse_args()
    print(f"{build(args.site, args.out, args.base)} redirects in {args.out}")
