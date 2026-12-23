# rgh-market

Claude Code plugin marketplace for [`rgh-sme`](https://github.com/chewcorp/rgh-sme)
and [`agentic-engineering-wiki`](https://github.com/chewcorp/agentic-engineering-wiki)
— Zettelkasten-style Agent Plugins wiki bundles — plus
[`bundle-curation-skills`](https://github.com/chewcorp/bundle-curation-skills), the
harness-agnostic curation tooling OKF wiki repos share. The catalog is
[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json). The
`rgh-sme` repo publishes a `rgh-sme-<version>.zip` GitHub Release asset on
every version bump; this repo vendors the newest one into `plugins/<name>/` so
Claude Code can install straight from git. `bundle-curation-skills` is not copied
into this repo. Its marketplace entry points at a pinned
`chewcorp/bundle-curation-skills` release. See
[`bundle-curation-skills`](#bundle-curation-skills) below.

## Install

### Claude Code

```shell
/plugin marketplace add chewcorp/rgh-market
/plugin install rgh-sme@rgh-plugins
/plugin install agentic-engineering-wiki@rgh-plugins
/plugin install bundle-curation-skills@rgh-plugins
```

### Cursor (desktop, CLI, team marketplace)

Cursor does not read `.claude-plugin/marketplace.json`. The Cursor catalog is
[`.cursor-plugin/marketplace.json`](.cursor-plugin/marketplace.json), generated
from the Claude catalog so the two cannot drift. Each vendored plugin also
carries a thin `.cursor-plugin/plugin.json` sidecar — Cursor Team Marketplace
resolution looks for that file — without replacing the Agent Plugins
`plugin.json` the release zip ships.

**Team / Enterprise** (best for org-wide desktop + Cloud Agents when a plugin
is marked Required): Dashboard → Plugins → Add Marketplace → Import from Repo
→ `https://github.com/chewcorp/rgh-market`. Then set each plugin to Default
On or Required.

**CLI / desktop user marketplace:**

```shell
agent plugin marketplace add https://github.com/chewcorp/rgh-market
```

Then install from `/plugin` or Customize. Local smoke-test without a
marketplace import:

```shell
python3 scripts/install_cursor_plugins.py --all
```

That copies each plugin to `~/.cursor/plugins/local/<name>/`.

### Cursor Cloud Agents

Cloud Agents boot a fresh VM. They do **not** see plugins you installed on a
laptop, and `.cursor/environment.json` has no `plugins` field. They *do* load:

- skills committed at `.cursor/skills/` (or `.agents/skills/`) in the cloned repo
- skills written to the VM's `~/.cursor/skills/` by the environment `install` script
- Team Marketplace plugins marked **Required**
- local plugin trees under `~/.cursor/plugins/local/<name>/`

The installer targets those last two paths. On a **personal or team Cloud
Agent environment**, add this to the environment install script (Dashboard →
Cloud Agents → environment, or `.cursor/environment.json` `install` in a
consuming repo):

```shell
curl -fsSL https://raw.githubusercontent.com/chewcorp/rgh-market/main/scripts/install_cursor_plugins.py | python3 - --all
```

Subset:

```shell
curl -fsSL https://raw.githubusercontent.com/chewcorp/rgh-market/main/scripts/install_cursor_plugins.py | python3 - rgh-sme bundle-curation-skills
```

`python3 - --all` is required when piping: stdin is the script, so flags go
after `-`. The script fetches [`.cursor-plugin/catalog.json`](.cursor-plugin/catalog.json)
(plugin names, source path, skill inventory) and extracts each plugin's
vendored tree from this repo's public GitHub tarball. The source repos'
release assets are private, so consumers never download them directly.
The exception is `bundle-curation-skills`, pinned to a commit of the private
`chewcorp/bundle-curation-skills` repo: the installer fetches that commit's
tarball and needs `GITHUB_TOKEN` (or `GH_TOKEN`) with read access to it.

To pin plugins into **one consuming repo** (so every Cloud Agent on that repo
gets them without an environment install):

```shell
python3 scripts/install_cursor_plugins.py --project --skills-only rgh-sme
git add .cursor/skills && git commit
```

`--list` prints the catalog. `--plugins-only` / `--skills-only` skip one of
the two destinations. Default destinations are `~/.cursor/plugins/local` and
`~/.cursor/skills/<plugin>/<skill>/` (plugin-prefixed so same-named skills
from different plugins do not overwrite each other).

## How it's wired

- **GitHub Releases are the artifact store, git is the install path.**
  Claude Code's `archive` plugin source (an HTTPS zip + `sha256`) would let
  an entry point at a release zip directly, but the stable CLI (verified
  against 2.1.223) doesn't support it yet — only `github`, `url` (git), and
  `git-subdir` sources install today. A vendored entry points at a
  `./plugins/<name>` [relative path](https://code.claude.com/docs/en/plugin-marketplaces#relative-paths)
  *inside this repo*, and `plugins/<name>/` is a vendored, verified copy of
  the newest release zip — install works on every Claude Code version, not
  just ones with archive support. `bundle-curation-skills` is the exception: its
  source is a `url` pin of `bundle-curation-skills`, not a directory here.
- The source repos are private, so the sync reads their releases with the
  `PLUGIN_RELEASES_TOKEN` Actions secret (fine-grained, Contents read-only on
  the source repos). `scripts/sync_marketplace.py` exits non-zero if it is
  unset or empty.
- `rgh-sme` packs its `plugin.json` (Agent Plugins 1.0.0 schema, not Claude
  Code's own `.claude-plugin/plugin.json`) at the zip root alongside
  `skills/`. The vendored `rgh-sme` entry sets `"strict": false` so Claude Code ignores
  that foreign manifest and falls back to its default `skills/*/SKILL.md`
  scan, which the vendored layout already satisfies — no changes needed to
  the plugin repo's build/pack/publish pipeline.
- Each `plugins/<name>/.release-source.json` stamp records where that
  directory is vendored from (`repo`) and what was last synced (release
  `tag`, `asset`, `sha256`, timestamp) — the audit trail for "what's
  actually in git right now."
- Cursor catalogs are generated, not hand-edited:
  `scripts/cursor_catalog.py` reads `.claude-plugin/marketplace.json` plus
  each plugin's layout/stamp and writes `.cursor-plugin/marketplace.json`
  (Team Marketplace / `agent plugin marketplace add`),
  `.cursor-plugin/catalog.json` (Cloud Agent installer), and
  `plugins/<name>/.cursor-plugin/plugin.json` (Cursor sidecar).
  `scripts/sync_marketplace.py` runs that step after every vendor update.
  `scripts/cursor_catalog.py --check` (and the Python-tests workflow) fail
  if the committed Cursor files are stale.

## Keeping it current

`scripts/sync_marketplace.py` walks `plugins/*/`, reads each
`.release-source.json` stamp, asks the GitHub API for that repo's latest
release, picks its `<name>-<version>.zip` asset, and — only if the asset's
`sha256` digest differs from what's stamped — downloads it, re-verifies the
checksum against the digest GitHub reported, and extracts it over the
vendored directory (clearing stale files first, so removed files don't
linger). It then updates that plugin's `version` in `marketplace.json`.
[`.github/workflows/sync-marketplace.yml`](.github/workflows/sync-marketplace.yml)
runs it on a schedule (and via manual dispatch) and commits the result when
it changes.

```shell
PLUGIN_RELEASES_TOKEN=... python3 scripts/sync_marketplace.py          # vendor the latest releases and refresh Cursor catalogs
PLUGIN_RELEASES_TOKEN=... python3 scripts/sync_marketplace.py --check  # exit 1 if anything would change
python3 scripts/cursor_catalog.py            # regenerate Cursor catalogs only
python3 scripts/cursor_catalog.py --check    # exit 1 if Cursor catalogs are stale
```

Adding a plugin: give `PLUGIN_RELEASES_TOKEN` read access to its repo, create
`plugins/<name>/.release-source.json` with `{"repo": "owner/repo"}`, add a
matching entry to `.claude-plugin/marketplace.json`'s `plugins[]` with
`"source": "./plugins/<name>"`, and the next sync run vendors it, keeps its
version current, and regenerates the Cursor catalogs. Do not edit
`.cursor-plugin/` by hand.

**Trade-off:** this repo carries a full copy of each plugin's release
(~6 MB for `rgh-sme` today) instead of just a pointer, and that copy — plus
git history — grows with every release. That's the price of installing on
Claude Code versions without `archive` support and of keeping the source
repos private.

## bundle-curation-skills

The `bundle-curation-skills` marketplace entry does not point at a directory in this
repo. `.claude-plugin/marketplace.json`, and the Cursor catalogs generated
from it, pin the plugin to `chewcorp/bundle-curation-skills` at ref `v0.3.0`
(`54d187fe6c6c639b28569446df8a8c86b13ba1ac`). Claude Code, Codex, and Grok Build
install that `url` source. The Cursor installer fetches that commit's tarball and needs
`GITHUB_TOKEN` (or `GH_TOKEN`) with read access to the private repo.
The previous entry name `bundle-curator@rgh-plugins` no longer resolves.
A previous Cursor helper install can leave `~/.cursor/plugins/local/bundle-curator`
and `~/.cursor/skills/bundle-curator`. Remove those two directories once; the
installer writes the new name and does not delete the old one.

Shared curation skills live in `bundle-curation-skills`. Source watch lives
in `bundle-curation-ingest`. Do not add a local curator tree back under
`plugins/`.

## Tests

```shell
pip install -r requirements-dev.txt
python3 scripts/cursor_catalog.py --check
pytest tests/ -v
```
