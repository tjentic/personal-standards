import json
import shlex
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_registered_session_hook_supplies_the_packaged_rules(tmp_path: Path) -> None:
    manifest = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
    (group,) = manifest["hooks"]["SessionStart"]
    (handler,) = group["hooks"]
    command = [
        arg.replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT))
        for arg in shlex.split(handler["command"])
    ]
    result = subprocess.run(
        command,
        cwd=tmp_path,
        input=json.dumps({"source": "startup", "cwd": str(tmp_path)}),
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )
    rules = ROOT / "standards" / "convention" / "rules.md"
    assert json.loads(result.stdout)["hookSpecificOutput"] == {
        "hookEventName": "SessionStart",
        "additionalContext": rules.read_text(encoding="utf-8"),
    }
    assert list(tmp_path.iterdir()) == []
