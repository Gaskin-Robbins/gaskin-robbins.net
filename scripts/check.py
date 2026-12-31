"""Dependency-free checks for the publishable static site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.tags = []
        self.lang = None
        self.meta = {}
        self.app_hosts = []
        self._item_link = None
        self._host_text = None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if tag == "html":
            self.lang = attrs.get("lang")
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"Duplicate ID: {attrs['id']}"
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if name in attrs:
                self.links.append(attrs[name])
        if tag == "meta":
            self.meta[attrs.get("name", attrs.get("property"))] = attrs.get("content")
        if tag == "li":
            self._item_link = None
        if tag == "a":
            self._item_link = attrs.get("href")
        if tag == "span" and "apps-host" in attrs.get("class", "").split():
            self._host_text = []

    def handle_data(self, data):
        if self._host_text is not None:
            self._host_text.append(data)

    def handle_endtag(self, tag):
        if tag == "span" and self._host_text is not None:
            self.app_hosts.append((self._item_link, "".join(self._host_text).strip()))
            self._host_text = None
        if tag == "li":
            self._item_link = None


def check():
    documents = {p: Document(p.read_text()) for p in PUBLIC.glob("*.html")}
    for path, doc in documents.items():
        assert doc.lang == "en", f"Missing language: {path.name}"
        for tag in ("title", "main", "h1"):
            assert doc.tags.count(tag) == 1, f"Expected one {tag}: {path.name}"
        assert doc.meta.get("viewport"), f"Missing viewport: {path.name}"
        assert "script" not in doc.tags, "This static site should not need JavaScript"
        for link in doc.links:
            url = urlsplit(link)
            assert url.scheme in ("", "https"), f"Unexpected URL scheme: {link}"
            if url.scheme or url.netloc:
                continue
            target = PUBLIC / unquote(url.path.lstrip("/")) if url.path else path
            if target.is_dir():
                target = target / "index.html"
            assert target.is_file(), f"Missing asset: {link} in {path.name}"
            if url.fragment:
                assert url.fragment in documents[target].ids, f"Broken anchor: {link}"
    home = documents[PUBLIC / "index.html"]
    for name in ("description", "og:title", "og:description", "og:image", "og:url"):
        assert home.meta.get(name), f"Missing metadata: {name}"
    assert home.meta["og:url"] == "https://gaskin-robbins.net/"
    assert "https://github.com/Gaskin-Robbins/Lyarr" in home.links, "Missing public Lyarr repository link"
    assert not any(
        urlsplit(link).netloc in ("", "gaskin-robbins.net") and
        urlsplit(link).path in ("/apps", "/apps/", "/apps.html")
        for link in home.links
    ), "The apps index must not appear on the public homepage"
    apps = documents[PUBLIC / "apps.html"]
    assert apps.meta.get("robots") == "noindex, nofollow"
    hosts = (
        "gaskin-robbins.net",
        *(f"{name}.gaskin-robbins.net" for name in (
            "guest", "ntfy", "id", "vtt", "career", "closet", "mealie",
            "home", "health", "plants", "baby", "nutrition", "workout", "wiki", "fantasy", "body",
            "finance", "ghostfolio", "uptime", "adguard", "vantage", "cron", "terminal", "books",
            "chaptarr", "lyarr", "comics", "restart", "qbittorrent", "prowlarr", "sonarr", "radarr",
            "jellyfin",
        )),
    )
    assert [link for link in apps.links if urlsplit(link).scheme] == [
        f"https://{host}" for host in hosts
    ], "The apps index must list the complete household inventory"
    windows_apps = {
        "vtt", "career", "closet", "mealie", "workout", "ghostfolio", "books", "chaptarr", "lyarr", "comics",
        "qbittorrent", "prowlarr", "sonarr", "radarr", "jellyfin",
    }
    host_badges = {
        "gaskin-robbins.net": "Cloudflare Workers",
        "wiki.gaskin-robbins.net": "Cloudflare Workers",
        **{f"{name}.gaskin-robbins.net": "Windows desktop" for name in windows_apps},
    }
    expected_app_hosts = [(f"https://{host}", host_badges.get(host, "Raspberry Pi")) for host in hosts]
    assert apps.app_hosts == expected_app_hosts, "Every app must display its correct host"
    assert (PUBLIC / "social-card.png").is_file()
    config = json.loads((ROOT / "wrangler.jsonc").read_text())
    assert config["routes"] == [{"pattern": "gaskin-robbins.net", "custom_domain": True}]
    assert config["workers_dev"] is False and config["preview_urls"] is False
    assert config["assets"]["not_found_handling"] == "404-page"
    headers = (PUBLIC / "_headers").read_text()
    assert "frame-ancestors 'none'" in headers and "X-Content-Type-Options: nosniff" in headers
    assert "/apps*\n  X-Robots-Tag: noindex, nofollow" in headers
    sitemap = ET.parse(PUBLIC / "sitemap.xml")
    assert sitemap.find(".//{*}loc").text == "https://gaskin-robbins.net/"
    assert all(not urlsplit(loc.text).path.startswith("/apps") for loc in sitemap.findall(".//{*}loc"))
    print(f"Site checks passed: {len(documents)} HTML documents, local links, metadata, sitemap, and deployment scope.")


if __name__ == "__main__":
    check()
