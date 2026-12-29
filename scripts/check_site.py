"""Validate rendered Hugo pages, required content, and internal assets/links."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()
        self.headings = 0
        self.has_title = False
        self.missing_alt = False
        self.has_icon = False
        self.has_canonical = False
        self.has_description = False
        self.json_ld = []
        self._json = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" and "alt" not in attrs:
            self.missing_alt = True
        if tag == "link" and attrs.get("rel") == "icon":
            self.has_icon = True
        if tag == "h1":
            self.headings += 1
        if tag == "title":
            self.has_title = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.has_canonical = bool(attrs.get("href"))
        if tag == "meta" and attrs.get("name") == "description":
            self.has_description = bool(attrs.get("content"))
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self._json = ""

    def handle_data(self, data):
        if self._json is not None:
            self._json += data

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            self.json_ld.append(json.loads(self._json))
            self._json = None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--prefix", default="/")
    args = parser.parse_args()
    root = args.root.resolve()
    prefix = "/" + args.prefix.strip("/") + "/" if args.prefix.strip("/") else "/"
    required = [
        "index.html", "projects/index.html", "projects/oreo-flavors/index.html",
        "blog/index.html", "blog/introducing-cafecito-software/index.html",
        "about/index.html", "contact/index.html", "privacy/index.html",
        "ai-usage/index.html", "404.html", "sitemap.xml", "robots.txt",
        "blog/index.xml", "images/social-preview.jpg",
        "blog/brand-identity-and-website-polish/index.html",
        "favicon.svg", "favicon.ico", "apple-touch-icon.png",
        "images/brand/moka-pot.svg", "images/brand/logo-1024.png",
        "images/brand/social-card.jpg", "images/brand/social-card.svg",
        "images/projects/oreo-flavors/tracker.jpg", "images/projects/oreo-flavors/catalog.jpg",
    ]
    errors = [f"Missing {path}" for path in required if not (root / path).is_file()]
    pages = {}
    for path in root.rglob("*.html"):
        page = Page()
        try:
            html = path.read_text(encoding="utf-8")
            page.feed(html)
            forbidden = ("https://x.com/bertcafecito", "https://bsky.app/profile/bertcafecito", "https://github.com/bertcafecito", "linkedin.com/in/", "Bert Cafecito")
            if any(value.lower() in html.lower() for value in forbidden):
                errors.append(f"{path.relative_to(root)}: personal profile reference")
            if page.missing_alt or not page.has_icon:
                errors.append(f"{path.relative_to(root)}: missing image alt attribute or favicon")
        except (ValueError, OSError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
            continue
        pages[path] = page
        if page.headings != 1 or not all((page.has_title, page.has_description, page.has_canonical, page.json_ld)):
            errors.append(f"{path.relative_to(root)}: missing single h1, title, description, canonical or JSON-LD")
    for path, page in pages.items():
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            raw = unquote(url.path)
            if not raw:
                target = path
            elif raw.startswith("/"):
                if not raw.startswith(prefix):
                    errors.append(f"{path.relative_to(root)}: link escapes base path: {href}")
                    continue
                target = root / raw[len(prefix):]
            else:
                target = path.parent / raw
            target = target.resolve()
            if not target.is_relative_to(root):
                errors.append(f"{path.relative_to(root)}: link escapes site: {href}")
                continue
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"{path.relative_to(root)}: broken internal link: {href}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(root)}: missing anchor: {href}")
    project_root = root / "projects"
    project_pages = sorted(p.relative_to(project_root).as_posix() for p in project_root.rglob("index.html") if p.parent != project_root)
    if project_pages != ["oreo-flavors/index.html"]:
        errors.append(f"Unexpected project pages: {project_pages}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(pages)} HTML pages and internal links (base path {prefix}).")

if __name__ == "__main__":
    main()
