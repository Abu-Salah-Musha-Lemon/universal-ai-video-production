#!/usr/bin/env python3
"""Validate an installable ZIP before distribution; does not install it."""
import argparse
from package_utils import validate_archive, PackageError, VERSION

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    parser.add_argument("--kind", choices=["plugin", "skill"], default="plugin")
    parser.add_argument("--version", default=VERSION, help="Expected package version")
    parser.add_argument("--compare-source", action="store_true", help="Require exact byte parity with the current checkout")
    args = parser.parse_args()
    try:
        count = validate_archive(args.archive, args.kind, expected_version=args.version,
                                 compare_source=args.compare_source)
    except PackageError as e:
        parser.exit(1, f"FAIL: {e}\n")
    print(f"PASS: {args.kind} ZIP, version {args.version}, {count} files; structure and integrity checked.")

if __name__ == "__main__":
    main()
