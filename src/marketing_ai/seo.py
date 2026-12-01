"""Analyze supplied HTML without making network requests."""
from html.parser import HTMLParser


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.description = ""
        self.h1_count = 0
        self.images = 0
        self.missing_alt = 0
        self.in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (data.get("name") or "").lower() == "description":
            self.description = data.get("content") or ""
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            self.images += 1
            self.missing_alt += int("alt" not in data or data["alt"] is None)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data


def analyze(html: str, *, allow_empty: bool = False) -> dict:
    if not isinstance(html, str) or (not allow_empty and not html.strip()):
        raise ValueError("HTML is required")
    page = Page()
    page.feed(html)
    page.close()
    findings = []
    if not page.title.strip():
        findings.append("Add a descriptive title.")
    if not page.description.strip():
        findings.append("Add a meta description.")
    if page.h1_count != 1:
        findings.append("Review the main heading structure.")
    if page.missing_alt:
        findings.append("Review images missing alt attributes.")
    return {"title": page.title.strip(), "description": page.description,
            "h1_count": page.h1_count, "images": page.images,
            "missing_alt": page.missing_alt, "findings": findings}
