#!/usr/bin/env python3
"""Download an Eclipse Temurin JDK into /tmp/java/<version>/ and print its JAVA_HOME.

Usage: python3 -I fetch_jdk.py <feature-version>   e.g. 21

Idempotent: an existing /tmp/java/<version>/ with bin/java is reused without downloading.
The archive's SHA-256 is checked against the checksum the Adoptium API publishes for it.
"""
import hashlib
import json
import platform
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path("/tmp/java")
# Adoptium's CDN answers 403 to urllib's default `Python-urllib/x.y` agent.
HEADERS = {"User-Agent": "temp-jdk-fetch/1.0"}
ARCH = {"x86_64": "x64", "amd64": "x64", "aarch64": "aarch64", "arm64": "aarch64"}


def fetch(url: str):
    return urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS))


def java_home(version: str) -> Path | None:
    for home in sorted((ROOT / version).glob("*/bin/java")):
        return home.parent.parent
    return None


def main() -> int:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print(__doc__, file=sys.stderr)
        return 2
    version = sys.argv[1]
    existing = java_home(version)
    if existing:
        print(existing)
        return 0

    arch = ARCH.get(platform.machine().lower())
    if arch is None:
        print(f"unsupported architecture: {platform.machine()}", file=sys.stderr)
        return 1
    api = (
        f"https://api.adoptium.net/v3/assets/latest/{version}/hotspot"
        f"?architecture={arch}&image_type=jdk&os=linux&vendor=eclipse"
    )
    with fetch(api) as resp:
        assets = json.load(resp)
    if not assets:
        print(f"no Temurin {version} JDK for linux/{arch}", file=sys.stderr)
        return 1
    package = assets[0]["binary"]["package"]

    # The archive goes in its own empty directory; nothing from it is executed until it is unpacked
    # and its checksum has matched.
    with tempfile.TemporaryDirectory(prefix="jdk-download-") as tmp:
        archive = Path(tmp) / package["name"]
        with fetch(package["link"]) as resp, archive.open("wb") as out:
            shutil.copyfileobj(resp, out)
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if digest != package["checksum"]:
            print(f"checksum mismatch: got {digest}, expected {package['checksum']}", file=sys.stderr)
            return 1
        dest = ROOT / version
        dest.mkdir(parents=True, exist_ok=True)
        with tarfile.open(archive) as tar:
            tar.extractall(dest, filter="tar")

    home = java_home(version)
    if home is None:
        print(f"unpacked into {dest} but found no bin/java", file=sys.stderr)
        return 1
    print(home)
    return 0


if __name__ == "__main__":
    sys.exit(main())
