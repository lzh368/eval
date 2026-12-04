#!/usr/bin/env python3
"""Materialize the pinned FrontierHarness v1.1 task files. Run with Python 3.11+."""

import argparse
from hashlib import file_digest
import json
import os
from pathlib import Path
from shutil import copyfile
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def git(directory, *arguments):
    return subprocess.run(
        ["git", "-C", str(directory), *arguments],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
        env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1", "GIT_TERMINAL_PROMPT": "0"},
    ).stdout.strip()


def checkout(source_name, source, task_names, scratch):
    path = ROOT / "sources" / source_name
    if not (path / ".git").exists():
        path = scratch / source_name
        path.mkdir()
        git(path, "init", "--quiet")
        git(path, "remote", "add", "origin", source["url"])
        git(path, "config", "remote.origin.promisor", "true")
        git(path, "config", "remote.origin.partialclonefilter", "blob:none")
        git(
            path, "sparse-checkout", "set", "--cone",
            *(f"{source['task_root']}/{name}" for name in task_names),
        )
        git(
            path, "-c", "protocol.version=2", "fetch", "--quiet", "--no-tags",
            "--no-recurse-submodules", "--depth=1", "--filter=blob:none", "origin", source["commit"],
        )
        git(path, "checkout", "--quiet", "--detach", "FETCH_HEAD")
    if git(path, "rev-parse", "HEAD") != source["commit"]:
        raise ValueError(f"{source_name} is not at its pinned commit")
    return path / source["task_root"]


def materialize(output):
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    dataset = json.loads((ROOT / "dataset.json").read_text(encoding="utf-8"))
    tasks = dataset["tasks"]
    with TemporaryDirectory(prefix=".frontier-prep-", dir=output.parent) as temp:
        scratch = Path(temp)
        inputs = {
            source_name: checkout(
                source_name,
                source,
                [name for name, task in tasks.items() if task["source"] == source_name],
                scratch,
            )
            for source_name, source in dataset["sources"].items()
        }
        destination = scratch / "release"
        for name, task in tasks.items():
            overrides = set(task["overrides"])
            for filename, expected in task["files"].items():
                tree = ROOT / "tasks" if filename in overrides else inputs[task["source"]]
                source = tree / name / filename
                target = destination / name / filename
                if not target.resolve().is_relative_to(destination):
                    raise ValueError(f"invalid task path: {name}/{filename}")
                if not source.resolve().is_relative_to(tree.resolve()) or not source.is_file():
                    raise ValueError(f"missing or invalid input: {name}/{filename}")
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(source, target)
                with target.open("rb") as content:
                    checksum = file_digest(content, "sha256").hexdigest()
                if checksum != expected["sha256"]:
                    raise ValueError(f"SHA-256 mismatch: {name}/{filename}")
                target.chmod(0o755 if expected["executable"] else 0o644)
        destination.rename(output)
    print(f"Prepared {len(tasks)} Harbor tasks at {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    materialize(args.output.absolute())
