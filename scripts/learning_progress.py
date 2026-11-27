"""Prepare or append to a selected standards checkout's Git-excluded learning record."""

import argparse
import os
import stat
import subprocess
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import date
from pathlib import Path
from typing import BinaryIO

FILENAME = "learning-progress.local.md"


class ProgressError(Exception):
    """The selected checkout cannot safely store a local progress record."""


def git(root: Path, env: dict[str, str], *args: str, ok: tuple[int, ...] = (0,)) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        check=False,
        timeout=15,
        env=env,
    )
    if result.returncode not in ok:
        raise ProgressError(
            os.fsdecode(result.stderr).strip() or f"git {args[0]} failed"
        )
    return os.fsdecode(result.stdout).rstrip("\r\n")


@contextmanager
def append_file(path: Path) -> Iterator[BinaryIO]:
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ProgressError(f"expected a regular local file: {path}")
    flags = os.O_CREAT | os.O_RDWR | os.O_APPEND | getattr(os, "O_NOFOLLOW", 0)
    with os.fdopen(os.open(path, flags, 0o600), "a+b") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink > 1:
            raise ProgressError(f"expected a regular file with a single link: {path}")
        yield stream


def save_progress(checkout: Path, observation: str | None, env: dict[str, str]) -> Path:
    root = checkout.resolve(strict=True)
    actual_root = Path(git(root, env, "rev-parse", "--show-toplevel")).resolve()
    if root != actual_root or not any(
        entry.is_file() for entry in (root / "standards").glob("*/*.md")
    ):
        raise ProgressError("select the root of the local standards checkout")
    if git(root, env, "ls-files", "--cached", "--", FILENAME):
        raise ProgressError(f"{FILENAME} is already tracked or staged in this checkout")

    exclude = Path(
        git(
            root,
            env,
            "rev-parse",
            "--path-format=absolute",
            "--git-path",
            "info/exclude",
        )
    )
    if exclude.parent.is_symlink():
        raise ProgressError(f"Git's info directory is redirected: {exclude.parent}")
    exclude.parent.mkdir(exist_ok=True)
    rule = f"/{FILENAME}".encode()
    with append_file(exclude) as stream:
        stream.seek(0)
        content = stream.read()
        if rule not in content.splitlines():
            prefix = b"\n" if content and not content.endswith(b"\n") else b""
            stream.write(prefix + rule + b"\n")
    if git(root, env, "check-ignore", "--", FILENAME, ok=(0, 1)) != FILENAME:
        raise ProgressError(f"a higher-priority Git rule exposes {FILENAME}")

    path = root / FILENAME
    with append_file(path) as stream:
        if observation is not None:
            # One append preserves other sessions' entries and any existing Markdown.
            prefix = b"\n" if os.fstat(stream.fileno()).st_size else b""
            entry = f"- {date.today().isoformat()} — {observation}\n"
            stream.write(prefix + entry.encode("utf-8"))
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "checkout", type=Path, help="explicit local standards checkout root"
    )
    parser.add_argument(
        "--record", action="store_true", help="append one observation from stdin"
    )
    args = parser.parse_args()
    try:
        observation = None
        if args.record:
            lines = sys.stdin.read().strip().splitlines()
            if len(lines) != 1:
                raise ProgressError(
                    "supply one nonempty line describing the learner's answer"
                )
            observation = lines[0]
        # A caller can be running inside another Git operation with its own index.
        env = os.environ.copy()
        for key in ("GIT_DIR", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
            env.pop(key, None)
        path = save_progress(args.checkout, observation, env)
    except (ProgressError, OSError, subprocess.TimeoutExpired) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
