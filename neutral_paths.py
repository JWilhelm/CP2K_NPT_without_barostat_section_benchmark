#!/usr/bin/env python3
"""Replace the cluster account name, the node names and the scratch path in all text files of this folder.

CP2K prints them in the header and at the end of every output. They become `user`, `node` and `/scratch/...`.

usage: python3 neutral_paths.py <account name>
"""
import io
import re
import sys
import tarfile
from pathlib import Path

ACCOUNT = sys.argv[1]
HERE = Path(__file__).resolve().parent
TEXT_SUFFIXES = {".out", ".stdout", ".log", ".sh", ".py", ".md", ".txt", ".inp", ".inc", ".ener", ".xyz", ".restart_sections"}

NODE_LINE = re.compile(r"^(.*(?:PROGRAM STARTED ON|PROGRAM RAN ON|CP2K\| Program compiled on))(\s+)(\S+)$")
USER_LINE = re.compile(r"^(.*(?:PROGRAM STARTED BY|PROGRAM RAN BY))(\s+)(\S+)$")
FOLDER_LINE = re.compile(
    r"^(.*(?:PROGRAM STARTED IN|PROGRAM STOPPED IN|CP2K\| Program compiled in|CP2K\| Program executable"
    r"|CP2K\| Data directory path))(\s+)(/\S+)$"
)
# a folder that does not fit into one line is continued on lines that hold nothing else
CONTINUATION_LINE = re.compile(r"^(?: CP2K\|)?\s{20,}\S+$")
SCRATCH_PATH = re.compile(r"/scratch/[^\s\"']*")


def right_aligned(label, old_gap, old_value, new_value):
    return label + " " * max(1, len(old_gap) + len(old_value) - len(new_value)) + new_value


def neutral_text(text):
    lines_out = []
    inside_folder = False
    for line in text.split("\n"):
        if inside_folder and CONTINUATION_LINE.match(line):
            continue
        inside_folder = False
        match = NODE_LINE.match(line)
        if match:
            line = right_aligned(match.group(1), match.group(2), match.group(3), "node")
        match = USER_LINE.match(line)
        if match:
            line = right_aligned(match.group(1), match.group(2), match.group(3), "user")
        match = FOLDER_LINE.match(line)
        if match:
            line = match.group(1) + match.group(2) + "/scratch/..."
            inside_folder = True
        line = SCRATCH_PATH.sub("/scratch/...", line).replace(ACCOUNT, "user")
        lines_out.append(line)
    return "\n".join(lines_out)


def neutral_archive(path):
    members = []
    with tarfile.open(path, "r:gz") as archive:
        for member in archive.getmembers():
            data = archive.extractfile(member).read()
            members.append((member, neutral_text(data.decode("utf-8", errors="replace")).encode()))
    with tarfile.open(path, "w:gz") as archive:
        for member, data in members:
            member.size = len(data)
            member.uname = member.gname = "user"
            archive.addfile(member, io.BytesIO(data))


changed = 0
for path in sorted(HERE.rglob("*")):
    if ".git" in path.parts or not path.is_file() or path.name == "neutral_paths.py":
        continue
    if path.name.endswith(".tar.gz"):
        neutral_archive(path)
        changed += 1
    elif path.suffix in TEXT_SUFFIXES:
        old = path.read_text(errors="replace")
        new = neutral_text(old)
        if new != old:
            path.write_text(new)
            changed += 1
print(f"{changed} files and archives rewritten")
