#!/usr/bin/env python3
"""Apply zed-i18n's distribution overlay to a checked-out Zed source tree.

The zed-i18n toolkit lives in the `i18n` checkout, while this script lives in
the outer repository. Run it with `i18n` as the working directory and with the
toolkit's Python environment, e.g.:

    cd i18n
    uv run python ../scripts/apply_distribution_patches.py \
        --zed-root ".cache/zed/v1.31.0" --config ../distribution.toml

The overlay points the in-app updater at this repository's manifest and patches
the About window/build label. On Windows it also patches bundle metadata and
resources (all identity values in distribution.toml match upstream, so those
are no-ops; only the publisher link and update source change).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--zed-root", required=True, help="checked-out zed source tree")
    parser.add_argument(
        "--config",
        default="../distribution.toml",
        help="distribution overlay TOML (default: ../distribution.toml)",
    )
    args = parser.parse_args()

    # The toolkit is in the working directory (the i18n checkout), not next to
    # this script; make its `tools` package importable.
    sys.path.insert(0, str(Path.cwd()))

    from tools.zed_i18n.ci_release import (  # noqa: E402
        apply_distribution_patches,
        load_distribution_config,
    )

    zed_root = Path(args.zed_root).resolve()
    if not (zed_root / "crates" / "auto_update").is_dir():
        print(f"error: not a zed source tree: {zed_root}", file=sys.stderr)
        return 2

    config = load_distribution_config(Path(args.config))
    apply_distribution_patches(zed_root, config)
    print(f"applied distribution patches; update manifest: {config.update_manifest_url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
