from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any, Mapping, Sequence


@dataclass(frozen=True)
class CommandResult:
    command: str
    cwd: str | None = None
    exit_code: int | None = None
    stdout: str = ""
    stderr: str = ""
    duration_ms: int | None = None


@dataclass(frozen=True)
class MetricRow:
    name: str
    value: str
    notes: str = ""


@dataclass(frozen=True)
class Failure:
    title: str
    details: str


@dataclass(frozen=True)
class HeartbeatReport:
    agent_name: str = "Atlas"
    heartbeat_id: str = ""
    summary_line: str = ""
    started_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    finished_at: datetime | None = None
    commands: Sequence[CommandResult] = field(default_factory=list)
    metrics: Sequence[MetricRow] = field(default_factory=list)
    failures: Sequence[Failure] = field(default_factory=list)
    next_steps: Sequence[str] = field(default_factory=list)
    files_created: Sequence[str] = field(default_factory=list)
    extra: Mapping[str, Any] = field(default_factory=dict)
