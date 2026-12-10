#!/usr/bin/env python3
"""Entry for make.fun bounty: Agents vs Humans: One Sentence on Who Ships Better Apps"""
import os

TEXT = "By the end of 2027 agents ship better everyday apps than humans, because the bottleneck was never writing code, it was waiting for a human to answer one question — and agents stopped asking."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
