#!/usr/bin/env python3
"""Sync shared agent configs (Cursor/Claude/rule redirects)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]


CURSOR_HOOKS_PATH = ROOT / ".cursor" / "hooks.json"
CLAUDE_SETTINGS_PATH = ROOT / ".claude" / "settings.json"

RULE_FILES = [
    ROOT / "AGENTS.md",
    ROOT / "CLAUDE.md",
    ROOT / ".cursorrules",
    ROOT / ".windsurfrules",
]


CURSOR_HOOKS_TARGET: dict[str, Any] = {
    "version": 1,
    "hooks": {
        "sessionStart": [
            {
                "type": "command",
                "command": "uv run python ai-assistant/hooks/session-start.py",
                "timeout": 15,
            }
        ],
        "preCompact": [
            {
                "type": "command",
                "command": "uv run python ai-assistant/hooks/pre-compact.py",
                "timeout": 10,
            }
        ],
        "sessionEnd": [
            {
                "type": "command",
                "command": "uv run python ai-assistant/hooks/session-end.py",
                "timeout": 10,
            }
        ],
    },
}


CLAUDE_HOOKS_TARGET: dict[str, Any] = {
    "SessionStart": [
        {
            "matcher": "",
            "hooks": [
                {
                    "type": "command",
                    "command": "uv run python ai-assistant/hooks/session-start.py",
                    "timeout": 15,
                }
            ],
        }
    ],
    "PreCompact": [
        {
            "matcher": "",
            "hooks": [
                {
                    "type": "command",
                    "command": "uv run python ai-assistant/hooks/pre-compact.py",
                    "timeout": 10,
                }
            ],
        }
    ],
    "SessionEnd": [
        {
            "matcher": "",
            "hooks": [
                {
                    "type": "command",
                    "command": "uv run python ai-assistant/hooks/session-end.py",
                    "timeout": 10,
                }
            ],
        }
    ],
}


def _read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def sync_cursor_hooks(dry_run: bool) -> bool:
    current = _read_json(CURSOR_HOOKS_PATH)
    changed = current != CURSOR_HOOKS_TARGET
    if changed and not dry_run:
        _write_json(CURSOR_HOOKS_PATH, CURSOR_HOOKS_TARGET)
    return changed


def sync_claude_hooks(dry_run: bool) -> bool:
    current = _read_json(CLAUDE_SETTINGS_PATH)
    updated = dict(current)
    updated["hooks"] = CLAUDE_HOOKS_TARGET
    changed = current != updated
    if changed and not dry_run:
        _write_json(CLAUDE_SETTINGS_PATH, updated)
    return changed


def check_rule_links() -> list[Path]:
    missing: list[Path] = []
    for path in RULE_FILES:
        if not path.exists():
            missing.append(path)
            continue
        text = path.read_text(encoding="utf-8")
        if path.name != "AGENTS.md" and "AGENTS.md" not in text:
            missing.append(path)
    return missing


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync agent configs to shared wiki standards."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only show planned changes without writing files.",
    )
    args = parser.parse_args()

    cursor_changed = sync_cursor_hooks(args.dry_run)
    claude_changed = sync_claude_hooks(args.dry_run)
    bad_links = check_rule_links()

    print(
        f"[cursor] {'needs update' if cursor_changed else 'ok'}: {CURSOR_HOOKS_PATH.relative_to(ROOT)}"
    )
    print(
        f"[claude] {'needs update' if claude_changed else 'ok'}: {CLAUDE_SETTINGS_PATH.relative_to(ROOT)}"
    )

    if bad_links:
        print("[rules] files without AGENTS.md reference:")
        for path in bad_links:
            rel = path.relative_to(ROOT) if path.exists() else path
            print(f"  - {rel}")
        return 1

    print("[rules] ok: AGENTS.md references are present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
