"""Install the collection from a checkout and verify its recorded provenance."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
RECORD = ".skill-software-development-installation.json"


def inventory(root, names):
    files = {}
    for name in sorted(names):
        directory = root / name
        if directory.is_symlink() or not (directory / "SKILL.md").is_file():
            raise ValueError(f"Missing or linked skill: {directory}")
        for path in sorted(directory.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Linked skill resource: {path}")
            if path.is_file():
                files[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def provenance(files):
    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)

    source = str(ROOT)
    commit = None
    modified = None
    if shutil.which("git"):
        checkout = git("rev-parse", "--show-toplevel")
        if checkout.returncode == 0 and Path(checkout.stdout.strip()).resolve() == ROOT:
            remote = git("remote", "get-url", "origin")
            if remote.returncode == 0:
                source = remote.stdout.strip()
                if "://" in source:
                    url = urlsplit(source)
                    source = url._replace(netloc=url.netloc.rsplit("@", 1)[-1],
                                          query="", fragment="").geturl()
            revision = git("rev-parse", "--verify", "HEAD")
            if revision.returncode == 0:
                commit = revision.stdout.strip()
                tracked = git("ls-tree", "-r", "--name-only", commit, "--", "skills/")
                changes = git("diff", "--quiet", commit, "--", "skills/")
                if tracked.returncode or changes.returncode not in (0, 1):
                    raise ValueError("Could not compare the checkout with its base commit")
                paths = {f"skills/{path}" for path in files}
                modified = changes.returncode == 1 or paths != set(tracked.stdout.splitlines())
    return {"source": source, "base_commit": commit, "locally_modified": modified, "sha256": files}


def verify(destination, record):
    files = record["sha256"]
    if not isinstance(files, dict) or record["installed_root"] != str(destination):
        raise ValueError("Invalid installation record or destination")
    names = {path.split("/")[0] for path in files}
    if not names or any(name in ("", ".", "..") for name in names):
        raise ValueError("Invalid skill paths in installation record")
    paths = [str(destination / name) for name in sorted(names)]
    if record.get("installed_paths", paths) != paths:
        raise ValueError("Skill list differs from the recorded paths")
    if inventory(destination, names) != files:
        raise ValueError("Installed files differ from the recorded fingerprints")
    return names


def install(destination, update):
    names = {path.parent.name for path in SOURCE.glob("*/SKILL.md")}
    if not names:
        raise ValueError("No skills found in the source collection")
    files = inventory(SOURCE, names)
    record = provenance(files)
    record.update(installed_root=str(destination),
                  installed_paths=[str(destination / name) for name in sorted(names)])
    destination.mkdir(parents=True, exist_ok=True)
    manifest = destination / RECORD
    previous = json.loads(manifest.read_text()) if manifest.exists() else None
    if previous:
        recorded = verify(destination, previous)
        if recorded != names:
            raise ValueError("The installed and source collections contain different skills")
        if previous["sha256"] != files and not update:
            raise ValueError("Use --update to replace the verified installation")
    if previous and all(previous.get(key) == value for key, value in record.items()):
        return
    if previous:
        history = previous.pop("history", [])
        if "previous_installation" in previous:
            history.append(previous.pop("previous_installation"))
        record["history"] = [*history, previous]
        present = recorded
        existing = previous["sha256"]
    else:
        present = {name for name in names
                   if (destination / name).exists() or (destination / name).is_symlink()}
        existing = inventory(destination, present)
    changed = {path.split("/")[0] for path in existing.keys() | files.keys()
               if files.get(path) != existing.get(path)}
    if not previous and changed & present:
        raise ValueError("Existing skills differ from the checkout and have no verified record")
    with tempfile.TemporaryDirectory(dir=destination) as temporary:
        stage = Path(temporary)
        for name in changed:
            shutil.copytree(SOURCE / name, stage / name)
        expected = {path: digest for path, digest in files.items() if path.split("/")[0] in changed}
        if inventory(stage, changed) != expected:
            raise ValueError("Source changed during installation")
        pending = stage / RECORD
        pending.write_text(json.dumps(record, indent=2) + "\n")
        replaced = []
        try:
            for name in sorted(changed):
                target = destination / name
                if name in present:
                    target.rename(stage / (name + ".previous"))
                replaced.append(name)
                (stage / name).rename(target)
            verify(destination, record)
            pending.replace(manifest)
        except BaseException:
            for name in reversed(replaced):
                target = destination / name
                if target.exists():
                    target.rename(stage / name)
                if name in present:
                    (stage / (name + ".previous")).rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    parser.add_argument("--dest", type=Path, default=home / "skills")
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--update", action="store_true", help="Replace a verified collection")
    actions.add_argument("--verify", action="store_true", help="Check installed files against the record")
    args = parser.parse_args()
    destination = args.dest.expanduser().resolve()
    manifest = destination / RECORD
    try:
        if destination == SOURCE or SOURCE in destination.parents:
            raise ValueError("Choose a destination outside the source skills")
        if not args.verify:
            install(destination, args.update)
        record = json.loads(manifest.read_text())
        names = verify(destination, record)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(f"Verified {len(names)} skills at {record['base_commit'] or 'unknown revision'}")
    print(f"Installation record: {manifest}")


if __name__ == "__main__":
    main()
