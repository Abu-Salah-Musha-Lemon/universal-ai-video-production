#!/usr/bin/env python3
"""Build the flat portable Agent Plugin ZIP, not a repository source archive."""
from package_utils import build

if __name__ == "__main__":
    build("plugin")
