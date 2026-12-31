"""Static checks of documentation only. No remote or live product action."""
import json
import unittest
from pathlib import Path
from test_guide_privacy import findings

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/COMPUTER_CONNECTION_RECOVERY.md"

class RecoveryGuide(unittest.TestCase):
    def test_connection_layers_and_no_false_success(self):
        text = DOC.read_text(encoding="utf-8").casefold()
        for phrase in ("does not prove that the computer is powered off",
                       "computer reachable by that route",
                       "a window disappearing is not exit verification",
                       "app restart receipt does not establish dot reconnection",
                       "harmless read", "actual state unknown"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
    def test_graceful_scope_and_stop(self):
        text = DOC.read_text(encoding="utf-8").casefold()
        for phrase in ("ask the owner before closing the app",
                       "preserve unsaved work", "do not forcibly terminate processes",
                       "before quitting, confirm that the owner is available to relaunch",
                       "do not invent inaccessible controls or try elevated activation",
                       "reopen the same installed desktop app through its normal launcher once",
                       "do not re-pair automatically", "host key or certificate warning",
                       "stop if it remains unavailable", "uncertain effects are reconciled"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
    def test_companion_and_public_privacy(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertFalse(findings(text))
        self.assertIn("not required for the ordinary OpenAI Dots computer connection", text)
        self.assertIn("not a built in OpenAI restart feature", text)
        self.assertIn("Qwen 4 35B", text)
        self.assertIn("no live product test", text)
    def test_navigation_and_catalog(self):
        topics=json.loads((ROOT/"catalog.json").read_text())["topics"]
        rows=[row for row in topics if row["id"]=="GUIDE23"]
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["document"],"docs/COMPUTER_CONNECTION_RECOVERY.md")
        for path in ("README.md","docs/TROUBLESHOOTING.md","docs/COMPUTERS_AND_PERMISSIONS.md",
                     "docs/DOTS_ACCESS.md","docs/RELIABILITY.md","docs/LLM_WIKI.md",
                     "docs/MIND_MAP.md","docs/SOURCES.md"):
            with self.subTest(path=path):
                self.assertIn("COMPUTER_CONNECTION_RECOVERY.md",(ROOT/path).read_text())
    def test_receipt_keeps_close_and_exit_distinct(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Window closed; actual app exit unverified; reopen not attempted", text)
        self.assertIn("activation denied and no new app process verified; Dot remains unavailable", text)

    def test_overlay_conflict_and_missing_launch_custody(self):
        text=DOC.read_text(encoding="utf-8").casefold()
        for phrase in ("accessible label and application identity match",
                       "native hit reports the taskbar",
                       "conflicting evidence. hold",
                       "do not send input",
                       "one scoped launch attempt, then verify",
                       "launch unverified. hold; do not repeat",
                       "do not disable its service, change its settings",
                       "first verify that exact overlay and the current focus",
                       "do not use dismissal as permission to repeat it",
                       "a click receipt is not a launch receipt",
                       "owner opens the app manually"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase,text)
        self.assertIn("ui_target",next(row["tags"] for row in json.loads((ROOT/"catalog.json").read_text())["topics"] if row["id"]=="GUIDE23"))

    def test_exact_official_windows_reference_only(self):
        url = "https://learn.microsoft.com/en-us/windows/win32/api/shobjidl_core/nf-shobjidl_core-iapplicationactivationmanager-activateapplication"
        self.assertFalse(findings(url))
        for point_url in ("https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-windowfrompoint",
                          "https://learn.microsoft.com/en-us/windows/win32/api/uiautomationclient/nf-uiautomationclient-iuiautomation-elementfrompoint"):
            self.assertFalse(findings(point_url))
            for bad_point in (point_url+"/other",point_url+"?query=1",point_url+"#fragment"):
                self.assertIn("unreviewed_url",findings(bad_point))
        for bad in (url+"/other", url+"?query=1", url+"#other", url.replace("https:", "http:"),
                    "https://learn.microsoft.com/en-us/windows/other"):
            with self.subTest(url=bad):
                self.assertIn("unreviewed_url",findings(bad))

if __name__=="__main__":
    unittest.main()
