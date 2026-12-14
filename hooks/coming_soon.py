"""Coming-soon flags: docs for what is on the dev website but not yet released.

The site publishes from `dev`, so it describes the dev website (fcs_dev). What the main
website does not have yet is flagged, in two ways:

- A page with `status: coming-soon` in its front matter gets Material's status marker in the
  navigation and a banner under its title.
- `{coming-soon}` anywhere else (after a heading, in a list item, after a sentence) becomes a
  "Coming soon" badge.

The help files, which the client fetches as raw Markdown (hooks/help_files.py), use the same two
flags; there both become a Bootstrap badge, which the client styles. At a release,
`scripts/coming_soon.py clear` removes every flag before `dev` is merged into `main`.
"""

import re

STATUS = "coming-soon"
TOKEN = "{coming-soon}"
DEV_SITE = "https://flightcoachscore.org/fcs_dev/"

# The front matter line, and the token with the space before it (so clearing leaves no gap).
STATUS_LINE = re.compile(rf"^status:\s*{STATUS}\s*\n", re.MULTILINE)
TOKEN_RE = re.compile(r"[ \t]?" + re.escape(TOKEN))
FRONT_MATTER = re.compile(r"\A---\s*\n(.*?\n)---\s*\n", re.DOTALL)

SITE_BADGE = '<span class="fcs-soon" title="On the dev website now; on the main website from the next release"></span>'
SITE_BANNER = (
    '!!! coming-soon "Coming soon"\n'
    f"    This page describes something on the [dev website]({DEV_SITE}) that comes to the main "
    "website with the next release.\n"
)
HELP_BADGE = '<span class="badge text-bg-info">Coming soon</span>'


def is_flagged(markdown: str) -> bool:
    """Whether a page carries either flag (front matter status or the inline token)."""
    front = FRONT_MATTER.match(markdown)
    return bool(TOKEN in markdown or (front and STATUS_LINE.search(front.group(1))))


def clear(markdown: str) -> str:
    """The page with every flag removed, and an emptied front matter block dropped."""
    front = FRONT_MATTER.match(markdown)
    if front and STATUS_LINE.search(front.group(1)):
        body = STATUS_LINE.sub("", front.group(1))
        rest = markdown[front.end():]
        markdown = rest.lstrip("\n") if not body.strip() else f"---\n{body}---\n{rest}"
    return TOKEN_RE.sub("", markdown)


def _after_title(markdown: str, block: str) -> str:
    """Insert a block after the first level-one heading, or at the top without one."""
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", block] + lines[i + 1 :])
    return block + "\n" + markdown


def render_help(raw: str) -> str:
    """A help file as the client should see it: front matter gone, flags as Bootstrap badges."""
    front = FRONT_MATTER.match(raw)
    flagged_page = bool(front and STATUS_LINE.search(front.group(1)))
    text = raw[front.end():] if front else raw
    text = TOKEN_RE.sub(" " + HELP_BADGE, text)
    if flagged_page:
        text = _after_title(text, f"<p>{HELP_BADGE} On the dev website now; on the main website from the next release.</p>\n")
    return text


def on_page_markdown(markdown, page, **kwargs):
    if page.meta.get("status") == STATUS:
        markdown = _after_title(markdown, SITE_BANNER)
    return TOKEN_RE.sub(" " + SITE_BADGE, markdown)
