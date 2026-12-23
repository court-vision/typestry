# Generated from typestry.toml by python -m gen. Do not edit.
"""
The Python package's version, made from what is in it. A reader pins a commit, and pip keeps the copy it has
when another commit's package calls itself the same version, so the version has to change with the types.
"""

import hashlib
from pathlib import Path

from setuptools import setup

files = sorted(f for f in (Path(__file__).resolve().parent / "python" / "typestry").iterdir() if f.is_file())
contents = hashlib.sha256(b"".join(f.name.encode() + b"\0" + f.read_bytes() for f in files))

setup(version=f"0+{contents.hexdigest()[:12]}")
