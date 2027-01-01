"""Static public candidate guide checks. No external calls or live product tests."""
from pathlib import Path
import json
import ipaddress
import re
import unittest
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parents[1]
ALLOWED_HOSTS = {"help.openai.com", "developers.openai.com", "learn.chatgpt.com", "status.openai.com"}
# Exact public setup entry points and official Git tooling references.
REVIEWED_SETUP_URLS = {
    # Exact public research reference paths.
    ("api.congress.gov", "/"),
    ("cli.github.com", "/manual/gh_release_list"),
    ("cli.github.com", "/manual/gh_search"),
    ("cli.github.com", "/manual/gh_search_code"),
    ("cli.github.com", "/manual/gh_search_issues"),
    ("cli.github.com", "/manual/gh_search_repos"),
    ("csrc.nist.gov", "/publications"),
    ("datatracker.ietf.org", "/"),
    ("docs.aws.amazon.com", "/"),
    ("docs.github.com", "/en/search-github/github-code-search/understanding-github-code-search-syntax"),
    ("docs.github.com", "/en/search-github/searching-on-github/searching-for-repositories"),
    ("docs.github.com", "/en/search-github/searching-on-github/searching-issues-and-pull-requests"),
    ("github.com", "/advisories/"),
    ("github.com", "/python-jsonschema/jsonschema"),
    ("learn.microsoft.com", "/en-us/docs/"),
    ("nvd.nist.gov", "/"),
    ("pubmed.ncbi.nlm.nih.gov", "/"),
    ("python-jsonschema.readthedocs.io", "/en/stable/validate/"),
    ("www.cisa.gov", "/known-exploited-vulnerabilities-catalog"),
    ("www.crossref.org", "/"),
    ("www.federalregister.gov", "/"),
    ("www.govinfo.gov", "/"),
    ("www.w3.org", "/standards/"),
    # Exact public CAD vendor and format reference paths.
    ("www.freecad.org", "/features/"),
    ("help.autodesk.com", "/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-DIMENSIONS.htm"),
    ("help.autodesk.com", "/cloudhelp/ENU/Fusion-Designs/files/TPD-SUPPORTED-FILE-FORMATS.htm"),
    ("help.autodesk.com", "/cloudhelp/ENU/Fusion-Designs/files/ASM-EXPORT-DESIGN.htm"),
    ("help.autodesk.com", "/cloudhelp/ENU/Fusion-Mesh/files/MESH-EXPORT-TOOLS.htm"),
    ("3mf.io", "/spec/"),
    ("www.asd-ste100.org", "/"),
    ("ai.engineer", "/speakers/lauren-tan"),
    ("youtu.be", "/O_zcc6Xl12g"),
    ("github.com", "/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md"),
    ("youtu.be", "/NjoZoUm85x0"),
    ("youtu.be", "/r5GdlT226hE"),
    ("cursor.com", "/changelog/origin-code-hosting"),
    ("docs.grok.com", "/build/agents-window/origin"),
    ("github.com", "/PurpleIndustriesAI/Repo_Clean_Protocol"),
    ("github.com", "/PurpleIndustriesAI/Guide_for_OpenAI_Dots"),
    ("github.com", "/PurpleIndustriesAI/Guide_for_OpenAI_Dots/discussions"),
    ("github.com", "/PurpleIndustriesAI/Repo_Clean_Protocol/blob/8c49c451b12a58f1d4cf16d82193378bbae73ba5/docs/GIT_RULES.md"),
    ("github.com", "/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/README.md"),
    ("github.com", "/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/docs/guide/README.md"),
    ("docs.github.com", "/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository"),
    ("docs.github.com", "/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository"),
    ("docs.github.com", "/en/billing/concepts/product-billing/github-actions"),
    ("github.com", "/PurpleIndustriesAI/AI_Prose"),
    ("github.com", "/PurpleIndustriesAI/AI_Prose/blob/main/docs/CLIENT_ADVOCACY.md"),
    ("openai.com", "/policies/usage-policies/"),
    ("chatgpt.com", "/pricing/"), ("chatgpt.com", "/plans/plus/"),
    ("developers.google.com", "/youtube/iframe_api_reference"),
    ("developers.google.com", "/youtube/terms/required-minimum-functionality"),
    ("chatgpt.com", "/download"), ("chatgpt.com", "/download/"),
    ("github.com", "/"), ("cli.github.com", "/"),
    ("git-scm.com", "/downloads"),
    ("docs.github.com", "/en/github-cli/github-cli/quickstart"),
    ("docs.github.com", "/en/github-cli/github-cli/authenticating-with-github-cli"),
}
PATTERNS = {
    "email": r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b",
    "uuid": r"(?i)\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b",
    "credential": r"(?i)\b(?:ghp_|github_pat_|sk-|xox[baprs]-|AKIA)[a-z0-9_-]{12,}\b",
    "auth_header": r"(?i)\bbearer\s+[a-z0-9._-]{14,}\b",
    "absolute_windows": r"(?i)(?:\b[a-z]:[\\/][^\s]+|\\\\[^\\\s]+\\[^\\\s]+)",
    "absolute_local": r"(?i)(?:^|[\s(\"'])(?:/(?:home|users|workspace|mnt|tmp|private|var/lib)/[^\s]+)",
    "phone": r"(?<!\w)(?:\+1[ .-]?)?(?:\([0-9]{3}\)[ .-]?|[0-9]{3}[ .-])[0-9]{3}[ .-][0-9]{4}(?!\w)",
    # Astra A3: public examples also reject generic credential assignments and SSN shapes.
    "credential_assignment": r"(?i)\b(?:password|passwd|passphrase|api[_ -]?key|client[_ -]?secret|access[_ -]?token|secret[_ -]?key)\b[\"']?\s*[:=]\s*(?:\"[^\"\r\n]{4,}\"|'[^'\r\n]{4,}'|[A-Za-z0-9_./~+\-]{4,})",
    "ssn_shape": r"(?<![\d-])\d{3}-\d{2}-\d{4}(?![\d-])",
    "private_artifact_reference": r"(?i)\b(?:libfile_[a-z0-9_-]{16,}|file_[0-9a-f]{20,})\b",
    "private_key_marker": r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
    "jwt_shape": r"\beyJ[a-zA-Z0-9_-]+\.eyJ[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]{12,}\b",
}
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
URL = re.compile(r'https?://[^\s<>)\]]+')
# Astra A4: parse finite private address shapes, not every dotted number.
IPV4_CANDIDATE = re.compile(r"(?<![\w.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![\w]|\.[0-9])")
# Astra A5: tokenize and parse standard local IPv6 forms. Do not use
# is_private alone: documentation ranges are intentionally not local here.
IPV6_CANDIDATE = re.compile(r"(?i)(?<![\w:.])[0-9a-f:.]*:[0-9a-f:.]+(?![\w:]|\.[0-9])")

def local_ipv4(address):
    a,b,*_=address.packed
    return a in (10,127) or (a==192 and b==168) or (a==172 and 16<=b<=31) or (a==169 and b==254)

def private_address(text):
    for match in IPV4_CANDIDATE.finditer(text):
        try:address=ipaddress.IPv4Address(match.group())
        except ValueError:continue
        if local_ipv4(address):return True
    for match in IPV6_CANDIDATE.finditer(text):
        try:address=ipaddress.IPv6Address(match.group().rstrip('.'))
        except ValueError:continue
        mapped=address.ipv4_mapped
        if mapped is not None:
            if local_ipv4(mapped):return True
        elif address.is_loopback or address.is_link_local or (address.packed[0] & 0xfe == 0xfc):
            return True
    return False

def findings(text):
    out={name for name,pattern in PATTERNS.items() if re.search(pattern,text)}
    if private_address(text):out.add("private_ip")
    for match in URL.finditer(text):
        parsed=urlsplit(match.group().rstrip(".,;"))
        official_entry = parsed.netloc=="chatgpt.com" and parsed.path=="/dots" and not parsed.fragment
        public_release = parsed.netloc=="github.com" and parsed.path=="/PurpleIndustriesAI/Guide_for_OpenAI_Dots/releases/tag/v1.0.0" and not parsed.fragment
        public_setup = (parsed.netloc, parsed.path) in REVIEWED_SETUP_URLS and not parsed.fragment
        # Orion: exact reviewed public source anchor. No arbitrary repository or fragment.
        public_source = (parsed.netloc, parsed.path, parsed.fragment) == (
            "github.com", "/PurpleIndustriesAI/Guide_for_OpenAI_Dots/blob/7258088b370fe0c42bf1d623de50c7dd79f4879d/apps/local_schedule_manager/dots_schedule/store.py", "L152-L166")
        if parsed.scheme!="https" or (parsed.netloc not in ALLOWED_HOSTS and not official_entry and not public_release and not public_setup and not public_source) or parsed.query:
            out.add("unreviewed_url")
    return out
def nested_findings(value):
    """Inspect raw public fixture strings and keys without escaping away markers."""
    out=set()
    if type(value) is str:
        return findings(value)
    if type(value) is dict:
        for key, item in value.items():
            out.update(nested_findings(key));out.update(nested_findings(item))
    elif type(value) is list:
        for item in value:out.update(nested_findings(item))
    return out

def public_docs():
    return [ROOT/"README.md",ROOT/"SECURITY.md",ROOT/"CONTRIBUTING.md",ROOT/"LICENSE",ROOT/"catalog.json",*sorted((ROOT/"docs").glob("*.md")),*sorted((ROOT/"docs").glob("*.csv")),*sorted((ROOT/"docs").glob("*.json"))]
class GuideChecks(unittest.TestCase):
    def test_public_text_privacy(self):
        for path in public_docs():
            with self.subTest(path=path.name):
                self.assertFalse(findings(path.read_text(encoding="utf-8")))
    def test_exact_public_setup_paths_only(self):
        for host, path in REVIEWED_SETUP_URLS:
            url = "https://" + host + path
            self.assertFalse(findings(url))
            for suffix in ("?token=fictional", "#fragment"):
                self.assertIn("unreviewed_url", findings(url + suffix))
        for url in ("https://github.com/fictional/private", "https://docs.github.com/en/fictional",
                    "https://cli.github.com/unreviewed", "https://git-scm.com/fictional"):
            self.assertIn("unreviewed_url", findings(url))
    def test_exact_public_release_link_only(self):
        base = "https://" + "github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots/releases/tag/"
        self.assertFalse(findings(base + "v1.0.0"))
        for url in (base + "v1.0.1", base + "v1.0.0?token=fictional", base + "v1.0.0#fragment",
                    "https://github.com/fictional/private/releases/tag/v1.0.0",
                    "https://github.com.example.invalid/PurpleIndustriesAI/Guide_for_OpenAI_Dots/releases/tag/v1.0.0"):
            self.assertIn("unreviewed_url", findings(url))
    def test_exact_public_source_anchor_only(self):
        url = "https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots/blob/7258088b370fe0c42bf1d623de50c7dd79f4879d/apps/local_schedule_manager/dots_schedule/store.py"
        self.assertFalse(findings(url+"#L152-L166"))
        for candidate in (url, url+"#L152-L167", url+"?token=fictional#L152-L166",
                          url.replace("github.com", "github.com.example.invalid")+"#L152-L166",
                          url.replace("7258088b370fe0c42bf1d623de50c7dd79f4879d", "main")+"#L152-L166"):
            self.assertIn("unreviewed_url", findings(candidate))
    def test_synthetic_sensitive_controls(self):
        # Construct fictional indicators only; no actual private data.
        raw=["sample"+chr(64)+"example.invalid","https"+"://example.invalid/p",
             "C"+":\\fiction\\sample","/"+"home"+"/fiction/file",
             "ghp_"+"x"*20,"00000000-"+"0000-0000-0000-000000000000",
             "555"+"-555-0100","192"+".168.2.1",
             "password"+"="+"fictional-value", "api_key"+": "+chr(34)+"fictional-value"+chr(34),
             "000"+"-00-0000", "libfile_"+"x"*24, "-----BEGIN "+"PRIVATE KEY-----"]
        for value in raw:
            with self.subTest(value=value):self.assertTrue(findings(value))
    def test_finite_private_address_ranges(self):
        for token in ('10'+'.0.0.1','127'+'.255.255.255','192'+'.168.0.1','172'+'.16.0.1','172'+'.31.255.255', '169'+'.254.0.1', 'fc00'+ '::', 'FDFF'+ '::1', '['+'fd00'+ '::1'+']:443', 'sentinel '+'fd00'+ ':0:0:0:0:0:0:1'+'.'):
            with self.subTest(category='fictional private address'):
                self.assertIn('private_ip',findings(token))
        for token in ('2026.12.31','version v1.2.3.4','version 1.2.3.4','172'+'.15.0.1','172'+'.32.0.1','169'+'.253.0.1','172'+'.16.999.1','2001'+':db8::1','fc00'+':invalid','2026-12-31'):
            with self.subTest(category='not a private address'):
                self.assertNotIn('private_ip',findings(token))

    def test_standard_local_ipv6_ranges(self):
        local=('::'+'1','0:0:0:0:0:0:0:'+'1','fe80'+'::1','FEBF'+'::1','['+'fe80'+'::1%fixture'+']:443','::ffff'+':c0a8:101','::ffff'+':7f00:1','::ffff'+':ac10:1','::ffff'+':a00:1','::ffff'+':a9fe:1','::ffff:'+ '192'+'.168.1.1')
        for token in local:
            with self.subTest(category='fictional local address'):
                self.assertIn('private_ip',findings(token))
        for token in ('2001'+':db8::1','2001'+':4860::1','::ffff'+':808:808','fe7f'+'::1','fec0'+'::1','12:34:56','2026-12-31T12:00:00Z','version 1.2.3.4','not an address '+ '::ffff:invalid'):
            with self.subTest(category='not a standard local address'):
                self.assertNotIn('private_ip',findings(token))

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
        for name in ("SCHEDULING.md","LLM_WIKI.md","MIND_MAP.md","GETTING_STARTED.md","EVERYDAY_WORKFLOWS.md","COMPUTERS_AND_PERMISSIONS.md","DEVELOPER_PLAYBOOK.md","TROUBLESHOOTING.md","SOURCES.md"): self.assertIn("docs/"+name,paths)
    def test_scheduling_controls_visible(self):
        s=(ROOT/"docs/SCHEDULING.md").read_text()
        for literal in ("A setup acknowledgment does not replace readback","Do not stack tasks","not proof of uninterrupted execution","before any repeat","No verified public app release","separate Dot limits","Qwen 4 35B"):
            with self.subTest(literal=literal):self.assertIn(literal.casefold(),s.casefold())
    def test_every_catalog_topic_reachable_from_readme(self):
        targets={row["document"] for row in json.loads((ROOT/"catalog.json").read_text())["topics"]}
        seen=set();pending=[ROOT/"README.md"]
        while pending:
            path=pending.pop()
            relative=str(path.relative_to(ROOT))
            if relative in seen:continue
            seen.add(relative)
            if path.suffix!=".md":continue
            for link in LINK.findall(path.read_text(encoding="utf-8")):
                if link.startswith(("https://","#")):continue
                target=(path.parent/link.split("#",1)[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(),str(target.relative_to(ROOT)) if target.is_relative_to(ROOT) else "outside")
                pending.append(target)
        self.assertFalse(targets-seen)
    def test_critical_boundary_guidance(self):
        expected={
          "README.md":["not always the final outcome","does not consume the shared"],
          "docs/GETTING_STARTED.md":["mobile web is not supported","Activity","account and workspace"],
          "docs/COMPUTERS_AND_PERMISSIONS.md":["does not grant access","separate","not ordinary SMS"],
          "docs/COST_MINIMIZATION.md":["saved instruction cannot add a confirmation","separate"],
          "docs/SCHEDULING.md":["3 for Free and Go","5 for Plus","10 for Business and Edu","15 for Pro and Enterprise","snapshot","not automatically"],
          "docs/DEVELOPER_PLAYBOOK.md":["One writer","exact remote revision","actual model"],
          "docs/TROUBLESHOOTING.md":["before any repeat","preserve the evidence"],
          "docs/SOURCES.md":["do not establish","December 31, 2026"],
        }
        for name,phrases in expected.items():
            text=(ROOT/name).read_text(encoding="utf-8").casefold()
            for phrase in phrases:
                with self.subTest(name=name,phrase=phrase):self.assertIn(phrase.casefold(),text)
    def test_catalog_covers_all_top_level_markdown_docs(self):
        topics=json.loads((ROOT/"catalog.json").read_text())["topics"]
        paths={row["document"] for row in topics}
        for path in (ROOT/"docs").glob("*.md"):
            self.assertIn(str(path.relative_to(ROOT)),paths)
        self.assertEqual(len(paths),47)
    def test_primary_source_register_has_no_unreviewed_urls(self):
        source=(ROOT/"docs/SOURCES.md").read_text(encoding="utf-8")
        self.assertFalse(findings(source))
        self.assertGreaterEqual(len(set(URL.findall(source))),15)
if __name__=="__main__": unittest.main()
