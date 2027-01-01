"""Foreground capture from an explicitly selected public JSONL export."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

LOCAL = Path(".local")
SETTINGS = LOCAL / "skill-debug.json"
LEVELS = ("off", "cost", "steps", "full")
SKILLS = ("intent-frame", "intent-evaluate", "plan-change", "implement-change",
          "skill-debug", "skill-debug-evaluate")


def identifier(value):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) or len(value) > 100:
        raise ValueError("Expected a lowercase kebab-case ID")
    return value


def ordinal(value):
    if type(value) is not int or value < 0:
        raise ValueError("Expected a nonnegative ordinal")
    return value


@contextmanager
def locked():
    LOCAL.mkdir(mode=0o700, exist_ok=True)
    if LOCAL.is_symlink():
        raise ValueError("Use a real .local directory")
    fd = os.open(LOCAL, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def prepare_local():
    """Guard private data against tracked files and accidental staging."""
    if not shutil.which("git"):
        if any((parent / ".git").exists() for parent in (Path.cwd(), *Path.cwd().parents)):
            raise ValueError("Git is required to verify this checkout")
        return
    root = git("rev-parse", "--show-toplevel")
    if root.returncode:
        if Path(".git").exists() or "not a git repository" not in root.stderr:
            raise ValueError("Cannot establish the Git working tree")
        return
    if Path(root.stdout.strip()).resolve() != Path.cwd():
        raise ValueError("Run from the project root")
    tracked = git("ls-files", "--", ".local/")
    if tracked.returncode or tracked.stdout:
        raise ValueError("Check for tracked files under .local before proceeding")
    if git("check-ignore", "-q", "--", ".local/").returncode == 1:
        exclude = git("rev-parse", "--git-path", "info/exclude")
        if exclude.returncode:
            raise ValueError("Cannot locate local excludes")
        path = Path(exclude.stdout.strip())
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as target:
            target.write("\n/.local/\n")
    if git("check-ignore", "-q", "--", ".local/").returncode:
        raise ValueError("Cannot verify local exclusion")


def read(path, default):
    if path.is_symlink():
        raise ValueError("Refusing a linked settings or log file")
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w",
                                     encoding="utf-8") as output:
        try:
            json.dump(data, output, indent=2, ensure_ascii=False)
            output.write("\n")
            output.close()
            os.replace(output.name, path)
        finally:
            Path(output.name).unlink(missing_ok=True)
    if read(path, None) != data:
        raise ValueError("Could not verify saved data")


def settings():
    if LOCAL.is_symlink():
        raise ValueError("Use a real .local directory")
    config = read(SETTINGS, {"level": "off"})
    if not isinstance(config, dict) or config.get("level") not in LEVELS:
        raise ValueError("Unknown tracking level")
    if set(config) == {"level"}:
        return config
    if set(config) != {"level", "source", "session", "start"} or config["level"] == "off":
        raise ValueError("Invalid settings")
    identifier(config["session"])
    ordinal(config["start"])
    if not Path(config["source"]).is_absolute():
        raise ValueError("Expected an absolute source path")
    return config


def configure(args):
    config = {"level": args.level}
    if any(v is not None for v in (args.source, args.session, args.start)):
        if args.level == "off" or not args.source or not args.session or args.start is None:
            raise ValueError("Active source requires --source, --session and --start")
        config.update(source=str(Path(args.source).resolve(strict=True)),
                      session=args.session, start=ordinal(args.start))
    save(SETTINGS, config)
    return config


def source_rows(config):
    """Yield only rows in the authorized session and current activation."""
    with open(config["source"], encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            if row["session_id"] == config["session"] and ordinal(row["ordinal"]) >= config["start"]:
                yield row


def bounds(config, session):
    """Expose source positions without sending bodies to the agent."""
    if session != config.get("session"):
        raise ValueError("No configured export for this session")
    positions = [row["ordinal"] for row in source_rows(config)]
    return dict(session=session, start=config["start"], stop=max(positions) + 1 if positions else None)


def project(row, level):
    kind = row["type"]
    result = {"ordinal": row["ordinal"], "type": kind}
    if kind == "usage":
        result["response_id"] = row["response_id"]
        counts = row["counts"]
        if counts is None:
            result["counts"] = None
        else:
            incoming = ordinal(counts["input_tokens"])
            cached = ordinal(counts["cached_input_tokens"])
            outgoing = ordinal(counts["output_tokens"])
            if cached > incoming:
                raise ValueError("Cached input exceeds input")
            result["counts"] = dict(input_tokens=incoming, cached_input_tokens=cached,
                                    output_tokens=outgoing, total_tokens=incoming + outgoing)
    elif level == "full" and kind == "message" and row["role"] in ("user", "assistant"):
        result.update(id=row["id"], role=row["role"], text=row["text"])
    elif level == "full" and kind == "tool":
        result.update(id=row["id"], name=row["name"], input=row["input"], output=row["output"])
    else:
        return None
    return result


def identity(record):
    key = record.get("response_id", record.get("id"))
    if not isinstance(key, str) or not key:
        raise ValueError("Missing record identity")
    return record["type"], key


def capture(config, args, event, seen):
    if "source" not in config or args.session != config["session"]:
        event["gaps"].append("No configured export for this session")
        return
    if args.start is None or args.stop is None:
        event["gaps"].append("No confirmed source window supplied")
        return
    event.update(source=config["source"], start=args.start, stop=args.stop)
    observed = set()
    available = set()
    for row in source_rows(config):
        index = row["ordinal"]
        if not args.start <= index < args.stop:
            continue
        observed.add(index)
        if row["confirmed"] is not True:
            event["gaps"].append(f"Unconfirmed ordinal {index}")
            continue
        item = project(row, config["level"])
        if item is None:
            continue
        available.add(item["type"])
        key = identity(item)
        if key in seen:
            if item["type"] != "usage" or item["counts"] is None:
                continue
            previous = seen[key]["counts"]
            if previous is not None:
                if previous != item["counts"]:
                    event["gaps"].append(f"Conflicting usage at ordinal {index}")
                continue
        seen[key] = item
        event["records"].append(item)
        if item.get("counts", True) is None:
            event["gaps"].append(f"Usage unavailable at ordinal {index}")
    if len(observed) != args.stop - args.start:
        event["gaps"].append("Source window has missing ordinals")
    event["records"].sort(key=lambda row: row["ordinal"])
    if "usage" not in available:
        event["gaps"].append("No usage in window")
    if config["level"] == "full" and not available.intersection({"message", "tool"}):
        event["gaps"].append("No public exchanges in window")


def record(args, config):
    level = config["level"]
    if args.work == "sessions":
        raise ValueError("The work ID sessions is reserved")
    if args.start is not None or args.stop is not None:
        if (args.start is None or args.stop is None or args.session != config.get("session")
                or not config["start"] <= args.start < args.stop):
            raise ValueError("Supply a nonempty window within the active source boundary")
    directory = LOCAL
    for part in ("debug", args.work or "sessions", args.session):
        directory /= part
        if directory.is_symlink():
            raise ValueError("Refusing linked log directory")
        directory.mkdir(mode=0o700, exist_ok=True)
    path = directory / "events.json"
    events = read(path, [])
    event = dict(skill=args.skill, run=args.run, phase=args.phase, level=level,
                 timestamp=datetime.now(timezone.utc).isoformat(), records=[], gaps=[])
    if args.shared:
        event["shared"] = True
    if level in ("steps", "full") and args.note:
        event["note"] = args.note
    seen = {identity(row): row for entry in events if entry.get("source") == config.get("source")
            for row in entry["records"]}
    try:
        capture(config, args, event, seen)
    except (OSError, ValueError, KeyError, TypeError) as error:
        event["records"] = []
        event["gaps"].append(f"Capture failed: {type(error).__name__}")
    events.append(event)
    save(path, events)
    return dict(path=str(path), level=level, records=len(event["records"]), gaps=event["gaps"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status")
    window = commands.add_parser("bounds", help="Show available export positions without bodies")
    window.add_argument("--session", required=True, type=identifier)
    commands.add_parser("prepare", help="Verify local storage before writing work files")
    setup = commands.add_parser("set")
    setup.add_argument("level", choices=LEVELS)
    setup.add_argument("--source")
    setup.add_argument("--session", type=identifier)
    setup.add_argument("--start", type=int)
    checkpoint = commands.add_parser("record")
    checkpoint.add_argument("skill", choices=SKILLS)
    checkpoint.add_argument("--session", required=True, type=identifier)
    checkpoint.add_argument("--work", type=identifier)
    checkpoint.add_argument("--run", required=True, type=identifier)
    checkpoint.add_argument("--phase", required=True, choices=("start", "checkpoint", "finish"))
    checkpoint.add_argument("--note")
    checkpoint.add_argument("--shared", action="store_true",
                            help="Mark a window whose usage spans multiple skills")
    checkpoint.add_argument("--start", type=int)
    checkpoint.add_argument("--stop", type=int)
    args = parser.parse_args()
    try:
        if args.command == "status":
            result = settings()
        elif args.command == "bounds":
            result = bounds(settings(), args.session)
        else:
            with locked():
                if args.command == "record":
                    config = settings()
                    result = config
                    if config["level"] != "off":
                        prepare_local()
                        result = record(args, config)
                elif args.command == "set":
                    prepare_local()
                    result = configure(args)
                else:
                    prepare_local()
                    result = {"local": str(LOCAL)}
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"Cannot apply tracking: {error}")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
