#!/usr/bin/env python3
"""Generate the in-app update manifest (manifest.json) for a release.

The updater in both the macOS and Windows builds is patched with zed-i18n's
distribution layer (see distribution.toml) and fetches
https://github.com/<owner>/<repo>/releases/latest/download/manifest.json,
then deserializes:

    struct I18nReleaseManifest {
        zed_version: String,
        i18n_revision: u64,        // optional, defaults to 0
        assets: Vec<I18nReleaseAsset>,
    }
    struct I18nReleaseAsset {
        kind: String,              // "app" is matched for the zed binary
        locale: Option<String>,    // absent = universal build
        platform: String,          // "macos" or "windows"
        arch: String,              // "aarch64" or "x86_64"
        download_url: Option<String>,
        url: Option<String>,
    }

The asset for the running platform must always be present: if it is missing
the update check fails with an error - it never falls back to the official
zed.dev download. Extra keys (sha256, size, release_tag, ...) are
informational; serde ignores unknown fields.

macOS ships a DMG; Windows ships the Inno Setup installer (update mode). The
platform/arch strings must match std::env::consts::{OS, ARCH} in the Zed
binary, which is what zed-i18n's patched auto_update.rs compares against.

Usage: make_update_manifest.py --dist <dir> --ref vX.Y.Z
                               --repository <owner/name> --out <manifest.json>
                               [--dmg <name.dmg>] [--setup <name-setup.exe>]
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


def asset_entry(
    base_url: str,
    path: Path,
    *,
    platform: str,
    arch: str,
) -> dict[str, object]:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return {
        "kind": "app",
        "platform": platform,
        "arch": arch,
        "download_url": f"{base_url}/{path.name}",
        "sha256": digest,
        "size": path.stat().st_size,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dist", required=True, help="directory holding the release assets")
    parser.add_argument("--ref", required=True, help="release tag, e.g. v1.30.2")
    parser.add_argument("--repository", required=True, help="GitHub repository as owner/name")
    parser.add_argument("--out", required=True, help="path of the manifest.json to write")
    parser.add_argument("--dmg", help="macOS DMG filename inside --dist")
    parser.add_argument("--setup", help="Windows Inno Setup installer filename inside --dist")
    args = parser.parse_args()

    if not args.ref.startswith("v"):
        return fail(f"--ref must be a tag like v1.30.2, got {args.ref!r}")
    if not args.dmg and not args.setup:
        return fail("at least one of --dmg / --setup is required")

    version = args.ref[1:]
    dist = Path(args.dist)
    base_url = f"https://github.com/{args.repository}/releases/download/{args.ref}"

    assets: list[dict[str, object]] = []
    summary: list[str] = []

    if args.dmg:
        expected = f"Zed-zhCN-{version}-macos-arm64.dmg"
        if args.dmg != expected:
            return fail(f"--dmg should be {expected} for ref {args.ref}, got {args.dmg!r}")
        path = dist / args.dmg
        if not path.is_file():
            return fail(f"DMG not found: {path}")
        assets.append(asset_entry(base_url, path, platform="macos", arch="aarch64"))
        summary.append(f"macOS {args.dmg} ({path.stat().st_size} bytes)")

    if args.setup:
        expected = f"Zed-zhCN-{version}-setup-x64.exe"
        if args.setup != expected:
            return fail(f"--setup should be {expected} for ref {args.ref}, got {args.setup!r}")
        path = dist / args.setup
        if not path.is_file():
            return fail(f"setup installer not found: {path}")
        assets.append(asset_entry(base_url, path, platform="windows", arch="x86_64"))
        summary.append(f"Windows {args.setup} ({path.stat().st_size} bytes)")

    manifest = {
        "zed_version": version,
        "i18n_revision": 0,
        "release_tag": args.ref,
        "repository": args.repository,
        "assets": assets,
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {out} with {len(assets)} asset(s): " + "; ".join(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
