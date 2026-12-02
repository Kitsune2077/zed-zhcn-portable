#!/usr/bin/env python3
"""Generate the in-app update manifest (manifest.json) for a release.

The macOS build's updater (patched with zed-i18n's distribution layer, see
distribution.toml) fetches
https://github.com/<owner>/<repo>/releases/latest/download/manifest.json
and deserializes:

    struct I18nReleaseManifest {
        zed_version: String,
        i18n_revision: u64,        // optional, defaults to 0
        assets: Vec<I18nReleaseAsset>,
    }
    struct I18nReleaseAsset {
        kind: String,              // "app" is matched for the zed binary
        locale: Option<String>,    // absent = universal build
        platform: String,          // "macos"
        arch: String,              // "aarch64"
        download_url: Option<String>,
        url: Option<String>,
    }

The app asset must always be present: if it is missing the update check
fails with an error - it never falls back to the official zed.dev download.
Extra keys (sha256, size, release_tag, ...) are informational; serde ignores
unknown fields.

Usage: make_update_manifest.py --dist <dir> --dmg <name.dmg> --ref vX.Y.Z
                               --repository <owner/name> --out <manifest.json>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dist", required=True, help="directory holding the release assets")
    parser.add_argument("--dmg", required=True, help="DMG filename inside --dist")
    parser.add_argument("--ref", required=True, help="release tag, e.g. v1.30.2")
    parser.add_argument("--repository", required=True, help="GitHub repository as owner/name")
    parser.add_argument("--out", required=True, help="path of the manifest.json to write")
    args = parser.parse_args()

    if not args.ref.startswith("v"):
        return fail(f"--ref must be a tag like v1.30.2, got {args.ref!r}")
    dmg = Path(args.dist) / args.dmg
    if not dmg.is_file():
        return fail(f"DMG not found: {dmg}")
    expected_dmg = f"Zed-zhCN-{args.ref[1:]}-macos-arm64.dmg"
    if args.dmg != expected_dmg:
        return fail(f"--dmg should be {expected_dmg} for ref {args.ref}, got {args.dmg!r}")

    digest = hashlib.sha256(dmg.read_bytes()).hexdigest()
    manifest = {
        "zed_version": args.ref[1:],
        "i18n_revision": 0,
        "release_tag": args.ref,
        "repository": args.repository,
        "assets": [
            {
                "kind": "app",
                "platform": "macos",
                "arch": "aarch64",
                "download_url": (
                    f"https://github.com/{args.repository}"
                    f"/releases/download/{args.ref}/{args.dmg}"
                ),
                "sha256": digest,
                "size": dmg.stat().st_size,
            }
        ],
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {out} ({dmg.stat().st_size} byte DMG, sha256 {digest[:12]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
