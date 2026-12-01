"""Inspect on-page HTML signals without network access."""
from html.parser import HTMLParser


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title_parts = []
        self.in_title = False
        self.description = ""
        self.h1_count = 0
        self.images = 0
        self.missing_alt = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (attrs.get("name") or "").lower() == "description":
            self.description = attrs.get("content") or ""
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            self.images += 1
            self.missing_alt += int("alt" not in attrs or attrs["alt"] is None)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)


def analyze(html: str) -> dict:
    parser = PageParser()
    parser.feed(html)
    parser.close()
    title = " ".join("".join(parser.title_parts).split())
    issues = []
    if not title:
        issues.append("Missing title")
    if not parser.description.strip():
        issues.append("Missing meta description")
    if parser.h1_count != 1:
        issues.append("Review H1 structure")
    if parser.missing_alt:
        issues.append("Review images missing alt attributes")
    return {"title": title, "description": parser.description,
            "h1_count": parser.h1_count, "images": parser.images,
            "missing_alt": parser.missing_alt, "issues": issues}
