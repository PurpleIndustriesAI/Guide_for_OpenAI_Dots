"""Static public candidate guide checks. No external calls or live product tests."""
from pathlib import Path
import json
import re
import unittest
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parents[1]
ALLOWED_HOSTS = {"help.openai.com", "developers.openai.com"}
PATTERNS = {
    "email": r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b",
    "uuid": r"(?i)\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b",
    "credential": r"(?i)\b(?:ghp_|github_pat_|sk-|xox[baprs]-|AKIA)[a-z0-9_-]{12,}\b",
    "auth_header": r"(?i)\bbearer\s+[a-z0-9._-]{14,}\b",
    "absolute_windows": r"(?i)(?:\b[a-z]:[\\/][^\s]+|\\\\[^\\\s]+\\[^\\\s]+)",
    "absolute_local": r"(?i)(?:^|[\s(\"'])(?:/(?:home|users|workspace|mnt|tmp|private|var/lib)/[^\s]+)",
    "phone": r"(?<!\w)(?:\+1[ .-]?)?(?:\([0-9]{3}\)[ .-]?|[0-9]{3}[ .-])[0-9]{3}[ .-][0-9]{4}(?!\w)",
    "private_ip": r"(?<![\d.])(?:127|10)\.\d{1,3}\.\d{1,3}\.\d{1,3}(?![\d.])|(?<![\d.])192\.168\.\d{1,3}\.\d{1,3}(?![\d.])",
}
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
URL = re.compile(r'https?://[^\s<>)\]]+')
def findings(text):
    out={name for name,pattern in PATTERNS.items() if re.search(pattern,text)}
    for match in URL.finditer(text):
        parsed=urlsplit(match.group().rstrip(".,;"))
        if parsed.scheme!="https" or parsed.netloc not in ALLOWED_HOSTS or parsed.query:
            out.add("unreviewed_url")
    return out
def public_docs():
    return [ROOT/"README.md",ROOT/"SECURITY.md",ROOT/"LICENSE",ROOT/"catalog.json",*sorted((ROOT/"docs").glob("*.md")),*sorted((ROOT/"docs").glob("*.csv"))]
class GuideChecks(unittest.TestCase):
    def test_public_text_privacy(self):
        for path in public_docs():
            with self.subTest(path=path.name):
                self.assertFalse(findings(path.read_text(encoding="utf-8")))
    def test_synthetic_sensitive_controls(self):
        # Construct fictional indicators only; no actual private data.
        raw=["sample"+chr(64)+"example.invalid","https"+"://example.invalid/p",
             "C"+":\\fiction\\sample","/"+"home"+"/fiction/file",
             "ghp_"+"x"*20,"00000000-"+"0000-0000-0000-000000000000",
             "555"+"-555-0100","192"+".168.2.1"]
        for value in raw:
            with self.subTest(value=value):self.assertTrue(findings(value))
    def test_local_links_resolve(self):
        for path in public_docs():
            if path.suffix!=".md":continue
            for link in LINK.findall(path.read_text(encoding="utf-8")):
                if link.startswith(("https://","#")):continue
                with self.subTest(path=path.name,link=link):
                    target=(path.parent/link.split("#",1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
    def test_catalog_unique_and_complete(self):
        topics=json.loads((ROOT/"catalog.json").read_text())["topics"]
        ids=[row["id"] for row in topics]; paths=[row["document"] for row in topics]
        self.assertEqual(len(set(ids)),len(ids)); self.assertEqual(len(set(paths)),len(paths))
        self.assertTrue(all((ROOT/p).resolve().is_relative_to(ROOT) and (ROOT/p).is_file() for p in paths))
        for name in ("SCHEDULING.md","LLM_WIKI.md","MIND_MAP.md"): self.assertIn("docs/"+name,paths)
    def test_scheduling_controls_visible(self):
        s=(ROOT/"docs/SCHEDULING.md").read_text()
        for literal in ("A setup acknowledgment does not replace readback","Do not stack tasks","not proof of uninterrupted execution","before any repeat","No verified public app release","separate Dot limits","Qwen 4 35B"):
            with self.subTest(literal=literal):self.assertIn(literal.casefold(),s.casefold())
if __name__=="__main__": unittest.main()
