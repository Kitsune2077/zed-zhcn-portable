#!/usr/bin/env python3
"""Patch the upstream Windows auto-update plumbing for this distribution.

Two anchor-based, insertion-only patches (idempotent, fail loudly on upstream
drift, same style as scripts/apply_portable_patch.py):

1. crates/auto_update_helper/src/updater.rs
   The upstream helper swaps a full official install layout (bin/, conpty.dll,
   appx, ...). This distribution ships a single zed.exe at the app root, so
   reduce the job list to the files we actually install:
   moves <app>\\zed.exe to old\\, installs install\\zed.exe, cleans up.

2. crates/auto_update/src/auto_update.rs
   Pass /DIR=<current exe dir> to the Inno Setup installer. The portable and
   ZIP builds live in arbitrary writable folders, so the updater must install
   back into the folder it is running from instead of the default
   %LOCALAPPDATA%\\Programs\\Zed-zhCN.

The install package itself implements /update=true by staging the new binary
in <app>\\install\\zed.exe and writing <app>\\updates\\versions.txt; the helper
finishes the swap after Zed exits (same mechanism as official Zed).
"""

from __future__ import annotations

import sys
from pathlib import Path

MARKER = "zed-zhcn-portable"

HELPER_JOBS = '''#[cfg(not(test))]
// zed-zhcn-portable: reduced job list. This distribution ships a single
// zed.exe at the app root (no bin/, conpty.dll or appx), so the official
// 22-job swap list is trimmed to the files we actually install. The Inno
// Setup installer writes the new binary to install\\zed.exe; this helper
// swaps it in after Zed exits.
pub(crate) static JOBS: LazyLock<[Job; 6]> = LazyLock::new(|| {
    fn p(value: &str) -> &Path {
        Path::new(value)
    }
    [
        Job::mkdir(p("old")),
        Job::move_file(p("zed.exe"), p("old\\\\zed.exe")),
        Job::move_file(p("install\\\\zed.exe"), p("zed.exe")),
        Job::rmdir_nofail(p("updates")),
        Job::rmdir_nofail(p("install")),
        Job::rmdir_nofail(p("old")),
    ]
});
'''

UPDATE_INSTALL_ANCHOR = '''async fn install_release_windows(downloaded_installer: &Path) -> Result<Option<PathBuf>> {
    let mut cmd = new_command(downloaded_installer);
    cmd.arg("/verysilent")
        .arg("/update=true")
        .arg("/MERGETASKS=!desktopicon");
'''

UPDATE_INSTALL_REPLACEMENT = '''async fn install_release_windows(downloaded_installer: &Path) -> Result<Option<PathBuf>> {
    // zed-zhcn-portable: update in place. The installer gets the directory of
    // the currently running zed.exe via /DIR, so portable/ZIP copies update
    // themselves instead of installing to the default %LOCALAPPDATA% path.
    let app_dir = std::env::current_exe()?
        .parent()
        .context("No parent dir for Zed.exe")?
        .to_path_buf();
    let mut cmd = new_command(downloaded_installer);
    cmd.arg("/verysilent")
        .arg("/update=true")
        .arg(format!("/DIR={}", app_dir.display()))
        .arg("/MERGETASKS=!desktopicon");
'''


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def patch_helper_jobs(zed_root: Path) -> None:
    path = zed_root / "crates" / "auto_update_helper" / "src" / "updater.rs"
    text = path.read_text(encoding="utf-8")
    if f"{MARKER}: reduced job list" in text:
        print(f"helper job list already patched: {path}")
        return

    start_marker = "#[cfg(not(test))]\npub(crate) static JOBS:"
    end_marker = "\n\n#[cfg(test)]\npub(crate) static JOBS:"
    start = text.find(start_marker)
    end = text.find(end_marker)
    if start == -1 or end == -1 or end <= start:
        raise ValueError(
            f"expected upstream helper JOBS block not found in {path}; "
            "auto_update_helper layout changed"
        )

    text = text[:start] + HELPER_JOBS + text[end + 1 :]
    path.write_text(text, encoding="utf-8")
    print(f"patched helper job list: {path}")


def patch_installer_dir(zed_root: Path) -> None:
    path = zed_root / "crates" / "auto_update" / "src" / "auto_update.rs"
    text = path.read_text(encoding="utf-8")
    if 'format!("/DIR=' in text:
        print(f"installer /DIR already patched: {path}")
        return
    if UPDATE_INSTALL_ANCHOR not in text:
        raise ValueError(
            f"expected install_release_windows anchor not found in {path}; "
            "upstream auto_update.rs changed"
        )
    text = text.replace(UPDATE_INSTALL_ANCHOR, UPDATE_INSTALL_REPLACEMENT, 1)
    path.write_text(text, encoding="utf-8")
    print(f"patched installer /DIR: {path}")


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {Path(sys.argv[0]).name} <zed-source-root>", file=sys.stderr)
        return 2

    zed_root = Path(sys.argv[1])
    if not (zed_root / "crates" / "auto_update").is_dir():
        return fail(f"not a zed source tree: {zed_root}")

    try:
        patch_helper_jobs(zed_root)
        patch_installer_dir(zed_root)
    except ValueError as error:
        return fail(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())
