#!/usr/bin/env python3
"""Build and validate both release assets and publishable SHA-256 checksums."""
from package_utils import build, digest, ROOT, VERSION

def main():
    outputs = [build("plugin"), build("skill")]
    checksums = ROOT / "dist" / f"SHA256SUMS-{VERSION}.txt"
    checksums.write_text("".join(f"{digest(path)}  {path.name}\n" for path in sorted(outputs)), encoding="utf-8", newline="\n")
    print(f"Wrote {checksums.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
