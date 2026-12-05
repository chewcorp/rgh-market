#!/usr/bin/env python3
"""Vendor GitHub Release plugin zips into plugins/<name>/ and keep
.claude-plugin/marketplace.json's version field current.

Claude Code's stable CLI installer (verified against 2.1.223) only supports
`github`, `url` (git), and `git-subdir` plugin sources -- not the `archive`
(HTTPS zip + sha256) source type. So each marketplace.json plugin entry
points at a `./plugins/<name>` path *inside this repo*, and this script
keeps that vendored copy in sync with the newest GitHub Release of the
plugin's source repo: it downloads the `<name>-<version>.zip` asset,
verifies it against the sha256 digest GitHub reports for the asset, and
extracts it over the vendored directory.

Each plugins/<name>/ directory carries a `.release-source.json` stamp
recording the source repo (`owner/repo`) and what was last synced (tag,
asset, sha256, timestamp). To vendor a new plugin, create
plugins/<name>/.release-source.json with `{"repo": "owner/repo"}`, add a
matching entry to marketplace.json's plugins[], and the next sync run
populates the directory and its version.

The source repos are private, so the GitHub API calls authenticate with the
`PLUGIN_RELEASES_TOKEN` environment variable (a read-only fine-grained
token); the script exits non-zero if it is unset or empty.

After vendoring, the script regenerates the Cursor-facing catalogs
(`.cursor-plugin/marketplace.json`, `.cursor-plugin/catalog.json`, and
per-plugin `.cursor-plugin/plugin.json` sidecars) so Claude and Cursor stay
in lockstep. Cursor sidecars are preserved across extract so a release zip
cannot wipe them.

Usage (from repo root, or any cwd -- script locates the root):
  PLUGIN_RELEASES_TOKEN=... scripts/sync_marketplace.py
  PLUGIN_RELEASES_TOKEN=... scripts/sync_marketplace.py --check   # exit 1 if anything would change
"""
from __future__ import annotations

import argparse
import functools
import hashlib
import json
import os
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

import cursor_catalog

TOKEN_ENV = "PLUGIN_RELEASES_TOKEN"
LATEST_RELEASE_API = "https://api.github.com/repos/{repo}/releases/latest"

STAMP_FILENAME = ".release-source.json"
# Marketplace metadata that lives beside a vendored release tree.
PRESERVE_IN_VENDOR = frozenset({STAMP_FILENAME, cursor_catalog.CURSOR_SIDECAR_DIR})

Fetcher = Callable[[str, str], dict]
Downloader = Callable[[str], bytes]


def find_root(start: Path) -> Path:
    cur = start.resolve()
    for candidate in [cur, *cur.parents]:
        if (candidate / ".claude-plugin" / "marketplace.json").is_file():
            return candidate
    raise SystemExit(f"error: could not find .claude-plugin/marketplace.json above {start}")


def github_get(url: str, token: str, accept: str) -> bytes:
    req = urllib.request.Request(url, headers={"Accept": accept})
    # Unredirected so the token is not forwarded to the asset's storage redirect.
    req.add_unredirected_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def fetch_latest_release(repo: str, name: str, token: str) -> dict:
    """Return {tag, version, asset, sha256, url} for `repo`'s latest release."""
    release = json.loads(
        github_get(LATEST_RELEASE_API.format(repo=repo), token, "application/vnd.github+json")
    )
    tag = release["tag_name"]
    version = tag.removeprefix("v")
    asset_name = f"{name}-{version}.zip"
    asset = next((a for a in release.get("assets", []) if a["name"] == asset_name), None)
    if asset is None or not (asset.get("digest") or "").startswith("sha256:"):
        raise SystemExit(f"error: {repo} release {tag} has no {asset_name} asset with a sha256 digest")
    return {
        "tag": tag,
        "version": version,
        "asset": asset_name,
        "sha256": asset["digest"].removeprefix("sha256:"),
        "url": asset["url"],
    }


def download_asset(url: str, token: str) -> bytes:
    return github_get(url, token, "application/octet-stream")


def _clear_dir(path: Path) -> None:
    """Remove everything under `path` except the stamp and Cursor sidecar."""
    for entry in path.iterdir():
        if entry.name in PRESERVE_IN_VENDOR:
            continue
        if entry.is_dir():
            shutil.rmtree(entry)
        else:
            entry.unlink()


def sync_plugin_dir(plugin_dir: Path, fetch: Fetcher, download: Downloader) -> str | None:
    """Vendor the newest GitHub Release asset into `plugin_dir` if it changed.

    Returns the new version string on a successful update, else None.
    """
    stamp_path = plugin_dir / STAMP_FILENAME
    if not stamp_path.is_file():
        print(f"warning: no {STAMP_FILENAME} in {plugin_dir}; skipping", file=sys.stderr)
        return None
    stamp = json.loads(stamp_path.read_text(encoding="utf-8"))
    repo = stamp.get("repo")
    if not repo:
        print(f"warning: {stamp_path} missing repo; skipping", file=sys.stderr)
        return None

    release = fetch(repo, plugin_dir.name)
    if stamp.get("sha256") == release["sha256"]:
        return None  # already vendoring the newest release

    data = download(release["url"])
    actual_sha256 = hashlib.sha256(data).hexdigest()
    if actual_sha256 != release["sha256"]:
        print(
            f"warning: downloaded {release['asset']} sha256 {actual_sha256} does not match "
            f"GitHub-reported {release['sha256']}; leaving vendored copy unchanged",
            file=sys.stderr,
        )
        return None

    with tempfile.TemporaryDirectory() as tmp:
        archive_path = Path(tmp) / "package.zip"
        archive_path.write_bytes(data)
        with zipfile.ZipFile(archive_path) as zf:
            _clear_dir(plugin_dir)
            zf.extractall(plugin_dir)

    stamp.update(
        tag=release["tag"],
        asset=release["asset"],
        sha256=release["sha256"],
        synced_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
    stamp_path.write_text(json.dumps(stamp, indent=2) + "\n", encoding="utf-8")
    return release["version"]


def update_marketplace_version(marketplace_path: Path, name: str, version: str) -> None:
    data = json.loads(marketplace_path.read_text(encoding="utf-8"))
    for entry in data.get("plugins", []):
        if entry.get("name") == name:
            entry["version"] = version
            break
    marketplace_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def sync_marketplace(
    root: Path,
    fetch: Fetcher,
    download: Downloader,
) -> tuple[list[str], dict[str, bool]]:
    """Sync vendored plugins and regenerate Cursor catalogs.

    Returns (updated plugin names, Cursor artifact change flags).
    """
    marketplace_path = root / ".claude-plugin" / "marketplace.json"
    plugins_dir = root / "plugins"
    changed: list[str] = []
    for plugin_dir in sorted(p for p in plugins_dir.iterdir() if p.is_dir()):
        new_version = sync_plugin_dir(plugin_dir, fetch, download)
        if new_version:
            update_marketplace_version(marketplace_path, plugin_dir.name, new_version)
            changed.append(plugin_dir.name)
            print(f"updated {plugin_dir.name} -> {new_version}")
    cursor_changed = cursor_catalog.write_cursor_artifacts(root)
    if any(cursor_changed.values()):
        print("updated Cursor catalogs: " + ", ".join(k for k, v in cursor_changed.items() if v))
    return changed, cursor_changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Marketplace repo root (default: located from cwd via .claude-plugin/marketplace.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if anything would change (CI guard; still writes the update)",
    )
    args = parser.parse_args()

    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token:
        raise SystemExit(f"error: {TOKEN_ENV} is not set; it must hold a token that can read the plugin repos' releases")
    root = args.root or find_root(Path.cwd())
    changed, cursor_changed = sync_marketplace(
        root,
        fetch=functools.partial(fetch_latest_release, token=token),
        download=functools.partial(download_asset, token=token),
    )

    if not changed:
        print("plugins are already up to date")
    if args.check and (changed or any(cursor_changed.values())):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
