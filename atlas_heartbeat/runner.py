from __future__ import annotations

import subprocess
import time
from dataclasses import replace
from datetime import UTC, datetime

from .models import CommandResult, HeartbeatReport, MetricRow


def run_command(command: str, *, cwd: str | None = None, timeout_s: int = 60) -> CommandResult:
    started = time.perf_counter()
    proc = subprocess.run(
        command,
        shell=True,
        cwd=cwd,
        text=True,
        capture_output=True,
        timeout=timeout_s,
    )
    dur_ms = int((time.perf_counter() - started) * 1000)
    return CommandResult(
        command=command,
        cwd=cwd,
        exit_code=proc.returncode,
        stdout=proc.stdout,
        stderr=proc.stderr,
        duration_ms=dur_ms,
    )


def demo_heartbeat(*, agent_name: str = "Atlas") -> HeartbeatReport:
    report = HeartbeatReport(
        agent_name=agent_name,
        heartbeat_id=datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ"),
        summary_line="Generated a local heartbeat email (demo).",
        started_at=datetime.now(UTC),
    )

    cmds: list[CommandResult] = []
    cmds.append(run_command("python3 -V"))
    cmds.append(run_command("uname -a"))
    cmds.append(run_command("git status -sb"))

    metrics = [
        MetricRow(name="commands_run", value=str(len(cmds)), notes="demo runner"),
        MetricRow(
            name="nonzero_exit_codes",
            value=str(sum(1 for c in cmds if (c.exit_code or 0) != 0)),
            notes="should be 0 in a healthy environment",
        ),
    ]

    report = replace(report, commands=cmds, metrics=metrics, finished_at=datetime.now(UTC))
    return report
