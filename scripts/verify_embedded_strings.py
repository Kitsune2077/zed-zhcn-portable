#!/usr/bin/env python3
"""Verify a built Zed binary embeds the first-run settings and updater URL.

Both values are plain string literals compiled into the binary:
  - the first-run settings JSON is inserted as a raw string literal by
    scripts/apply_portable_patch.py;
  - ZED_I18N_UPDATE_MANIFEST_URL is read with option_env! by zed-i18n's
    auto_update patch (without it the updater stays pointing at official
    zed.dev, or is disabled).

Usage:
    verify_embedded_strings.py --binary <zed[.exe]> --seed <settings.json> \
        --manifest-url https://github.com/.../manifest.json

Exits 1 and prints GitHub Actions error annotations when a literal is missing.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--binary", required=True, help="built zed / zed.exe")
    parser.add_argument("--seed", required=True, help="seed settings JSON baked into the build")
    parser.add_argument("--manifest-url", required=True, help="update manifest URL baked into the build")
    args = parser.parse_args()

    binary = Path(args.binary).read_bytes()
    seed = Path(args.seed).read_text(encoding="utf-8")
    # The source patch normalises the literal by ensuring a trailing newline.
    if not seed.endswith("\n"):
        seed += "\n"

    needles = [
        ("预置配置", seed.encode("utf-8")),
        ("更新清单地址", args.manifest_url.encode("utf-8")),
    ]
    # An empty needle would match anything, so treat it as missing too.
    missing = [name for name, needle in needles if not needle or needle not in binary]
    for name in missing:
        print(
            f"::error::二进制里没有找到{name}的字符串字面量,"
            "预置补丁或 ZED_I18N_UPDATE_MANIFEST_URL 可能没生效"
        )
    if missing:
        return 1

    print("embedded seed settings and update manifest URL: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
