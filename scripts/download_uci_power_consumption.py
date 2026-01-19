"""Download the UCI 'Individual household electric power consumption' dataset.

Run from repo root:
    python scripts/download_uci_power_consumption.py

It downloads the zip from UCI and extracts it into `data/raw/`.
"""

from __future__ import annotations

import os
import pathlib
import urllib.request
import zipfile

UCI_ZIP_URL = (
    "https://archive.ics.uci.edu/static/public/235/individual+household+electric+power+consumption.zip"
)


def main() -> None:
    repo_root = pathlib.Path(__file__).resolve().parents[1]
    raw_dir = repo_root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    zip_path = raw_dir / "uci_power_consumption.zip"

    if not zip_path.exists():
        print(f"Downloading to: {zip_path}")
        urllib.request.urlretrieve(UCI_ZIP_URL, zip_path)  # noqa: S310
    else:
        print(f"Zip already exists: {zip_path}")

    print("Extracting...")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(raw_dir)

    print(f"Done. Extracted files in: {raw_dir}")


if __name__ == "__main__":
    # Allow corporate proxies if needed
    if os.getenv("HTTP_PROXY"):
        print("Using HTTP_PROXY from environment")
    main()
