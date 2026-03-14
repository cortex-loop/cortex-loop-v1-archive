from __future__ import annotations

import sys

from ._shared import run_hook


def main(argv: list[str] | None = None) -> int:
    return run_hook(hook_name="PostToolUseFailure", event_name="post_tool_use", argv=argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
