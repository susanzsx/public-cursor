from __future__ import annotations

import argparse
import sys

from .deliver import delivery_from_env
from .render import render_html, render_subject
from .runner import demo_heartbeat


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Generate a heartbeat HTML email locally.")
    p.add_argument("--to", action="append", default=[], help="Recipient email (repeatable).")
    p.add_argument("--agent-name", default="Atlas", help="Agent display name.")
    args = p.parse_args(argv)

    to = args.to or ["hiu.tuan.ting@advancegroup.com"]

    report = demo_heartbeat(agent_name=args.agent_name)
    subject = render_subject(report)
    html = render_html(report)

    delivery = delivery_from_env()
    out_path = delivery.deliver(subject=subject, html=html, to=to)
    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
