"""
Which fields of the registry's messages a Rust program reads, and which it fills in, as rustc sees it: in a copy of the
reader's repo, whose files of generated types have everything in them marked as deprecated, the compiler says where each is
named. A field that is only filled in or written out by serde isn't named, and a test isn't built.

It is built with the reader's own flags, and one more from a wrapper around rustc, since RUSTFLAGS would take the place of
those that its repo sets. It is built as the machine it runs on would have it, with every feature. What is only there on
another isn't seen.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Iterator

MARK = "by typestry: "
LEFT = shutil.ignore_patterns(".git", "target", "node_modules")
ITEM = re.compile(r"\s*pub (struct|enum|type|const) (\w+)")
FIELD = re.compile(r"\s+pub ((?:r#)?\w+): ")
TEXT = r'"(?:[^"\\]|\\.)*"'
RENAMED = re.compile(rf"((?:r#)?\w+) = ({TEXT})")          # in what is read
SAID = re.compile(rf"\s*#\[serde\(rename = ({TEXT})")     # and on what is sent
WHOSE = re.compile(r"\s*// ([a-z][a-z0-9-]*)/(\w+)'s\.$")
OWN = "// Its own."
NAMELESS = "The contract has no name for this."
WRAPPER = '#!/bin/sh\nexec "$@" --force-warn=deprecated\n'


def quoted(text: str) -> str:
    """A string literal: as JSON has it, but for how a control character is said."""
    said = {'"': '\\"', "\\": "\\\\"}
    return '"{}"'.format("".join(said.get(c, c if c.isprintable() else f"\\u{{{ord(c):x}}}") for c in text))


def unquoted(literal: str) -> str:
    """What `quoted` made one of."""
    return re.sub(r"\\(?:u\{(\w+)\}|(.))", lambda found: chr(int(found[1], 16)) if found[1] else found[2], literal[1:-1])


def marked(text: str, service: str) -> tuple[str, dict[str, tuple[str, str]]]:
    """A file written by `python -m gen types`, marked, and what each name in it stands for: "features::Seat" is a document and
    its name for that. A mark says the same of what it is on, so that what the compiler says of it does."""
    lines, names, document, module, item, whose, words = [], {}, service, "", "", ("", ""), {}
    said = text.split("\n")
    for at, line in enumerate(said):
        mark = ""
        if inside := re.match(r"pub mod (\w+) \{", line):
            document, module = inside[1].replace("_", "-"), f"{inside[1]}::"
        elif found := ITEM.match(line):
            kind, item = found.groups()
            above, whose = "".join(said[at - said[at::-1].index(""):at]), (document, item)
            reads = re.search(rf"^\s*reads! \{{ {item} \{{(.*?)\}} \}}$", "\n".join(said[at:]), re.M | re.S) if kind == "struct" else None
            words = {rust: unquoted(word) for rust, word in RENAMED.findall(reads[1])} if reads else {}
            hows = "+".join(how for how, so in (("read", reads or "serde::Deserialize" in above), ("sent", "serde::Serialize" in above)) if so)
            if kind == "const":
                item = "{} {}".format(*map(unquoted, re.findall(TEXT, "".join(said[at:at + 4]))[:2]))
            if NAMELESS not in above:
                names[f"{module}{found[2]}"] = document, item
                mark = f" {document}/{item}"
        elif found := WHOSE.match(line):
            whose = found.groups()
        elif line.strip() == OWN:
            whose = document, item
        elif found := FIELD.match(line):
            renamed = SAID.match(said[at - 1])
            name = unquoted(renamed[1]) if renamed else words.get(found[1], found[1].removeprefix("r#"))
            mark = f"{hows} {whose[0]}/{whose[1]}.{name}"
        if mark:
            lines.append(f"#[deprecated(note = {quoted(MARK + mark)})]")
        lines.append(line)
    return "\n".join(lines), names


def rust(root: Path, crate: Path, files: dict[Path, str]) -> Iterator[tuple[str, str, str, tuple[str, ...]]]:
    """What a crate of the repo's names of its generated `files`, whose documents they are the types of: the document, what it is
    called there, and, when that is a message, the field and whether it is "read" or "sent"."""
    with tempfile.TemporaryDirectory() as folder:
        copy, wrapper = Path(folder) / "repo", Path(folder) / "rustc"
        wrapper.write_text(WRAPPER)
        wrapper.chmod(0o755)
        shutil.copytree(root, copy, ignore=LEFT, symlinks=True)
        for file, service in files.items():
            there = copy / file.relative_to(root)
            there.unlink()      # which may be a link to one that isn't in the copy
            there.write_text(marked(file.read_text(encoding="utf-8"), service)[0], encoding="utf-8")
        done = subprocess.run(["cargo", "check", "--all-features", "--message-format=json", "--quiet"], cwd=copy / crate.relative_to(root),
                              capture_output=True, text=True, env={**os.environ, "RUSTC_WORKSPACE_WRAPPER": str(wrapper), "CARGO_TARGET_DIR": f"{folder}/target"})
        if done.returncode:
            raise RuntimeError(f"cargo said: {(_errors(done.stdout) or done.stderr.strip())[:2000]}")
        written = {file.relative_to(at).as_posix() for file in files for at in (crate, *crate.parents) if at.is_relative_to(root)}     # from its workspace's folder
        for said in _messages(done.stdout):
            _, marks, what = said["message"].partition(f": {MARK}")
            if marks and any(span["is_primary"] and span["file_name"] not in written for span in said["spans"]):
                hows, _, what = what.partition(" ")
                document, _, name = what.partition("/")
                name, _, field = name.partition(".") if hows else (name, "", "")
                yield document, name, field, tuple(hows.split("+")) if hows else ()


def _messages(out: str) -> list[dict[str, Any]]:
    return [said["message"] for said in map(json.loads, out.splitlines()) if said.get("reason") == "compiler-message"]


def _errors(out: str) -> str:
    return " ".join(said["message"] for said in _messages(out) if said["level"] == "error")
