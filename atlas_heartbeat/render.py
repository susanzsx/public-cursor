from __future__ import annotations

import html
from datetime import datetime, timezone

from .models import HeartbeatReport


def _fmt_dt(dt: datetime | None) -> str:
     if not dt:
         return "—"
     if dt.tzinfo is None:
         dt = dt.replace(tzinfo=timezone.utc)
     return dt.isoformat(timespec="seconds")


def _esc(s: str) -> str:
     return html.escape(s, quote=True)


def render_subject(report: HeartbeatReport) -> str:
     prefix = f"[{report.agent_name}]"
     if report.summary_line.strip():
         return f"{prefix} Heartbeat: {report.summary_line.strip()}"
     if report.heartbeat_id.strip():
         return f"{prefix} Heartbeat {report.heartbeat_id.strip()}"
     return f"{prefix} Heartbeat"


def render_html(report: HeartbeatReport) -> str:
     # Keep this pure: no external dependencies, deterministic output for testing.
     started = _fmt_dt(report.started_at)
     finished = _fmt_dt(report.finished_at)
 
     cmd_rows = []
     for i, c in enumerate(report.commands, start=1):
         meta = []
         if c.cwd:
             meta.append(f"cwd={c.cwd}")
         if c.exit_code is not None:
             meta.append(f"exit={c.exit_code}")
         if c.duration_ms is not None:
             meta.append(f"t={c.duration_ms}ms")
         meta_line = (" (" + ", ".join(meta) + ")") if meta else ""
         block = (
             f"<div style='margin:12px 0'>"
             f"<div style='font-weight:600'>Command #{i}{_esc(meta_line)}</div>"
             f"<pre style='background:#0b1020;color:#e6edf3;padding:12px;border-radius:8px;"
             f"overflow:auto;white-space:pre-wrap;word-break:break-word'>"
             f"$ {_esc(c.command)}\n"
             f"{_esc(c.stdout)}"
         )
         if c.stderr.strip():
             block += f"\n--- stderr ---\n{_esc(c.stderr)}"
         block += "</pre></div>"
         cmd_rows.append(block)
 
     metrics_table = ""
     if report.metrics:
         rows = []
         for m in report.metrics:
             rows.append(
                 "<tr>"
                 f"<td style='padding:8px;border-bottom:1px solid #e5e7eb'>{_esc(m.name)}</td>"
                 f"<td style='padding:8px;border-bottom:1px solid #e5e7eb;font-weight:600'>{_esc(m.value)}</td>"
                 f"<td style='padding:8px;border-bottom:1px solid #e5e7eb;color:#374151'>{_esc(m.notes)}</td>"
                 "</tr>"
             )
         metrics_table = (
             "<table style='width:100%;border-collapse:collapse'>"
             "<thead>"
             "<tr>"
             "<th style='text-align:left;padding:8px;border-bottom:2px solid #111827'>Metric</th>"
             "<th style='text-align:left;padding:8px;border-bottom:2px solid #111827'>Value</th>"
             "<th style='text-align:left;padding:8px;border-bottom:2px solid #111827'>Notes</th>"
             "</tr>"
             "</thead>"
             "<tbody>"
             + "".join(rows)
             + "</tbody></table>"
         )
 
     failures_html = ""
     if report.failures:
         items = []
         for f in report.failures:
             items.append(
                 "<div style='margin:10px 0;padding:10px;border:1px solid #fecaca;"
                 "background:#fff1f2;border-radius:8px'>"
                 f"<div style='font-weight:700;color:#9f1239'>{_esc(f.title)}</div>"
                 f"<pre style='margin:8px 0 0;background:#ffffff;color:#111827;"
                 f"white-space:pre-wrap;word-break:break-word'>{_esc(f.details)}</pre>"
                 "</div>"
             )
         failures_html = "".join(items)
 
     next_steps_html = ""
     if report.next_steps:
         lis = "".join(f"<li>{_esc(s)}</li>" for s in report.next_steps)
         next_steps_html = f"<ul style='margin:8px 0 0;padding-left:20px'>{lis}</ul>"
 
     files_html = ""
     if report.files_created:
         lis = "".join(f"<li><code>{_esc(p)}</code></li>" for p in report.files_created)
         files_html = f"<ul style='margin:8px 0 0;padding-left:20px'>{lis}</ul>"
 
     summary = _esc(report.summary_line) if report.summary_line.strip() else "—"
 
     return f"""
 <div style="font-family:ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial;max-width:760px;margin:0 auto">
   <div style="padding:18px;border:1px solid #e5e7eb;border-radius:12px">
     <div style="display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap">
       <div style="font-size:18px;font-weight:800;color:#111827">[{_esc(report.agent_name)}] Heartbeat</div>
       <div style="font-size:12px;color:#6b7280">started: {started} · finished: {finished}</div>
     </div>
 
     <div style="margin-top:10px;padding:12px;border-radius:10px;background:#f9fafb;border:1px solid #eef2f7">
       <div style="font-size:12px;color:#6b7280">One-line summary</div>
       <div style="font-size:14px;font-weight:700;color:#111827;margin-top:4px">{summary}</div>
     </div>
 
     <h3 style="margin:18px 0 8px;font-size:14px;color:#111827">What I did</h3>
     {("".join(cmd_rows) if cmd_rows else "<div style='color:#6b7280'>—</div>")}
 
     <h3 style="margin:18px 0 8px;font-size:14px;color:#111827">Metrics / Results</h3>
     {(metrics_table if metrics_table else "<div style='color:#6b7280'>—</div>")}
 
     <h3 style="margin:18px 0 8px;font-size:14px;color:#111827">What failed</h3>
     {(failures_html if failures_html else "<div style='color:#6b7280'>—</div>")}
 
     <h3 style="margin:18px 0 8px;font-size:14px;color:#111827">Files created</h3>
     {(files_html if files_html else "<div style='color:#6b7280'>—</div>")}
 
     <h3 style="margin:18px 0 8px;font-size:14px;color:#111827">Next steps</h3>
     {(next_steps_html if next_steps_html else "<div style='color:#6b7280'>—</div>")}
 
     <div style="margin-top:18px;font-size:12px;color:#6b7280">
       Generated by <code>atlas-heartbeat</code>.
     </div>
   </div>
 </div>
 """.strip()
