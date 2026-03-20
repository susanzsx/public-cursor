import unittest
from datetime import datetime

from atlas_heartbeat.models import CommandResult, HeartbeatReport, MetricRow
from atlas_heartbeat.render import render_html, render_subject


class TestRender(unittest.TestCase):
    def test_subject_includes_agent_name(self) -> None:
        r = HeartbeatReport(agent_name="Atlas", summary_line="Hello")
        self.assertEqual(render_subject(r), "[Atlas] Heartbeat: Hello")

    def test_html_escapes_content(self) -> None:
        r = HeartbeatReport(
            agent_name="Atlas",
            summary_line='x <script>alert("y")</script>',
            started_at=datetime(2026, 1, 1),
            finished_at=datetime(2026, 1, 1),
            commands=[CommandResult(command="echo '<b>hi</b>'", stdout="<b>hi</b>\n")],
            metrics=[MetricRow(name="AUC", value="0.80", notes="ok")],
            next_steps=["try threshold < 0.5"],
            files_created=["outbox/demo.html"],
        )
        html = render_html(r)
        self.assertIn("&lt;script&gt;alert(&quot;y&quot;)&lt;/script&gt;", html)
        self.assertIn("echo &#x27;&lt;b&gt;hi&lt;/b&gt;&#x27;", html)
        self.assertIn("&lt;b&gt;hi&lt;/b&gt;", html)


if __name__ == "__main__":
    unittest.main()
