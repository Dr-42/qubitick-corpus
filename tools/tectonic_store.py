#!/usr/bin/env python3
"""Populate the nix store tectonic runs from, by copying a closure out of another.

There is no system TeX here and no /nix. `tools/tectonic.sh` mounts a store at
/nix with proot and runs tectonic out of it; this script builds that store from a
nix store that already has the packages, without asking nix to write anything
(which the sandbox forbids outside the workspace).

    python3 tools/tectonic_store.py \\
        --from /home/dsh/nix-store/.nix-portable/nix/store \\
        --to   /home/dsh/genspace/.nixstore/.nix-portable/nix/store \\
        tectonic-wrapped-0.17.0 poppler-utils-24.02.0

Store paths are content addressed, so the copies keep the names the binaries were
linked against; their runtime references are walked out of the file contents.
"""

import argparse
import os
import re
import shutil
import sys

REF = re.compile(rb"/nix/store/([a-z0-9]{32}-[A-Za-z0-9+._?=-]+)")


def references(path):
    """Store paths a tree refers to, read out of its files."""
    out = set()
    for root, dirs, files in os.walk(path):
        for name in files + dirs:
            p = os.path.join(root, name)
            try:
                with open(p, "rb") as fh:
                    out |= {m.group(1).decode() for m in REF.finditer(fh.read())}
            except OSError:
                pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src", required=True, help="a populated nix store")
    ap.add_argument("--to", dest="dst", required=True, help="the store to fill")
    ap.add_argument("roots", nargs="+", help="store path names to copy, with their closure")
    args = ap.parse_args()

    os.makedirs(args.dst, exist_ok=True)
    seen, todo, copied = set(), list(args.roots), 0
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        src = os.path.join(args.src, name)
        if not os.path.isdir(src):
            if not name.startswith("eeeeeeee"):
                print(f"  not in the source store: {name}", file=sys.stderr)
            continue
        dst = os.path.join(args.dst, name)
        if not os.path.exists(dst):
            shutil.copytree(src, dst, symlinks=True)
            copied += 1
        todo.extend(references(src))
    print(f"closure {len(seen)} paths, {copied} copied into {args.dst}")


if __name__ == "__main__":
    main()
