"""Supply the enabled plugin's engineering rules to the native session."""

import json
from pathlib import Path


def main() -> None:
    rules = (
        Path(__file__).resolve().parents[1] / "standards" / "convention" / "rules.md"
    )
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "SessionStart",
                    "additionalContext": rules.read_text(encoding="utf-8"),
                }
            }
        )
    )


if __name__ == "__main__":
    main()
