# FCScoreDocs

Flight Coach Score Documentation

This site is deployed [here](https://pyflightcoach.github.io/FCScoreDocs/) from the `dev` branch.

## Local development

Install the locked environment (uv 0.13.8, see the pinned version in `.github/workflows/pages.yml`):

```bash
uv sync
```

Serve locally:

```bash
uv run mkdocs serve
```

Build with strict checks:

```bash
uv run mkdocs build --strict
```

`DOCS_SITE_URL` overrides `site_url` in `mkdocs.yml`, for example when building for a preview deployment.

## Moving to flightcoach.org

The docs are moving to the FCScore server: `https://flightcoach.org/documentation/` built from `main`
and `https://flightcoach.org/fcsdocs_dev/` from `dev`, published by
`scripts/publish-docs.py` in FCScoreDeployment (its `docs/docs-site.md` has the steps). Until
the switch, the site below publishes as before. After it, set the repository variable
`DOCS_MOVED_TO=https://flightcoach.org/documentation/`: GitHub Pages then serves only redirects
(`scripts/build_redirects.py`), and merging here no longer publishes the docs by itself.

A typo on the main copy: branch from `main`, merge into `main`, publish `main`, then merge
`main` back into `dev`.

## Branches and publishing: coming soon

The site publishes from `dev`, which describes the dev website (fcs_dev). `main` holds the
documentation of what is released, and is built as a check only. Whatever the main website does
not have yet is flagged **Coming soon**, so the docs can go out as soon as a feature is on fcs_dev:

- A new page: `status: coming-soon` in its front matter. It gets a marker in the navigation and a
  banner under its title.
- A new section, sentence, table row or list item in an existing page: `{coming-soon}` after it
  (before a heading's `{ #id }`). It becomes a "Coming soon" badge.

Help files take the same flags; the client shows both as a badge. Docs for a scoring change held
on `future` wait there, as they are not on fcs_dev. When the client goes from dev to main, on
`dev`:

```bash
uv run python scripts/coming_soon.py list    # what is flagged
uv run python scripts/coming_soon.py clear   # remove every flag
```

then commit and merge `dev` into `main`. The hook is `hooks/coming_soon.py`.

## Help pages

Files in `docs/help/` are not in the navigation. They are copied verbatim to `help/<name>.md` in the built site, because FlightCoachScore's help panel fetches them as raw Markdown. The file names must match the client's `helpFileName()` in `src/routes/help-file.ts`.

Check the help files against a FlightCoachScore checkout:

```bash
uv run python scripts/check_help.py --client ../FlightCoachScore
```

Add `--strict` to fail when a route has no matching help file.

## Downgrade reference

`docs/downgrades/<discipline>.md` are generated from FCScore's rule data
(`src/fcscore_engine/rules/<discipline>/` in the fcscore-engine repository). Do not
edit them by hand. Check out the released commit, not work in progress: the site is
public. With fcscore-engine or FCScoreDev next to this repository:

```bash
uv run python scripts/generate_downgrades.py
```

(`--rules PATH` names another folder of rule sets.)

`--check` exits 1 if a committed page differs from what the rule data would
produce (the line with the scoring version and commit is ignored). Run it at each
release, and update "What changed" in `docs/downgrades/index.md` by hand. The
generated pages are committed, so the Pages build does not need the rule data.

The text of the rule data is frozen with a scoring version. Put a mistake in it right
in `scripts/downgrade_corrections.json`, with the reason. The generator stops when a
correction no longer finds its old text, so delete it then.

Each downgrade's anchor is its key (`#track_z`, `#inter.loop_radius`), and each
rulebook extract's is `#rb-<judging_guide key>`; these anchors are a contract for links from the client.

