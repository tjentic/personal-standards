import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "learning_progress.py"
NAME = "learning-progress.local.md"


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=True,
        timeout=15,
    )
    return result.stdout.rstrip("\r\n")


def run_helper(
    root: Path, observation: str | None = None
) -> subprocess.CompletedProcess[str]:
    args = [sys.executable, str(SCRIPT), str(root)]
    if observation is not None:
        args.append("--record")
    return subprocess.run(
        args, input=observation, capture_output=True, check=False, text=True, timeout=15
    )


@pytest.fixture
def stack(tmp_path: Path) -> Path:
    name = "stack checkout"
    git(tmp_path, "init", name)
    root = tmp_path / name
    git(root, "config", "core.hooksPath", str(tmp_path / "unused-hooks"))
    example = root / "standards" / "convention" / "imports.md"
    example.parent.mkdir(parents=True)
    example.write_text("# Imports\n", encoding="utf-8")
    return root


def test_local_exclude_and_appends_preserve_existing_files(stack: Path) -> None:
    exclude = Path(
        git(stack, "rev-parse", "--path-format=absolute", "--git-path", "info/exclude")
    )
    exclude.write_bytes(b"# existing exclusions\r\n/other-local-file")
    record = stack / NAME
    record.write_text("# Existing progress", encoding="utf-8")
    assert run_helper(stack).returncode == 0
    result = run_helper(stack, "Explained why imports form a cycle.")
    assert result.returncode == 0, result.stderr
    assert Path(result.stdout.strip()) == record
    assert record.read_text(encoding="utf-8").startswith("# Existing progress\n- ")
    assert record.read_text(encoding="utf-8").endswith(
        "Explained why imports form a cycle.\n"
    )
    assert (
        exclude.read_bytes()
        == b"# existing exclusions\r\n/other-local-file\n/learning-progress.local.md\n"
    )
    assert git(stack, "status", "--porcelain", "--", NAME) == ""


def test_refuses_an_indexed_record(stack: Path) -> None:
    record = stack / NAME
    record.write_text("Shared file", encoding="utf-8")
    git(stack, "add", "--force", NAME)
    result = run_helper(stack, "New observation")
    assert result.returncode != 0
    assert "tracked or staged" in result.stderr
    assert record.read_text(encoding="utf-8") == "Shared file"


def test_uses_selected_checkout_index_even_inside_another_git_operation(
    stack: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    record = stack / NAME
    record.write_bytes(b"tracked")
    git(stack, "add", "--force", NAME)
    monkeypatch.setenv("GIT_INDEX_FILE", str(tmp_path / "another-index"))
    result = run_helper(stack, "New observation")
    assert result.returncode != 0
    assert "tracked or staged" in result.stderr
    assert record.read_bytes() == b"tracked"


def test_refuses_higher_priority_unignore_rule(stack: Path) -> None:
    (stack / ".gitignore").write_text(f"!/{NAME}\n", encoding="utf-8")
    result = run_helper(stack, "New observation")
    assert result.returncode != 0
    assert "Git rule exposes" in result.stderr
    assert not (stack / NAME).exists()


def test_requires_an_explicit_standards_root_and_one_observation(
    stack: Path, tmp_path: Path
) -> None:
    consumer = tmp_path / "consumer"
    git(tmp_path, "init", str(consumer))
    for invalid in (stack / "standards", consumer):
        assert run_helper(invalid, "Wrong destination").returncode != 0
        assert not (invalid / NAME).exists()
    for invalid_answer in ("", "first\nsecond"):
        assert run_helper(stack, invalid_answer).returncode != 0
    assert not (stack / NAME).exists()


def test_existing_progress_symlink_is_preserved(stack: Path, tmp_path: Path) -> None:
    other = tmp_path / "other.md"
    other.write_text("A separate file", encoding="utf-8")
    try:
        (stack / NAME).symlink_to(other)
    except OSError as error:
        pytest.skip(f"this environment cannot create a symlink: {error}")
    result = run_helper(stack, "New observation")
    assert result.returncode != 0
    assert other.read_text(encoding="utf-8") == "A separate file"


def test_linked_worktree_keeps_note_local_to_selected_checkout(
    stack: Path, tmp_path: Path
) -> None:
    git(stack, "add", "standards")
    git(
        stack,
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-m",
        "Fixture",
    )
    linked = tmp_path / "linked"
    git(stack, "worktree", "add", "--detach", str(linked))
    assert (linked / ".git").is_file()
    result = run_helper(linked, "Recognizes an import cycle.")
    assert result.returncode == 0, result.stderr
    assert (linked / NAME).is_file()
    assert not (stack / NAME).exists()
    assert git(linked, "status", "--porcelain", "--", NAME) == ""
