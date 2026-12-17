"""Check a built static site for search, AI-answer and agent readiness basics.

Usage: python3 check_ai_visibility.py <built-site-folder> [--strict]

Reads only local files. Prints ERROR and WARN lines, then a summary.
Exits 1 only with --strict and at least one ERROR, so it can start as a
warn-only PR check and be made blocking later.
"""
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

ANSWER_BOTS = ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User",
               "Claude-SearchBot", "Claude-User", "Googlebot", "Bingbot"]


def snippet_limit(directives):
    """Name a robots directive that keeps text out of snippets and AI answers, or ''."""
    for part in directives.lower().replace(" ", "").split(","):
        if part.startswith(("googlebot:", "robots:")):  # "X-Robots-Tag: googlebot: nosnippet"
            part = part.split(":", 1)[1]
        if part == "nosnippet" or (part.startswith("max-snippet:") and part != "max-snippet:-1"):
            return part
    return ""


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.description = None
        self.canonical = None
        self.robots_meta = ""
        self.nosnippet_attr = False
        self.og_image = ""
        self.h1 = 0
        self.svg = 0
        self.jsonld = []
        self._in = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if "data-nosnippet" in a:
            self.nosnippet_attr = True
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "svg":
            self.svg += 1
        elif tag == "title" and not self.svg:  # an <svg> <title> is an image label, not the page title
            self._in, self._buf = "title", []
        elif tag == "meta":
            name = a.get("name", "").lower()
            if name == "description":
                self.description = a.get("content", "")
            elif name in ("robots", "googlebot"):
                self.robots_meta += "," + a.get("content", "").lower()
            elif a.get("property", "").lower() == "og:image":
                self.og_image = a.get("content", "")
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical = a.get("href", "")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in, self._buf = "jsonld", []

    def handle_data(self, data):
        if self._in:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == "svg" and self.svg:
            self.svg -= 1
        if self._in == "title" and tag == "title":
            self.title = "".join(self._buf).strip()
            self._in = None
        elif self._in == "jsonld" and tag == "script":
            self.jsonld.append("".join(self._buf))
            self._in = None


ARTICLE_TYPES = {"Article", "NewsArticle", "BlogPosting"}


def articles(item):
    """Yield every Article-like dict in a JSON-LD item, including inside @graph."""
    if isinstance(item, list):
        for x in item:
            yield from articles(x)
    elif isinstance(item, dict):
        kind = item.get("@type")
        if ARTICLE_TYPES & set(kind if isinstance(kind, list) else [kind]):
            yield item
        yield from articles(item.get("@graph", []))


def article_warnings(rel, page):
    """Discover and Top Stories favour a large, page-specific image (Google Discover guide)."""
    found = []
    for block in page.jsonld:
        try:
            found += articles(json.loads(block))
        except json.JSONDecodeError:
            pass  # reported by the main JSON-LD check
    if not found:
        return []
    out = []
    if not (page.og_image or any(a.get("image") for a in found)):
        out.append(f"{rel}: article has no image (JSON-LD image or og:image, 1200px+ wide)")
    if "max-image-preview:large" not in page.robots_meta.replace(" ", ""):
        out.append(f"{rel}: article page lacks robots meta max-image-preview:large")
    return out


def robots_groups(text):
    """Return {agent_lowercase: [disallow paths]} from robots.txt."""
    groups, agents, in_rules = {}, [], False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, value = (s.strip() for s in line.split(":", 1))
        key = key.lower()
        if key == "user-agent":
            if in_rules:
                agents, in_rules = [], False
            agents.append(value.lower())
            groups.setdefault(value.lower(), [])
        elif key in ("disallow", "allow"):
            in_rules = True
            if key == "disallow" and value:
                for agent in agents:
                    groups[agent].append(value)
    return groups


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    strict = "--strict" in argv
    if len(args) != 1 or not pathlib.Path(args[0]).is_dir():
        print(__doc__)
        return 2
    root = pathlib.Path(args[0])
    errors, warns = [], []

    robots = root / "robots.txt"
    hidden = False
    if robots.exists():
        groups = robots_groups(robots.read_text(encoding="utf-8", errors="replace"))
        pages_all = [p for p in root.rglob("*.html") if p.name != "404.html"]
        def noindex(path):
            page = Page()
            page.feed(path.read_text(encoding="utf-8", errors="replace"))
            return "noindex" in page.robots_meta
        hidden = "/" in groups.get("*", []) and bool(pages_all) and all(noindex(p) for p in pages_all)
    if hidden:
        # A pre-launch site kept out of search on purpose (robots.txt Disallow: / and noindex on
        # every page). Nothing to check until launch; the full check starts once that is lifted.
        print("Site is hidden from search on purpose (robots.txt Disallow: / and noindex on every page).")
        print("Nothing to check until launch.")
        return 0
    if not robots.exists():
        warns.append("robots.txt: missing")
    else:
        text = robots.read_text(encoding="utf-8", errors="replace")
        groups = robots_groups(text)
        if "/" in groups.get("*", []):
            errors.append("robots.txt: 'User-agent: *' disallows the whole site")
        for bot in ANSWER_BOTS:
            if "/" in groups.get(bot.lower(), []):
                errors.append(f"robots.txt: blocks {bot}, an answer or search crawler")
        if "/" in groups.get("google-extended", []):
            warns.append("robots.txt: disallows Google-Extended, which also drops the site from "
                         "Gemini app answers (not AI Overviews); allow it unless James chose this")
        if not re.search(r"^\s*sitemap\s*:", text, re.I | re.M):
            warns.append("robots.txt: no Sitemap: line")

    headers = root / "_headers"
    if headers.exists():
        for line in headers.read_text(encoding="utf-8", errors="replace").splitlines():
            name, _, value = line.strip().partition(":")
            if name.lower() == "x-robots-tag" and snippet_limit(value):
                errors.append(f"_headers: X-Robots-Tag '{value.strip()}' limits snippets and AI answers")

    if not (root / "sitemap.xml").exists() and not list(root.glob("sitemap*.xml")):
        warns.append("sitemap.xml: missing")

    llms = root / "llms.txt"
    if not llms.exists():
        warns.append("llms.txt: missing (optional, low cost)")
    elif not llms.read_text(encoding="utf-8", errors="replace").lstrip().startswith("# "):
        warns.append("llms.txt: should start with '# ' and the site name")

    pages = sorted(p for p in root.rglob("*.html") if p.name != "404.html")
    titles = {}
    for path in pages:
        rel = path.relative_to(root)
        page = Page()
        page.feed(path.read_text(encoding="utf-8", errors="replace"))
        if "noindex" in page.robots_meta:
            continue
        limit = snippet_limit(page.robots_meta)
        if limit:
            errors.append(f"{rel}: robots meta '{limit}' limits snippets and AI answers")
        if page.nosnippet_attr:
            warns.append(f"{rel}: data-nosnippet hides a passage from snippets and AI answers; check it is meant")
        if not page.title:
            errors.append(f"{rel}: no <title>")
        else:
            titles.setdefault(page.title, []).append(str(rel))
            if not 15 <= len(page.title) <= 65:
                warns.append(f"{rel}: title is {len(page.title)} characters (aim for 50 to 60)")
        if page.description is None:
            errors.append(f"{rel}: no meta description")
        elif not 70 <= len(page.description) <= 170:
            warns.append(f"{rel}: description is {len(page.description)} characters (aim for 120 to 160)")
        if not page.canonical:
            warns.append(f"{rel}: no canonical link")
        elif not page.canonical.startswith("https://"):
            warns.append(f"{rel}: canonical is not a full https URL")
        if not page.lang:
            warns.append(f"{rel}: <html> has no lang")
        if page.h1 != 1:
            warns.append(f"{rel}: {page.h1} <h1> elements (want 1)")
        if not page.jsonld:
            warns.append(f"{rel}: no JSON-LD structured data")
        for block in page.jsonld:
            try:
                data = json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel}: JSON-LD does not parse ({exc.msg}, line {exc.lineno})")
                continue
            items = data if isinstance(data, list) else [data]
            for item in items:
                if isinstance(item, dict) and "@context" not in item:
                    warns.append(f"{rel}: JSON-LD block has no @context")
        warns += article_warnings(rel, page)

    for title, where in titles.items():
        if len(where) > 1:
            warns.append(f"duplicate title '{title[:40]}' on {len(where)} pages: {', '.join(where[:3])}")

    for line in errors:
        print(f"ERROR {line}")
    for line in warns:
        print(f"WARN  {line}")
    print(f"{len(pages)} pages checked: {len(errors)} errors, {len(warns)} warnings")
    return 1 if strict and errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
