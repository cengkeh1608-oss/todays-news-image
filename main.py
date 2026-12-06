#!/usr/bin/env python3
"""Copy the prepared front-page image to the make.fun output path."""

import os
import shutil
from pathlib import Path


ASSET_NAME = "entry_asset.png"
OUTPUT_NAME = "entry.png"


def bot_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    source = bot_dir() / ASSET_NAME
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / OUTPUT_NAME)


if __name__ == "__main__":
    main()
