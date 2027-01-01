"""Validate Hugo HTML, internal links, metadata, structured data, sitemap and RSS."""
import argparse
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET
from urllib.parse import unquote, urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.anchors = []
        self.refresh = ""
        self.ids = set()
        self.headings = 0
        self.has_title = False
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.canonical = ""
        self.rss = ""
        self.breadcrumbs = False
        self.missing_alt = False
        self.has_icon = False
        self.has_canonical = False
        self.has_description = False
        self.json_ld = []
        self._json = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href"):
            self.anchors.append(attrs)
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.refresh = attrs.get("content", "")
        if tag == "img" and "alt" not in attrs:
            self.missing_alt = True
        if tag == "link" and attrs.get("rel") == "icon":
            self.has_icon = True
        if tag == "h1":
            self.headings += 1
        if tag == "title":
            self.has_title = True
            self._in_title = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.has_canonical = bool(attrs.get("href"))
            self.canonical = attrs.get("href", "")
        if tag == "link" and attrs.get("type") == "application/rss+xml":
            self.rss = attrs.get("href", "")
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.meta[key] = attrs.get("content", "")
        if tag == "nav" and attrs.get("aria-label") == "Breadcrumb":
            self.breadcrumbs = True
        if tag == "meta" and attrs.get("name") == "description":
            self.has_description = bool(attrs.get("content"))
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self._json = ""

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._json is not None:
            self._json += data

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._json is not None:
            self.json_ld.append(json.loads(self._json))
            self._json = None

def validate_seo(root, prefix, pages, errors):
    """Check indexability, crawl metadata and project-specific schema from built output."""
    base = "https://cafecitosoftware.github.io" + prefix
    expected = set()
    titles, descriptions = set(), set()
    rss_url = base + "blog/index.xml"
    blog_urls = set()
    for path, page in pages.items():
        rel = path.relative_to(root).as_posix()
        is_404 = rel == "404.html"
        is_pager = bool(re.search(r"/page/\d+/index\.html$", rel))
        is_blog_post = rel.startswith("blog/") and rel.count("/") == 2 and not is_pager
        is_project = rel == "projects/oreo-flavors/index.html"
        public_url = base + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        if not is_404:
            if not is_pager:
                expected.add(public_url)
            if page.canonical != public_url:
                errors.append(f"{rel}: canonical {page.canonical!r} != {public_url!r}")
            if "noindex" in page.meta.get("robots", "").lower():
                errors.append(f"{rel}: indexable page has noindex")
        elif "noindex" not in page.meta.get("robots", "").lower():
            errors.append(f"{rel}: 404 must have noindex")
        if is_blog_post:
            blog_urls.add(public_url)
        title = page.title.strip()
        desc = page.meta.get("description", "").strip()
        if not title or not desc:
            errors.append(f"{rel}: empty search metadata")
        if not is_404:
            if title.casefold() in titles or desc.casefold() in descriptions:
                errors.append(f"{rel}: duplicate title or description")
            titles.add(title.casefold())
            descriptions.add(desc.casefold())
        values = {
            "og:title": title, "twitter:title": title,
            "og:description": desc, "twitter:description": desc,
            "og:url": page.canonical, "og:site_name": "Cafecito Software",
            "og:locale": "en_US", "twitter:card": "summary_large_image",
            "og:type": "article" if is_blog_post else "website",
        }
        for key, value in values.items():
            if page.meta.get(key) != value:
                errors.append(f"{rel}: invalid or missing {key}")
        image = page.meta.get("og:image", "")
        alt = page.meta.get("og:image:alt", "")
        if not image.startswith(base) or not (root / image[len(base):]).is_file():
            errors.append(f"{rel}: missing or non-local social image")
        if page.meta.get("twitter:image") != image or not alt or page.meta.get("twitter:image:alt") != alt:
            errors.append(f"{rel}: inconsistent social image metadata")
        if page.rss != rss_url:
            errors.append(f"{rel}: missing blog RSS discovery")
        if len(page.json_ld) != 1 or page.json_ld[0].get("@context") != "https://schema.org":
            errors.append(f"{rel}: expected one schema.org graph")
            continue
        graph = page.json_ld[0].get("@graph", [])
        if not isinstance(graph, list) or any(not isinstance(n, dict) for n in graph):
            errors.append(f"{rel}: invalid JSON-LD graph")
            continue
        nodes = {n.get("@type"): n for n in graph}
        ids = {n.get("@id") for n in graph}
        if None in ids or len(ids) != len(graph):
            errors.append(f"{rel}: missing or duplicate schema identifiers")
        required_types = {"Organization", "WebSite", "WebPage"}
        if is_blog_post:
            required_types |= {"BlogPosting", "BreadcrumbList"}
            article = nodes.get("BlogPosting", {})
            if not all(article.get(k) for k in ("headline", "datePublished", "dateModified", "image", "author", "publisher")):
                errors.append(f"{rel}: incomplete article schema")
        if is_project:
            required_types |= {"SoftwareApplication", "Dataset", "BreadcrumbList"}
            app = nodes.get("SoftwareApplication", {})
            dataset = nodes.get("Dataset", {})
            if app.get("url") != "https://cafecitosoftware.github.io/oreo-flavors/" or app.get("offers", {}).get("price") != "0":
                errors.append(f"{rel}: inaccurate application URL or price")
            dist = dataset.get("distribution", [])
            if {d.get("encodingFormat") for d in dist} != {"application/json", "text/csv"} or not all(dataset.get(k) for k in ("name", "description", "license", "sameAs")):
                errors.append(f"{rel}: incomplete dataset schema")
            if any(k in app for k in ("aggregateRating", "review")):
                errors.append(f"{rel}: unsupported application ratings")
        if not required_types <= nodes.keys():
            errors.append(f"{rel}: missing schema types {sorted(required_types - nodes.keys())}")
        if "BreadcrumbList" in required_types:
            items = nodes.get("BreadcrumbList", {}).get("itemListElement", [])
            if not page.breadcrumbs or [i.get("position") for i in items] != [1, 2, 3] or not items or items[-1].get("item") != public_url:
                errors.append(f"{rel}: invalid or invisible breadcrumbs")
        if nodes.get("WebPage", {}).get("url") != page.canonical:
            errors.append(f"{rel}: WebPage schema URL mismatch")

    try:
        sitemap = ET.parse(root / "sitemap.xml")
        urls = [e.text for e in sitemap.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        if set(urls) != expected or len(urls) != len(set(urls)):
            errors.append(f"Sitemap mismatch: missing {sorted(expected - set(urls))}, unexpected {sorted(set(urls) - expected)}")
        robots = (root / "robots.txt").read_text(encoding="utf-8")
        if f"Sitemap: {base}sitemap.xml" not in robots or "Disallow: /" in robots:
            errors.append("robots.txt must declare the canonical sitemap and allow crawling")
        feed = ET.parse(root / "blog/index.xml")
        feed_urls = {e.text for e in feed.findall("./channel/item/link")}
        if feed_urls != blog_urls:
            errors.append("Blog RSS item URLs do not match published blog articles")
    except (ET.ParseError, OSError, ValueError) as exc:
        errors.append(f"Could not validate sitemap, robots or RSS: {exc}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--prefix", default="/")
    parser.add_argument("--preview-drafts", action="store_true", help="Validate a separate build that includes drafts.")
    parser.add_argument("--preview-future", action="store_true", help="Validate a separate build that includes future publication dates.")
    parser.add_argument("--search-index", action="store_true", help="Check the production Pagefind bundle and indexed page count.")
    parser.add_argument("--as-of", type=datetime.fromisoformat, help="Use the same ISO-8601 clock as a simulated Hugo build.")
    args = parser.parse_args()
    now = args.as_of or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    root = args.root.resolve()
    prefix = "/" + args.prefix.strip("/") + "/" if args.prefix.strip("/") else "/"
    required = [
        "index.html", "projects/index.html", "projects/oreo-flavors/index.html",
        "blog/index.html", "blog/introducing-cafecito-software/index.html",
        "blog/cafecito-2026-rewind-dev-challenge/index.html", "search/index.html",
        "about/index.html", "contact/index.html", "privacy/index.html",
        "ai-usage/index.html", "404.html", "sitemap.xml", "robots.txt",
        "blog/index.xml", "images/social-preview.jpg",
        "blog/brand-identity-and-website-polish/index.html",
        "blog/seo-and-discoverability/index.html",
        "blog/blog-and-technical-content/index.html",
        "categories/index.html", "tags/index.html",
        "categories/announcements/index.html",
        "favicon.svg", "favicon.ico", "apple-touch-icon.png",
        "images/brand/moka-pot.svg", "images/brand/logo-1024.png",
        "images/brand/social-card.jpg", "images/brand/social-card.svg",
        "images/projects/oreo-flavors/oreo-flavors-tasting-progress.jpg",
        "images/projects/oreo-flavors/oreo-flavors-catalog-filters.jpg",
    ]
    errors = [f"Missing {path}" for path in required if not (root / path).is_file()]
    for source in Path("content/blog").glob("*.md"):
        if source.name == "_index.md":
            continue
        front = source.read_text(encoding="utf-8").split("---", 2)
        if len(front) <= 2:
            continue
        draft = bool(re.search(r"(?mi)^draft:\s*true\s*$", front[1]))
        # Hugo defaults publishDate to date when no explicit publishDate is present.
        match = re.search(r"(?mi)^publishDate:[ \t]*(.+)$", front[1])
        if match is None:
            match = re.search(r"(?mi)^date:[ \t]*(.+)$", front[1])
        future = False
        if match:
            published_at = datetime.fromisoformat(match.group(1).strip().strip("\"'"))
            if published_at.tzinfo is None:
                published_at = published_at.replace(tzinfo=timezone.utc)
            future = published_at > now
        expected = (not draft or args.preview_drafts) and (not future or args.preview_future)
        article = f"blog/{source.stem}/index.html"
        if (root / article).is_file() != expected:
            errors.append(f"{article}: publication state incorrect (draft={draft}, future={future}, expected={expected})")
    pages = {}
    aliases = {
        f"blog/{slug}/index.html"
        for slug in ("brand-identity-and-website-polish", "seo-and-discoverability",
                     "blog-and-technical-content", "community-and-engagement")
    }
    canonical_intro = "https://cafecitosoftware.github.io" + prefix + "blog/introducing-cafecito-software/"
    approved_social = {
        "https://github.com/cafecitosoftware",
        "https://github.com/bertcafecito",
        "https://x.com/bertcafecito",
        "https://bsky.app/profile/bertcafecito.bsky.social",
        "https://dev.to/bertcafecito",
    }
    for path in root.rglob("*.html"):
        page = Page()
        try:
            html = path.read_text(encoding="utf-8")
            page.feed(html)
            relative = path.relative_to(root).as_posix()
            if relative in aliases:
                if page.canonical != canonical_intro or page.refresh != f"0; url={canonical_intro}" or "noindex" not in page.meta.get("robots", ""):
                    errors.append(f"{relative}: invalid legacy article redirect")
                continue
            if "linkedin.com/in/" in html.lower():
                errors.append(f"{relative}: unapproved LinkedIn profile reference")
            if not approved_social <= {a["href"] for a in page.anchors}:
                errors.append(f"{relative}: approved social links missing")
            for anchor in page.anchors:
                target = urlsplit(anchor["href"])
                external = (bool(target.netloc) and
                            (target.netloc.lower() != "cafecitosoftware.github.io" or
                             not (target.path.startswith(prefix) or target.path == prefix.rstrip("/"))))
                if external and (anchor.get("target") != "_blank" or
                                 not {"noopener", "noreferrer"} <= set(anchor.get("rel", "").split())):
                    errors.append(f"{relative}: external link lacks tab isolation: {anchor['href']}")
                if not external and anchor.get("target") == "_blank":
                    errors.append(f"{relative}: internal link opens in a new tab: {anchor['href']}")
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
    validate_seo(root, prefix, pages, errors)
    # Pagination should reflect current published article counts, not removed historical posts.
    article_count = sum(1 for path in pages if re.fullmatch(r"blog/[^/]+/index\.html", path.relative_to(root).as_posix()))
    expected_pagers = set(range(2, (article_count + 2) // 3 + 1))
    actual_pagers = {int(p.parent.name) for p in (root / "blog/page").glob("*/index.html")}
    if actual_pagers != expected_pagers:
        errors.append(f"Blog pagination mismatch: expected {expected_pagers}, got {actual_pagers}")

    if args.search_index:
        try:
            entry = json.loads((root / "pagefind/pagefind-entry.json").read_text(encoding="utf-8"))
            indexed = sum(language["page_count"] for language in entry["languages"].values())
            eligible = sum(
                1 for path in pages
                if re.fullmatch(r"(?:blog|projects)/[^/]+/index\.html", path.relative_to(root).as_posix())
            )
            if indexed != eligible:
                errors.append(f"Pagefind indexed {indexed} pages; expected {eligible} published articles/projects")
            if not (root / "pagefind/pagefind.js").is_file():
                errors.append("Missing local Pagefind browser bundle")
        except (OSError, KeyError, TypeError, ValueError) as exc:
            errors.append(f"Invalid Pagefind search index: {exc}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(pages)} HTML pages, internal links, SEO metadata, schema, sitemap and RSS (base path {prefix}).")

if __name__ == "__main__":
    main()
