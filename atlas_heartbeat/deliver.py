from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class FileOutboxDelivery:
    outbox_dir: Path

    def deliver(self, *, subject: str, html: str, to: list[str]) -> Path:
        self.outbox_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        safe = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in subject)[:80]
        filename = f"{ts}__{safe or 'heartbeat'}.html"
        path = self.outbox_dir / filename

        header = (
            "<!--\n"
            f"to: {', '.join(to)}\n"
            f"subject: {subject}\n"
            f"generated_at_utc: {ts}\n"
            "-->\n"
        )
        path.write_text(header + html, encoding="utf-8")
        return path


def delivery_from_env() -> FileOutboxDelivery:
    outbox = os.environ.get("ATLAS_OUTBOX_DIR", "outbox")
    return FileOutboxDelivery(outbox_dir=Path(outbox))
