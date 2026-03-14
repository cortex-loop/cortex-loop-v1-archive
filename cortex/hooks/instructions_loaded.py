from __future__ import annotations

import sys

from cortex.core import CortexKernel

from ._shared import _parse_args, _read_stdin_json


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parse_args(argv)
        if args.adapter is not None:
            raise ValueError(
                "--adapter is no longer supported. Configure [runtime].adapter in cortex.toml."
            )
        payload = _read_stdin_json()
        session_id = str(payload.get("session_id") or "").strip()
        if session_id:
            kernel = CortexKernel(root=args.root, config_path=args.config)
            kernel.ctx.store.ensure_session_start(
                session_id=session_id,
                status="running",
                genome_path=kernel.ctx.genome.source_path,
                metadata={"hook": "InstructionsLoaded", "auto_started": True},
            )
            kernel.ctx.store.record_event(
                session_id=session_id,
                hook="InstructionsLoaded",
                payload=dict(payload),
            )
    except Exception:  # noqa: BLE001
        # Telemetry-only hook: fail open and preserve runtime semantics.
        pass
    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
